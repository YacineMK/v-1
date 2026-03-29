---
name: ecommerce-website-generator
description: >
  Generates clean, modern e-commerce website blueprints (single or multi-product) 
  with beautiful hero sections, product-first layout, clear categories, optional feedback/testimonials, 
  and responsive design for desktop, tablet, and mobile.
  Input: validated project_spec (brand fields resolved).
  Output: CreateWebsiteOutput JSON only.
---

# Modern Clean E-Commerce Website Blueprint

## Architecture Philosophy
- Clean & product-first: expose products immediately with minimal text.
- Responsive layouts: desktop, tablet, mobile.
- Hero section: visually striking, minimal headline, clear CTA.
- Category-first browsing: products grouped by category, grid layout.
- Optional sections: testimonials, social proof, press mentions (used sparingly).
- Minimal navigation: Home, Products (if multi), About (optional), Cart, Success/Fail.
- UX-focused: users can browse and buy without reading long text.
- Single & multi-product ready.

## Page Architecture by Type

**Single Product (3 pages)**  
- `/` → Hero + Product showcase + Features + CTA → Checkout  
- `/success` → Minimal confirmation  
- `/fail` → Retry + Support  

**Multi-Product (4–5 pages)**  
- `/` → Hero + FeaturedProducts + Categories + CTA → Products  
- `/products` → Product catalog grid by category  
- `/products/:id` → Product detail + checkout  
- `/success` → Minimal confirmation  
- `/fail` → Retry + Support  

**Service (3–4 pages)**  
- `/` → Hero + Solution + Lead form + optional testimonials  
- `/about` → Brand story / credentials (optional)  
- `/success` → Form confirmation  
- `/fail` → Retry + Support  

## Component Library

### Universal
- Navbar, Footer  
- HeroBanner: full-width image/video, headline ≤6 words, CTA  
- FeaturedProducts / ProductGrid: 2–4 column grid, category filters  
- ProductCard: image, name, price, CTA  
- CheckoutForm / LeadForm: essential fields  
- Optional: Testimonials, Social Proof, Press logos  

### Single Product
- Hero → Product preview → Features → CTA → Checkout → Footer  

### Multi-Product
- Hero → FeaturedProducts → Categories → Grid → CTA → Optional Testimonials → Footer  

### Product Detail
- ProductImages → ProductInfo → CheckoutForm → OrderSummary → OptionalFeedback → SecurePaymentBadge  

### Success / Fail
- Success: order confirmation  
- Fail: retry + support  

## Layout & Additional Sections
- Hero: full-width visual, minimal headline, CTA  
- Categories: clickable cards with product previews  
- Featured Products: grid layout, CTA → detail/add to cart  
- Optional feedback/testimonials: 3–5 items, first name + city  
- Optional press/trust: 3–4 logos  
- Minimal FAQ if necessary  

## Navigation Flows
- Single Product / Service: `/` → checkout → success/fail → retry → `/`  
- Multi-Product: `/` → products → product_detail → success/fail → retry → `/products/:id`  

## Component Schema
```json
{
  "render_order": integer,
  "name": "ComponentName",
  "headline": "≤6 words",
  "subtext": "≤1 line | null",
  "cta_text": "verb+≤4 words | null",
  "action_type": "click | submit_success | submit_fail | scroll | external_redirect | null",
  "redirect_page": "page_name | external_url | null",
  "other_content": {
    "image_description": "exact visual description",
    "badge_texts": ["..."],
    "form_fields": ["Full Name", "Email", "Phone"],
    "list_items": ["benefit1","benefit2"],
    "faq_items": [{ "q":"...", "a":"..." }],
    "product_count": null
  }
}