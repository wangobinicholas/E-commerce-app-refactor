from dataclasses import dataclass
from typing import List

@dataclass
class User:
    id: int
    name: str
    email: str

@dataclass
class Product:
    id: int
    name: str
    price: float
    stock: int

@dataclass
class Order:
    id: int
    user_id: int
    product_ids: List[int]
    total_price: float
    status: str = "PENDING"
