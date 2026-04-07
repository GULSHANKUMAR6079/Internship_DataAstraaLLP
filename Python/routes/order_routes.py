from flask import Blueprint, jsonify
from models import Order

order_bp = Blueprint("orders", __name__)


# View order history for a customer
@order_bp.route("/orders/<customer_id>", methods=["GET"])
def get_orders(customer_id):
    orders = Order.query.filter_by(customer_id=customer_id).all()

    if not orders:
        return jsonify({"message": "No orders found", "orders": []})

    output = []
    for order in orders:
        output.append({
            "order_id": order.id,
            "customer_id": order.customer_id,
            "total": order.total,
            "discount": order.discount,
            "final_total": order.final_total
        })

    return jsonify({
        "customer_id": customer_id,
        "orders": output,
        "total_orders": len(output)
    })
