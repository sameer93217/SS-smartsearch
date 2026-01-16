import React from 'react';
import { X, Trash2, Plus, Minus, Phone } from 'lucide-react';
import { Button } from './ui/button';
import { companyInfo } from '../mock';

const Cart = ({ isOpen, onClose, cartItems, onUpdateQuantity, onRemoveItem }) => {
  if (!isOpen) return null;

  const total = cartItems.reduce((sum, item) => {
    const price = parseFloat(item.price.replace(/,/g, ''));
    return sum + (isNaN(price) ? 0 : price * item.quantity);
  }, 0);

  const handleWhatsAppOrder = () => {
    let message = "Hello! I would like to enquire about the following silver items:\n\n";
    
    cartItems.forEach((item, index) => {
      message += `${index + 1}. ${item.name}\n`;
      message += `   Quantity: ${item.quantity}\n`;
      if (item.customization) {
        message += `   Weight: ${item.customization.weight}g per piece\n`;
        message += `   Purity: ${item.customization.purity}%\n`;
      }
      message += `   Base Price: ₹${item.price}\n\n`;
    });
    
    message += `Total Items: ${cartItems.length}\n\n`;
    message += "Please share exact pricing, availability, and delivery details for these items.";
    
    const whatsappUrl = `https://wa.me/${companyInfo.whatsapp}?text=${encodeURIComponent(message)}`;
    window.open(whatsappUrl, '_blank');
  };

  return (
    <>
      <div className="cart-overlay" onClick={onClose}></div>
      <div className="cart-drawer">
        <div className="cart-header">
          <h2 className="cart-title">My Enquiry</h2>
          <button onClick={onClose} className="cart-close">
            <X />
          </button>
        </div>

        <div className="cart-content">
          {cartItems.length === 0 ? (
            <div className="cart-empty">
              <p className="cart-empty-message">No items selected yet. Browse our silver collection and add items to your enquiry.</p>
              <Button onClick={onClose} className="btn-primary">
                Browse Products
              </Button>
            </div>
          ) : (
            <>
              <div className="cart-description">
                <p>Review your selected silver items below. Once ready, send the enquiry on WhatsApp to get exact pricing and availability.</p>
              </div>
              
              <div className="cart-items">
                {cartItems.map((item) => (
                  <div key={item.id} className="cart-item">
                    <img src={item.image} alt={item.name} className="cart-item-image" />
                    <div className="cart-item-details">
                      <h4 className="cart-item-name">{item.name}</h4>
                      <p className="cart-item-price">₹{item.price}</p>
                      {item.customization && (
                        <div className="cart-item-customization">
                          <span className="custom-detail">Weight: {item.customization.weight}g</span>
                          <span className="custom-detail">Purity: {item.customization.purity}%</span>
                        </div>
                      )}
                      <div className="cart-item-quantity">
                        <button
                          onClick={() => onUpdateQuantity(item.id, item.quantity - 1)}
                          className="quantity-btn"
                        >
                          <Minus className="icon-xs" />
                        </button>
                        <span className="quantity-value">{item.quantity}</span>
                        <button
                          onClick={() => onUpdateQuantity(item.id, item.quantity + 1)}
                          className="quantity-btn"
                        >
                          <Plus className="icon-xs" />
                        </button>
                      </div>
                    </div>
                    <button
                      onClick={() => onRemoveItem(item.id)}
                      className="cart-item-remove"
                    >
                      <Trash2 className="icon-sm" />
                    </button>
                  </div>
                ))}
              </div>

              <div className="cart-trust-note">
                <p>We provide authentic silver with verified purity. Pricing is shared transparently before confirmation.</p>
              </div>

              <div className="cart-footer">
                <Button onClick={handleWhatsAppOrder} className="btn-primary btn-whatsapp">
                  <Phone className="icon-sm" />
                  Send Enquiry for Selected Items on WhatsApp
                </Button>
              </div>
            </>
          )}
        </div>
      </div>
    </>
  );
};

export default Cart;