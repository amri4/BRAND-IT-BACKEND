from flask import Blueprint, request, jsonify

accounts = Blueprint("accounts", __name__, url_prefix="/api/accounts")

@accounts.route("/register", methods=["POST"])
def registration():
    data = request.get_json()