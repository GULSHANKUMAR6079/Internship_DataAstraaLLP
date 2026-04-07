"""
run.py — New entry point for the Shopping Cart app.
Imports the existing app and registers additional blueprints.
Run this instead of app.py: python run.py
"""

from app import app
from models import db

# Import new route blueprints
from routes.product_admin_routes import product_admin_bp
from routes.cart_view_routes import cart_view_bp
from routes.order_routes import order_bp

# Register new blueprints
app.register_blueprint(product_admin_bp)
app.register_blueprint(cart_view_bp)
app.register_blueprint(order_bp)

# Override home route to serve the frontend
from flask import render_template, request, jsonify
from models import Customer

@app.route("/shop")
def shop_frontend():
    return render_template("index.html")

# Auto-register customer if they don't exist (solves FK constraint on cart)
@app.route("/customers/ensure", methods=["POST"])
def ensure_customer():
    data = request.json
    customer_id = data.get("customer_id", "").strip()
    if not customer_id:
        return jsonify({"error": "customer_id is required"}), 400

    existing = Customer.query.filter_by(customer_id=customer_id).first()
    if existing:
        return jsonify({"message": "Customer already exists", "customer_id": customer_id})

    new_customer = Customer(
        customer_id=customer_id,
        name=data.get("name", customer_id),
        phone=data.get("phone", "N/A")
    )
    db.session.add(new_customer)
    db.session.commit()
    return jsonify({"message": "Customer registered", "customer_id": customer_id}), 201

# Create tables if they don't exist
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
