from sqlalchemy import Column, Integer, String, DECIMAL, DATETIME, ForeignKey, Float
from .database import Base

class Shipment(Base):
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True, index=True)
    item_ref_number = Column(Integer)
    shipment_number = Column(Integer, ForeignKey("shipment_details.shipment_number"))
    description = Column(String)
    qty = Column(Integer)
    price_per_item = Column(Float)
    total_price = Column(Float)
    country_of_origin = Column(String)

class ShipmentDetails(Base):
    __tablename__ = "shipment_details"

    id = Column(Integer, primary_key=True, index=True)
    shipment_number = Column(Integer, unique=True)
    acquisition_date = Column(DATETIME)
    release_date = Column(DATETIME)
    arrived_at_destination = Column(DATETIME)
    courier_name = Column(String)
    shipment_cost_exc_fees = Column(Float)
    shipment_fees = Column(Float)
    bank_fees = Column(Float)
    customs_duty = Column(Float)
    other_fees = Column(Float)
    total = Column(Float)