import pandas as pd
from app.crud import get_shipment, get_shipment_details, get_all_shipment_details
from datetime import datetime

def export(shipment_number):

    shipment_items = get_shipment(shipment_number)
    shipment_details = get_shipment_details(shipment_number)

    shipment_items_df = pd.DataFrame([{
        "shipment number": item.shipment_number,
        "item_ref_number": item.item_ref_number,
        "description": item.description,
        "qty": item.qty,
        "price_per_item": item.price_per_item,
        "total_price": item.total_price,
        "country_of_origin": item.country_of_origin
    } for item in shipment_items])

    shipment_details_df = pd.DataFrame([{
        "shipment_number": shipment_details.shipment_number,
        "acquisition_date": shipment_details.acquisition_date,
        "release_date": shipment_details.release_date,
        "arrived_at_destination": shipment_details.arrived_at_destination,
        "courier_name": shipment_details.courier_name,
        "shipment_cost_exc_fees": shipment_details.shipment_cost_exc_fees,
        "shipment_fees": shipment_details.shipment_fees,
        "bank_fees": shipment_details.bank_fees,
        "customs_duty": shipment_details.customs_duty,
        "other_fees": shipment_details.other_fees,
        "total": shipment_details.total
    }])

    shipment_items_df.to_csv(f"shipment_{shipment_number}_items_{datetime.now().strftime('%Y-%m-%d')}.csv", index=False)
    shipment_details_df.to_csv(f"shipment_{shipment_number}_details_{datetime.now().strftime('%Y-%m-%d')}.csv", index=False)

def export_all():
    shipments = get_all_shipment_details()
    shipment_details_df = pd.DataFrame([{
        "shipment_number": shipment_details.shipment_number,
        "acquisition_date": shipment_details.acquisition_date,
        "release_date": shipment_details.release_date,
        "arrived_at_destination": shipment_details.arrived_at_destination,
        "courier_name": shipment_details.courier_name,
        "shipment_cost_exc_fees": shipment_details.shipment_cost_exc_fees,
        "shipment_fees": shipment_details.shipment_fees,
        "bank_fees": shipment_details.bank_fees,
        "customs_duty": shipment_details.customs_duty,
        "other_fees": shipment_details.other_fees,
        "total": shipment_details.total
    }for shipment_details in shipments])

    shipment_details_df.to_csv(f"all_shipment_details_{datetime.now().strftime('%Y-%m-%d')}.csv", index=False)