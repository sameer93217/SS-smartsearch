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

# MongoDB connection - Lazy initialization
_client = None
_db = None

def get_db():
    """Get database connection with lazy initialization"""
    global _client, _db
    if _db is None:
        mongo_url = os.environ['MONGO_URL']
        _client = AsyncIOMotorClient(
            mongo_url,
            serverSelectionTimeoutMS=5000
        )
        _db = _client[os.environ['DB_NAME']]
    return _db

db = get_db()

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
# CRITICAL: HEALTH CHECK FOR DEPLOYMENT
# ========================================

@app.get("/health")
def health_check():
    """Health check endpoint required for Kubernetes deployment"""
    return {"status": "ok"}

@api_router.get("/")
async def root():
    """API health check"""
    return {
        "message": "Jilani Khan Silver Works API",
        "version": "1.0.0",
        "status": "running"
    }

# ========================================
# AUTHENTICATION API
# ========================================

@api_router.post("/auth/register", response_model=Token)
async def register(user: UserCreate):
    """Register new user"""
    try:
        # Check if user already exists
        identifier_query = []
        if user.email:
            identifier_query.append({"email": user.email})
        if user.phone:
            identifier_query.append({"phone": user.phone})
        
        existing_user = await db.users.find_one({"$or": identifier_query})
        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="User with this email or phone already exists"
            )
        
        # Create user
        user_id = str(uuid.uuid4())
        user_dict = user.dict(exclude={'password'})
        user_dict["user_id"] = user_id
        user_dict["password_hash"] = get_password_hash(user.password)
        user_dict["created_at"] = datetime.utcnow()
        user_dict["updated_at"] = datetime.utcnow()
        
        await db.users.insert_one(user_dict)
        
        # Create access token
        token_data = {
            "user_id": user_id,
            "email": user.email,
            "phone": user.phone
        }
        access_token = create_access_token(token_data)
        
        user_response = UserResponse(
            user_id=user_id,
            email=user.email,
            phone=user.phone,
            name=user.name,
            created_at=user_dict["created_at"]
        )
        
        return Token(access_token=access_token, user=user_response)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error registering user: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/auth/login", response_model=Token)
async def login(credentials: UserLogin):
    """Login user with email/phone and password"""
    try:
        # Find user by email or phone
        user = await db.users.find_one({
            "$or": [
                {"email": credentials.identifier},
                {"phone": credentials.identifier}
            ]
        })
        
        if not user or not verify_password(credentials.password, user["password_hash"]):
            raise HTTPException(
                status_code=401,
                detail=\"Incorrect email/phone or password\"
            )
        
        # Create access token
        token_data = {
            "user_id": user["user_id"],
            "email": user.get("email"),
            "phone": user.get("phone")
        }
        access_token = create_access_token(token_data)
        
        user_response = UserResponse(
            user_id=user["user_id"],
            email=user.get("email"),
            phone=user.get("phone"),
            name=user["name"],
            created_at=user["created_at"]
        )
        
        return Token(access_token=access_token, user=user_response)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error logging in: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/auth/me", response_model=UserResponse)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    """Get current logged-in user info"""
    try:
        user = await db.users.find_one({"user_id": current_user["user_id"]}, {"_id": 0, "password_hash": 0})
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        return UserResponse(**user)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching user info: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.put("/auth/update", response_model=UserResponse)
async def update_user_profile(
    user_update: UserUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update user profile"""
    try:
        update_data = {k: v for k, v in user_update.dict().items() if v is not None}
        
        if not update_data:
            raise HTTPException(status_code=400, detail="No fields to update")
        
        update_data["updated_at"] = datetime.utcnow()
        
        result = await db.users.update_one(
            {"user_id": current_user["user_id"]},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="User not found")
        
        updated_user = await db.users.find_one(
            {"user_id": current_user["user_id"]},
            {"_id": 0, "password_hash": 0}
        )
        
        return UserResponse(**updated_user)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating user: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.put("/auth/change-password")
async def change_password(
    password_change: PasswordChange,
    current_user: dict = Depends(get_current_user)
):
    """Change user password"""
    try:
        user = await db.users.find_one({"user_id": current_user["user_id"]})
        
        if not verify_password(password_change.old_password, user["password_hash"]):
            raise HTTPException(status_code=400, detail="Incorrect current password")
        
        new_password_hash = get_password_hash(password_change.new_password)
        
        await db.users.update_one(
            {"user_id": current_user["user_id"]},
            {"$set": {"password_hash": new_password_hash, "updated_at": datetime.utcnow()}}
        )
        
        return {"success": True, "message": "Password changed successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error changing password: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# CART API
# ========================================

@api_router.get("/cart")
async def get_cart(current_user: dict = Depends(get_current_user)):
    """Get user's cart"""
    try:
        cart = await db.carts.find_one({"user_id": current_user["user_id"]}, {"_id": 0})
        
        if not cart:
            return {"success": True, "data": {"items": []}}
        
        # Populate product details
        cart_items_detailed = []
        for item in cart.get("items", []):
            product = await db.products.find_one(
                {"product_id": item["product_id"]},
                {"_id": 0, "product_id": 1, "name": 1, "price": 1, "image": 1}
            )
            if product:
                cart_items_detailed.append({
                    "product_id": product["product_id"],
                    "product_name": product["name"],
                    "price": product["price"],
                    "image": product["image"],
                    "quantity": item["quantity"]
                })
        
        return {
            "success": True,
            "data": {
                "items": cart_items_detailed,
                "updated_at": cart.get("updated_at")
            }
        }
        
    except Exception as e:
        logger.error(f"Error fetching cart: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/cart")
async def update_cart(
    cart_update: CartUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update user's cart"""
    try:
        cart_data = {
            "user_id": current_user["user_id"],
            "items": [item.dict() for item in cart_update.items],
            "updated_at": datetime.utcnow()
        }
        
        result = await db.carts.update_one(
            {"user_id": current_user["user_id"]},
            {"$set": cart_data},
            upsert=True
        )
        
        return {
            "success": True,
            "message": "Cart updated successfully"
        }
        
    except Exception as e:
        logger.error(f"Error updating cart: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.delete("/cart")
async def clear_cart(current_user: dict = Depends(get_current_user)):
    """Clear user's cart"""
    try:
        await db.carts.delete_one({"user_id": current_user["user_id"]})
        
        return {
            "success": True,
            "message": "Cart cleared successfully"
        }
        
    except Exception as e:
        logger.error(f"Error clearing cart: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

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