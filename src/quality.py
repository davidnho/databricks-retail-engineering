"""Reusable pure-Python data quality helpers."""
def is_valid_order(order):
 if not isinstance(order,dict) or any(not order.get(k) for k in ("order_id","customer_id","product_id")): return False
 try: quantity=int(order.get("quantity")); price=float(order.get("unit_price"))
 except (TypeError,ValueError): return False
 return quantity>0 and price>=0
def calculate_line_amount(quantity,unit_price):
 quantity=int(quantity); unit_price=float(unit_price)
 if quantity<=0 or unit_price<0: raise ValueError("quantity must be positive and unit_price cannot be negative")
 return round(quantity*unit_price,2)
