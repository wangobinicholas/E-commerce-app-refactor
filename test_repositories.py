import pytest
from models import Product, Order
from repositories import MockProductRepository, MockOrderRepository

def test_mock_product_repository():
    repo = MockProductRepository()
    product = Product(id=1, name="Test Phone", price=500.0, stock=10)
    repo.save(product)
    
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == "Test Phone"
    assert fetched.stock == 10
    
    assert repo.get_by_id(999) is None

def test_mock_order_repository():
    repo = MockOrderRepository()
    order = Order(id=100, user_id=1, product_ids=[1, 2], total_price=100.0)
    repo.save(order)
    
    assert repo._db[100] == order
