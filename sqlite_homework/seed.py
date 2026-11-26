
import sqlite3

from database import init_db, DB_NAME
from models import (
    add_client,
    add_service,
    create_order,
    get_orders_with_details,
    update_order_status,
    add_inventory_item,
    get_low_stock_items
)


def seed_data():
    init_db()

    # Очищаємо попередні тестові дані для повторного запуску
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("DELETE FROM orders")
        conn.execute("DELETE FROM inventory")
        conn.execute("DELETE FROM clients")
        conn.execute("DELETE FROM services")

    # Клієнти
    clients = [
        add_client("Іваненко Олег", "0501112233", "oleg@gmail.com"),
        add_client("Петренко Марія", "0672223344", "maria@gmail.com"),
        add_client("Коваль Андрій", "0933334455", "andrii@gmail.com")
    ]

    # Послуги
    services = [
        add_service("Oil Change", 850.00, 60),
        add_service("Tire Rotation", 400.00, 30),
        add_service("Brake Check", 600.00, 45),
        add_service("Engine Diagnostics", 1200.00, 90)
    ]

    # Замовлення
    orders = [
        create_order(clients[0], services[0]),
        create_order(clients[1], services[1]),
        create_order(clients[2], services[2]),
        create_order(clients[0], services[3]),
        create_order(clients[1], services[0])
    ]

    # Змінюємо статуси замовлень
    update_order_status(orders[0], "Done")
    update_order_status(orders[1], "In Progress")
    update_order_status(orders[2], "Created")
    update_order_status(orders[3], "Done")
    update_order_status(orders[4], "In Progress")

    # Склад
    add_inventory_item("Моторна олива 5W-30", 2, 450.00)
    add_inventory_item("Гальмівні колодки", 1, 850.00)
    add_inventory_item("Повітряний фільтр", 10, 250.00)
    add_inventory_item("Масляний фільтр", 3, 180.00)
    add_inventory_item("Свічки запалювання", 2, 120.00)


def show_results():
    print("\n=== Замовлення ===")

    orders = get_orders_with_details()

    for order in orders:
        order_id, client_name, service_name, total_price, status = order

        print(
            f"[{order_id}] {client_name:<18} | "
            f"{service_name:<20} | "
            f"{total_price:.2f} | {status}"
        )

    print("\n=== Мало на складі (< 3 шт.) ===")

    items = get_low_stock_items(3)

    for item in items:
        print(f"{item[1]:<25}: {item[2]} шт.")


if __name__ == "__main__":
    seed_data()
    show_results()

