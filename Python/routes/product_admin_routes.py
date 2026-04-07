from flask import Blueprint, request, jsonify
from models import db, Product

product_admin_bp = Blueprint("product_admin", __name__)


# Add a new product
@product_admin_bp.route("/products", methods=["POST"])
def add_product():
    data = request.json

    new_product = Product(
        name=data["name"],
        price=data["price"],
        quantity=data["quantity"],
        category=data.get("category", "General")
    )

    db.session.add(new_product)
    db.session.commit()

    return jsonify({
        "message": "Product added successfully!",
        "product": {
            "id": new_product.id,
            "name": new_product.name,
            "price": new_product.price,
            "quantity": new_product.quantity,
            "category": new_product.category
        }
    }), 201


# Get a single product by ID
@product_admin_bp.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = Product.query.get(product_id)

    if not product:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "quantity": product.quantity,
        "category": product.category
    })


# Delete a product
@product_admin_bp.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = Product.query.get(product_id)

    if not product:
        return jsonify({"error": "Product not found"}), 404

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": f"Product '{product.name}' deleted successfully!"})
