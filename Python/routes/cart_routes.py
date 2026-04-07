from flask import Blueprint, request, jsonify
from models import db, Cart

cart_bp = Blueprint("cart", __name__)

@cart_bp.route("/cart/add", methods=["POST"])
def add_to_cart():
    data = request.json

    cart_item = Cart(
        customer_id=data["customer_id"],
        product_id=data["product_id"],
        quantity=data["quantity"]
    )

    db.session.add(cart_item)
    db.session.commit()

    return jsonify({"message": "Product added to cart!"})
