import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Mock data
products_data = [
    {
        "product_id": 1,
        "name": "Pure Silver Dinner Plate",
        "category": "Dining Essentials",
        "description": "Handcrafted 10-inch pure silver dinner plate with traditional engravings",
        "price": "12,500",
        "weight": "350g",
        "image": "https://images.unsplash.com/photo-1705909212738-b1d638cb892a?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwxfHxzaWx2ZXIlMjB0YWJsZXdhcmV8ZW58MHx8fHwxNzY4NTQ4NTg2fDA&ixlib=rb-4.1.0&q=85",
        "featured": True,
        "stock_status": "In Stock"
    },
    {
        "product_id": 2,
        "name": "Silver Glass Set",
        "category": "Dining Essentials",
        "description": "Set of 6 elegant silver glasses for traditional dining",
        "price": "8,900",
        "weight": "180g per piece",
        "image": "https://images.unsplash.com/photo-1602860410987-246683848cc3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDJ8MHwxfHNlYXJjaHwyfHxzaWx2ZXIlMjBkaW5uZXIlMjBwbGF0ZXxlbnwwfHx8fDE3Njg1NDg1Nzd8MA&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 3,
        "name": "Silver Coffee Cup Set",
        "category": "Dining Essentials",
        "description": "Premium silver coffee cups with matching saucers - Set of 4",
        "price": "15,800",
        "weight": "200g per set",
        "image": "https://images.unsplash.com/photo-1759774312847-2735fc59e95e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxsdXh1cnklMjBzaWx2ZXJ3YXJlfGVufDB8fHx8MTc2ODU0ODU4Mnww&ixlib=rb-4.1.0&q=85",
        "featured": True,
        "stock_status": "In Stock"
    },
    {
        "product_id": 4,
        "name": "Silver Serving Bowl",
        "category": "Dining Essentials",
        "description": "Large handcrafted silver serving bowl with ornate designs",
        "price": "18,500",
        "weight": "450g",
        "image": "https://images.unsplash.com/photo-1687818796578-3cc02821f70f?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwyfHxzaWx2ZXIlMjB0YWJsZXdhcmV8ZW58MHx8fHwxNzY4NTQ4NTg2fDA&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 5,
        "name": "Silver Water Jug",
        "category": "Dining Essentials",
        "description": "1.5 liter capacity silver water jug with traditional handle",
        "price": "22,000",
        "weight": "600g",
        "image": "https://images.unsplash.com/photo-1705909212738-b1d638cb892a?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwxfHxzaWx2ZXIlMjB0YWJsZXdhcmV8ZW58MHx8fHwxNzY4NTQ4NTg2fDA&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 6,
        "name": "Silver Cutlery Set",
        "category": "Dining Essentials",
        "description": "24-piece pure silver cutlery set in premium gift box",
        "price": "45,000",
        "weight": "1200g",
        "image": "https://images.unsplash.com/photo-1602860410987-246683848cc3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDJ8MHwxfHNlYXJjaHwyfHxzaWx2ZXIlMjBkaW5uZXIlMjBwbGF0ZXxlbnwwfHx8fDE3Njg1NDg1Nzd8MA&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 7,
        "name": "Silver Dessert Plate Set",
        "category": "Dining Essentials",
        "description": "Set of 6 small silver plates perfect for desserts and snacks",
        "price": "9,800",
        "weight": "150g per piece",
        "image": "https://images.unsplash.com/photo-1759774312847-2735fc59e95e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxsdXh1cnklMjBzaWx2ZXJ3YXJlfGVufDB8fHx8MTc2ODU0ODU4Mnww&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 8,
        "name": "Silver Tea Set",
        "category": "Dining Essentials",
        "description": "Complete silver tea set with teapot, sugar bowl, and cream jug",
        "price": "38,000",
        "weight": "900g",
        "image": "https://images.unsplash.com/photo-1687818796578-3cc02821f70f?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwyfHxzaWx2ZXIlMjB0YWJsZXdhcmV8ZW58MHx8fHwxNzY4NTQ4NTg2fDA&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 9,
        "name": "Traditional Silver Chambulu",
        "category": "Traditional Pooja Articles",
        "description": "Authentic handcrafted silver Chambulu for ritual ceremonies",
        "price": "25,000",
        "weight": "500g",
        "image": "https://images.unsplash.com/photo-1687818796578-3cc02821f70f?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2Mzl8MHwxfHNlYXJjaHwxfHxzaWx2ZXIlMjByaXR1YWwlMjB2ZXNzZWxzfGVufDB8fHx8MTc2ODU0ODYxOXww&ixlib=rb-4.1.0&q=85",
        "featured": True,
        "stock_status": "In Stock"
    },
    {
        "product_id": 10,
        "name": "Silver Pooja Thali",
        "category": "Traditional Pooja Articles",
        "description": "Complete silver pooja thali with 7 essential items",
        "price": "32,000",
        "weight": "700g",
        "image": "https://images.unsplash.com/photo-1610000819616-7168539b2a3c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NTYxOTF8MHwxfHNlYXJjaHwzfHxzaWx2ZXIlMjBwb29qYSUyMGl0ZW1zfGVufDB8fHx8MTc2ODU0ODYxM3ww&ixlib=rb-4.1.0&q=85",
        "featured": True,
        "stock_status": "In Stock"
    },
    {
        "product_id": 11,
        "name": "Silver Diya Set",
        "category": "Traditional Pooja Articles",
        "description": "Set of 5 traditional silver diyas for auspicious occasions",
        "price": "12,500",
        "weight": "300g",
        "image": "https://images.unsplash.com/photo-1682322756678-a24183bd8e1c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2Mzl8MHwxfHNlYXJjaHw0fHxzaWx2ZXIlMjByaXR1YWwlMjB2ZXNzZWxzfGVufDB8fHx8MTc2ODU0ODYxOXww&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 12,
        "name": "Silver Kalash",
        "category": "Traditional Pooja Articles",
        "description": "Sacred silver kalash for religious ceremonies and pujas",
        "price": "28,500",
        "weight": "650g",
        "image": "https://images.unsplash.com/photo-1652960018678-1f19799996c5?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NTYxOTF8MHwxfHNlYXJjaHwyfHxzaWx2ZXIlMjBwb29qYSUyMGl0ZW1zfGVufDB8fHx8MTc2ODU0ODYxM3ww&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 13,
        "name": "Silver Camphor Holder",
        "category": "Traditional Pooja Articles",
        "description": "Elegant silver camphor holder with traditional design",
        "price": "5,800",
        "weight": "120g",
        "image": "https://images.unsplash.com/photo-1687818796578-3cc02821f70f?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2Mzl8MHwxfHNlYXJjaHwxfHxzaWx2ZXIlMjByaXR1YWwlMjB2ZXNzZWxzfGVufDB8fHx8MTc2ODU0ODYxOXww&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 14,
        "name": "Silver Incense Holder",
        "category": "Traditional Pooja Articles",
        "description": "Beautiful silver agarbatti stand with ash collector",
        "price": "6,500",
        "weight": "150g",
        "image": "https://images.unsplash.com/photo-1682322756678-a24183bd8e1c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2Mzl8MHwxfHNlYXJjaHw0fHxzaWx2ZXIlMjByaXR1YWwlMjB2ZXNzZWxzfGVufDB8fHx8MTc2ODU0ODYxOXww&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 15,
        "name": "Silver Panchamrit Set",
        "category": "Traditional Pooja Articles",
        "description": "5-piece silver panchamrit set with spoon and tray",
        "price": "18,000",
        "weight": "400g",
        "image": "https://images.unsplash.com/photo-1610000819616-7168539b2a3c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NTYxOTF8MHwxfHNlYXJjaHwzfHxzaWx2ZXIlMjBwb29qYSUyMGl0ZW1zfGVufDB8fHx8MTc2ODU0ODYxM3ww&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 16,
        "name": "Silver Bell (Ghanti)",
        "category": "Traditional Pooja Articles",
        "description": "Traditional silver pooja bell with melodious sound",
        "price": "8,500",
        "weight": "200g",
        "image": "https://images.unsplash.com/photo-1652960018678-1f19799996c5?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NTYxOTF8MHwxfHNlYXJjaHwyfHxzaWx2ZXIlMjBwb29qYSUyMGl0ZW1zfGVufDB8fHx8MTc2ODU0ODYxM3ww&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "In Stock"
    },
    {
        "product_id": 17,
        "name": "Custom Engraved Plate",
        "category": "Custom Silverware",
        "description": "Personalized silver plate with your custom engraving",
        "price": "15,000",
        "weight": "300g (varies)",
        "image": "https://images.unsplash.com/photo-1705909212738-b1d638cb892a?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwxfHxzaWx2ZXIlMjB0YWJsZXdhcmV8ZW58MHx8fHwxNzY4NTQ4NTg2fDA&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "Made to Order"
    },
    {
        "product_id": 18,
        "name": "Bespoke Silver Trophy",
        "category": "Custom Silverware",
        "description": "Custom-designed silver trophy for special occasions",
        "price": "Custom Quote",
        "weight": "Varies",
        "image": "https://images.unsplash.com/photo-1687818796578-3cc02821f70f?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwyfHxzaWx2ZXIlMjB0YWJsZXdhcmV8ZW58MHx8fHwxNzY4NTQ4NTg2fDA&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "Made to Order"
    },
    {
        "product_id": 19,
        "name": "Corporate Gift Set",
        "category": "Custom Silverware",
        "description": "Customized silver gift sets for corporate occasions",
        "price": "Custom Quote",
        "weight": "Varies",
        "image": "https://images.unsplash.com/photo-1759774312847-2735fc59e95e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxsdXh1cnklMjBzaWx2ZXJ3YXJlfGVufDB8fHx8MTc2ODU0ODU4Mnww&ixlib=rb-4.1.0&q=85",
        "featured": True,
        "stock_status": "Made to Order"
    },
    {
        "product_id": 20,
        "name": "Wedding Gift Set",
        "category": "Custom Silverware",
        "description": "Elegant silver sets customized for weddings and anniversaries",
        "price": "Custom Quote",
        "weight": "Varies",
        "image": "https://images.unsplash.com/photo-1602860410987-246683848cc3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDJ8MHwxfHNlYXJjaHwyfHxzaWx2ZXIlMjBkaW5uZXIlMjBwbGF0ZXxlbnwwfHx8fDE3Njg1NDg1Nzd8MA&ixlib=rb-4.1.0&q=85",
        "featured": False,
        "stock_status": "Made to Order"
    }
]

testimonials_data = [
    {
        "testimonial_id": 1,
        "name": "Rajesh Kumar",
        "location": "Guntur",
        "rating": 5,
        "text": "Exceptional craftsmanship! The silver Chambulu we ordered for our temple is absolutely stunning. The intricate work is a testament to their expertise.",
        "date": "2024-12",
        "approved": True
    },
    {
        "testimonial_id": 2,
        "name": "Priya Sharma",
        "location": "Vijayawada",
        "rating": 5,
        "text": "Purchased a complete dining set for my daughter's wedding. The quality and finish exceeded our expectations. Truly premium silverware!",
        "date": "2024-11",
        "approved": True
    },
    {
        "testimonial_id": 3,
        "name": "Venkat Rao",
        "location": "Hyderabad",
        "rating": 5,
        "text": "Outstanding service and beautiful products. The custom engraving work was perfect. Will definitely recommend to family and friends.",
        "date": "2024-10",
        "approved": True
    },
    {
        "testimonial_id": 4,
        "name": "Lakshmi Devi",
        "location": "Tenali",
        "rating": 5,
        "text": "I've been buying from Jilani Khan Silver Works for years. Their traditional designs and quality are unmatched. A trusted name in silver craftsmanship.",
        "date": "2024-09",
        "approved": True
    }
]

gallery_data = [
    {
        "gallery_id": 1,
        "url": "https://images.unsplash.com/photo-1654076847645-b72b3b66d576",
        "alt": "Artisan working on intricate silver details",
        "title": "Precision Craftsmanship",
        "display_order": 1,
        "active": True
    },
    {
        "gallery_id": 2,
        "url": "https://images.unsplash.com/photo-1691315040131-8785183c20e8",
        "alt": "Traditional metalwork with hammer and anvil",
        "title": "Traditional Techniques",
        "display_order": 2,
        "active": True
    },
    {
        "gallery_id": 3,
        "url": "https://images.unsplash.com/photo-1626252685643-8a305c55e98d",
        "alt": "Hands crafting silver items",
        "title": "Handcrafted Excellence",
        "display_order": 3,
        "active": True
    },
    {
        "gallery_id": 4,
        "url": "https://images.unsplash.com/photo-1693823462803-8921d3f5ea2c",
        "alt": "Workshop with traditional tools",
        "title": "Heritage Workshop",
        "display_order": 4,
        "active": True
    }
]

company_info_data = {
    "name": "Jilani Khan Silver Works",
    "proprietor": "P. Jilani Khan",
    "tagline": "Manufacturers of All Kinds of Silver Items",
    "gstin": "37AQHPJ0790K1ZJ",
    "address": "#22-12-28, Bheemalingam Vari Street, Kothapet, Tenali - 522 201, A.P.",
    "phone1": "9618179890",
    "phone2": "9966651154",
    "email": "info@jilanikhansilverworks.com",
    "whatsapp": "9618179890"
}

async def seed_database():
    print("🌱 Starting database seeding...")
    
    try:
        # Clear existing data
        print("\n🗑️  Clearing existing data...")
        await db.products.delete_many({})
        await db.testimonials.delete_many({})
        await db.gallery.delete_many({})
        await db.company_info.delete_many({})
        print("✅ Existing data cleared")
        
        # Seed products
        print("\n📦 Seeding products...")
        result = await db.products.insert_many(products_data)
        print(f"✅ Inserted {len(result.inserted_ids)} products")
        
        # Seed testimonials
        print("\n💬 Seeding testimonials...")
        result = await db.testimonials.insert_many(testimonials_data)
        print(f"✅ Inserted {len(result.inserted_ids)} testimonials")
        
        # Seed gallery
        print("\n🖼️  Seeding gallery images...")
        result = await db.gallery.insert_many(gallery_data)
        print(f"✅ Inserted {len(result.inserted_ids)} gallery images")
        
        # Seed company info
        print("\n🏢 Seeding company info...")
        await db.company_info.insert_one(company_info_data)
        print("✅ Inserted company information")
        
        # Create indexes
        print("\n📊 Creating indexes...")
        await db.products.create_index("product_id", unique=True)
        await db.products.create_index("category")
        await db.products.create_index("featured")
        await db.testimonials.create_index("testimonial_id", unique=True)
        await db.testimonials.create_index("approved")
        await db.gallery.create_index("gallery_id", unique=True)
        await db.gallery.create_index("active")
        print("✅ Indexes created")
        
        print("\n🎉 Database seeding completed successfully!")
        print("\n📊 Summary:")
        print(f"   - Products: {len(products_data)}")
        print(f"   - Testimonials: {len(testimonials_data)}")
        print(f"   - Gallery Images: {len(gallery_data)}")
        print(f"   - Company Info: 1")
        
    except Exception as e:
        print(f"\n❌ Error during seeding: {str(e)}")
        raise
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(seed_database())
