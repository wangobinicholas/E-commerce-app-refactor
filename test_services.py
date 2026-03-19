import pytest
from unittest.mock import MagicMock
from models import Product, Order
from services import OrderService, InventoryException

@pytest.fixture
def mock_product_repo():
    repo = MagicMock()
    # Mocking standard product
    repo.get_by_id.side_effect = lambda pid: Product(id=pid, name=f"Product {pid}", price=100.0, stock=5) if pid in [1, 2] else None
    return repo

@pytest.fixture
def mock_order_repo():
    return MagicMock()

def test_create_order_success(mock_product_repo, mock_order_repo):
    service = OrderService(mock_product_repo, mock_order_repo)
    order = service.create_order(order_id=1, user_id=42, product_ids=[1, 2])
    
    assert order.total_price == 200.0
    assert order.status == "CONFIRMED"
    mock_order_repo.save.assert_called_once()
    assert mock_order_repo.save.call_args[0][0] == order
    
    # Check inventory deduction
    assert mock_product_repo.save.call_count == 2
    
def test_create_order_with_discount(mock_product_repo, mock_order_repo):
    service = OrderService(mock_product_repo, mock_order_repo)
    order = service.create_order(order_id=2, user_id=42, product_ids=[1], discount_code="DISCOUNT10")
    
    assert order.total_price == 90.0

def test_create_order_product_not_found(mock_product_repo, mock_order_repo):
    service = OrderService(mock_product_repo, mock_order_repo)
    with pytest.raises(ValueError, match="Product 999 not found"):
        service.create_order(order_id=3, user_id=42, product_ids=[999])

def test_create_order_out_of_stock(mock_product_repo, mock_order_repo):
    # Setup out of stock product
    mock_product_repo.get_by_id.side_effect = lambda pid: Product(id=pid, name="OOS", price=100.0, stock=0) if pid == 1 else None
    
    service = OrderService(mock_product_repo, mock_order_repo)
    with pytest.raises(InventoryException, match="Product 1 is out of stock"):
        service.create_order(order_id=4, user_id=42, product_ids=[1])
