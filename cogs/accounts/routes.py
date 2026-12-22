from flask import Blueprint, request, jsonify, session
from datetime import date

from .auth import verify_google_token
from .accounts import (get_user, create_user, get_membership, create_family)

accounts = Blueprint("accounts", __name__)



@accounts.route("/api/auth/google", methods=["POST"])
def google_login():

    data = request.get_json(silent=True)

    if not data or not data.get("token"):
        return jsonify({"error": "Missing token"}), 400

    google_user = verify_google_token(data["token"])

    if not google_user:
        return jsonify({"error": "Invalid Google token"}), 401

    if not google_user["email_verified"]:
        return jsonify({"error": "Email not verified"}), 401

    user = get_user(google_user["google_id"])

    if not user:
        create_user(
            google_user["google_id"],
            google_user["email"],
            google_user["display_name"]
        )

    session.clear()
    session["google_id"] = google_user["google_id"]

    membership = get_membership(google_user["google_id"])

    if not membership:
        return jsonify({"status": "registration_required"})

    return jsonify({"status": "authenticated"})



@accounts.route("/api/auth/me", methods=["GET"])
def get_current_user():

    google_id = session.get("google_id")

    if not google_id:
        return jsonify({"authenticated": False}), 401

    user = get_user(google_id)

    if not user:
        session.clear()
        return jsonify({"authenticated": False}), 401

    membership = get_membership(google_id)
    
    return jsonify({
        "authenticated": True,
        "registered": membership is not None,
        "display_name": user[2],
        "email": user[1]
    })



@accounts.route("/api/auth/logout", methods=["POST"])
def logout():

    session.clear()

    return jsonify({
        "success": True,
        "message": "Logged out successfully"
    })



@accounts.route("/api/auth/register", methods=["POST"])
def register():

    google_id = session.get("google_id")

    if not google_id:
        return jsonify({"error": "Not authenticated"}), 401

    if get_membership(google_id):
        return jsonify({"error": "Already registered"}), 409

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid request"}), 400

    family_name = data.get("family_name", "").strip()
    relationship = data.get("relationship", "").lower()
    birth_date = data.get("birth_date", "")

    allowed_relationships = {
        "father", "mother", "son", "daughter",
        "brother", "sister", "grandfather",
        "grandmother", "other"
    }

    if not family_name or len(family_name) > 80:
        return jsonify({"error": "Invalid family name"}), 400

    if relationship not in allowed_relationships:
        return jsonify({"error": "Invalid relationship"}), 400

    try:
        parsed_date = date.fromisoformat(birth_date)

        if parsed_date > date.today():
            raise ValueError

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid birth date"}), 400

    family_id, invite_code = create_family(
        family_name,
        google_id,
        birth_date,
        relationship
    )

    return jsonify({
        "status": "registered",
        "family_id": family_id,
        "invite_code": invite_code
    })
