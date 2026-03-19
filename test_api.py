import pytest
from unittest.mock import MagicMock
from models import Order
from services import InventoryException
from api import OrderAPIController

@pytest.fixture
def mock_order_service():
    return MagicMock()

def test_handle_create_order_success(mock_order_service):
    mock_order_service.create_order.return_value = Order(id=1, user_id=42, product_ids=[1], total_price=100.0, status="CONFIRMED")
    
    controller = OrderAPIController(mock_order_service)
    response = controller.handle_create_order({"order_id": 1, "user_id": 42, "product_ids": [1]})
    
    assert response["status"] == 201
    assert response["data"]["order_id"] == 1
    assert response["data"]["total"] == 100.0

def test_handle_create_order_missing_fields(mock_order_service):
    controller = OrderAPIController(mock_order_service)
    response = controller.handle_create_order({"order_id": 1})
    assert response["status"] == 400
    assert "Missing required fields" in response["error"]

def test_handle_create_order_invalid_products(mock_order_service):
    controller = OrderAPIController(mock_order_service)
    response = controller.handle_create_order({"order_id": 1, "user_id": 42, "product_ids": "not_a_list"})
    assert response["status"] == 400
    assert "must be a list" in response["error"]

def test_handle_create_order_product_not_found(mock_order_service):
    mock_order_service.create_order.side_effect = ValueError("Product 999 not found")
    controller = OrderAPIController(mock_order_service)
    response = controller.handle_create_order({"order_id": 1, "user_id": 42, "product_ids": [999]})
    assert response["status"] == 404
    assert response["error"] == "Product 999 not found"

def test_handle_create_order_out_of_stock(mock_order_service):
    mock_order_service.create_order.side_effect = InventoryException("Product 1 is out of stock")
    controller = OrderAPIController(mock_order_service)
    response = controller.handle_create_order({"order_id": 1, "user_id": 42, "product_ids": [1]})
    assert response["status"] == 409
    assert response["error"] == "Product 1 is out of stock"

def test_handle_create_order_internal_error(mock_order_service):
    mock_order_service.create_order.side_effect = Exception("DB connection failed")
    controller = OrderAPIController(mock_order_service)
    response = controller.handle_create_order({"order_id": 1, "user_id": 42, "product_ids": [1]})
    assert response["status"] == 500
    assert response["error"] == "Internal server error"
