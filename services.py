from typing import List
from models import Order, Product
from repositories import ProductRepository, OrderRepository

class InventoryException(Exception):
    pass

class OrderService:
    def __init__(self, product_repo: ProductRepository, order_repo: OrderRepository):
        self.product_repo = product_repo
        self.order_repo = order_repo

    def create_order(self, order_id: int, user_id: int, product_ids: List[int], discount_code: str = None) -> Order:
        total_price = 0.0
        
        # Verify inventory and calculate price
        for pid in product_ids:
            product = self.product_repo.get_by_id(pid)
            if not product:
                raise ValueError(f"Product {pid} not found")
            if product.stock <= 0:
                raise InventoryException(f"Product {pid} is out of stock")
            total_price += product.price
            
        # Apply business rule: 10% discount
        if discount_code == "DISCOUNT10":
            total_price *= 0.9
            
        # Deduct inventory
        for pid in product_ids:
            product = self.product_repo.get_by_id(pid)
            product.stock -= 1
            self.product_repo.save(product)
            
        order = Order(
            id=order_id,
            user_id=user_id,
            product_ids=product_ids,
            total_price=total_price,
            status="CONFIRMED"
        )
        self.order_repo.save(order)
        return order
