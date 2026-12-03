import pytest
from src.quality import calculate_line_amount,is_valid_order
def test_valid_order():
 assert is_valid_order({"order_id":"O1","customer_id":"C1","product_id":"P1","quantity":2,"unit_price":10})
@pytest.mark.parametrize("order",[None,{},{"order_id":"O1","customer_id":"C1","product_id":"P1","quantity":0,"unit_price":2},{"order_id":"O1","customer_id":"C1","product_id":"P1","quantity":1,"unit_price":-1},{"order_id":"O1","customer_id":"C1","product_id":"P1","quantity":"x","unit_price":2}])
def test_invalid_order(order): assert not is_valid_order(order)
def test_amount(): assert calculate_line_amount(3,12.5)==37.5
def test_invalid_amount():
 with pytest.raises(ValueError): calculate_line_amount(0,12.5)
