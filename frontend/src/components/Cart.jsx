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
    let message = "Hello! I would like to order the following items:\n\n";
    
    cartItems.forEach((item, index) => {
      message += `${index + 1}. ${item.name}\n`;
      message += `   Quantity: ${item.quantity}\n`;
      message += `   Price: ₹${item.price}\n\n`;
    });
    
    message += `Total: ₹${total.toLocaleString('en-IN')}\n\n`;
    message += "Please confirm availability and delivery details.";
    
    const whatsappUrl = `https://wa.me/${companyInfo.whatsapp}?text=${encodeURIComponent(message)}`;
    window.open(whatsappUrl, '_blank');
  };

  return (
    <>
      <div className="cart-overlay" onClick={onClose}></div>
      <div className="cart-drawer">
        <div className="cart-header">
          <h2 className="cart-title">Your Cart</h2>
          <button onClick={onClose} className="cart-close">
            <X />
          </button>
        </div>

        <div className="cart-content">
          {cartItems.length === 0 ? (
            <div className="cart-empty">
              <p>Your cart is empty</p>
              <Button onClick={onClose} className="btn-primary">
                Continue Shopping
              </Button>
            </div>
          ) : (
            <>
              <div className="cart-items">
                {cartItems.map((item) => (
                  <div key={item.id} className="cart-item">
                    <img src={item.image} alt={item.name} className="cart-item-image" />
                    <div className="cart-item-details">
                      <h4 className="cart-item-name">{item.name}</h4>
                      <p className="cart-item-price">₹{item.price}</p>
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

              <div className="cart-footer">
                <div className="cart-total">
                  <span className="cart-total-label">Total:</span>
                  <span className="cart-total-value">₹{total.toLocaleString('en-IN')}</span>
                </div>
                <Button onClick={handleWhatsAppOrder} className="btn-primary btn-whatsapp">
                  <Phone className="icon-sm" />
                  Order via WhatsApp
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