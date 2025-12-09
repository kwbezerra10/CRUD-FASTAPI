from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id            = Column(Integer, primary_key=True)
    username      = Column(String(100), unique=True)
    email         = Column(String(120), unique=True)
    password_hash = Column(String(200))

    # RELAÇÃO: User -> Orders
    orders = relationship("Order", back_populates="user")

class Product(Base):
    __tablename__ = "products"

    id    = Column(Integer, primary_key=True)
    name  = Column(String(100))
    price = Column(Float)

class Order(Base):
    __tablename__ = "orders"

    id      = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    total   = Column(Float)

     # RELAÇÃO: Order → User
    user = relationship("User", back_populates="orders")

    # RELAÇÃO: Order → OrderItems
    items = relationship("OrderItem", back_populates="order")

class OrderItem(Base):
    __tablename__ = "order_items"

    id         = Column(Integer, primary_key=True)
    order_id   = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))

    quantity   = Column(Integer)
    price      = Column(Float)  # snapshot do preço no momento da compra

    order      = relationship("Order", back_populates="items")
    product    = relationship("Product")
