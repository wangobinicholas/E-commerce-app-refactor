from abc import ABC, abstractmethod
from typing import List, Optional
from models import User, Product, Order

class ProductRepository(ABC):
    @abstractmethod
    def get_by_id(self, product_id: int) -> Optional[Product]:
        pass

    @abstractmethod
    def save(self, product: Product) -> None:
        pass

class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: Order) -> None:
        pass

class MockProductRepository(ProductRepository):
    def __init__(self):
        self._db = {}

    def get_by_id(self, product_id: int) -> Optional[Product]:
        return self._db.get(product_id)

    def save(self, product: Product) -> None:
        self._db[product.id] = product

class MockOrderRepository(OrderRepository):
    def __init__(self):
        self._db = {}

    def save(self, order: Order) -> None:
        self._db[order.id] = order
