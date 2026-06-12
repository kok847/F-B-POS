from .repositories import ProductRepository, OrderRepository, PaymentRepository
from .models import Product, Order, OrderItem, Payment


class POSService:
    def __init__(self, session):
        self.session = session
        self.products = ProductRepository(session)
        self.orders = OrderRepository(session)
        self.payments = PaymentRepository(session)

    def create_product(self, name: str, price_cents: int, stock: int = 0):
        p = Product(name=name, price_cents=price_cents, stock=stock)
        self.products.add(p)
        return p

    def list_products(self):
        return self.products.list_all()

    def create_order(self, order_items):
        # order_items: list of dicts with product_id and quantity
        order = Order(total_cents=0)
        total = 0
        for it in order_items:
            product = self.products.get(it["product_id"]) if isinstance(it, dict) else self.products.get(it.product_id)
            if product is None:
                raise ValueError(f"Product {it['product_id']} not found")
            if product.stock < (it["quantity"] if isinstance(it, dict) else it.quantity):
                raise ValueError(f"Insufficient stock for product {product.id}")
            qty = it["quantity"] if isinstance(it, dict) else it.quantity
            product.stock -= qty
            line_total = product.price_cents * qty
            total += line_total
            oi = OrderItem(product_id=product.id, quantity=qty, unit_price_cents=product.price_cents)
            order.items.append(oi)
        order.total_cents = total
        self.orders.add(order)
        return order

    def add_payment(self, order: Order, amount_cents: int, method: str = "cash"):
        payment = Payment(order_id=order.id, amount_cents=amount_cents, method=method)
        self.payments.add(payment)
        return payment
