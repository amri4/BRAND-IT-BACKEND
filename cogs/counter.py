from flask import Blueprint, request, jsonify

counter = Blueprint("counter", __name__)

@counter.route("/api/count", methods=["POST"])
def count_characters():

    data = request.get_json()

    text = data.get("text", "")

    return jsonify({
        "count": len(text)
    })