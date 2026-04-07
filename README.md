# DATA ASTRAA Project Repository
Welcome to the DATA ASTRAA project repository. This structured workspace is dedicated to analyzing datasets, building dynamic dashboards in **Power BI**, and deploying a robust backend infrastructure in **Python**.
## 📁 Repository Structure
The workspace is divided into two major components:
### 1. Power BI (`/Power BI`)
This directory contains raw datasets, interactive dashboards, and documented final solutions for data reporting tasks.
**📊 Datasets (Excel):**
- `Pharma_Sales_Database_Dirty.xlsx`: Initial raw pharmaceutical sales data.
- `customer_data.xlsx`: Customer tracking log.
- `financial_transactions.xlsx`: Financial tracking details.
- `inventory_data.xlsx`: Current stock levels and logistics.
- `sales_transactions.xlsx`: Transaction logs.
**📈 Dashboards (PBIX):**
- `Task_1.pbix` / `Task1.pbix`: Dashboard implementation for Task 1.
- `TASK_2.pbix` / `TASK 2.pbix`: Dashboard implementation for Task 2.
- `TASK_3.pbix`: Dashboard implementation for Task 3.
**📘 Solution Documents:**
- `Assignment 1 - Lectures 1-4.pdf`
- `Assignment 2 - Lectures 5-8.pdf`
- `TASK 1 PDF SOLUTION.pdf`
- `TASK_2 Solution.pdf`
---
### 2. Python (`/Python`)
This directory contains a complete **Shopping Cart API** system built with **Flask**, **SQLAlchemy**, and integrated with a MySQL database.
**⚙️ Core Files:**
- `app.py` & `run.py`: Application entry points, initializing the Flask server and blueprints.
- `models.py`: Relational database schemas for `Product`, `Customer`, `Cart`, and `Order`.
- `config.py`: MySQL database configuration details.
- `requirements.txt`: Python package manager dependencies.
**🌐 Routes & Templates:**
- `routes/product_routes.py` & `routes/product_admin_routes.py`: Admin/user side endpoints for managing products.
- `routes/customer_routes.py`: Handles customer accounts, details, and loyalty points.
- `routes/cart_routes.py` & `routes/cart_view_routes.py`: Handles cart operations (adding/viewing items).
- `routes/checkout_routes.py` & `routes/order_routes.py`: Checkout processing, generating final totals, and applying discounts.
- `templates/index.html`: Web user interface template.

## 🚀 Getting Started
### Running the Python Backend
1. Open your terminal and navigate to the project directory: `cd Python`
2. Install the necessary dependencies: `pip install -r requirements.txt`
3. Adjust the MySQL credentials in `config.py` to match your local database settings.
4. Launch the application: `python run.py`
5. Visit `http://127.0.0.1:5000` to interact with the user interface.
### Running the Power BI Projects
1. Launch **Power BI Desktop**.
2. Open any desired `.pbix` file (e.g., `Power BI/TASK_2.pbix`).
3. Ensure the active queries appropriately map to the Excel dataset logs embedded inside the `Power BI` folder.
