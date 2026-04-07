from flask import Flask
from models import db
from config import Config

app = Flask(__name__)

# MySQL Connection
app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"mysql://{Config.MYSQL_USER}:{Config.MYSQL_PASSWORD}"
    f"@{Config.MYSQL_HOST}/{Config.MYSQL_DB}"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Import Routes
from routes.product_routes import product_bp
from routes.customer_routes import customer_bp
from routes.cart_routes import cart_bp
from routes.checkout_routes import checkout_bp

# Register Blueprints
app.register_blueprint(product_bp)
app.register_blueprint(customer_bp)
app.register_blueprint(cart_bp)
app.register_blueprint(checkout_bp)

@app.route("/")
def home():
    return "Shopping Cart Backend is Running Successfully 🚀"

if __name__ == "__main__":
    app.run(debug=True)
