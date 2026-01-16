from fastapi import FastAPI, APIRouter, HTTPException, Query, Depends
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from typing import List, Optional
from datetime import datetime
import uuid
from models import (
    Product, ProductCreate, ProductUpdate,
    Order, OrderCreate, OrderStatusUpdate, OrderItem,
    Testimonial, TestimonialCreate,
    GalleryImage, GalleryImageCreate,
    CompanyInfo
)
from auth_models import UserCreate, UserLogin, Token, UserResponse, UserUpdate, PasswordChange
from cart_models import CartUpdate, CartItemDetail
from auth import (
    get_password_hash, verify_password, create_access_token,
    get_current_user, get_current_user_optional
)

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI(title="Jilani Khan Silver Works API", version="1.0.0")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ========================================
# PRODUCTS API
# ========================================

@api_router.get("/products")
async def get_products(
    category: Optional[str] = Query(None, description="Filter by category"),
    featured: Optional[bool] = Query(None, description="Filter by featured status")
):
    """Get all products with optional filtering"""
    try:
        query = {}
        if category:
            query["category"] = category
        if featured is not None:
            query["featured"] = featured
        
        products = await db.products.find(query, {"_id": 0}).sort("product_id", 1).to_list(100)
        
        return {
            "success": True,
            "data": products,
            "count": len(products)
        }
    except Exception as e:
        logger.error(f"Error fetching products: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/products/{product_id}")
async def get_product(product_id: int):
    """Get single product by product_id"""
    try:
        product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        
        return {
            "success": True,
            "data": product
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching product: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/products")
async def create_product(product: ProductCreate):
    """Create new product (Admin only)"""
    try:
        # Get the last product_id and increment
        last_product = await db.products.find_one(sort=[("product_id", -1)])
        new_product_id = (last_product["product_id"] + 1) if last_product else 1
        
        product_dict = product.dict()
        product_dict["product_id"] = new_product_id
        product_dict["created_at"] = datetime.utcnow()
        product_dict["updated_at"] = datetime.utcnow()
        
        await db.products.insert_one(product_dict)
        
        return {
            "success": True,
            "data": product_dict,
            "message": "Product created successfully"
        }
    except Exception as e:
        logger.error(f"Error creating product: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.put("/products/{product_id}")
async def update_product(product_id: int, product_update: ProductUpdate):
    """Update product (Admin only)"""
    try:
        update_data = {k: v for k, v in product_update.dict().items() if v is not None}
        
        if not update_data:
            raise HTTPException(status_code=400, detail="No fields to update")
        
        update_data["updated_at"] = datetime.utcnow()
        
        result = await db.products.update_one(
            {"product_id": product_id},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")
        
        updated_product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
        
        return {
            "success": True,
            "data": updated_product,
            "message": "Product updated successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating product: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.delete("/products/{product_id}")
async def delete_product(product_id: int):
    """Delete product (Admin only)"""
    try:
        result = await db.products.delete_one({"product_id": product_id})
        
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")
        
        return {
            "success": True,
            "message": "Product deleted successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting product: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# ORDERS API
# ========================================

@api_router.post("/orders")
async def create_order(order_create: OrderCreate):
    """Create new order"""
    try:
        # Calculate total amount
        total_amount = 0
        for item in order_create.items:
            price_str = item.price.replace(',', '')
            if price_str != "Custom Quote" and price_str.replace('.', '').isdigit():
                total_amount += float(price_str) * item.quantity
        
        order_dict = order_create.dict()
        order_dict["order_id"] = f"ORD-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"
        order_dict["total_amount"] = total_amount
        order_dict["order_status"] = "Pending"
        order_dict["order_source"] = "Website"
        order_dict["created_at"] = datetime.utcnow()
        order_dict["updated_at"] = datetime.utcnow()
        
        await db.orders.insert_one(order_dict)
        
        return {
            "success": True,
            "data": order_dict,
            "message": "Order created successfully"
        }
    except Exception as e:
        logger.error(f"Error creating order: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/orders")
async def get_orders(
    status: Optional[str] = Query(None, description="Filter by order status"),
    limit: int = Query(50, ge=1, le=100),
    skip: int = Query(0, ge=0)
):
    """Get all orders (Admin only)"""
    try:
        query = {}
        if status:
            query["order_status"] = status
        
        orders = await db.orders.find(query, {"_id": 0}).sort("created_at", -1).skip(skip).limit(limit).to_list(limit)
        total = await db.orders.count_documents(query)
        
        return {
            "success": True,
            "data": orders,
            "count": len(orders),
            "total": total
        }
    except Exception as e:
        logger.error(f"Error fetching orders: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/orders/{order_id}")
async def get_order(order_id: str):
    """Get order by order_id"""
    try:
        order = await db.orders.find_one({"order_id": order_id}, {"_id": 0})
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
        
        return {
            "success": True,
            "data": order
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching order: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.put("/orders/{order_id}")
async def update_order_status(order_id: str, status_update: OrderStatusUpdate):
    """Update order status (Admin only)"""
    try:
        update_data = status_update.dict()
        update_data["updated_at"] = datetime.utcnow()
        
        result = await db.orders.update_one(
            {"order_id": order_id},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Order not found")
        
        updated_order = await db.orders.find_one({"order_id": order_id}, {"_id": 0})
        
        return {
            "success": True,
            "data": updated_order,
            "message": "Order status updated successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating order: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# TESTIMONIALS API
# ========================================

@api_router.get("/testimonials")
async def get_testimonials():
    """Get approved testimonials"""
    try:
        testimonials = await db.testimonials.find({"approved": True}, {"_id": 0}).sort("created_at", -1).to_list(100)
        
        return {
            "success": True,
            "data": testimonials
        }
    except Exception as e:
        logger.error(f"Error fetching testimonials: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/testimonials")
async def create_testimonial(testimonial: TestimonialCreate):
    """Submit new testimonial"""
    try:
        # Get the last testimonial_id and increment
        last_testimonial = await db.testimonials.find_one(sort=[("testimonial_id", -1)])
        new_testimonial_id = (last_testimonial["testimonial_id"] + 1) if last_testimonial else 1
        
        testimonial_dict = testimonial.dict()
        testimonial_dict["testimonial_id"] = new_testimonial_id
        testimonial_dict["date"] = datetime.utcnow().strftime("%Y-%m")
        testimonial_dict["approved"] = False
        testimonial_dict["created_at"] = datetime.utcnow()
        
        await db.testimonials.insert_one(testimonial_dict)
        
        return {
            "success": True,
            "message": "Thank you for your testimonial! It will be reviewed and published soon."
        }
    except Exception as e:
        logger.error(f"Error creating testimonial: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.put("/testimonials/{testimonial_id}/approve")
async def approve_testimonial(testimonial_id: int):
    """Approve testimonial (Admin only)"""
    try:
        result = await db.testimonials.update_one(
            {"testimonial_id": testimonial_id},
            {"$set": {"approved": True}}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Testimonial not found")
        
        return {
            "success": True,
            "message": "Testimonial approved successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error approving testimonial: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# GALLERY API
# ========================================

@api_router.get("/gallery")
async def get_gallery():
    """Get active gallery images"""
    try:
        images = await db.gallery.find({"active": True}, {"_id": 0}).sort("display_order", 1).to_list(100)
        
        return {
            "success": True,
            "data": images
        }
    except Exception as e:
        logger.error(f"Error fetching gallery: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/gallery")
async def create_gallery_image(gallery_image: GalleryImageCreate):
    """Add gallery image (Admin only)"""
    try:
        # Get the last gallery_id and increment
        last_image = await db.gallery.find_one(sort=[("gallery_id", -1)])
        new_gallery_id = (last_image["gallery_id"] + 1) if last_image else 1
        
        image_dict = gallery_image.dict()
        image_dict["gallery_id"] = new_gallery_id
        image_dict["active"] = True
        image_dict["created_at"] = datetime.utcnow()
        
        await db.gallery.insert_one(image_dict)
        
        return {
            "success": True,
            "data": image_dict,
            "message": "Gallery image added successfully"
        }
    except Exception as e:
        logger.error(f"Error adding gallery image: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# COMPANY INFO API
# ========================================

@api_router.get("/company-info")
async def get_company_info():
    """Get company information"""
    try:
        company_info = await db.company_info.find_one({}, {"_id": 0})
        
        if not company_info:
            raise HTTPException(status_code=404, detail="Company information not found")
        
        return {
            "success": True,
            "data": company_info
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching company info: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# HEALTH CHECK
# ========================================

@api_router.get("/")
async def root():
    """API health check"""
    return {
        "message": "Jilani Khan Silver Works API",
        "version": "1.0.0",
        "status": "running"
    }

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()