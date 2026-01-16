"""
Admin Panel Script - Manage Products, Images, and Prices
Run: python admin_panel.py
"""

import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

def clear_screen():
    os.system('clear' if os.name != 'nt' else 'cls')

def print_header():
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║              JILANI KHAN SILVER WORKS - ADMIN PANEL                          ║
║           Manage Products, Images, Prices & Customization                    ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")

async def list_all_products():
    """List all products with complete details"""
    print("\n" + "="*100)
    print("📦 ALL PRODUCTS")
    print("="*100 + "\n")
    
    products = await db.products.find({}, {"_id": 0}).sort("product_id", 1).to_list(100)
    
    for product in products:
        print(f"{'='*100}")
        print(f"ID: {product['product_id']} | Category: {product['category']}")
        print(f"Name: {product['name']}")
        print(f"Price: ₹{product['price']}")
        print(f"Weight Range: {product.get('min_weight_grams', 'N/A')}g - {product.get('max_weight_grams', 'N/A')}g")
        print(f"Purity Range: {product.get('min_purity', 60)}% - {product.get('max_purity', 99)}%")
        print(f"Image: {product['image'][:80]}...")
        print(f"Featured: {'✅ Yes' if product.get('featured') else '❌ No'}")
        print(f"{'='*100}\n")
    
    input("\nPress Enter to continue...")

async def update_product_image():
    """Update product image"""
    print("\n📸 UPDATE PRODUCT IMAGE")
    print("="*100)
    
    product_id = int(input("Enter Product ID: ").strip())
    
    # Show current product
    product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
    if not product:
        print(f"❌ Product {product_id} not found!")
        input("Press Enter to continue...")
        return
    
    print(f"\n Current Product: {product['name']}")
    print(f" Current Image: {product['image']}")
    
    new_image = input("\nEnter new image URL (or press Enter to skip): ").strip()
    
    if new_image:
        result = await db.products.update_one(
            {"product_id": product_id},
            {"$set": {"image": new_image, "updated_at": datetime.utcnow()}}
        )
        print(f"✅ Image updated successfully!")
    else:
        print("⚠️  No changes made")
    
    input("\nPress Enter to continue...")

async def update_product_price():
    """Update product pricing"""
    print("\n💰 UPDATE PRODUCT PRICE")
    print("="*100)
    
    product_id = int(input("Enter Product ID: ").strip())
    
    product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
    if not product:
        print(f"❌ Product {product_id} not found!")
        input("Press Enter to continue...")
        return
    
    print(f"\nCurrent Product: {product['name']}")
    print(f"Current Price: ₹{product['price']}")
    
    print("\nPricing Options:")
    print("1. Fixed Price (e.g., 15,000)")
    print("2. Custom Quote")
    print("3. Price Range (e.g., 10,000 - 20,000)")
    
    choice = input("\nChoose option (1-3): ").strip()
    
    new_price = None
    if choice == "1":
        new_price = input("Enter fixed price (numbers only, e.g., 15000): ").strip()
        new_price = f"{int(new_price):,}"
    elif choice == "2":
        new_price = "Custom Quote"
    elif choice == "3":
        min_price = input("Enter minimum price: ").strip()
        max_price = input("Enter maximum price: ").strip()
        new_price = f"{int(min_price):,} - {int(max_price):,}"
    
    if new_price:
        await db.products.update_one(
            {"product_id": product_id},
            {"$set": {"price": new_price, "updated_at": datetime.utcnow()}}
        )
        print(f"✅ Price updated to: ₹{new_price}")
    
    input("\nPress Enter to continue...")

async def update_weight_range():
    """Update product weight range"""
    print("\n⚖️  UPDATE WEIGHT RANGE")
    print("="*100)
    
    product_id = int(input("Enter Product ID: ").strip())
    
    product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
    if not product:
        print(f"❌ Product {product_id} not found!")
        input("Press Enter to continue...")
        return
    
    print(f"\nCurrent Product: {product['name']}")
    print(f"Current Weight Range: {product.get('min_weight_grams')}g - {product.get('max_weight_grams')}g")
    
    min_weight = int(input("\nEnter minimum weight (grams): ").strip())
    max_weight = int(input("Enter maximum weight (grams): ").strip())
    
    await db.products.update_one(
        {"product_id": product_id},
        {"$set": {
            "min_weight_grams": min_weight,
            "max_weight_grams": max_weight,
            "updated_at": datetime.utcnow()
        }}
    )
    
    print(f"✅ Weight range updated: {min_weight}g - {max_weight}g")
    input("\nPress Enter to continue...")

async def update_purity_range():
    """Update silver purity range"""
    print("\n💎 UPDATE PURITY RANGE")
    print("="*100)
    
    product_id = int(input("Enter Product ID: ").strip())
    
    product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
    if not product:
        print(f"❌ Product {product_id} not found!")
        input("Press Enter to continue...")
        return
    
    print(f"\nCurrent Product: {product['name']}")
    print(f"Current Purity Range: {product.get('min_purity')}% - {product.get('max_purity')}%")
    
    min_purity = int(input("\nEnter minimum purity (%): ").strip())
    max_purity = int(input("Enter maximum purity (%): ").strip())
    
    await db.products.update_one(
        {"product_id": product_id},
        {"$set": {
            "min_purity": min_purity,
            "max_purity": max_purity,
            "updated_at": datetime.utcnow()
        }}
    )
    
    print(f"✅ Purity range updated: {min_purity}% - {max_purity}%")
    input("\nPress Enter to continue...")

async def update_complete_product():
    """Update all product details at once"""
    print("\n🔧 COMPLETE PRODUCT UPDATE")
    print("="*100)
    
    product_id = int(input("Enter Product ID: ").strip())
    
    product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
    if not product:
        print(f"❌ Product {product_id} not found!")
        input("Press Enter to continue...")
        return
    
    print(f"\nCurrent Product: {product['name']}")
    print("\nEnter new values (press Enter to keep current value):\n")
    
    updates = {}
    
    # Name
    new_name = input(f"Name [{product['name']}]: ").strip()
    if new_name:
        updates['name'] = new_name
    
    # Description
    new_desc = input(f"Description [{product['description']}]: ").strip()
    if new_desc:
        updates['description'] = new_desc
    
    # Price
    new_price = input(f"Price [{product['price']}]: ").strip()
    if new_price:
        updates['price'] = new_price
    
    # Weight
    new_weight = input(f"Weight [{product['weight']}]: ").strip()
    if new_weight:
        updates['weight'] = new_weight
    
    # Image
    new_image = input(f"Image URL [current]: ").strip()
    if new_image:
        updates['image'] = new_image
    
    # Weight range
    min_w = input(f"Min weight grams [{product.get('min_weight_grams')}]: ").strip()
    if min_w:
        updates['min_weight_grams'] = int(min_w)
    
    max_w = input(f"Max weight grams [{product.get('max_weight_grams')}]: ").strip()
    if max_w:
        updates['max_weight_grams'] = int(max_w)
    
    # Featured
    featured = input(f"Featured (yes/no) [{'yes' if product.get('featured') else 'no'}]: ").strip().lower()
    if featured in ['yes', 'no']:
        updates['featured'] = featured == 'yes'
    
    if updates:
        updates['updated_at'] = datetime.utcnow()
        await db.products.update_one(
            {"product_id": product_id},
            {"$set": updates}
        )
        print(f"\n✅ Product updated successfully!")
        print(f"Updated fields: {', '.join(updates.keys())}")
    else:
        print("\n⚠️  No changes made")
    
    input("\nPress Enter to continue...")

async def main_menu():
    """Main interactive menu"""
    while True:
        clear_screen()
        print_header()
        
        print("📋 ADMIN MENU")
        print("="*100)
        print()
        print("  1. 📦 List All Products")
        print("  2. 📸 Update Product Image")
        print("  3. 💰 Update Product Price")
        print("  4. ⚖️  Update Weight Range")
        print("  5. 💎 Update Purity Range")
        print("  6. 🔧 Complete Product Update")
        print("  7. 🚪 Exit")
        print()
        print("="*100)
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            await list_all_products()
        elif choice == "2":
            await update_product_image()
        elif choice == "3":
            await update_product_price()
        elif choice == "4":
            await update_weight_range()
        elif choice == "5":
            await update_purity_range()
        elif choice == "6":
            await update_complete_product()
        elif choice == "7":
            print("\n👋 Thank you for using the Admin Panel!")
            break
        else:
            print("\n❌ Invalid choice! Please select 1-7.")
            input("Press Enter to continue...")

async def main():
    try:
        await main_menu()
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(main())
