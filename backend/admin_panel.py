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

async def create_new_product():
    """Create a brand new product"""
    print("\n✨ CREATE NEW PRODUCT")
    print("="*100)
    
    # Get the last product ID and increment
    last_product = await db.products.find_one(sort=[("product_id", -1)])
    new_product_id = (last_product["product_id"] + 1) if last_product else 1
    
    print(f"\nNew Product ID will be: {new_product_id}")
    print("\nEnter product details:\n")
    
    name = input("Product Name: ").strip()
    
    print("\nCategory Options:")
    print("1. Dining Essentials")
    print("2. Traditional Pooja Articles")
    print("3. Custom Silverware")
    cat_choice = input("Choose category (1-3): ").strip()
    
    category_map = {
        "1": "Dining Essentials",
        "2": "Traditional Pooja Articles",
        "3": "Custom Silverware"
    }
    category = category_map.get(cat_choice, "Dining Essentials")
    
    description = input("Product Description: ").strip()
    
    print("\nPrice Options:")
    print("1. Fixed Price (e.g., 15,000)")
    print("2. Custom Quote")
    print("3. Price Range (e.g., 10,000 - 20,000)")
    price_choice = input("Choose option (1-3): ").strip()
    
    price = "Custom Quote"
    if price_choice == "1":
        price_input = input("Enter price (numbers only): ").strip()
        price = f"{int(price_input):,}"
    elif price_choice == "3":
        min_price = input("Enter minimum price: ").strip()
        max_price = input("Enter maximum price: ").strip()
        price = f"{int(min_price):,} - {int(max_price):,}"
    
    weight = input("Weight (e.g., 350g): ").strip()
    
    image = input("Image URL: ").strip()
    
    min_weight = int(input("Minimum weight in grams (e.g., 50): ").strip() or "50")
    max_weight = int(input("Maximum weight in grams (e.g., 500): ").strip() or "500")
    
    min_purity = int(input("Minimum purity % (e.g., 60): ").strip() or "60")
    max_purity = int(input("Maximum purity % (e.g., 99): ").strip() or "99")
    
    featured = input("Featured product? (yes/no): ").strip().lower() == "yes"
    
    # Create product document
    new_product = {
        "product_id": new_product_id,
        "name": name,
        "category": category,
        "description": description,
        "price": price,
        "weight": weight,
        "image": image,
        "featured": featured,
        "stock_status": "In Stock",
        "min_weight_grams": min_weight,
        "max_weight_grams": max_weight,
        "allow_custom_weight": True,
        "min_purity": min_purity,
        "max_purity": max_purity,
        "default_purity": 92,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    await db.products.insert_one(new_product)
    
    print(f"\n✅ NEW PRODUCT CREATED!")
    print(f"   ID: {new_product_id}")
    print(f"   Name: {name}")
    print(f"   Category: {category}")
    print(f"   Price: ₹{price}")
    print(f"   Weight Range: {min_weight}g - {max_weight}g")
    print(f"   Purity Range: {min_purity}% - {max_purity}%")
    
    input("\nPress Enter to continue...")

async def delete_product():
    """Delete a product"""
    print("\n🗑️  DELETE PRODUCT")
    print("="*100)
    print("⚠️  WARNING: This will permanently delete the product!")
    
    product_id = int(input("\nEnter Product ID to delete: ").strip())
    
    product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
    if not product:
        print(f"❌ Product {product_id} not found!")
        input("Press Enter to continue...")
        return
    
    print(f"\nProduct to delete:")
    print(f"  Name: {product['name']}")
    print(f"  Category: {product['category']}")
    print(f"  Price: ₹{product['price']}")
    
    confirm = input("\nAre you sure you want to delete this? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        await db.products.delete_one({"product_id": product_id})
        print(f"✅ Product {product_id} deleted successfully!")
    else:
        print("❌ Deletion cancelled")
    
    input("\nPress Enter to continue...")

async def bulk_add_products():
    """Add multiple products quickly"""
    print("\n🚀 BULK ADD PRODUCTS")
    print("="*100)
    print("Add multiple products one after another\n")
    
    count = 0
    while True:
        # Get the last product ID
        last_product = await db.products.find_one(sort=[("product_id", -1)])
        new_product_id = (last_product["product_id"] + 1) if last_product else 1
        
        print(f"\n--- Product #{count + 1} (ID: {new_product_id}) ---")
        
        name = input("Name (or type 'done' to finish): ").strip()
        if name.lower() == 'done':
            break
        
        category = input("Category (1=Dining, 2=Pooja, 3=Custom) [1]: ").strip() or "1"
        category_map = {"1": "Dining Essentials", "2": "Traditional Pooja Articles", "3": "Custom Silverware"}
        category = category_map.get(category, "Dining Essentials")
        
        description = input("Description: ").strip()
        price = input("Price (or 'custom' for Custom Quote): ").strip()
        if price.lower() == 'custom':
            price = "Custom Quote"
        else:
            price = f"{int(price):,}" if price.isdigit() else price
        
        weight = input("Weight (e.g., 350g) [300g]: ").strip() or "300g"
        image = input("Image URL: ").strip()
        
        min_w = int(input("Min grams [50]: ").strip() or "50")
        max_w = int(input("Max grams [500]: ").strip() or "500")
        
        new_product = {
            "product_id": new_product_id,
            "name": name,
            "category": category,
            "description": description,
            "price": price,
            "weight": weight,
            "image": image,
            "featured": False,
            "stock_status": "In Stock",
            "min_weight_grams": min_w,
            "max_weight_grams": max_w,
            "allow_custom_weight": True,
            "min_purity": 60,
            "max_purity": 99,
            "default_purity": 92,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        await db.products.insert_one(new_product)
        count += 1
        print(f"✅ Product #{count} added!")
    
    print(f"\n🎉 Successfully added {count} new products!")
    input("\nPress Enter to continue...")

async def main_menu():
    """Main interactive menu"""
    while True:
        clear_screen()
        print_header()
        
        print("📋 ADMIN MENU")
        print("="*100)
        print()
        print("  📦 PRODUCT MANAGEMENT")
        print("  1. List All Products")
        print("  2. ✨ Create New Product")
        print("  3. 🚀 Bulk Add Products")
        print("  4. 🗑️  Delete Product")
        print()
        print("  ✏️  EDIT EXISTING PRODUCTS")
        print("  5. 📸 Update Product Image")
        print("  6. 💰 Update Product Price")
        print("  7. ⚖️  Update Weight Range")
        print("  8. 💎 Update Purity Range")
        print("  9. 🔧 Complete Product Update")
        print()
        print("  10. 🚪 Exit")
        print()
        print("="*100)
        
        choice = input("\nEnter your choice (1-10): ").strip()
        
        if choice == "1":
            await list_all_products()
        elif choice == "2":
            await create_new_product()
        elif choice == "3":
            await bulk_add_products()
        elif choice == "4":
            await delete_product()
        elif choice == "5":
            await update_product_image()
        elif choice == "6":
            await update_product_price()
        elif choice == "7":
            await update_weight_range()
        elif choice == "8":
            await update_purity_range()
        elif choice == "9":
            await update_complete_product()
        elif choice == "10":
            print("\n👋 Thank you for using the Admin Panel!")
            break
        else:
            print("\n❌ Invalid choice! Please select 1-10.")
            input("Press Enter to continue...")

async def main():
    try:
        await main_menu()
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(main())
