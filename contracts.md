# Jilani Khan Silver Works - API Contracts & Integration Guide

## Overview
This document outlines the API contracts and integration strategy for converting the frontend-only silver works e-commerce website into a full-stack application.

## Current Frontend State (MOCKED DATA)

### Mock Data Location: `/app/frontend/src/mock.js`

**Mocked Data Includes:**
1. **products** (20 items) - Product catalog with categories
2. **testimonials** (4 items) - Customer reviews
3. **galleryImages** (4 items) - Craftsmanship gallery
4. **categories** (3 items) - Product categories
5. **companyInfo** - Business details and contact information
6. **cartItems** - Stored in localStorage (frontend-only)

---

## Backend API Contracts

### Base URL
All API routes should be prefixed with `/api` to match Kubernetes ingress rules.

### Database Schema

#### 1. Products Collection
```javascript
{
  _id: ObjectId,
  product_id: Number (unique),
  name: String,
  category: String, // "Dining Essentials", "Traditional Pooja Articles", "Custom Silverware"
  description: String,
  price: String, // Format: "12,500" or "Custom Quote"
  weight: String,
  image: String (URL),
  featured: Boolean,
  stock_status: String, // "In Stock", "Out of Stock", "Made to Order"
  created_at: DateTime,
  updated_at: DateTime
}
```

#### 2. Orders Collection
```javascript
{
  _id: ObjectId,
  order_id: String (unique),
  customer_name: String,
  customer_phone: String,
  customer_email: String (optional),
  items: [
    {
      product_id: Number,
      product_name: String,
      quantity: Number,
      price: String
    }
  ],
  total_amount: Number,
  order_status: String, // "Pending", "Confirmed", "In Progress", "Completed", "Cancelled"
  order_source: String, // "Website", "WhatsApp", "Phone"
  notes: String (optional),
  created_at: DateTime,
  updated_at: DateTime
}
```

#### 3. Testimonials Collection
```javascript
{
  _id: ObjectId,
  testimonial_id: Number (unique),
  name: String,
  location: String,
  rating: Number (1-5),
  text: String,
  date: String,
  approved: Boolean,
  created_at: DateTime
}
```

#### 4. Gallery Collection
```javascript
{
  _id: ObjectId,
  gallery_id: Number (unique),
  url: String,
  alt: String,
  title: String,
  display_order: Number,
  active: Boolean,
  created_at: DateTime
}
```

---

## API Endpoints

### Products API

#### GET `/api/products`
Get all products or filter by category
```javascript
Query Parameters:
  - category (optional): String
  - featured (optional): Boolean

Response: {
  success: Boolean,
  data: Product[],
  count: Number
}
```

#### GET `/api/products/:id`
Get single product by product_id
```javascript
Response: {
  success: Boolean,
  data: Product
}
```

#### POST `/api/products` (Admin)
Create new product
```javascript
Request Body: Product object

Response: {
  success: Boolean,
  data: Product,
  message: String
}
```

#### PUT `/api/products/:id` (Admin)
Update product
```javascript
Request Body: Partial Product object

Response: {
  success: Boolean,
  data: Product,
  message: String
}
```

#### DELETE `/api/products/:id` (Admin)
Delete product
```javascript
Response: {
  success: Boolean,
  message: String
}
```

---

### Orders API

#### POST `/api/orders`
Create new order (inquiry)
```javascript
Request Body: {
  customer_name: String,
  customer_phone: String,
  customer_email: String (optional),
  items: [
    {
      product_id: Number,
      quantity: Number
    }
  ],
  notes: String (optional)
}

Response: {
  success: Boolean,
  data: Order,
  message: String
}
```

#### GET `/api/orders` (Admin)
Get all orders
```javascript
Query Parameters:
  - status (optional): String
  - limit (optional): Number
  - skip (optional): Number

Response: {
  success: Boolean,
  data: Order[],
  count: Number,
  total: Number
}
```

#### GET `/api/orders/:order_id`
Get order by order_id
```javascript
Response: {
  success: Boolean,
  data: Order
}
```

#### PUT `/api/orders/:order_id` (Admin)
Update order status
```javascript
Request Body: {
  order_status: String,
  notes: String (optional)
}

Response: {
  success: Boolean,
  data: Order,
  message: String
}
```

---

### Testimonials API

#### GET `/api/testimonials`
Get approved testimonials
```javascript
Response: {
  success: Boolean,
  data: Testimonial[]
}
```

#### POST `/api/testimonials`
Submit new testimonial
```javascript
Request Body: {
  name: String,
  location: String,
  rating: Number,
  text: String
}

Response: {
  success: Boolean,
  message: String
}
```

#### PUT `/api/testimonials/:id/approve` (Admin)
Approve testimonial
```javascript
Response: {
  success: Boolean,
  message: String
}
```

---

### Gallery API

#### GET `/api/gallery`
Get active gallery images
```javascript
Response: {
  success: Boolean,
  data: GalleryImage[]
}
```

#### POST `/api/gallery` (Admin)
Add gallery image
```javascript
Request Body: {
  url: String,
  alt: String,
  title: String
}

Response: {
  success: Boolean,
  data: GalleryImage
}
```

---

### Company Info API

#### GET `/api/company-info`
Get company information
```javascript
Response: {
  success: Boolean,
  data: CompanyInfo
}
```

---

## Frontend Integration Plan

### Phase 1: Replace Mock Data with API Calls

**Files to Modify:**
1. `/app/frontend/src/App.js` - Replace mock imports with API calls
2. Create `/app/frontend/src/services/api.js` - API service layer

**API Service Layer Structure:**
```javascript
// /app/frontend/src/services/api.js
import axios from 'axios';

const API_BASE_URL = `${process.env.REACT_APP_BACKEND_URL}/api`;

export const api = {
  products: {
    getAll: (category) => axios.get(`${API_BASE_URL}/products`, { params: { category } }),
    getById: (id) => axios.get(`${API_BASE_URL}/products/${id}`)
  },
  orders: {
    create: (orderData) => axios.post(`${API_BASE_URL}/orders`, orderData)
  },
  testimonials: {
    getAll: () => axios.get(`${API_BASE_URL}/testimonials`)
  },
  gallery: {
    getAll: () => axios.get(`${API_BASE_URL}/gallery`)
  },
  companyInfo: {
    get: () => axios.get(`${API_BASE_URL}/company-info`)
  }
};
```

### Phase 2: Update Cart to Create Orders

**Cart Component Changes:**
- When user clicks "Order via WhatsApp", first save order to database
- Then open WhatsApp with order details
- Store order_id for tracking

### Phase 3: Remove Mock Data

**Steps:**
1. Remove `/app/frontend/src/mock.js`
2. Replace all mock data imports in App.js
3. Add loading states during API calls
4. Add error handling for failed API requests

---

## Data Migration Strategy

### Initial Data Population

**Seed Script:** `/app/backend/seed_data.py`
- Populate products collection with 20 products from mock.js
- Populate testimonials collection with 4 testimonials
- Populate gallery collection with 4 images
- Create company_info document

**MongoDB Collections to Create:**
1. `products`
2. `orders`
3. `testimonials`
4. `gallery`
5. `company_info`

---

## Backend Implementation Checklist

### Essential Features
- ✅ Products CRUD API
- ✅ Orders creation and management API
- ✅ Testimonials API (with approval workflow)
- ✅ Gallery API
- ✅ Company Info API
- ✅ Error handling middleware
- ✅ CORS configuration
- ✅ Input validation
- ✅ MongoDB indexes for performance

### Optional Enhancements (Future)
- Admin authentication
- Image upload for products/gallery
- Email notifications for orders
- Analytics dashboard
- Inventory management
- Payment gateway integration

---

## Testing Strategy

### Backend Testing
1. Test all product endpoints with curl/Postman
2. Verify order creation with WhatsApp integration
3. Test testimonial submission and approval
4. Verify CORS and API prefix routing

### Frontend Integration Testing
1. Verify products load from API
2. Test category filtering
3. Test cart functionality with order creation
4. Verify WhatsApp order flow
5. Test testimonials display
6. Test gallery image loading

### Error Scenarios
1. Network failures - show user-friendly messages
2. Product out of stock - handle gracefully
3. Invalid order data - validate on both frontend and backend
4. Database connection issues - proper error responses

---

## Notes
- All cart functionality currently uses localStorage
- WhatsApp integration is frontend-only (no backend required)
- No payment processing in MVP (inquiry-based ordering)
- No user authentication required (admin features can be added later)
- Focus on seamless data flow from mock to API

---

## Current Frontend Features (MOCK BASED)
✅ Product catalog with 20 items across 3 categories
✅ Shopping cart with localStorage persistence
✅ Category filtering (All, Dining, Pooja, Custom)
✅ Add to cart with quantity management
✅ Cart drawer with quantity controls
✅ WhatsApp order inquiry (frontend-only)
✅ Testimonials display
✅ Craftsmanship gallery
✅ Contact information with GSTIN
✅ Responsive design
✅ Toast notifications

## Backend Integration Goals
🎯 Replace mock products with database-driven catalog
🎯 Save customer orders to database before WhatsApp redirect
🎯 Dynamic testimonials from database
🎯 Admin-managed gallery images
🎯 Centralized company info management
🎯 Order tracking and management system
