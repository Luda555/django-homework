from models import Client, Procedure, Order, Product


class ClientCRUD:
    @staticmethod
    def create(session, **kwargs):
        client = Client(**kwargs)
        session.add(client)
        session.commit()
        session.refresh(client)
        return client

    @staticmethod
    def get_by_id(session, client_id):
        return session.query(Client).filter(Client.id == client_id).first()

    @staticmethod
    def get_all(session):
        return session.query(Client).all()

    @staticmethod
    def update(session, client_id, **kwargs):
        client = ClientCRUD.get_by_id(session, client_id)
        if client:
            for key, value in kwargs.items():
                setattr(client, key, value)
            session.commit()
            session.refresh(client)
        return client

    @staticmethod
    def delete(session, client_id):
        client = ClientCRUD.get_by_id(session, client_id)
        if client:
            session.delete(client)
            session.commit()
            return True
        return False


class ProcedureCRUD:
    @staticmethod
    def create(session, **kwargs):
        procedure = Procedure(**kwargs)
        session.add(procedure)
        session.commit()
        session.refresh(procedure)
        return procedure

    @staticmethod
    def get_by_id(session, procedure_id):
        return session.query(Procedure).filter(
            Procedure.id == procedure_id
        ).first()

    @staticmethod
    def get_all(session):
        return session.query(Procedure).all()

    @staticmethod
    def update(session, procedure_id, **kwargs):
        procedure = ProcedureCRUD.get_by_id(session, procedure_id)
        if procedure:
            for key, value in kwargs.items():
                setattr(procedure, key, value)
            session.commit()
            session.refresh(procedure)
        return procedure

    @staticmethod
    def delete(session, procedure_id):
        procedure = ProcedureCRUD.get_by_id(session, procedure_id)
        if procedure:
            session.delete(procedure)
            session.commit()
            return True
        return False


class OrderCRUD:
    @staticmethod
    def create(session, **kwargs):
        order = Order(**kwargs)
        session.add(order)
        session.commit()
        session.refresh(order)
        return order

    @staticmethod
    def get_by_id(session, order_id):
        return session.query(Order).filter(Order.id == order_id).first()

    @staticmethod
    def get_all(session):
        return session.query(Order).all()

    @staticmethod
    def update(session, order_id, **kwargs):
        order = OrderCRUD.get_by_id(session, order_id)
        if order:
            for key, value in kwargs.items():
                setattr(order, key, value)
            session.commit()
            session.refresh(order)
        return order

    @staticmethod
    def delete(session, order_id):
        order = OrderCRUD.get_by_id(session, order_id)
        if order:
            session.delete(order)
            session.commit()
            return True
        return False


class ProductCRUD:
    @staticmethod
    def create(session, **kwargs):
        product = Product(**kwargs)
        session.add(product)
        session.commit()
        session.refresh(product)
        return product

    @staticmethod
    def get_by_id(session, product_id):
        return session.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def get_all(session):
        return session.query(Product).all()

    @staticmethod
    def update(session, product_id, **kwargs):
        product = ProductCRUD.get_by_id(session, product_id)
        if product:
            for key, value in kwargs.items():
                setattr(product, key, value)
            session.commit()
            session.refresh(product)
        return product

    @staticmethod
    def delete(session, product_id):
        product = ProductCRUD.get_by_id(session, product_id)
        if product:
            session.delete(product)
            session.commit()
            return True
        return False