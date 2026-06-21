from pydantic import BaseModel
from typing import List

class OrderItemCreate(BaseModel):
    product_name: str
    quantity: int
    price: float

class OrderCreate(BaseModel):
    full_name: str
    phone: str
    address: str
    city: str
    items: List[OrderItemCreate]

class OrderOut(BaseModel):
    id: int
    full_name: str
    phone: str
    address: str
    city: str
    status: str
    total_amount: float
    class Config:
        from_attributes = True
