import React from 'react';
import { ShoppingCart } from 'lucide-react';
import { Button } from './ui/button';

const ProductCard = ({ product, onAddToCart }) => {
  return (
    <div className="product-card">
      <div className="product-image-wrapper">
        <img
          src={product.image}
          alt={product.name}
          className="product-card-image"
        />
        {product.featured && (
          <span className="product-badge">Featured</span>
        )}
      </div>
      <div className="product-card-content">
        <h3 className="product-card-title">{product.name}</h3>
        <p className="product-card-description">{product.description}</p>
        <div className="product-card-meta">
          <span className="product-weight">{product.weight}</span>
        </div>
        <div className="product-card-footer">
          <span className="product-price">₹{product.price}</span>
          <Button
            onClick={() => onAddToCart(product)}
            className="btn-add-cart"
            size="sm"
          >
            <ShoppingCart className="icon-sm" />
            Add to Cart
          </Button>
        </div>
      </div>
    </div>
  );
};

export default ProductCard;