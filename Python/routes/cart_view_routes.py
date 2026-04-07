from flask import Blueprint, request, jsonify
from models import db, Cart, Product

cart_view_bp = Blueprint("cart_view", __name__)


# View cart for a customer (with product details and subtotals)
@cart_view_bp.route("/cart/<customer_id>", methods=["GET"])
def view_cart(customer_id):
    cart_items = Cart.query.filter_by(customer_id=customer_id).all()

    if not cart_items:
        return jsonify({"message": "Cart is empty", "items": [], "total": 0})

    items = []
    total = 0

    for item in cart_items:
        product = Product.query.get(item.product_id)
        if product:
            subtotal = product.price * item.quantity
            total += subtotal
            items.append({
                "cart_id": item.id,
                "product_id": item.product_id,
                "product_name": product.name,
                "price": product.price,
                "quantity": item.quantity,
                "subtotal": round(subtotal, 2),
                "category": product.category
            })

    return jsonify({
        "customer_id": customer_id,
        "items": items,
        "total": round(total, 2),
        "item_count": len(items)
    })


# Update quantity of an item in cart
@cart_view_bp.route("/cart/update", methods=["PUT"])
def update_cart_item():
    data = request.json
    cart_item = Cart.query.get(data["cart_id"])

    if not cart_item:
        return jsonify({"error": "Cart item not found"}), 404

    cart_item.quantity = data["quantity"]
    db.session.commit()

    return jsonify({"message": "Cart updated successfully!"})


# Remove a specific item from cart
@cart_view_bp.route("/cart/remove", methods=["DELETE"])
def remove_from_cart():
    data = request.json
    cart_item = Cart.query.get(data["cart_id"])

    if not cart_item:
        return jsonify({"error": "Cart item not found"}), 404

    db.session.delete(cart_item)
    db.session.commit()

    return jsonify({"message": "Item removed from cart!"})


# Clear entire cart for a customer
@cart_view_bp.route("/cart/clear/<customer_id>", methods=["DELETE"])
def clear_cart(customer_id):
    deleted = Cart.query.filter_by(customer_id=customer_id).delete()
    db.session.commit()

    return jsonify({
        "message": f"Cart cleared! {deleted} item(s) removed."
    })
