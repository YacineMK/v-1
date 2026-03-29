---
name: component-distribution
description: >
  Spatial distribution, layout patterns, and component mapping per section.
  shadcn/ui primitives ONLY. Images from FakeStore API, never placeholders.
  Always use when generating page_layouts in designer output.
---

# Component Distribution

## Component Source Decision Tree

⛔ **commercn REMOVED**. Everything uses shadcn primitives + FakeStore API.

```
Is it a product grid?                 → shadcn Card · fetch GET /products
Is it a product detail page?          → shadcn Card · Image · fetch GET /products/{id}
Is it categories/section?             → shadcn Button · fetch GET /products/categories
Is it reviews/testimonials?           → shadcn Card (if user-provided data, not generated)
Is it a checkout form?                → shadcn Form · Input · Select · Button
Is it any UI pattern?                 → shadcn primitives
All images?                           → product.image from API, never placehold.co
```

## NAVBAR (shadcn — every page)

```
Layout: [logo] ──────── [NavigationMenu] ──────── [Badge + cart Button]
        left             center                    right

Sticky behavior:
  - Default: bg-transparent
  - On scroll >80px: bg-background/95 backdrop-blur-md border-b border-border/50
  - Transition: background + border 200ms ease-out

Nav links: href="#section-id" + scrollIntoView({behavior:"smooth",block:"start"})

Cart Drawer (shadcn Drawer — right side):
  - Trigger: cart Button in navbar (shows cart-count Badge)
  - DrawerContent side="right" w-96 (desktop) / full (mobile)
  - DrawerHeader: "Your Cart" title
  - DrawerBody: 
    • Product list: map selected items → each item = image thumbnail (product.image from API)
      + product name + price (DZD format) + qty spinner (up/down buttons)
    • Separator
    • Subtotal row: "Subtotal: X,XXX DZD"
    • DrawerFooter: Button primary full-width "Proceed to Checkout"
  - Mobile: slides up from bottom, full-width
  - Source: shadcn Drawer · Button · Separator
  
Mobile:
  - Menu: HamburgerIcon → Sheet side="left" w-72 (NavigationMenu vertical)
  - Cart icon: always visible top-right (also triggers Drawer)
```

## PROMO BAR (commercn)

When requested, always above navbar OR pinned top:
- Default: promo-banner-02 (full-width branded with CTA)
- Sticky strip: promo-banner-01 (dismissible bar, countdown support)
- Minimal: promo-banner-03 (text-only strip)

## HERO BANNER (shadcn — home/landing page)

ANIMATION-FIRST CLEAN UI — NO image-dominant layout

```
Desktop layout:
┌──────────────────────────────────────────────────────┐
│  [Badge - minimal]                                    │
│  [H1 Headline - clamp display size]                   │
│  [Subtext - muted foreground]                         │
│  [Button primary] [Button ghost]                      │
│  [trust micro - small gray text]                      │
│  [optional: subtle gradient or accent shape animation]│
└──────────────────────────────────────────────────────┘
  Centered, full-width min-h-[90vh]

Tailwind: flex flex-col items-center justify-center min-h-[90vh] px-12 lg:px-16 gap-6 mx-auto max-w-3xl

Optional background: 
  - gradient subtle shift (bg-gradient-to-b from-background via-accent/5 to-background)
  - OR minimal accent shape (rounded square, blur-xl, absolute opacity-20 top positioning)
  - OR pure white/light neutral background (no image)

Badge:   inline-block · relative positioning · fade-in 0ms
h1:      font-heading clamp(2rem,8vw,4.5rem) font-bold · clip-reveal + scale animation · delay 200ms
subtext: text-muted-foreground clamp(1rem,2vw,1.25rem) · opacity+translateY · delay 400ms
CTAs:    flex gap-3 mt-8 (Button primary lg + Button ghost lg) · stagger 200ms each from delay 600ms
Trust:   flex items-center gap-2 mt-8 text-sm text-muted-foreground · opacity fade · delay 1000ms

Load animations (run on page load — NOT Intersection Observer):
  Badge:   animate-reveal-fade (0ms delay)
  H1:      animate-clip-reveal + scale(0.95→1) (800ms ease-out, delay 200ms)
  Subtext: animate-reveal-up (400ms ease-out, delay 400ms)
  CTAs:    animate-reveal-up (400ms ease-out, stagger 200ms from delay 600ms)
  Trust:   animate-reveal-fade (500ms ease-out, delay 1000ms)

Mobile:
  flex flex-col items-center justify-center min-h-screen px-4
  content centered, full-width
  stagger same as desktop
```

## CATEGORIES (commercn — multi-product only)

```
categories-01: grid layout  → use when showing 4+ categories as equal cards
categories-02: list layout  → use when categories have descriptions and need more space
categories-03: featured     → use when 1 category is hero + 2-3 smaller (editorial)
```

All three: scroll-reveal stagger 60ms per card on scroll enter.

## PRODUCT GRID (commercn product-cards)

```
product-card-01: standard  → image + name + price + CTA (most common)
product-card-02: alternate → horizontal card or larger image ratio
product-card-03: minimal   → price-forward, less visual noise

Grid: grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6
Scroll: stagger 60ms per card, max 8 then sync
```

## PRODUCT DETAIL PAGE (commercn + shadcn)

```
Stack order:
1. Breadcrumb (shadcn)
   Home › Products › [Category] › [Product Name]
   text-sm text-muted-foreground · active = text-foreground font-medium

2. product-detail-01 (commercn)
   Includes: image gallery + thumbnails + product info + variants + add-to-cart
   Extend with: Select (DZ wilaya if needed) · RadioGroup (variants)

3. review-01 (commercn)
   Reviews section below product info
```

## SECTIONS BY AIDA

### AWARENESS
- AnnouncementBar → promo-banner-01 (commercn) if requested
- HeroBanner → shadcn pattern (see above)
- TrustBar → shadcn: flex Separator-divided items (icon + label) · muted bg · py-6

### INTEREST
- FeatureHighlights → shadcn Card grid · 3-col · stagger reveal
- ProblemStatement → centered max-w-xl · shadcn Badge + Separator
- Categories → commercn categories-01/02/03

### DESIRE
- Testimonials/Reviews → commercn review-01 (always)
- PricingBlock → shadcn: brand-bg section · Badge + large price + CTA
- GuaranteeBlock → shadcn Card · shield icon · centered

### ACTION
- CheckoutForm → commercn checkout-01 base + shadcn Form extensions
- OrderSummary → shadcn Card sticky · AspectRatio thumbnail + Separator + total

### POST-ACTION
- ConfirmationMessage → shadcn Alert · CheckCircle 64px · WhatsApp CTA Button

## FOOTER (shadcn — every page)

```
Desktop: grid grid-cols-4 gap-8 pt-16 pb-8
  Col 1 Brand:      logo + tagline text-muted-foreground + social Button ghost-sm row
  Col 2 Links:      h5 + ul of anchor links (products, about, blog)
  Col 3 Support:    h5 + ul (help center, contact, returns, FAQ)
  Col 4 Newsletter: h5 + p text-sm + Input + Button primary "Subscribe"

Separator full-width mt-8

Bottom bar: flex justify-between text-xs text-muted-foreground
  Left:  © 2025 BrandName
  Right: payment badge icons (Visa, Mastercard, BaridiMob, CIB, Dahabiya)

Mobile: grid-cols-1 · each col wrapped in Accordion (closed by default)
```

## RESPONSIVE RULES

```
Mobile  <640px:  single column · hero image top · products 2-col · reviews scroll
Tablet 640–1024: 2-col hero · 2-col features · 3-col products
Desktop >1024px: full layouts · sticky order summary · commercn blocks at full width
```

## Output Format

```json
{
  "page_layouts": [
    {
      "page": "home",
      "sections": [
        {
          "name": "HeroBanner",
          "source": "shadcn",
          "install_command": null,
          "aida_stage": "awareness",
          "shadcn_components": ["Badge", "Button", "AspectRatio"],
          "layout_pattern": "image-left content-right",
          "grid_spec": "grid grid-cols-2 min-h-[90vh] overflow-hidden",
          "visual_treatment": "image fills left 50% absolute object-cover · 2px primary rule right edge · Badge -top-3 above h1 · content flex-col justify-center px-12",
          "scroll_animation": "image: clip-reveal 800ms on load · content: stagger 200ms each (badge→h1→sub→CTA)",
          "spacing": { "padding": "0", "gap": "0" },
          "images_required": [
            {
              "slot": "hero_image",
              "description": "lifestyle product photo matching brand identity",
              "aspect_ratio": "9:16",
              "style_keywords": ["editorial", "studio lighting", "minimalist"],
              "search_query": "product lifestyle minimal studio photography vertical",
              "filename": "hero-image.jpg"
            }
          ]
        },
        {
          "name": "Categories",
          "source": "commercn",
          "install_command": "npx shadcn@latest add \"https://commercn.com/r/categories-01.json\"",
          "aida_stage": "interest",
          "shadcn_components": [],
          "layout_pattern": "grid",
          "grid_spec": "grid grid-cols-2 md:grid-cols-4 gap-6",
          "visual_treatment": "category cards with cover image + overlay label · hover scale(1.03) + brightness(0.9)",
          "scroll_animation": "stagger 60ms per card · opacity+translateY 24px · 400ms ease-out · once:true",
          "spacing": { "padding": "py-24 px-12", "gap": "24px" },
          "images_required": [
            {
              "slot": "category_skincare_cover",
              "description": "skincare products flat lay clean background",
              "aspect_ratio": "4:3",
              "style_keywords": ["clean", "product photography", "white background"],
              "search_query": "skincare products flat lay white background minimal",
              "filename": "category-skincare.jpg"
            }
          ]
        }
      ]
    }
  ]
}
```

## IMAGE PLACEHOLDERS (all images use placehold.co)

Instead of sourcing images, use placeholder URLs for all images in the design manifest.

**Placeholder dimensions by use case:**
- Product card/grid (1:1): `https://placehold.co/300x300`
- Product detail main (4:3): `https://placehold.co/400x300`
- Product thumbnail (1:1): `https://placehold.co/100x100`
- Category cover (16:9): `https://placehold.co/400x225`
- Testimonial avatar (1:1): `https://placehold.co/80x80`
- Promo banner (16:9): `https://placehold.co/1920x1080`

Developer uses these URLs directly in img src attributes — no image downloading pipeline.