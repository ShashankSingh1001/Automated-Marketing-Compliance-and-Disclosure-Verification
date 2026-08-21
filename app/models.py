from sqlalchemy import Column, String, Integer, Numeric, Boolean, Date
from app.database import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    segment = Column(String, nullable=False)
    region = Column(String, nullable=False)
    credit_score = Column(Integer, nullable=False)


class Offer(Base):
    __tablename__ = "offers"

    offer_id = Column(String, primary_key=True, index=True)
    product_type = Column(String, nullable=False, index=True)
    apr = Column(Numeric, nullable=True)
    fee = Column(Numeric, nullable=True)
    disclaimer_id = Column(String, nullable=True)
    version = Column(Integer, nullable=False, default=1)
    status = Column(String, nullable=False, default="DRAFT")
    expiry_date = Column(Date, nullable=True)


class Disclosure(Base):
    __tablename__ = "disclosures"

    disclosure_id = Column(String, primary_key=True, index=True)
    product_type = Column(String, nullable=False, index=True)
    text = Column(String, nullable=False)
    version = Column(Integer, nullable=False, default=1)
    active = Column(Boolean, nullable=False, default=True)


class Communication(Base):
    __tablename__ = "communications"

    communication_id = Column(String, primary_key=True, index=True)
    customer_id = Column(String, nullable=False, index=True)
    offer_id = Column(String, nullable=False, index=True)
    offer_version = Column(Integer, nullable=False)
    rendered_apr = Column(Numeric, nullable=True)
    disclosure_id = Column(String, nullable=True)
    status = Column(String, nullable=False, default="PENDING")