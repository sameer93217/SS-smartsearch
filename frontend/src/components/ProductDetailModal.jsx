import React, { useState, useEffect } from 'react';
import { X, MessageCircle, Minus, Plus, ShoppingCart } from 'lucide-react';
import { Button } from './ui/button';
import { companyInfo } from '../mock';

const ProductDetailModal = ({ product, isOpen, onClose, onAddToCart }) => {
  const [selectedWeight, setSelectedWeight] = useState(0);
  const [selectedPurity, setSelectedPurity] = useState(92);
  const [quantity, setQuantity] = useState(1);
  const [isValid, setIsValid] = useState(false);

  const minWeight = product?.min_weight_grams || 8;
  const maxWeight = product?.max_weight_grams || 250;
  const minPurity = product?.min_purity || 60;
  const maxPurity = product?.max_purity || 99;

  useEffect(() => {
    if (product) {
      const defaultWeight = Math.floor((minWeight + maxWeight) / 2);
      setSelectedWeight(defaultWeight);
      setSelectedPurity(product?.default_purity || 92);
      setQuantity(1);
    }
  }, [product, minWeight, maxWeight]);

  useEffect(() => {
    const weightValid = selectedWeight >= minWeight && selectedWeight <= maxWeight;
    const purityValid = selectedPurity >= minPurity && selectedPurity <= maxPurity;
    setIsValid(weightValid && purityValid);
  }, [selectedWeight, selectedPurity, minWeight, maxWeight, minPurity, maxPurity]);

  if (!isOpen || !product) return null;

  const handleWeightChange = (e) => {
    const value = parseInt(e.target.value);
    if (value >= minWeight && value <= maxWeight) {
      setSelectedWeight(value);
    }
  };

  const handleWeightIncrement = () => {
    if (selectedWeight < maxWeight) {
      setSelectedWeight(selectedWeight + 1);
    }
  };

  const handleWeightDecrement = () => {
    if (selectedWeight > minWeight) {
      setSelectedWeight(selectedWeight - 1);
    }
  };

  const handlePurityChange = (e) => {
    const value = parseInt(e.target.value);
    if (value >= minPurity && value <= maxPurity) {
      setSelectedPurity(value);
    }
  };

  const handleQuantityIncrement = () => {
    setQuantity(quantity + 1);
  };

  const handleQuantityDecrement = () => {
    if (quantity > 1) {
      setQuantity(quantity - 1);
    }
  };

  const getDiscountMessage = () => {
    if (quantity >= 10) {
      return '🎉 Amazing! 20% discount on 10+ pieces';
    } else if (quantity >= 5) {
      return '🎁 Great! 15% discount on 5+ pieces';
    } else if (quantity >= 3) {
      return '✨ Nice! 10% discount on 3+ pieces';
    } else if (quantity >= 2) {
      return '💫 Good! 5% discount on 2+ pieces';
    }
    return null;
  };

  const handleWhatsAppEnquiry = () => {
    const discountMsg = getDiscountMessage();
    const message = `Hello! I am interested in ${product.name}

Quantity: ${quantity} piece${quantity > 1 ? 's' : ''}
Weight per piece: ${selectedWeight} grams
Silver Purity: ${selectedPurity}%
${discountMsg ? `\n${discountMsg}` : ''}

Please share details about availability, pricing and total cost.`;

    const whatsappUrl = `https://wa.me/${companyInfo.whatsapp}?text=${encodeURIComponent(message)}`;
    window.open(whatsappUrl, '_blank');
  };

  const handleAddToCartClick = () => {
    if (onAddToCart && isValid) {
      const customProduct = {
        ...product,
        customization: {
          weight: selectedWeight,
          purity: selectedPurity,
          quantity: quantity
        }
      };
      onAddToCart(customProduct);
      onClose();
    }
  };

  const purityOptions = [];
  for (let i = minPurity; i <= maxPurity; i++) {
    purityOptions.push(i);
  }

  const discountMessage = getDiscountMessage();

  return (
    <>
      <div className="product-detail-overlay" onClick={onClose}></div>
      <div className="product-detail-modal">
        <button onClick={onClose} className="product-detail-close">
          <X />
        </button>

        <div className="product-detail-content">
          {/* Product Image */}
          <div className="product-detail-image-section">
            <img
              src={product.image}
              alt={product.name}
              className="product-detail-image"
            />
            {product.featured && (
              <span className="product-detail-badge">FEATURED</span>
            )}
            {/* Display Price */}
            <div className="product-detail-price-display">
              <span className="price-label">Base Price</span>
              <span className="price-value">₹{product.price}</span>
            </div>
          </div>

          {/* Product Info & Customization */}
          <div className="product-detail-info-section">
            <h2 className="product-detail-title">{product.name}</h2>
            <p className="product-detail-description">{product.description}</p>
            <p className="product-detail-category">{product.category}</p>

            {/* Customization Section */}
            <div className="customization-section">
              <h3 className="customization-title">Customize Your Order</h3>

              {/* Quantity Selection */}
              <div className="customization-group">
                <label className="customization-label">
                  Select Quantity (Pieces)
                  <span className="customization-highlight">Buy More, Save More!</span>
                </label>

                <div className="quantity-selector-large">
                  <button
                    onClick={handleQuantityDecrement}
                    className="quantity-btn-large"
                    disabled={quantity <= 1}
                  >
                    <Minus />
                  </button>

                  <div className="quantity-display-large">
                    <span className="quantity-value-large">{quantity}</span>
                    <span className="quantity-unit-large">piece{quantity > 1 ? 's' : ''}</span>
                  </div>

                  <button
                    onClick={handleQuantityIncrement}
                    className="quantity-btn-large"
                  >
                    <Plus />
                  </button>
                </div>

                {/* Discount Incentive Message */}
                {discountMessage && (
                  <div className="discount-message">
                    {discountMessage}
                  </div>
                )}

                {/* Bulk Purchase Benefits */}
                <div className="bulk-benefits">
                  <p className="bulk-title">🎁 Bulk Purchase Discounts:</p>
                  <ul className="bulk-list">
                    <li>2+ pieces = 5% off</li>
                    <li>3+ pieces = 10% off</li>
                    <li>5+ pieces = 15% off</li>
                    <li>10+ pieces = 20% off</li>
                  </ul>
                </div>
              </div>

              {/* Weight Selection */}
              <div className="customization-group">
                <label className="customization-label">
                  Select Weight (Grams)
                  <span className="customization-range">
                    {minWeight}g - {maxWeight}g
                  </span>
                </label>

                <div className="weight-selector">
                  <button
                    onClick={handleWeightDecrement}
                    className="weight-btn"
                    disabled={selectedWeight <= minWeight}
                  >
                    <Minus className="icon-xs" />
                  </button>

                  <div className="weight-display">
                    <span className="weight-value">{selectedWeight}</span>
                    <span className="weight-unit">grams</span>
                  </div>

                  <button
                    onClick={handleWeightIncrement}
                    className="weight-btn"
                    disabled={selectedWeight >= maxWeight}
                  >
                    <Plus className="icon-xs" />
                  </button>
                </div>

                <input
                  type="range"
                  min={minWeight}
                  max={maxWeight}
                  value={selectedWeight}
                  onChange={handleWeightChange}
                  className="weight-slider"
                />
                <div className="slider-labels">
                  <span>{minWeight}g</span>
                  <span>{maxWeight}g</span>
                </div>
              </div>

              {/* Purity Selection */}
              <div className="customization-group">
                <label className="customization-label">
                  Select Silver Purity
                  <span className="customization-range">
                    {minPurity}% - {maxPurity}%
                  </span>
                </label>

                <div className="purity-selector">
                  <select
                    value={selectedPurity}
                    onChange={handlePurityChange}
                    className="purity-select"
                  >
                    {purityOptions.map(purity => (
                      <option key={purity} value={purity}>
                        {purity}% Silver
                      </option>
                    ))}
                  </select>
                </div>

                <input
                  type="range"
                  min={minPurity}
                  max={maxPurity}
                  value={selectedPurity}
                  onChange={handlePurityChange}
                  className="purity-slider"
                />
                <div className="slider-labels">
                  <span>{minPurity}%</span>
                  <span>{maxPurity}%</span>
                </div>
              </div>
            </div>

            {/* Selection Summary */}
            <div className="selection-summary">
              <h4 className="summary-title">Your Selection Summary</h4>
              <div className="summary-details">
                <div className="summary-item">
                  <span className="summary-label">Product:</span>
                  <span className="summary-value">{product.name}</span>
                </div>
                <div className="summary-item">
                  <span className="summary-label">Quantity:</span>
                  <span className="summary-value">{quantity} piece{quantity > 1 ? 's' : ''}</span>
                </div>
                <div className="summary-item">
                  <span className="summary-label">Weight per piece:</span>
                  <span className="summary-value">{selectedWeight} grams</span>
                </div>
                <div className="summary-item">
                  <span className="summary-label">Purity:</span>
                  <span className="summary-value">{selectedPurity}% Silver</span>
                </div>
                <div className="summary-item summary-total">
                  <span className="summary-label">Total Weight:</span>
                  <span className="summary-value-highlight">{selectedWeight * quantity} grams</span>
                </div>
              </div>
            </div>

            {/* Action Buttons */}
            <div className="action-buttons">
              <Button
                onClick={handleAddToCartClick}
                disabled={!isValid}
                className="btn-primary btn-add-to-cart-modal"
              >
                <ShoppingCart className="icon-sm" />
                Add {quantity} to Cart
              </Button>

              <Button
                onClick={handleWhatsAppEnquiry}
                disabled={!isValid}
                className="btn-primary btn-whatsapp-enquiry"
              >
                <MessageCircle className="icon-sm" />
                Enquire on WhatsApp
              </Button>
            </div>

            {!isValid && (
              <p className="validation-message">
                Please select valid weight and purity to proceed
              </p>
            )}
          </div>
        </div>
      </div>
    </>
  );
};

export default ProductDetailModal;
