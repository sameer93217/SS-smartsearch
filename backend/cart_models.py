from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class CartItem(BaseModel):
    product_id: int
    quantity: int

class CartItemDetail(CartItem):
    product_name: str
    price: str
    image: str

class Cart(BaseModel):
    user_id: str
    items: List[CartItemDetail]
    created_at: datetime
    updated_at: datetime

class CartUpdate(BaseModel):
    items: List[CartItem]
