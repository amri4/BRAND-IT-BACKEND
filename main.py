import os
import mycord
from flask import Flask
from flask_cors import CORS
from waitress import serve
from flask import request, jsonify

from cogs.counter import counter

app = Flask(__name__)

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

app.register_blueprint(counter)

if __name__ == "__main__":
    print("Starting Flask backend...", flush=True)

    port = int(os.environ.get(
        "SERVER_PORT",
        os.environ.get("PORT", 5000)
    ))

    print(f"Starting server on port {port}...", flush=True)

    serve(app, host="0.0.0.0", port=port)