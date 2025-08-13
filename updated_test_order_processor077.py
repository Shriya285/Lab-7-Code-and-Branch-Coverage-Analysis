import pytest
from order_processor import calculate_discount, update_order_status

def test_regular_high_amount():
    assert calculate_discount("regular", 2000) == 100

def test_regular_low_amount():
    assert calculate_discount("regular", 800) == 0

def test_premium_discount():
    assert calculate_discount("premium", 2000) == 200

def test_vip_medium_amount():
    assert calculate_discount("vip", 3000) == 300

def test_vip_large_purchase():
    assert calculate_discount("vip", 6000) == 1200

def test_unknown_customer():
    with pytest.raises(ValueError):
        calculate_discount("alien", 1000)

def test_update_status_pending_paid():
    order = {"status": "pending", "paid": True}
    assert update_order_status(order) == "processing"

def test_update_status_pending_unpaid():
    order = {"status": "pending", "paid": False}
    assert update_order_status(order) == "awaiting_payment"

def test_update_status_processing_with_stock():
    order = {"status": "processing", "items_available": True}
    assert update_order_status(order) == "shipped"

def test_update_status_processing_no_stock():
    order = {"status": "processing", "items_available": False}
    assert update_order_status(order) == "backorder"