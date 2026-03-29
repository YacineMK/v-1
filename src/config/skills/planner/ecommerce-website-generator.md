---
name: ecommerce-website-generator
description: >
  Generates complete, animated e-commerce website blueprints (single or multi-product).
  Produces rich landing pages with 8–11 sections including Nouveautés carousel,
  TrustBar, NewsletterSignup, and scroll animations on every component.
  All product data from live FakeStore API — no mock data, no placehold.co.
  Input: validated project_spec. Output: CreateWebsiteOutput JSON only.
---

# Modern E-Commerce Website Blueprint Generator

## Architecture Philosophy

- **Product-first**: expose products immediately, minimal prose.
- **Rich landing page**: 8–11 sections — not just 3. Every section earns its place.
- **Scroll animations everywhere**: every section reveals on scroll using useScrollReveal().
- **Nouveautés section**: always included on landing — horizontal carousel of newest products.
- **Trust signals**: TrustBar + SecurePaymentBadge on every checkout flow.
- **Newsletter capture**: always on landing page before footer.
- **Live API data only**: FakeStore API for all products, categories, images.
- **Responsive**: mobile-first, desktop-enhanced. Every grid adapts.
- **shadcn/ui only**: no commercn, no third-party registries.

---

## Page Architecture by Type

### Single Product (3 pages)
```
/             → Navbar + Hero + AnnouncementBar + ProductShowcase + TrustBar + [Testimonials] + NewsletterSignup + Footer
/success      → ConfirmationMessage + NextStepsBlock + PassiveUpsell
/fail         → FriendlyErrorMessage + RetryButton + SupportCTA
```

### Multi-Product (5 pages)
```
/             → Navbar + Hero + AnnouncementBar + FeaturedProducts + CategoriesSection + Nouveautés + TrustBar + [Testimonials] + NewsletterSignup + [FAQ] + Footer
/products     → CategoryFilter + ProductGrid + Pagination + CheckoutForm + OrderSummary + SecurePaymentBadge
/products/:id → Breadcrumb + ProductImages + ProductInfo + RelatedProducts + CheckoutForm + OrderSummary + SecurePaymentBadge
/success      → ConfirmationMessage + NextStepsBlock + PassiveUpsell
/fail         → FriendlyErrorMessage + RetryButton + SupportCTA
```

### Service (3 pages)
```
/             → Navbar + Hero + AnnouncementBar + SolutionBlock + TrustBar + LeadForm + [Testimonials] + NewsletterSignup + Footer
/success      → ConfirmationMessage + NextStepsBlock
/fail         → FriendlyErrorMessage + RetryButton + SupportCTA
```

---

## Landing Page Sections — Full Spec

### 1. Navbar
- shadcn: `navigation-menu sheet badge button`
- Logo LEFT · NavigationMenu CENTER · Cart Badge+Sheet RIGHT
- Transparent on top → `bg-background/95 backdrop-blur-md border-b` on scroll >80px
- Mobile: hamburger Sheet left · cart icon always visible
- scroll_animation: `fade-in 200ms on mount`

### 2. HeroBanner
- shadcn: `badge button`
- Layout: `grid-cols-2 min-h-[90vh]` · text LEFT · product image RIGHT
- Animation: `clip-path inset(0 100% 0 0)→inset(0 0%) 800ms ease-out` on image
- Stagger: badge → h1 → subtext → CTA buttons · 200ms each
- Headline ≤6 words · subtext ≤1 line
- Primary CTA (solid) + Secondary CTA (ghost/outline)
- data_source: `GET /products` (featured product for hero image)

### 3. AnnouncementBar ← NEW
- Build from `div + Badge` (no install)
- Thin full-width bar (below navbar or above hero)
- Rotating promotional text: free shipping · new arrivals · promo code
- scroll_animation: `fade-in 300ms on mount`
- Content: brand-specific copy only

### 4. FeaturedProducts
- shadcn: `card button badge skeleton`
- Grid: `grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6`
- scroll_animation: `opacity+translateY 24px→0 · 400ms ease-out · stagger 60ms · once:true`
- data_source: `GET /products` limit 8, sorted by rating.rate desc
- hook: `useProducts()`
- Each card: product.image · product.title (2 lines max) · price DZD · CTA button

### 5. CategoriesSection
- shadcn: `badge card`
- Layout: `flex flex-wrap justify-center gap-4`
- scroll_animation: `opacity+translateY 24px→0 · 400ms ease-out · stagger 80ms · once:true`
- data_source: `GET /products/categories`
- hook: `useCategories()`
- Each category = clickable card/badge → `/products?category={name}`

### 6. Nouveautés ← REQUIRED NEW SECTION
- shadcn: `carousel card button badge skeleton`
- Layout: horizontal Carousel · peek next card · arrow + dot navigation
- scroll_animation: `opacity+translateY 24px→0 · 500ms ease-out · once:true` (section reveal)
                    `carousel auto-scroll 3s · pause-on-hover`
- Headline: "Nouveautés" (FR) / "New Arrivals" (EN) / "وصل حديثاً" (AR)
- data_source: `GET /products` limit 10, sorted by id desc
- hook: `useNewArrivals()`
- image_field: `product.image`
- Each card: "NEW" badge · product.image · product.title · price DZD · CTA → `/products/{id}`
- Mobile: single card · swipe gesture support via embla-carousel

### 7. TrustBar ← NEW
- Build from `div + Separator + lucide-react icons` (no install)
- 4 trust signals inline: Free Shipping · Secure Payment · Easy Returns · 24/7 Support
- Icons from lucide-react: `Truck · ShieldCheck · RotateCcw · Headphones`
- scroll_animation: `opacity+translateY 24px→0 · 400ms ease-out · once:true`
- Layout: `flex justify-around items-center py-8 border-y`
- Mobile: `grid-cols-2 gap-6`

### 8. Testimonials (conditional)
- Include ONLY if: vibe in [luxury, modern, playful] AND goal = sell_product
- shadcn: `card avatar separator`
- Grid: `grid-cols-1 md:grid-cols-3 gap-8`
- scroll_animation: `opacity+translateY 24px→0 · 400ms ease-out · stagger 100ms · once:true`
- ⛔ NO hardcoded testimonial arrays — use user-provided content only
- If no user testimonials → OMIT completely

### 9. NewsletterSignup ← NEW
- shadcn: `input button badge`
- Layout: `full-width bg-primary/5 · py-20 · max-w-2xl mx-auto text-center`
- scroll_animation: `opacity+scale 0.95→1 · 500ms ease-out · once:true`
- Fields: email only
- action_type: `submit_success` → inline success state (no page redirect)
- Copy: brand-specific incentive (discount code, early access, exclusive drops)

### 10. FAQ (conditional)
- Include ONLY if: vibe in [corporate, modern] AND goal = generate_leads
- shadcn: `accordion`
- scroll_animation: `opacity+translateY 24px→0 · 400ms ease-out · once:true`
- ⛔ NO hardcoded FAQ arrays — user-provided only
- If no user FAQ → OMIT completely

### 11. Footer
- shadcn: `separator input button accordion`
- Layout: `grid-cols-4 desktop · Accordion mobile`
- Columns: Brand · Shop · Help · Newsletter
- Payment badges row at bottom

---

## Nouveautés — Implementation Notes for Coder

```tsx
// Hook: useNewArrivals()
// Fetches GET /products, sorts by id desc, returns first 10
// Uses TanStack Query with staleTime: 5 * 60 * 1000

// Carousel config (embla-carousel-react)
// opts: { loop: true, align: 'start', slidesToScroll: 1 }
// Auto-scroll: autoplay plugin 3000ms, pause on hover
// Each slide: w-[280px] md:w-[320px] flex-shrink-0

// Badge on each card:
<Badge className="absolute top-2 left-2 bg-primary text-primary-foreground">
  NEW
</Badge>
```

---

## Scroll Animation Patterns

Every component MUST declare one of these:

| Pattern | Use case |
|---|---|
| `opacity+translateY 24px→0 · {n}ms ease-out · stagger {x}ms · once:true` | Cards, grids, lists |
| `opacity+scale 0.95→1 · {n}ms ease-out · once:true` | CTA blocks, modals |
| `clip-path inset(0 100% 0 0)→inset(0 0%) · {n}ms ease-out` | Hero image reveal |
| `stagger {x}ms — child1 → child2 → child3 · once:true` | Hero text sequence |
| `carousel auto-scroll 3s · pause-on-hover` | Nouveautés carousel |
| `fade-in {n}ms · once:true` | Bars, badges, simple reveals |

Implementation: `useScrollReveal()` hook wrapping `IntersectionObserver`.
Always includes `prefers-reduced-motion` guard.

---

## Data Sources Reference

| Component | Endpoint | Hook | image_field |
|---|---|---|---|
| HeroBanner | GET /products | useProducts() | product.image |
| FeaturedProducts | GET /products | useProducts() | product.image |
| CategoriesSection | GET /products/categories | useCategories() | null |
| Nouveautés | GET /products | useNewArrivals() | product.image |
| ProductGrid | GET /products | useProducts(filters) | product.image |
| ProductImages | GET /products/{id} | useProduct(id) | product.image |
| ProductInfo | GET /products/{id} | useProduct(id) | null |
| RelatedProducts | GET /products/category/{cat} | useProductsByCategory(cat) | product.image |
| PassiveUpsell | GET /products | useProducts() | product.image |

---

## Currency & Formatting

- Currency: DZD only — never $ or €
- Format: `"1,500 DZD"` — always comma-separated thousands
- Prices come from `product.price` via API — multiply by exchange rate if needed
- All price rendering uses `formatDZD(amount)` utility from `src/lib/utils.ts`

---

## Component Schema

```json
{
  "render_order": 1,
  "name": "ComponentName",
  "headline": "≤6 words | null",
  "subtext": "≤1 line | null",
  "cta_text": "verb ≤4 words | null",
  "action_type": "click | submit_success | submit_fail | scroll | null",
  "redirect_page": "page_name | /path | null",
  "scroll_animation": "opacity+translateY 24px→0 · 400ms ease-out · once:true",
  "install_command": "npx shadcn@latest add badge button | null",
  "shadcn_components": ["Badge", "Button"],
  "data_source": {
    "endpoint": "GET /products",
    "hook": "useProducts()",
    "image_field": "product.image",
    "params": { "limit": 8, "sort": "rating", "category": null }
  },
  "images_required": [],
  "other_content": {
    "form_fields": null,
    "badge_texts": ["NEW"],
    "trust_signals": null,
    "layout_note": "grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6"
  }
}
```

---

## Navigation Flows

```
Single/Service:  / → checkout → /success | /fail → retry → /
Multi-product:   / → /products → /products/:id → /success | /fail → retry → /products/:id
Nouveautés:      card click → /products/{id}
Category badge:  click → /products?category={name}
Newsletter:      submit → inline success (no redirect)
```

---

## Quality Checklist

- [ ] Landing has 8–11 sections in correct render_order
- [ ] Nouveautés carousel present with data_source + scroll_animation
- [ ] TrustBar present on landing
- [ ] NewsletterSignup present on landing before Footer
- [ ] AnnouncementBar present on landing
- [ ] RelatedProducts present on product_detail
- [ ] Every component has scroll_animation declared
- [ ] Every data component has data_source with endpoint + hook
- [ ] All images from product.image — zero placehold.co
- [ ] All prices in DZD format
- [ ] All installs use npx shadcn@latest add (no commercn)
- [ ] images_required = [] on every component
- [ ] Testimonials/FAQ only if conditions met + user provided content
- [ ] prefers-reduced-motion respected in all animations