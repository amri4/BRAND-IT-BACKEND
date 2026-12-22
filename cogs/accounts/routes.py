from flask import Blueprint, request, jsonify, session

from .auth import verify_google_token
from .accounts import (get_user, create_user, get_membership)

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