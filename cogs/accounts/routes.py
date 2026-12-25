from flask import Blueprint, request, jsonify, session
from .auth import register, verify_email, login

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



@accounts.route("/verify", methods=["POST"])
def verification():
    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Invalid request data."
        }), 400

    email = data.get("email")
    code = data.get("code")

    result = verify_email(email, code)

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
        session["user_id"] = result["id"]

    return jsonify(result)