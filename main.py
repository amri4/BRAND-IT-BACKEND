from flask import Flask
from flask_cors import CORS

from cogs.counter import counter

app = Flask(__name__)

CORS(app, origins=[
    "http://127.0.0.1:8000",
    "http://localhost:8000",
    "http://127.0.0.1:8158"
])

app.register_blueprint(counter)

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )