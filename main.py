from flask import Flask
from flask_cors import CORS

from cogs.counter import counter

app = Flask(__name__)

app.register_blueprint(counter)

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )