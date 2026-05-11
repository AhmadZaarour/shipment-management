from .database import SessionLocal
from .models import Shipment, ShipmentDetails
from typing import List

def add_shipment(shipment_number, item_ref_number, description, qty, price_per_item, total_price, country_of_origin):
    db = SessionLocal()

    shipment = Shipment(
        shipment_number=shipment_number,
        item_ref_number=item_ref_number,
        description=description,
        qty=qty,
        price_per_item=price_per_item,
        total_price=total_price,
        country_of_origin=country_of_origin
    )

    db.add(shipment)
    db.commit()

    db.close()

def delete_shipment(shipment_number):
    db = SessionLocal()

    shipment = db.query(Shipment).filter(Shipment.shipment_number == shipment_number).first()

    if shipment:
        db.delete(shipment)
        db.commit()

    db.close()

def update_shipment(item_ref_number, shipment_number, description=None, qty=None, price_per_item=None, total_price=None, country_of_origin=None):
    db = SessionLocal()

    shipment = db.query(Shipment).filter(Shipment.item_ref_number == item_ref_number and Shipment.shipment_number == shipment_number).first()

    if shipment:
        if item_ref_number is not None:
            shipment.item_ref_number = item_ref_number
        if shipment_number is not None:
            shipment.shipment_number = shipment_number
        if description is not None:
            shipment.description = description
        if qty is not None:
            shipment.qty = qty
        if price_per_item is not None:
            shipment.price_per_item = price_per_item
        if total_price is not None:
            shipment.total_price = total_price
        if country_of_origin is not None:
            shipment.country_of_origin = country_of_origin

        db.commit()

    db.close()

def get_item_number(item_ref_number, shipment_number):
    db = SessionLocal()

    item = db.query(Shipment).filter(Shipment.item_ref_number == item_ref_number and Shipment.shipment_number == shipment_number).first()

    db.close()

    return item

def get_shipment(shipment_number):
    db = SessionLocal()

    shipment = db.query(Shipment).filter(Shipment.shipment_number == shipment_number).all()

    db.close()

    return shipment

def delete_shipment_item(item_ref_number, shipment_number):
    db = SessionLocal()

    item = db.query(Shipment).filter(Shipment.item_ref_number == item_ref_number and Shipment.shipment_number == shipment_number).first()

    if item:
        db.delete(item)
        db.commit()

    db.close()

def get_all_shipments():
    db = SessionLocal()

    shipments = db.query(Shipment).all()

    db.close()

    return shipments

def add_shipment_details(shipment_number, acquisition_date, release_date, arrived_at_destination, courier_name, shipment_cost_exc_fees, shipment_fees, bank_fees, customs_duty, other_fees, total):
    db = SessionLocal()

    shipment_details = ShipmentDetails(
        shipment_number=shipment_number,
        acquisition_date=acquisition_date,
        release_date=release_date,
        arrived_at_destination=arrived_at_destination,
        courier_name=courier_name,
        shipment_cost_exc_fees=shipment_cost_exc_fees,
        shipment_fees=shipment_fees,
        bank_fees=bank_fees,
        customs_duty=customs_duty,
        other_fees=other_fees,
        total=total
    )

    db.add(shipment_details)
    db.commit()

    db.close()

def delete_shipment_details(shipment_number):
    db = SessionLocal()
    shipment_details = db.query(ShipmentDetails).filter(ShipmentDetails.shipment_number == shipment_number).first()
    items = db.query(Shipment).filter(Shipment.shipment_number == shipment_number).all()
    if items:
        for item in items:
            db.delete(item)
    if shipment_details:
        db.delete(shipment_details)
        db.commit()
    db.close()

def edit_shipment_details(shipment_number, acquisition_date=None, release_date=None, arrived_at_destination=None, courier_name=None, shipment_cost_exc_fees=None, shipment_fees=None, bank_fees=None, customs_duty=None, other_fees=None, total=None):
    db = SessionLocal()
    shipment_details = db.query(ShipmentDetails).filter(ShipmentDetails.shipment_number == shipment_number).first()
    if shipment_details:
        if acquisition_date is not None:
            shipment_details.acquisition_date = acquisition_date
        if release_date is not None:
            shipment_details.release_date = release_date
        if arrived_at_destination is not None:
            shipment_details.arrived_at_destination = arrived_at_destination
        if courier_name is not None:
            shipment_details.courier_name = courier_name
        if shipment_cost_exc_fees is not None:
            shipment_details.shipment_cost_exc_fees = shipment_cost_exc_fees
        if shipment_fees is not None:
            shipment_details.shipment_fees = shipment_fees
        if bank_fees is not None:
            shipment_details.bank_fees = bank_fees
        if customs_duty is not None:
            shipment_details.customs_duty = customs_duty
        if other_fees is not None:
            shipment_details.other_fees = other_fees
        if total is not None:
            shipment_details.total = total
        db.commit()
    db.close()

def get_shipment_details(shipment_number):
    db = SessionLocal()
    shipment_details = db.query(ShipmentDetails).filter(ShipmentDetails.shipment_number == shipment_number).first()
    db.close()
    return shipment_details

def get_all_shipment_details():
    db = SessionLocal()
    shipment_details = db.query(ShipmentDetails).all()
    db.close()
    return shipment_details

