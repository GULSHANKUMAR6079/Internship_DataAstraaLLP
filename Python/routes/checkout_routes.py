from flask import Blueprint, request, jsonify
from models import db, Cart, Product, Order

checkout_bp = Blueprint("checkout", __name__)

@checkout_bp.route("/checkout", methods=["POST"])
def checkout():
    data = request.json
    customer_id = data["customer_id"]
    discount = data.get("discount", 0)

    cart_items = Cart.query.filter_by(customer_id=customer_id).all()

    total = 0
    for item in cart_items:
        product = Product.query.get(item.product_id)
        total += product.price * item.quantity

        # Reduce stock
        product.quantity -= item.quantity

    final_total = total * (1 - discount/100)

    # Save Order
    order = Order(
        customer_id=customer_id,
        total=total,
        discount=discount,
        final_total=final_total
    )

    db.session.add(order)

    # Clear Cart
    Cart.query.filter_by(customer_id=customer_id).delete()

    db.session.commit()

    return jsonify({
        "message": "Checkout successful!",
        "total": total,
        "final_total": final_total
    })
