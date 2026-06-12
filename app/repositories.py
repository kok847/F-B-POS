from .models import Product, Order, OrderItem, Payment


class ProductRepository:
    def __init__(self, session):
        self.session = session

    def add(self, product: Product):
        self.session.add(product)

    def get(self, product_id: int):
        return self.session.get(Product, product_id)

    def list_all(self):
        return self.session.query(Product).all()


class OrderRepository:
    def __init__(self, session):
        self.session = session

    def add(self, order: Order):
        self.session.add(order)

    def get(self, order_id: int):
        return self.session.get(Order, order_id)


class PaymentRepository:
    def __init__(self, session):
        self.session = session

    def add(self, payment: Payment):
        self.session.add(payment)
