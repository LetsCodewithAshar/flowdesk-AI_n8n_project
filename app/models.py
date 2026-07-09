# Defining SQLAlchemy ORM models that specify how data is stored in the database.

from sqlalchemy import Integer, Column, String

from .database import Base

class Product(Base):
    __tablename__ = "products"
    product_id=Column(Integer,primary_key=True)
    name=Column(String(100))
    price=Column(Integer)
    quantity=Column(Integer)

class Customer(Base):
    __tablename__="customers"
    id=Column(Integer,primary_key=True)
    name=Column(String(100))
    email=Column(String(255))


class Inquiry(Base):
    __tablename__ = "inquiries"

    inquiry_id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer)
    product_id = Column(Integer)
    quantity = Column(Integer)
    status = Column(String(20), default="Pending")
