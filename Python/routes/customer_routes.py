from flask import Blueprint, request, jsonify
from models import db, Customer

customer_bp = Blueprint("customers", __name__)

@customer_bp.route("/customers", methods=["POST"])
def add_customer():
    data = request.json

    new_customer = Customer(
        customer_id=data["customer_id"],
        name=data["name"],
        phone=data["phone"]
    )

    db.session.add(new_customer)
    db.session.commit()

    return jsonify({"message": "Customer added successfully!"})
