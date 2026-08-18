import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("smartfulfill.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sku TEXT NOT NULL UNIQUE,
                item_name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                reorder_point INTEGER NOT NULL,
                lead_time_days INTEGER NOT NULL,
                category TEXT NOT NULL
            )
            """
        )

        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id TEXT NOT NULL UNIQUE,
                customer TEXT NOT NULL,
                sku TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                status TEXT NOT NULL,
                priority TEXT NOT NULL,
                promised_date TEXT NOT NULL
            )
            """
        )

        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS exceptions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                issue TEXT NOT NULL,
                severity TEXT NOT NULL,
                location TEXT NOT NULL,
                description TEXT NOT NULL
            )
            """
        )

        inventory_count = connection.execute("SELECT COUNT(*) FROM inventory").fetchone()[0]
        if inventory_count == 0:
            connection.executemany(
                """
                INSERT INTO inventory (sku, item_name, quantity, reorder_point, lead_time_days, category)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                [
                    ("SKU-1001", "Smart Speaker", 28, 35, 7, "Electronics"),
                    ("SKU-1002", "Wireless Mouse", 12, 25, 5, "Accessories"),
                    ("SKU-1003", "USB-C Cable", 42, 30, 3, "Accessories"),
                    ("SKU-1004", "Laptop Stand", 7, 20, 12, "Office"),
                    ("SKU-1005", "Bluetooth Earbuds", 18, 40, 9, "Electronics"),
                    ("SKU-1006", "Mechanical Keyboard", 9, 18, 8, "Office"),
                ],
            )

        order_count = connection.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
        if order_count == 0:
            connection.executemany(
                """
                INSERT INTO orders (order_id, customer, sku, quantity, status, priority, promised_date)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    ("ORD-1042", "Northwind Retail", "SKU-1001", 18, "Ready", "High", "2026-08-18"),
                    ("ORD-1043", "Harbor Labs", "SKU-1004", 4, "Pending", "Urgent", "2026-08-18"),
                    ("ORD-1044", "BluePeak", "SKU-1002", 10, "Packed", "Medium", "2026-08-19"),
                    ("ORD-1045", "Crestview Office", "SKU-1005", 5, "Queued", "High", "2026-08-19"),
                    ("ORD-1046", "Meridian Co.", "SKU-1006", 2, "Hold", "Low", "2026-08-20"),
                ],
            )

        exception_count = connection.execute("SELECT COUNT(*) FROM exceptions").fetchone()[0]
        if exception_count == 0:
            connection.executemany(
                """
                INSERT INTO exceptions (issue, severity, location, description)
                VALUES (?, ?, ?, ?)
                """,
                [
                    ("Supplier delay", "High", "SKU-1004", "Lead time extended by 3 days for the next inbound shipment."),
                    ("Carrier exception", "Medium", "ORD-1046", "Last-mile delivery route was rerouted due to weather conditions."),
                    ("Low stock threshold", "Medium", "SKU-1006", "Inventory is below reorder point and approaching a stockout."),
                ],
            )

        connection.commit()


def fetch_inventory():
    with get_connection() as connection:
        cursor = connection.execute("SELECT * FROM inventory")
        return [dict(row) for row in cursor.fetchall()]


def fetch_orders():
    with get_connection() as connection:
        cursor = connection.execute("SELECT * FROM orders")
        return [dict(row) for row in cursor.fetchall()]


def fetch_exceptions():
    with get_connection() as connection:
        cursor = connection.execute("SELECT * FROM exceptions")
        return [dict(row) for row in cursor.fetchall()]
