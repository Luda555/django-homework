
import sqlite3
from database import DB_NAME


def add_client(name, phone, email):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO clients (name, phone, email)
            VALUES (?, ?, ?)
            """,
            (name, phone, email)
        )
        return cursor.lastrowid


def add_service(name, price, duration):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO services (name, price, duration)
            VALUES (?, ?, ?)
            """,
            (name, price, duration)
        )
        return cursor.lastrowid


def create_order(client_id, service_id):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT price FROM services WHERE id = ?",
            (service_id,)
        )
        service = cursor.fetchone()

        if service is None:
            raise ValueError("Послугу не знайдено")

        total_price = service[0]

        cursor.execute(
            """
            INSERT INTO orders (client_id, service_id, status, total_price)
            VALUES (?, ?, 'Created', ?)
            """,
            (client_id, service_id, total_price)
        )

        return cursor.lastrowid


def get_all_orders():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders")
        return cursor.fetchall()


def get_orders_with_details():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT
                orders.id,
                clients.name,
                services.name,
                orders.total_price,
                orders.status
            FROM orders
            JOIN clients ON orders.client_id = clients.id
            JOIN services ON orders.service_id = services.id
            ORDER BY orders.id
        """)
        return cursor.fetchall()


def update_order_status(order_id, new_status):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE orders
            SET status = ?
            WHERE id = ?
            """,
            (new_status, order_id)
        )
        return cursor.rowcount > 0


def add_inventory_item(name, quantity, price):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO inventory (name, quantity, price)
            VALUES (?, ?, ?)
            """,
            (name, quantity, price)
        )
        return cursor.lastrowid


def get_low_stock_items(threshold):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT * FROM inventory
            WHERE quantity < ?
            ORDER BY quantity
            """,
            (threshold,)
        )
        return cursor.fetchall()
