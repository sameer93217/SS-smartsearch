#!/usr/bin/env python3
"""
Admin Tool: Update Product Photos and Prices
Usage: python admin_update_product.py
"""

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

async def list_all_products():
    """List all products with their IDs"""
    print("\n" + "="*80)
    print("📦 ALL PRODUCTS IN DATABASE")
    print("="*80 + "\n")
    
    products = await db.products.find({}, {"_id": 0}).sort("product_id", 1).to_list(100)
    
    for product in products:
        print(f"ID: {product['product_id']}")
        print(f"Name: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Price: ₹{product['price']}")
        print(f"Weight: {product['weight']}")
        print(f"Image: {product['image'][:60]}...")
        print(f"Featured: {'Yes' if product.get('featured') else 'No'}")
        print("-" * 80)

async def update_product_image(product_id: int, new_image_url: str):
    """Update product image"""
    result = await db.products.update_one(
        {"product_id": product_id},
        {"$set": {"image": new_image_url}}
    )
    
    if result.matched_count > 0:
        print(f"✅ Product {product_id} image updated successfully!")
        product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
        print(f"   New image: {product['image']}")
    else:
        print(f"❌ Product {product_id} not found!")

async def update_product_price(product_id: int, new_price: str):
    """Update product price"""
    result = await db.products.update_one(
        {"product_id": product_id},
        {"$set": {"price": new_price}}
    )
    
    if result.matched_count > 0:
        print(f"✅ Product {product_id} price updated successfully!")
        product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
        print(f"   New price: ₹{product['price']}")
    else:
        print(f"❌ Product {product_id} not found!")

async def update_product_complete(product_id: int, updates: dict):
    """Update multiple fields of a product"""
    result = await db.products.update_one(
        {"product_id": product_id},
        {"$set": updates}
    )
    
    if result.matched_count > 0:
        print(f"✅ Product {product_id} updated successfully!")
        product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
        print(f"   Updated fields: {', '.join(updates.keys())}")
        for key, value in updates.items():
            print(f"   {key}: {value}")
    else:
        print(f"❌ Product {product_id} not found!")

async def interactive_update():
    """Interactive mode to update products"""
    print("\n" + "="*80)
    print("🛠️  PRODUCT UPDATE TOOL")
    print("="*80 + "\n")
    
    while True:
        print("\nWhat would you like to do?")
        print("1. List all products")
        print("2. Update product image")
        print("3. Update product price")
        print("4. Update product (multiple fields)")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            await list_all_products()
            
        elif choice == "2":
            product_id = int(input("Enter Product ID: ").strip())
            new_image = input("Enter new image URL: ").strip()
            await update_product_image(product_id, new_image)
            
        elif choice == "3":
            product_id = int(input("Enter Product ID: ").strip())
            new_price = input("Enter new price (e.g., 15,000 or Custom Quote): ").strip()
            await update_product_price(product_id, new_price)
            
        elif choice == "4":
            product_id = int(input("Enter Product ID: ").strip())
            updates = {}
            
            if input("Update name? (y/n): ").lower() == 'y':
                updates['name'] = input("Enter new name: ").strip()
            
            if input("Update description? (y/n): ").lower() == 'y':
                updates['description'] = input("Enter new description: ").strip()
            
            if input("Update price? (y/n): ").lower() == 'y':
                updates['price'] = input("Enter new price: ").strip()
            
            if input("Update weight? (y/n): ").lower() == 'y':
                updates['weight'] = input("Enter new weight: ").strip()
            
            if input("Update image? (y/n): ").lower() == 'y':
                updates['image'] = input("Enter new image URL: ").strip()
            
            if input("Update featured status? (y/n): ").lower() == 'y':
                updates['featured'] = input("Featured (true/false): ").lower() == 'true'
            
            if updates:
                await update_product_complete(product_id, updates)
            else:
                print("No updates specified!")
                
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please select 1-5.")

# Quick update examples (uncomment to use)
async def quick_updates():
    """Quick update examples - uncomment and modify as needed"""
    
    # Example 1: Update image for product ID 1
    # await update_product_image(1, "https://your-new-image-url.jpg")
    
    # Example 2: Update price for product ID 1
    # await update_product_price(1, "18,000")
    
    # Example 3: Update multiple fields
    # await update_product_complete(1, {
    #     "name": "Premium Silver Dinner Plate",
    #     "price": "18,000",
    #     "image": "https://your-new-image-url.jpg"
    # })
    
    pass

async def main():
    try:
        # Run interactive mode
        await interactive_update()
        
        # OR run quick updates (uncomment to use)
        # await quick_updates()
        
    finally:
        client.close()

if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                   JILANI KHAN SILVER WORKS - ADMIN TOOL                      ║
║                       Update Products, Photos & Prices                       ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")
    asyncio.run(main())
