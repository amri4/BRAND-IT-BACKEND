from flask import Blueprint, request, jsonify
from .markets.mahmoud_elfar import get_product

barcode = Blueprint("barcode", __name__)

@barcode.route("/api/barcode", methods=["GET"])
def lookup():
    code = request.args.get("barcode", "")

    try:
        product = get_product(code)
        return jsonify(product), 200 if product else 404

    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    except Exception:
        return jsonify({"error": "Product lookup failed"}), 500