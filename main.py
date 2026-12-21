import os
import mycord
from flask import Flask
from flask_cors import CORS
from waitress import serve
from flask import request, jsonify
from cogs.accounts.auth import verify_google_token
from cogs.accounts.accounts import get_user, create_user

from cogs.accounts.database import create_tables

create_tables()

from cogs.counter import counter

app = Flask(__name__)

app.secret_key = os.environ["SECRET_KEY"]

CORS(app, resources={
    r"/*": {
        "origins": [
            "http://127.0.0.1:8000",
            "http://localhost:8000",
            "http://127.0.0.1:8158",
            "https://localhost"
        ]
    }
})

@app.route("/api/auth/google", methods=["POST"])
def google_login():

    data = request.get_json()

    if not data or not data.get("token"):
        return jsonify({
            "error": "Missing Google token"
        }), 400

    google_user = verify_google_token(data["token"])

    if not google_user:
        return jsonify({
            "error": "Invalid Google token"
        }), 401

    if not google_user.get("email_verified"):
        return jsonify({
            "error": "Google email is not verified"
        }), 401

    user = get_user(google_user["google_id"])

    if not user:
        create_user(
            google_user["google_id"],
            google_user["email"],
            google_user["display_name"]
        )

        return jsonify({
            "status": "new_user"
        })

    return jsonify({
        "status": "existing_user"
    }), 200

app.register_blueprint(counter)

if __name__ == "__main__":
    print("Starting Flask backend...", flush=True)

    port = int(os.environ.get(
        "SERVER_PORT",
        os.environ.get("PORT", 5000)
    ))

    print(f"Starting server on port {port}...", flush=True)

    serve(app, host="0.0.0.0", port=port)