from pydantic import BaseModel
from typing import Optional

class ProductBase(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None
    price: float
    old_price: Optional[float] = None
    stock: int = 0
    image_url: Optional[str] = None
    category: str = 'برنج'
    weight: str = '10kg'
    is_featured: bool = False

class ProductCreate(ProductBase):
    pass

class ProductOut(ProductBase):
    id: int
    class Config:
        from_attributes = True
