from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Product Table
class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)
    quantity = db.Column(db.Integer)
    category = db.Column(db.String(50))


# Customer Table
class Customer(db.Model):
    __tablename__ = "customers"

    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.String(10), unique=True)
    name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    loyalty_points = db.Column(db.Integer, default=0)


# Cart Table
class Cart(db.Model):
    __tablename__ = "cart"

    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.String(10))
    product_id = db.Column(db.Integer)
    quantity = db.Column(db.Integer)


# Orders Table
class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.String(10))
    total = db.Column(db.Float)
    discount = db.Column(db.Float)
    final_total = db.Column(db.Float)
