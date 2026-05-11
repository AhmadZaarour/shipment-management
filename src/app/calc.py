def calculate_total_price(qty, price_per_item):
    return qty * price_per_item

def base_cost(shipment_cost_exc_fees, shipment_fees, bank_fees, customs_duty, other_fees):
    return shipment_cost_exc_fees + shipment_fees + bank_fees + customs_duty + other_fees