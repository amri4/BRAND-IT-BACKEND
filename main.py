import os
import mycord
from flask import Flask
from flask_cors import CORS
from waitress import serve
from dotenv import load_dotenv
load_dotenv()
from cogs.counter import counter
from cogs.accounts.routes import accounts
from cogs.accounts.database import create_tables


app = Flask(__name__)
create_tables()

app.config.update(
    SECRET_KEY=os.environ["SECRET_KEY"],
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_SAMESITE="None"
)

CORS(
    app,
    supports_credentials=True,
    resources={
        r"/*": {
            "origins": [
                "http://127.0.0.1:8000",
                "http://localhost:8000",
                "http://127.0.0.1:8158",
                "https://localhost"
            ]
        }
    }
)
app.register_blueprint(counter)
app.register_blueprint(accounts)


if __name__ == "__main__":
    print("Starting Flask backend...", flush=True)

    port = int(os.environ.get(
        "SERVER_PORT",
        os.environ.get("PORT", 5000)
    ))

    print(f"Starting server on port {port}...", flush=True)

    serve(app, host="0.0.0.0", port=port)