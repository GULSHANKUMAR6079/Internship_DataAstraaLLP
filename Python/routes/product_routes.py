from flask import Blueprint, jsonify
from models import Product

product_bp = Blueprint("products", __name__)

@product_bp.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()

    output = []
    for p in products:
        output.append({
            "id": p.id,
            "name": p.name,
            "price": p.price,
            "quantity": p.quantity,
            "category": p.category
        })

    return jsonify(output)
