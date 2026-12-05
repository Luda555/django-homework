from datetime import date
from decimal import Decimal

from database import SessionLocal
from models import OrderStatus
from crud_operations import (
    ClientCRUD,
    ProcedureCRUD,
    OrderCRUD,
    ProductCRUD,
)


def test_crud():
    session = SessionLocal()

    try:
        print("=== CLIENT CRUD ===")

        client = ClientCRUD.create(
            session,
            name="Anna Test",
            phone="+380991112233",
            email="anna_test@example.com"
        )
        print("Created client:", client.name)

        found_client = ClientCRUD.get_by_id(session, client.id)
        print("Found client:", found_client.name)

        ClientCRUD.update(
            session,
            client.id,
            name="Anna Updated"
        )
        print("Updated client:", ClientCRUD.get_by_id(
            session, client.id
        ).name)

        print("All clients:", len(ClientCRUD.get_all(session)))

        print("\n=== PROCEDURE CRUD ===")

        procedure = ProcedureCRUD.create(
            session,
            name="Facial Cleansing",
            description="Deep facial cleansing",
            price=Decimal("1200.00"),
            duration_minutes=60
        )
        print("Created procedure:", procedure.name)

        print("All procedures:", len(ProcedureCRUD.get_all(session)))

        print("\n=== ORDER CRUD ===")

        order = OrderCRUD.create(
            session,
            client_id=client.id,
            procedure_id=procedure.id,
            order_date=date.today(),
            status=OrderStatus.CREATED,
            total_price=Decimal("1200.00"),
            notes="Test order"
        )
        print("Created order:", order.id)

        OrderCRUD.update(
            session,
            order.id,
            status=OrderStatus.CONFIRMED
        )
        print("Updated order status:", OrderCRUD.get_by_id(
            session, order.id
        ).status.value)

        print("All orders:", len(OrderCRUD.get_all(session)))

        print("\n=== PRODUCT CRUD ===")

        product = ProductCRUD.create(
            session,
            name="Face Cream",
            quantity=20,
            unit_price=Decimal("450.00"),
            min_quantity=5
        )
        print("Created product:", product.name)

        ProductCRUD.update(
            session,
            product.id,
            quantity=15
        )
        print("Updated product quantity:", ProductCRUD.get_by_id(
            session, product.id
        ).quantity)

        print("All products:", len(ProductCRUD.get_all(session)))

        print("\n=== DELETE TESTS ===")

        print("Delete order:", OrderCRUD.delete(session, order.id))
        print("Delete product:", ProductCRUD.delete(session, product.id))
        print("Delete procedure:", ProcedureCRUD.delete(session, procedure.id))
        print("Delete client:", ClientCRUD.delete(session, client.id))

        print("\nAll CRUD operations completed successfully!")

    finally:
        session.close()


if __name__ == "__main__":
    test_crud()