from flask import Blueprint, request, jsonify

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