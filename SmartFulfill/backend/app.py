import os
from flask import Flask, render_template

from database import fetch_exceptions, fetch_inventory, fetch_orders, init_db
from decision_engine import prioritize_orders
from inventory_engine import inventory_overview

# Get the parent directory to locate frontend folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
template_dir = os.path.join(base_dir, 'frontend', 'templates')
static_dir = os.path.join(base_dir, 'frontend', 'static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)


@app.before_request
def setup_database():
    init_db()


@app.route("/")
def dashboard():
    inventory = fetch_inventory()
    orders = fetch_orders()
    exceptions = fetch_exceptions()
    priority_plan = prioritize_orders(orders, inventory)
    overview = inventory_overview(inventory)

    stats = {
        "total_items": overview["total_sku"],
        "low_stock": overview["low_stock_count"],
        "orders_ready": sum(1 for order in orders if order["status"] in {"Ready", "Packed"}),
        "at_risk": len(exceptions),
    }

    return render_template(
        "dashboard.html",
        stats=stats,
        inventory=inventory,
        priority_plan=priority_plan[:5],
        exceptions=exceptions[:3],
    )


@app.route("/inventory")
def inventory_page():
    inventory = fetch_inventory()
    overview = inventory_overview(inventory)
    return render_template("inventory.html", inventory=inventory, overview=overview)


@app.route("/orders")
def orders_page():
    orders = fetch_orders()
    inventory = fetch_inventory()
    priority_plan = prioritize_orders(orders, inventory)
    return render_template("orders.html", orders=priority_plan)


@app.route("/exceptions")
def exceptions_page():
    exceptions = fetch_exceptions()
    return render_template("exceptions.html", exceptions=exceptions)


if __name__ == "__main__":
    app.run(debug=True)
