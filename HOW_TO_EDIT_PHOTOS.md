# 📸 How to Edit Product Photos and Prices

## ✅ Premium Theme Applied Successfully!

Your website now features:
- **Deep emerald green** (#0A4D2E) - more sophisticated
- **Champagne gold accents** (#C9A961) - luxurious featured badges
- **Refined typography** - lighter weights, better spacing
- **Enhanced shadows and depth** - premium feel
- **Uppercase navigation** with gold hover effects
- **Larger product cards** with better hover animations
- **Gold "FEATURED" badges** instead of plain gold

---

## 🎯 3 Ways to Edit Product Photos & Prices

### Method 1: Using Interactive Admin Tool (Recommended)

**Step 1:** Navigate to backend directory
```bash
cd /app/backend
```

**Step 2:** Run the admin tool
```bash
python admin_update_product.py
```

**Step 3:** Choose from the menu:
```
1. List all products - See all 20 products with IDs
2. Update product image - Change photo URL
3. Update product price - Update pricing
4. Update product (multiple fields) - Change name, description, price, image, etc.
5. Exit
```

**Example Session:**
```
What would you like to do?
1. List all products
2. Update product image
3. Update product price
4. Update product (multiple fields)
5. Exit

Enter your choice (1-5): 2
Enter Product ID: 1
Enter new image URL: https://your-image-url.com/photo.jpg
✅ Product 1 image updated successfully!
```

---

### Method 2: Direct MongoDB Update (Advanced)

**Connect to MongoDB:**
```bash
mongosh "mongodb://localhost:27017/silverworks"
```

**Update a product image:**
```javascript
db.products.updateOne(
  { product_id: 1 },
  { $set: { image: "https://your-new-image-url.com/photo.jpg" }}
)
```

**Update product price:**
```javascript
db.products.updateOne(
  { product_id: 1 },
  { $set: { price: "18,000" }}
)
```

**Update multiple fields:**
```javascript
db.products.updateOne(
  { product_id: 1 },
  { $set: { 
      name: "Premium Silver Dinner Plate",
      price: "18,500",
      weight: "400g",
      image: "https://your-new-image-url.com/photo.jpg",
      description: "Handcrafted premium silver dinner plate",
      featured: true
    }
  }
)
```

**View all products:**
```javascript
db.products.find({}, { _id: 0, product_id: 1, name: 1, price: 1 }).sort({ product_id: 1 })
```

---

### Method 3: Using API (For Automation)

**Update product via API:**
```bash
curl -X PUT http://localhost:8001/api/products/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Premium Silver Dinner Plate",
    "price": "18,000",
    "image": "https://your-image-url.com/photo.jpg",
    "description": "Updated description"
  }'
```

**Get product details:**
```bash
curl http://localhost:8001/api/products/1
```

**Get all products:**
```bash
curl http://localhost:8001/api/products
```

---

## 📋 Current Product List

| ID | Product Name | Category | Current Price |
|----|--------------|----------|---------------|
| 1  | Pure Silver Dinner Plate | Dining Essentials | ₹12,500 |
| 2  | Silver Glass Set | Dining Essentials | ₹8,900 |
| 3  | Silver Coffee Cup Set | Dining Essentials | ₹15,800 |
| 4  | Silver Serving Bowl | Dining Essentials | ₹18,500 |
| 5  | Silver Water Jug | Dining Essentials | ₹22,000 |
| 6  | Silver Cutlery Set | Dining Essentials | ₹45,000 |
| 7  | Silver Dessert Plate Set | Dining Essentials | ₹9,800 |
| 8  | Silver Tea Set | Dining Essentials | ₹38,000 |
| 9  | Traditional Silver Chambulu | Traditional Pooja | ₹25,000 |
| 10 | Silver Pooja Thali | Traditional Pooja | ₹32,000 |
| 11 | Silver Diya Set | Traditional Pooja | ₹12,500 |
| 12 | Silver Kalash | Traditional Pooja | ₹28,500 |
| 13 | Silver Camphor Holder | Traditional Pooja | ₹5,800 |
| 14 | Silver Incense Holder | Traditional Pooja | ₹6,500 |
| 15 | Silver Panchamrit Set | Traditional Pooja | ₹18,000 |
| 16 | Silver Bell (Ghanti) | Traditional Pooja | ₹8,500 |
| 17 | Custom Engraved Plate | Custom Silverware | ₹15,000 |
| 18 | Bespoke Silver Trophy | Custom Silverware | Custom Quote |
| 19 | Corporate Gift Set | Custom Silverware | Custom Quote |
| 20 | Wedding Gift Set | Custom Silverware | Custom Quote |

---

## 🖼️ Image Requirements

**Recommended Image Specifications:**
- **Format:** JPG, PNG, or WebP
- **Size:** 1200x1200px (square) or 1200x800px (landscape)
- **Quality:** High resolution, well-lit
- **Background:** Clean white or neutral background
- **File Size:** Under 500KB (optimized for web)

**Image Hosting Options:**
1. **Unsplash/Pexels** - Free stock photos (current)
2. **Your own server** - Upload to your hosting
3. **Cloud storage** - Google Drive, Dropbox (public links)
4. **CDN services** - Cloudinary, ImageKit (recommended)

---

## 💡 Quick Examples

### Example 1: Update Product #1 with Your Photo
```bash
cd /app/backend
python admin_update_product.py

# Choose option 2
# Enter Product ID: 1
# Enter new image URL: https://your-image-hosting.com/silver-plate.jpg
```

### Example 2: Update Price for Product #9 (Chambulu)
```bash
cd /app/backend
python admin_update_product.py

# Choose option 3
# Enter Product ID: 9
# Enter new price: 28,000
```

### Example 3: Update Everything for Product #1
```bash
cd /app/backend
python admin_update_product.py

# Choose option 4
# Enter Product ID: 1
# Update name? y -> Premium Handcrafted Silver Plate
# Update description? y -> Exquisite 10-inch silver dinner plate
# Update price? y -> 15,500
# Update weight? y -> 380g
# Update image? y -> https://your-image.com/plate.jpg
# Update featured? y -> true
```

---

## 🔄 Refresh Website

After updating products, the changes appear **immediately** - just refresh your browser!

No restart needed for:
- ✅ Product image updates
- ✅ Price changes
- ✅ Description updates
- ✅ Any product modifications

---

## 📞 Need Help?

**Common Issues:**

1. **Image not showing?**
   - Verify the image URL is publicly accessible
   - Test URL in browser first
   - Check image format (JPG/PNG/WebP only)

2. **Price format?**
   - Use commas: `12,500` (not `12500` or `12.5k`)
   - For custom items: `Custom Quote`

3. **Product ID?**
   - Run admin tool option 1 to list all IDs
   - IDs are 1-20 for existing products

---

## 🎨 Premium Theme Colors

**Current Color Palette:**
- Primary Background: `#FDFCF7` (Sophisticated cream)
- Emerald Green: `#0A4D2E` (Deep, premium)
- Champagne Gold: `#C9A961` (Luxurious accents)
- Text Primary: `#1C1B1A` (Rich black)
- Featured Badges: Gold with uppercase text

**Typography:**
- Navigation: Uppercase with letter-spacing
- Headings: Light weight (300), refined
- Buttons: Uppercase, bold hover effects
- Product cards: Enhanced shadows and transitions

---

## ✨ What's Live Now

✅ **Full Backend API** - All products in MongoDB
✅ **Premium Theme** - Enhanced luxury design
✅ **Admin Tool** - Easy product updates
✅ **Shopping Cart** - Full functionality
✅ **WhatsApp Integration** - Direct ordering
✅ **20 Products** - Ready to customize
✅ **All Sections** - Hero, Products, About, Gallery, Testimonials, Contact

**Your website is live and ready!** Just update the photos and prices as needed.
