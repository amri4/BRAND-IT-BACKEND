from flask import Blueprint, request, jsonify, session
from .database import db
from .auth import register, verify_email, login, resend_verification_code

accounts = Blueprint("accounts", __name__, url_prefix="/api/accounts")



@accounts.route("/register", methods=["POST"])
def registration():
    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Invalid request data."
        }), 400

    first_name = data.get("first_name")
    last_name = data.get("last_name")
    email = data.get("email")
    password = data.get("password")

    result = register(first_name, last_name, email, password)

    return jsonify(result)



@accounts.route("/resend", methods=["POST"])
def reverify():
    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Invalid request data."
        }), 400

    registration_token = data.get("registration_token")
    
    result = resend_verification_code(registration_token)
    
    return jsonify(result)



@accounts.route("/verify", methods=["POST"])
def verification():
    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Invalid request data."
        }), 400

    registration_token = data.get("registration_token")
    code = data.get("code")

    result = verify_email(registration_token, code)

    return jsonify(result)



@accounts.route("/login", methods=["POST"])
def logging_in():
    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Invalid request data."
        }), 400

    email = data.get("email")
    password = data.get("password")

    result = login(email, password)

    if result["status"] == "logged_in":
        session.clear()
        session["user_id"] = result["id"]

    return jsonify(result)



@accounts.route("/session", methods=["GET"])
def running_sessions():
    running_session = session.get("user_id")

    if not running_session:
        return jsonify({
            "status": "not_logged_in"
        })
    account = db.fetchone(
        "accounts",
        "id = ?",
        (running_session,)
    )
    if account is None or not account[5]:
        session.clear()
        return jsonify({
            "status": "not_logged_in"
        })
    return jsonify({
        "status": "logged_in",
        "id": account[0],
        "first_name": account[1],
        "last_name": account[2],
        "email": account[3]
    })



@accounts.route("/logout", methods=["POST"])
def logging_out():
    session.clear()
    return jsonify({
        "status": "logged_out"
    })