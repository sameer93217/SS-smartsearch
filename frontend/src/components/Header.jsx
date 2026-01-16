import React, { useState } from 'react';
import { ShoppingCart, Menu, X, Phone } from 'lucide-react';
import { Button } from './ui/button';

const Header = ({ cartCount, onCartClick }) => {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const scrollToSection = (sectionId) => {
    const element = document.getElementById(sectionId);
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
      setMobileMenuOpen(false);
    }
  };

  return (
    <header className="navigation-header">
      <div className="container">
        <div className="header-content">
          <div className="navigation-logo" onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}>
            Jilani Khan Silver Works
          </div>

          {/* Desktop Navigation */}
          <nav className="navigation-menu">
            <button onClick={() => scrollToSection('home')} className="navigation-link">
              Home
            </button>
            <button onClick={() => scrollToSection('products')} className="navigation-link">
              Products
            </button>
            <button onClick={() => scrollToSection('about')} className="navigation-link">
              About Us
            </button>
            <button onClick={() => scrollToSection('gallery')} className="navigation-link">
              Gallery
            </button>
            <button onClick={() => scrollToSection('contact')} className="navigation-link">
              Contact
            </button>
          </nav>

          <div className="navigation-utilities">
            <a href="tel:9618179890" className="utility-link">
              <Phone className="icon-sm" />
            </a>
            <button onClick={onCartClick} className="cart-button">
              <ShoppingCart className="icon-sm" />
              {cartCount > 0 && <span className="cart-badge">{cartCount}</span>}
            </button>
            <button
              className="mobile-menu-toggle"
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
            >
              {mobileMenuOpen ? <X /> : <Menu />}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Menu */}
      {mobileMenuOpen && (
        <div className="mobile-menu">
          <button onClick={() => scrollToSection('home')} className="mobile-menu-link">
            Home
          </button>
          <button onClick={() => scrollToSection('products')} className="mobile-menu-link">
            Products
          </button>
          <button onClick={() => scrollToSection('about')} className="mobile-menu-link">
            About Us
          </button>
          <button onClick={() => scrollToSection('gallery')} className="mobile-menu-link">
            Gallery
          </button>
          <button onClick={() => scrollToSection('contact')} className="mobile-menu-link">
            Contact
          </button>
        </div>
      )}
    </header>
  );
};

export default Header;