from flask import Flask, request, jsonify
from flask_cors import CORS
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import sessionmaker, declarative_base, relationship
import os

BASE = declarative_base()

class Product(BASE):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    price_cents = Column(Integer, nullable=False)
    stock = Column(Integer, nullable=False, default=0)


class Order(BASE):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    total_cents = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    items = relationship('OrderItem', back_populates='order', cascade='all, delete-orphan')


class OrderItem(BASE):
    __tablename__ = 'order_items'
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    product_id = Column(Integer, ForeignKey('products.id'))
    quantity = Column(Integer, nullable=False)
    unit_price_cents = Column(Integer, nullable=False)
    order = relationship('Order', back_populates='items')


class Purchase(BASE):
    __tablename__ = 'purchases'
    id = Column(Integer, primary_key=True)
    user_id = Column(String(200), nullable=False)
    product_id = Column(Integer, nullable=False)
    quantity = Column(Integer, nullable=False)
    purchased_at = Column(DateTime(timezone=True), server_default=func.now())


DB_PATH = os.path.join(os.path.dirname(__file__), 'pos_local.db')
engine = create_engine(f'sqlite:///{DB_PATH}', connect_args={"check_same_thread": False}, future=True)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False, future=True)
BASE.metadata.create_all(bind=engine)

app = Flask(__name__)
CORS(app)


def seed_if_empty():
    with SessionLocal() as s:
        if s.query(Product).count() > 0:
            return
        latte = Product(name='Latte', price_cents=350, stock=20)
        capp = Product(name='Cappuccino', price_cents=320, stock=15)
        esp = Product(name='Espresso', price_cents=220, stock=30)
        muffin = Product(name='Blueberry Muffin', price_cents=250, stock=25)
        s.add_all([latte, capp, esp, muffin])
        s.commit()
        s.add_all([
            Purchase(user_id='alice', product_id=latte.id, quantity=2),
            Purchase(user_id='alice', product_id=esp.id, quantity=1),
            Purchase(user_id='bob', product_id=muffin.id, quantity=3)
        ])
        s.commit()


@app.route('/api/products', methods=['GET'])
def list_products():
    with SessionLocal() as s:
        prods = s.query(Product).all()
        return jsonify([{"id": p.id, "name": p.name, "price_cents": p.price_cents, "stock": p.stock} for p in prods])


@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.json
    with SessionLocal() as s:
        p = Product(name=data['name'], price_cents=int(data['price_cents']), stock=int(data.get('stock', 0)))
        s.add(p)
        s.commit()
        return jsonify({"id": p.id, "name": p.name, "price_cents": p.price_cents, "stock": p.stock})


@app.route('/api/orders', methods=['POST'])
def create_order():
    items = request.json or []
    user_id = request.args.get('userId') or request.args.get('userId')
    with SessionLocal() as s:
        order = Order(total_cents=0)
        total = 0
        s.add(order)
        s.flush()
        for it in items:
            pid = int(it['productId'])
            qty = int(it['quantity'])
            prod = s.get(Product, pid)
            if not prod:
                return (jsonify({"error": f"product {pid} not found"}), 400)
            if prod.stock < qty:
                return (jsonify({"error": f"insufficient stock for product {pid}"}), 400)
            prod.stock -= qty
            oi = OrderItem(order_id=order.id, product_id=pid, quantity=qty, unit_price_cents=prod.price_cents)
            s.add(oi)
            total += prod.price_cents * qty
            if user_id:
                s.add(Purchase(user_id=user_id, product_id=pid, quantity=qty))
        order.total_cents = total
        s.commit()
        return jsonify({"id": order.id, "total_cents": order.total_cents})


@app.route('/api/recommendations', methods=['GET'])
def recommendations():
    user_id = request.args.get('userId')
    limit = int(request.args.get('limit', '5'))
    if not user_id:
        return jsonify([])
    with SessionLocal() as s:
        rows = s.execute(
            "SELECT product_id, SUM(quantity) as cnt FROM purchases WHERE user_id = :uid GROUP BY product_id ORDER BY cnt DESC LIMIT :lim",
            {"uid": user_id, "lim": limit}
        ).all()
        prods = []
        for pid, cnt in rows:
            p = s.get(Product, pid)
            if p:
                prods.append({"id": p.id, "name": p.name, "price_cents": p.price_cents, "stock": p.stock})
        return jsonify(prods)


if __name__ == '__main__':
    seed_if_empty()
    app.run(host='0.0.0.0', port=5000, debug=True)
