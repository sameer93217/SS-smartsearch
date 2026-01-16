from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

class Product(BaseModel):
    product_id: int
    name: str
    category: str
    description: str
    price: str
    weight: str
    image: str
    featured: bool = False
    stock_status: str = "In Stock"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class ProductCreate(BaseModel):
    name: str
    category: str
    description: str
    price: str
    weight: str
    image: str
    featured: bool = False
    stock_status: str = "In Stock"

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    price: Optional[str] = None
    weight: Optional[str] = None
    image: Optional[str] = None
    featured: Optional[bool] = None
    stock_status: Optional[str] = None

class OrderItem(BaseModel):
    product_id: int
    product_name: str
    quantity: int
    price: str

class Order(BaseModel):
    order_id: str = Field(default_factory=lambda: f"ORD-{uuid.uuid4().hex[:8].upper()}")
    customer_name: str
    customer_phone: str
    customer_email: Optional[str] = None
    items: List[OrderItem]
    total_amount: float
    order_status: str = "Pending"
    order_source: str = "Website"
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class OrderCreate(BaseModel):
    customer_name: str
    customer_phone: str
    customer_email: Optional[str] = None
    items: List[OrderItem]
    notes: Optional[str] = None

class OrderStatusUpdate(BaseModel):
    order_status: str
    notes: Optional[str] = None

class Testimonial(BaseModel):
    testimonial_id: int
    name: str
    location: str
    rating: int
    text: str
    date: str
    approved: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TestimonialCreate(BaseModel):
    name: str
    location: str
    rating: int
    text: str

class GalleryImage(BaseModel):
    gallery_id: int
    url: str
    alt: str
    title: str
    display_order: int = 0
    active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)

class GalleryImageCreate(BaseModel):
    url: str
    alt: str
    title: str
    display_order: int = 0

class CompanyInfo(BaseModel):
    name: str
    proprietor: str
    tagline: str
    gstin: str
    address: str
    phone1: str
    phone2: str
    email: str
    whatsapp: str

class APIResponse(BaseModel):
    success: bool
    message: Optional[str] = None
    data: Optional[dict] = None
    count: Optional[int] = None
