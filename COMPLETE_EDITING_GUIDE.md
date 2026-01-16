# 📖 Complete Guide: Edit Photos & Prices (Local + Deployment)

## 🎯 Table of Contents
1. [Local Editing (Before Deployment)](#local-editing)
2. [After Deployment Editing](#after-deployment)
3. [Quick Reference Commands](#quick-reference)
4. [Image Hosting Options](#image-hosting)
5. [Common Tasks](#common-tasks)

---

## 🏠 LOCAL EDITING (Before Deployment)

### Method 1: Interactive Admin Tool ⭐ RECOMMENDED

**Step 1:** Open terminal and navigate to backend
```bash
cd /app/backend
```

**Step 2:** Run the admin tool
```bash
python admin_update_product.py
```

**Step 3:** Choose from menu:
```
1. List all products          - View all products with IDs
2. Update product image       - Change photo URL
3. Update product price       - Update pricing
4. Update product (multiple)  - Change name, description, price, image, etc.
5. Exit
```

**Example: Update Product Image**
```
Enter your choice: 2
Enter Product ID: 1
Enter new image URL: https://your-image-url.com/silver-plate.jpg
✅ Product 1 image updated successfully!
```

**Example: Update Multiple Fields**
```
Enter your choice: 4
Enter Product ID: 9
Update name? y
Enter new name: Premium Silver Chambulu
Update price? y
Enter new price: 28,000
Update image? y
Enter new image URL: https://your-url.com/chambulu.jpg
✅ Product 9 updated successfully!
```

---

### Method 2: Direct MongoDB Commands

**Connect to MongoDB:**
```bash
mongosh "mongodb://localhost:27017/silverworks"
```

**View all products:**
```javascript
db.products.find({}, {
  product_id: 1,
  name: 1,
  price: 1,
  _id: 0
}).sort({product_id: 1})
```

**Update single product image:**
```javascript
db.products.updateOne(
  { product_id: 1 },
  { $set: { 
      image: "https://your-new-image-url.com/photo.jpg",
      updated_at: new Date()
    }
  }
)
```

**Update product price:**
```javascript
db.products.updateOne(
  { product_id: 1 },
  { $set: { 
      price: "18,500",
      updated_at: new Date()
    }
  }
)
```

**Update multiple fields:**
```javascript
db.products.updateOne(
  { product_id: 1 },
  { $set: { 
      name: "Premium Silver Dinner Plate - 12 inch",
      price: "19,500",
      weight: "420g",
      description: "Handcrafted premium silver plate with intricate designs",
      image: "https://your-url.com/new-plate.jpg",
      featured: true,
      updated_at: new Date()
    }
  }
)
```

**Add new product:**
```javascript
db.products.insertOne({
  product_id: 21,
  name: "Silver Water Glass - Large",
  category: "Dining Essentials",
  description: "Extra large silver water glass for special occasions",
  price: "6,500",
  weight: "200g",
  image: "https://your-image-url.com/glass.jpg",
  featured: false,
  stock_status: "In Stock",
  created_at: new Date(),
  updated_at: new Date()
})
```

---

### Method 3: API Calls (For Automation)

**Update via API:**
```bash
curl -X PUT http://localhost:8001/api/products/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Premium Silver Dinner Plate",
    "price": "18,500",
    "image": "https://your-image-url.com/plate.jpg"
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

## 🚀 AFTER DEPLOYMENT EDITING

### Important: How Deployment Works

When you deploy your app on Emergent:
- Your code is deployed to production servers
- MongoDB database is separate and persistent
- Product data stays in the database even after deployments
- You can edit products anytime without redeploying

---

### Method 1: SSH into Deployed App ⭐ EASIEST

**Step 1:** Go to Emergent Dashboard
- Navigate to your deployed app
- Click on "Console" or "SSH Access"

**Step 2:** Run Admin Tool
```bash
cd /app/backend
python admin_update_product.py
```

**Step 3:** Edit products using the same interactive menu!

---

### Method 2: MongoDB Atlas/Cloud Database (Recommended for Production)

**If using MongoDB Atlas (recommended):**

**Step 1:** Get MongoDB Connection String
- Go to MongoDB Atlas dashboard
- Click "Connect" → "Connect your application"
- Copy connection string

**Step 2:** Connect from anywhere
```bash
mongosh "mongodb+srv://username:password@cluster.mongodb.net/silverworks"
```

**Step 3:** Use same MongoDB commands as local
```javascript
db.products.updateOne(
  { product_id: 1 },
  { $set: { price: "20,000" }}
)
```

---

### Method 3: API Calls to Deployed App

**Update product remotely:**
```bash
curl -X PUT https://your-app.emergent.sh/api/products/1 \
  -H "Content-Type: application/json" \
  -d '{
    "price": "22,000",
    "image": "https://cdn.your-domain.com/new-image.jpg"
  }'
```

---

### Method 4: Build Admin Panel (Future Enhancement)

Create a web-based admin panel at `/admin` where you can:
- Upload images directly
- Edit products with forms
- View orders
- Manage inventory

*(Can be built later as an enhancement)*

---

## 🖼️ IMAGE HOSTING OPTIONS

### Option 1: Free Image Hosting

**Imgur (Free, No Account Needed)**
1. Go to https://imgur.com/upload
2. Upload image
3. Right-click → "Copy image address"
4. Use this URL in your product

**Cloudinary (Free tier: 25GB)**
1. Sign up at https://cloudinary.com
2. Upload images
3. Get shareable URLs
4. Built-in image optimization

---

### Option 2: Professional CDN (Recommended for Production)

**ImageKit (Free tier: 20GB bandwidth/month)**
1. Sign up at https://imagekit.io
2. Upload images to Media Library
3. Get optimized URLs
4. Automatic resizing and compression

**Why use CDN?**
- Faster loading times
- Automatic image optimization
- Global content delivery
- Bandwidth savings

---

### Option 3: Own Server/Hosting

**If you have web hosting:**
1. Upload images to your server via FTP
2. Use URLs like: `https://yourdomain.com/images/product1.jpg`

---

## 🎯 QUICK REFERENCE COMMANDS

### View All Products
```bash
# Local
cd /app/backend && python admin_update_product.py
# Choose option 1

# MongoDB
mongosh "mongodb://localhost:27017/silverworks"
db.products.find({}, {product_id:1, name:1, price:1, _id:0})

# API
curl http://localhost:8001/api/products
```

### Update Single Image
```bash
# Admin Tool (Interactive)
python admin_update_product.py → Option 2

# MongoDB Direct
db.products.updateOne(
  {product_id: 1},
  {$set: {image: "NEW_URL"}}
)

# API
curl -X PUT http://localhost:8001/api/products/1 \
  -H "Content-Type: application/json" \
  -d '{"image": "NEW_URL"}'
```

### Update Single Price
```bash
# Admin Tool
python admin_update_product.py → Option 3

# MongoDB
db.products.updateOne(
  {product_id: 1},
  {$set: {price: "15,000"}}
)

# API
curl -X PUT http://localhost:8001/api/products/1 \
  -H "Content-Type: application/json" \
  -d '{"price": "15,000"}'
```

### Bulk Update Multiple Products
```javascript
// MongoDB - Update all products in a category
db.products.updateMany(
  { category: "Dining Essentials" },
  { $mul: { price: 1.1 } }  // Increase all prices by 10%
)

// Update stock status for multiple products
db.products.updateMany(
  { product_id: { $in: [1, 2, 3, 4] } },
  { $set: { stock_status: "In Stock" } }
)
```

---

## 💡 COMMON TASKS

### Task 1: Replace All Product Images with Your Photos

**Step-by-step:**

1. **Upload your 20 product photos** to image hosting (Imgur/Cloudinary)

2. **Get all image URLs** and note them down

3. **Run update script:**
```bash
cd /app/backend
python admin_update_product.py
```

4. **For each product (1-20):**
```
Choose option: 2
Enter Product ID: 1
Enter new image URL: [paste your URL]
```

5. **Refresh website** - changes appear instantly!

---

### Task 2: Update Prices for All Products

```javascript
// Connect to MongoDB
mongosh "mongodb://localhost:27017/silverworks"

// Update each product
db.products.updateOne({product_id: 1}, {$set: {price: "12,500"}})
db.products.updateOne({product_id: 2}, {$set: {price: "8,900"}})
// ... continue for all products
```

---

### Task 3: Add New Product

**Using Admin Tool:**
```bash
# Create new entry in MongoDB
mongosh "mongodb://localhost:27017/silverworks"

db.products.insertOne({
  product_id: 21,
  name: "Your New Product Name",
  category: "Dining Essentials",
  description: "Product description",
  price: "10,000",
  weight: "300g",
  image: "https://your-image-url.com/photo.jpg",
  featured: false,
  stock_status: "In Stock",
  created_at: new Date(),
  updated_at: new Date()
})
```

---

### Task 4: Mark Products as Out of Stock

```javascript
// Single product
db.products.updateOne(
  {product_id: 5},
  {$set: {stock_status: "Out of Stock"}}
)

// Multiple products
db.products.updateMany(
  {product_id: {$in: [5, 8, 12]}},
  {$set: {stock_status: "Out of Stock"}}
)
```

---

### Task 5: Feature/Unfeature Products

```javascript
// Make product featured
db.products.updateOne(
  {product_id: 1},
  {$set: {featured: true}}
)

// Remove featured status
db.products.updateOne(
  {product_id: 1},
  {$set: {featured: false}}
)
```

---

## 🔒 SECURITY NOTES

### For Production (After Deployment):

1. **Change JWT Secret Key**
```bash
# In your deployed app, set environment variable:
JWT_SECRET_KEY=your-very-secure-random-secret-key-here
```

2. **Restrict MongoDB Access**
- Use MongoDB Atlas with IP whitelist
- Create read-only user for application
- Create admin user for editing

3. **API Authentication**
- Protect product update endpoints with admin authentication
- Currently endpoints are open (suitable for MVP)

---

## 📊 MONITORING CHANGES

### Check Recent Updates
```javascript
// See recently updated products
db.products.find({}).sort({updated_at: -1}).limit(5)

// See products updated today
db.products.find({
  updated_at: {
    $gte: new Date(new Date().setHours(0,0,0,0))
  }
})
```

### Backup Database
```bash
# Before making bulk changes, backup your data
mongodump --uri="mongodb://localhost:27017/silverworks" --out=/backup/$(date +%Y%m%d)
```

---

## 🎓 LEARNING RESOURCES

### MongoDB Basics
- [MongoDB CRUD Operations](https://www.mongodb.com/docs/manual/crud/)
- [Update Operators](https://www.mongodb.com/docs/manual/reference/operator/update/)

### Image Optimization
- [TinyPNG](https://tinypng.com/) - Compress images before upload
- [Squoosh](https://squoosh.app/) - Google's image optimizer

---

## 🆘 TROUBLESHOOTING

### Issue: Image not showing

**Solution:**
1. Test image URL in browser - should load directly
2. Check image format (JPG/PNG/WebP only)
3. Ensure URL starts with `https://` or `http://`
4. Check if image hosting allows hotlinking

### Issue: Price not updating

**Solution:**
1. Check price format: Use `"12,500"` not `12500`
2. For custom items: Use `"Custom Quote"`
3. Refresh browser cache (Ctrl+Shift+R)

### Issue: Can't connect to MongoDB after deployment

**Solution:**
1. Check MongoDB connection string in environment variables
2. Verify MongoDB Atlas IP whitelist includes your app server
3. Check username/password in connection string

---

## 📞 SUMMARY

### LOCAL (Development):
✅ Use `python admin_update_product.py` - easiest
✅ Direct MongoDB for bulk operations
✅ API calls for automation

### AFTER DEPLOYMENT (Production):
✅ SSH into deployed app → run admin tool
✅ Connect to MongoDB Atlas from anywhere
✅ API calls to deployed URL
✅ Build web admin panel (future)

### IMAGES:
✅ Upload to Cloudinary/Imgur/ImageKit
✅ Use CDN for best performance
✅ Get shareable URLs

### CHANGES ARE INSTANT:
✅ No redeployment needed
✅ Just refresh browser
✅ Database changes persist forever

---

**🎉 You're all set! Edit products anytime, anywhere, before or after deployment!**
