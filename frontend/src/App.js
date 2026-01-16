import React, { useState, useEffect } from 'react';
import './App.css';
import Header from './components/Header';
import Cart from './components/Cart';
import ProductCard from './components/ProductCard';
import AuthModal from './components/AuthModal';
import ProductDetailModal from './components/ProductDetailModal';
import { products, testimonials, galleryImages, categories, companyInfo } from './mock';
import { Button } from './components/ui/button';
import { Star, Phone, Mail, MapPin, Award, Users, Clock, Shield, ArrowRight } from 'lucide-react';
import { Toaster } from './components/ui/sonner';
import { toast } from 'sonner';
import { useAuth } from './contexts/AuthContext';

function App() {
  const [cartItems, setCartItems] = useState([]);
  const [isCartOpen, setIsCartOpen] = useState(false);
  const [isAuthOpen, setIsAuthOpen] = useState(false);
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [isProductDetailOpen, setIsProductDetailOpen] = useState(false);
  const { isAuthenticated } = useAuth();

  useEffect(() => {
    const savedCart = localStorage.getItem('cart');
    if (savedCart) {
      setCartItems(JSON.parse(savedCart));
    }
  }, []);

  useEffect(() => {
    localStorage.setItem('cart', JSON.stringify(cartItems));
  }, [cartItems]);

  const handleAddToCart = (product) => {
    const existingItem = cartItems.find(item => item.id === product.id);
    
    if (existingItem) {
      setCartItems(cartItems.map(item =>
        item.id === product.id
          ? { ...item, quantity: item.quantity + 1 }
          : item
      ));
      toast.success(`Added another ${product.name} to cart`);
    } else {
      setCartItems([...cartItems, { ...product, quantity: 1 }]);
      toast.success(`${product.name} added to cart`);
    }
  };

  const handleUpdateQuantity = (id, quantity) => {
    if (quantity <= 0) {
      handleRemoveItem(id);
      return;
    }
    setCartItems(cartItems.map(item =>
      item.id === id ? { ...item, quantity } : item
    ));
  };

  const handleRemoveItem = (id) => {
    setCartItems(cartItems.filter(item => item.id !== id));
    toast.info('Item removed from cart');
  };

  const cartCount = cartItems.reduce((sum, item) => sum + item.quantity, 0);

  const filteredProducts = selectedCategory === 'All'
    ? products
    : products.filter(p => p.category === selectedCategory);

  const handleWhatsAppInquiry = () => {
    const message = "Hello! I would like to inquire about your silver products.";
    const whatsappUrl = `https://wa.me/${companyInfo.whatsapp}?text=${encodeURIComponent(message)}`;
    window.open(whatsappUrl, '_blank');
  };

  const handleProductClick = (product) => {
    setSelectedProduct(product);
    setIsProductDetailOpen(true);
  };

  const handleCloseProductDetail = () => {
    setIsProductDetailOpen(false);
    setSelectedProduct(null);
  };

  return (
    <div className="App">
      <Header cartCount={cartCount} onCartClick={() => setIsCartOpen(true)} onAuthClick={() => setIsAuthOpen(true)} />
      <Toaster position="top-right" />
      <AuthModal isOpen={isAuthOpen} onClose={() => setIsAuthOpen(false)} />
      <ProductDetailModal 
        product={selectedProduct} 
        isOpen={isProductDetailOpen} 
        onClose={handleCloseProductDetail}
        onAddToCart={handleAddToCart}
      />
      
      {/* Hero Section */}
      <section id="home" className="hero-section">
        <div className="hero-background">
          <img
            src="https://images.unsplash.com/photo-1719214364761-6d85085f0d21"
            alt="Silver craftsmanship"
            className="hero-bg-image"
          />
          <div className="hero-overlay"></div>
        </div>
        <div className="container hero-content">
          <div className="hero-text">
            <h1 className="hero-large">Exquisite Silver Craftsmanship for Every Occasion</h1>
            <p className="hero-subtitle">Handcrafted with precision and passion for over three generations</p>
            <div className="hero-buttons">
              <Button onClick={() => document.getElementById('products').scrollIntoView({ behavior: 'smooth' })} className="btn-primary">
                Browse Collection
                <ArrowRight className="icon-sm" />
              </Button>
              <Button onClick={handleWhatsAppInquiry} className="btn-secondary">
                Get in Touch
              </Button>
            </div>
          </div>
        </div>
      </section>

      {/* Why Choose Us */}
      <section className="section-padding why-choose-section">
        <div className="container">
          <h2 className="section-title">Why Choose Jilani Khan Silver Works</h2>
          <div className="features-grid">
            <div className="feature-card">
              <div className="feature-icon">
                <Award />
              </div>
              <h3 className="feature-title">Premium Quality</h3>
              <p className="feature-description">100% pure silver crafted with meticulous attention to detail and traditional techniques</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">
                <Users />
              </div>
              <h3 className="feature-title">Generations of Expertise</h3>
              <p className="feature-description">Three generations of master craftsmen perfecting the art of silver making</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">
                <Shield />
              </div>
              <h3 className="feature-title">Trusted & Verified</h3>
              <p className="feature-description">GSTIN verified business with transparent pricing and authentic craftsmanship</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">
                <Clock />
              </div>
              <h3 className="feature-title">Custom Orders</h3>
              <p className="feature-description">Bespoke silver items tailored to your specific requirements and designs</p>
            </div>
          </div>
        </div>
      </section>

      {/* Products Section */}
      <section id="products" className="section-padding products-section">
        <div className="container">
          <h2 className="section-title">Our Collection</h2>
          <p className="section-subtitle">Explore our range of handcrafted silver items</p>

          {/* Category Filter */}
          <div className="category-filter">
            <button
              onClick={() => setSelectedCategory('All')}
              className={`category-btn ${selectedCategory === 'All' ? 'active' : ''}`}
            >
              All Products
            </button>
            {categories.map(cat => (
              <button
                key={cat.name}
                onClick={() => setSelectedCategory(cat.name)}
                className={`category-btn ${selectedCategory === cat.name ? 'active' : ''}`}
              >
                {cat.name}
              </button>
            ))}
          </div>

          {/* Products Grid */}
          <div className="products-grid">
            {filteredProducts.map(product => (
              <div key={product.id} onClick={() => handleProductClick(product)}>
                <ProductCard
                  product={product}
                  onAddToCart={handleAddToCart}
                />
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* About Section */}
      <section id="about" className="section-padding about-section">
        <div className="container">
          <div className="about-grid">
            <div className="about-content">
              <h2 className="heading-1">Our Heritage</h2>
              <p className="body-large">
                Jilani Khan Silver Works has been a trusted name in silver craftsmanship since 1975. 
                Founded by P. Jilani Khan, our workshop in Tenali has been creating exquisite silver 
                items that blend traditional artistry with contemporary elegance.
              </p>
              <p className="body-large">
                Each piece that leaves our workshop is a testament to three generations of expertise, 
                passion, and unwavering commitment to quality. From sacred Pooja articles to elegant 
                dining essentials, we craft silver items that become cherished family heirlooms.
              </p>
              <div className="about-stats">
                <div className="stat-item">
                  <span className="stat-number">50+</span>
                  <span className="stat-label">Years Experience</span>
                </div>
                <div className="stat-item">
                  <span className="stat-number">10,000+</span>
                  <span className="stat-label">Happy Customers</span>
                </div>
                <div className="stat-item">
                  <span className="stat-number">100%</span>
                  <span className="stat-label">Pure Silver</span>
                </div>
              </div>
            </div>
            <div className="about-image">
              <img
                src="https://images.unsplash.com/photo-1759774312847-2735fc59e95e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxsdXh1cnklMjBzaWx2ZXJ3YXJlfGVufDB8fHx8MTc2ODU0ODU4Mnww&ixlib=rb-4.1.0&q=85"
                alt="Silver craftsmanship"
                className="about-img"
              />
            </div>
          </div>
        </div>
      </section>

      {/* Gallery Section */}
      <section id="gallery" className="section-padding gallery-section">
        <div className="container">
          <h2 className="section-title">Craftsmanship Gallery</h2>
          <p className="section-subtitle">Witness the artistry behind every piece</p>
          <div className="gallery-grid">
            {galleryImages.map(image => (
              <div key={image.id} className="gallery-item">
                <img src={image.url} alt={image.alt} className="gallery-image" />
                <div className="gallery-overlay">
                  <h3 className="gallery-title">{image.title}</h3>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Testimonials Section */}
      <section className="section-padding testimonials-section">
        <div className="container">
          <h2 className="section-title">What Our Customers Say</h2>
          <div className="testimonials-grid">
            {testimonials.map(testimonial => (
              <div key={testimonial.id} className="testimonial-card">
                <div className="testimonial-rating">
                  {[...Array(testimonial.rating)].map((_, i) => (
                    <Star key={i} className="star-icon" fill="currentColor" />
                  ))}
                </div>
                <p className="testimonial-text">"{testimonial.text}"</p>
                <div className="testimonial-author">
                  <strong>{testimonial.name}</strong>
                  <span className="testimonial-location">{testimonial.location}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Contact Section */}
      <section id="contact" className="section-padding contact-section">
        <div className="container">
          <div className="contact-grid">
            <div className="contact-info">
              <h2 className="heading-1">Get in Touch</h2>
              <p className="body-large">Visit our workshop or reach out to us for inquiries and custom orders</p>
              
              <div className="contact-details">
                <div className="contact-item">
                  <MapPin className="contact-icon" />
                  <div>
                    <strong>Address</strong>
                    <p>{companyInfo.address}</p>
                  </div>
                </div>
                <div className="contact-item">
                  <Phone className="contact-icon" />
                  <div>
                    <strong>Phone</strong>
                    <p>
                      <a href={`tel:${companyInfo.phone1}`}>{companyInfo.phone1}</a>
                      {' / '}
                      <a href={`tel:${companyInfo.phone2}`}>{companyInfo.phone2}</a>
                    </p>
                  </div>
                </div>
                <div className="contact-item">
                  <Mail className="contact-icon" />
                  <div>
                    <strong>Email</strong>
                    <p><a href={`mailto:${companyInfo.email}`}>{companyInfo.email}</a></p>
                  </div>
                </div>
              </div>

              <div className="gstin-badge">
                <Shield className="icon-sm" />
                <div>
                  <strong>GSTIN</strong>
                  <p>{companyInfo.gstin}</p>
                </div>
              </div>
            </div>

            <div className="contact-cta">
              <div className="cta-card">
                <h3 className="heading-2">Ready to Order?</h3>
                <p className="body-regular">Connect with us on WhatsApp for quick inquiries and orders</p>
                <Button onClick={handleWhatsAppInquiry} className="btn-primary btn-whatsapp-cta">
                  <Phone className="icon-sm" />
                  WhatsApp Us Now
                </Button>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="footer">
        <div className="container">
          <div className="footer-content">
            <div className="footer-brand">
              <h3 className="footer-logo">{companyInfo.name}</h3>
              <p className="footer-tagline">{companyInfo.tagline}</p>
              <p className="footer-proprietor">Proprietor: {companyInfo.proprietor}</p>
            </div>
            <div className="footer-links">
              <h4 className="footer-heading">Quick Links</h4>
              <button onClick={() => document.getElementById('home').scrollIntoView({ behavior: 'smooth' })} className="footer-link">Home</button>
              <button onClick={() => document.getElementById('products').scrollIntoView({ behavior: 'smooth' })} className="footer-link">Products</button>
              <button onClick={() => document.getElementById('about').scrollIntoView({ behavior: 'smooth' })} className="footer-link">About</button>
              <button onClick={() => document.getElementById('contact').scrollIntoView({ behavior: 'smooth' })} className="footer-link">Contact</button>
            </div>
            <div className="footer-contact">
              <h4 className="footer-heading">Contact Us</h4>
              <p className="footer-text">{companyInfo.address}</p>
              <p className="footer-text">
                <a href={`tel:${companyInfo.phone1}`}>{companyInfo.phone1}</a>
              </p>
            </div>
          </div>
          <div className="footer-bottom">
            <p>© 2025 {companyInfo.name}. All rights reserved.</p>
            <p className="footer-gstin">GSTIN: {companyInfo.gstin}</p>
          </div>
        </div>
      </footer>

      <Cart
        isOpen={isCartOpen}
        onClose={() => setIsCartOpen(false)}
        cartItems={cartItems}
        onUpdateQuantity={handleUpdateQuantity}
        onRemoveItem={handleRemoveItem}
      />
    </div>
  );
}

export default App;