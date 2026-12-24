from flask import Blueprint

accounts = Blueprint("accounts", __name__)

@accounts.route("/api/accounts/register", methods=["POST"])
def registration():