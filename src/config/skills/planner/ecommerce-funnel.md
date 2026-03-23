---
name: ecommerce-funnel
description: >
  Use this skill whenever a user wants to build, plan, improve, or understand an e-commerce or
  sales funnel. Trigger for ANY of these: "funnel", "vente en ligne", "e-commerce", "how to sell
  online", "dropshipping", "boutique en ligne", "single product funnel", "multi product funnel",
  "service funnel", "AIDA funnel", "landing page", "checkout flow", "conversion funnel",
  or any request about selling online or increasing conversions. Always use this skill — even
  without the word "funnel" — when the user is clearly describing an online selling challenge.
---

# E-Commerce Funnel Skill

This skill provides **market-agnostic funnel intelligence**, the **AIDA funnel framework**,
and **page architecture guidance** to help the Planner agent define the right components,
pages, and structure for any funnel. It fully understands the `OrchestratorOutput` schema
and produces a valid `CreateProjectOutput`.

---

## Funnel Fundamentals (Read This First)

| Principle | Rule |
|---|---|
| **Primary device** | Mobile-first — design for 390px width, scale up |
| **Trust** | Always build trust before asking for action |
| **Language** | French first → English second → Arabic third |
| **Page count** | 3 to 5 pages max — no more |
| **Conversion path** | Ad → Home → Product(s) → Product Detail → Checkout → Success/Fail |
| **Top categories** | Tech, fashion, beauty, food, education, services |

---

## Step 1 — Identify the Funnel Type

Map the user's request to one of the three `TypeEnum` values:

| `type` | When to use | Examples |
|---|---|---|
| `single_product` | One hero product, no catalog needed | Gadget, supplement, clothing item |
| `multi_product` | Catalog or brand store with multiple products | Fashion brand, tech store, beauty line |
| `service` | Selling expertise or digital work | Freelancer, coach, consultant, agency |

Also identify:
- `industry` → `fitness` / `beauty` / `tech` / `fashion` / `food` / `education` / `other`
- `goal` → `sell_product` / `generate_leads` / `book_calls` / `subscribe`

---

## Step 2 — AIDA Framework (Applied to All Funnel Types)

Every funnel must be structured around the **AIDA model**. Each stage maps to specific
pages and components the Planner must build.

```
Awareness  →  Interest  →  Desire  →  Action
```

---

### A — AWARENESS
**Goal**: Make the user stop and notice the brand/product.
**Where it happens**: Hero section of the `home` page.

**Components:**
- `HeroBanner` — Bold headline targeting a pain point or desire. Product image or video above the fold. Mobile-first.
- `AnnouncementBar` — Top of page: promotional offer, free shipping flag, or limited stock alert
- `BrandBadge` — Brand name + tagline visible immediately

**Copy direction**: Address the audience's exact frustration or desire in the first 3 words.
Example: "Tired of...?" / "Enfin une solution pour..." / "هل تبحث عن...؟"

---

### B — INTEREST
**Goal**: Make the user curious and want to learn more.
**Where it happens**: Sections below the hero on `home` page.

**Components:**
- `ProblemStatement` — Describe the problem the audience faces (relatable, emotional)
- `SolutionIntro` — Introduce the product/service as the answer
- `FeatureHighlights` — 3–5 key features or benefits (icon + short text, scannable on mobile)
- `TrustBar` — Badges: "100% Guaranteed", "Secure Payment", "Customer Support Available"

---

### C — DESIRE
**Goal**: Make the user emotionally want the product and feel they'd be missing out without it.
**Where it happens**: Lower sections of `home`, and `product/:id` page.

**Components:**
- `SocialProof` — Short, authentic testimonials with first name and city. Order counter: "Over X orders delivered" / "Plus de X commandes livrées"
- `PricingBlock` — Show price with old price strikethrough. Scarcity: "Only X left" / "Offre valable jusqu'à..."
- `GuaranteeBlock` — Satisfaction guarantee, return policy. "7-day money-back guarantee"
- `UrgencyTimer` — Countdown timer for limited offer (use only if real)

---

### D — ACTION
**Goal**: Get the user to complete the purchase or desired goal.
**Where it happens**: Inline on `home` (Pattern A), or on `product/:id` (Pattern B).

**Components:**
- `CheckoutForm` — Direct checkout. Fields: Full Name, Email, Phone, Address. Payment section below.
- `OrderSummary` — Product thumbnail, qty, price, total — shown alongside form
- `SecurePaymentBadge` — "100% Secure & Encrypted" / "Paiement 100% sécurisé"
- Submit button: "Place Order" / "Confirmer la commande" / "تأكيد الطلب"

---

## Step 3 — PAGE ROUTING PATTERNS

**This is the core routing decision. Choose ONE pattern based on funnel type.**

---

### PATTERN A — Single Page Funnel
**Use when**: `type = single_product` AND the product needs no catalog, no browsing.
The entire AIDA journey + checkout lives on ONE page (`home`). No product listing needed.

```
/          → home              (full AIDA: hero + features + social proof + checkout form)
/success   → checkout_success
/fail      → checkout_fail
```

**Total: 3 pages**

Choose Pattern A when:
- Single hero product with one clear offer
- No variants or categories to browse
- Goal is fast conversion — user lands and buys in one scroll

---

### PATTERN B — Home → Products → Product Detail
**Use when**: `type = multi_product` OR the product benefits from browsing/discovery.

```
/              → home           (Awareness + Interest: hero, features, social proof, FeaturedProducts → /products)
/products      → products       (full product catalog grid)
/products/:id  → product_detail (single product page: images, description, variants, checkout form)
/success       → checkout_success
/fail          → checkout_fail
```

**Total: 5 pages** (home + products + product_detail + success + fail)

`home` contains a `FeaturedProducts` section that previews 3–6 products with a "View All" CTA
redirecting to `/products`. Each product card on `/products` links to its `/products/:id`.

Choose Pattern B when:
- Multiple products or categories exist
- User needs to browse and compare before deciding
- Brand store experience is expected

---

### PATTERN C — Service Funnel
**Use when**: `type = service`

```
/        → home          (full AIDA: hero, problem, solution, results, lead form)
/success → checkout_success   (form confirmed + next steps)
/fail    → checkout_fail      (form failed + support fallback)
/about   → about              (optional 4th page — portfolio, credentials, case studies)
```

**Total: 3–4 pages**

Add `about` only if the service is high-ticket or trust-dependent (consulting, agency, coaching).

---

### OPTIONAL 5th PAGE — Add only if genuinely needed

| Extra page | Add when | Route |
|---|---|---|
| `faq` | Product has many objections, high abandonment expected | `/faq` |
| `about` | Brand credibility gap for a multi_product store | `/about` |

Never add both. Never exceed 5 pages total.

---

## Step 4 — Page & Component Definitions

### `home` — all patterns (`/`)

**Role**: First impression and AIDA entry point. Content varies by pattern.

Render order:
1. `Navbar` — logo left, cart icon (product funnel), hamburger on mobile
2. `AnnouncementBar` — offer, shipping, or scarcity signal
3. `HeroBanner` — headline + subtext + primary CTA
4. `TrustBar` — 3–4 trust badges
5. `ProblemStatement` — emotional pain point
6. `SolutionIntro` — product/service as the answer
7. `FeatureHighlights` — 3–5 icon + text benefit rows
8. `FeaturedProducts` *(Pattern B only)* — preview grid → "View All" → `/products`
9. `SocialProof` — testimonials + order count
10. `GuaranteeBlock` — guarantee + return policy
11. `CheckoutForm` *(Pattern A only)* — full inline checkout
12. `LeadForm` *(Pattern C only)* — lead capture or booking form
13. `Footer`

---

### `products` — Pattern B only (`/products`)

**Role**: Full product catalog. Desire stage.

Render order:
1. `Navbar`
2. `CategoryFilter` — filter tabs or dropdown by category
3. `ProductGrid` — cards with image, name, price, "View" button → `/products/:id`
4. `Footer`

---

### `product_detail` — Pattern B only (`/products/:id`)

**Role**: Single product deep-dive + conversion. Desire → Action.

Render order:
1. `Navbar`
2. `ProductImages` — gallery with zoom, mobile swipe
3. `ProductInfo` — name, price (old + new), short description, variant/size selector, qty selector
4. `AddToCartButton` — large, high-contrast, min 48px tap target
5. `PricingBlock` — scarcity signal ("Only X left")
6. `CheckoutForm` — inline direct checkout (Name, Email, Phone, Address, Payment)
7. `OrderSummary` — product thumbnail, qty, total
8. `SecurePaymentBadge`
9. `SocialProof` — product-specific reviews
10. `GuaranteeBlock`
11. `Footer`

---

### `checkout_success` (`/success`)

**Role**: Post-purchase reassurance. Action result.

Render order:
1. `Navbar`
2. `ConfirmationMessage` — warm tone, order number, estimated delivery
3. `NextStepsBlock` — what happens now: processing → shipped → delivered
4. `PassiveUpsell` *(product funnels only)* — "Customers also bought..." — no second form
5. `Footer`

---

### `checkout_fail` (`/fail`)

**Role**: Recovery. Never blame the user. Action recovery.

Render order:
1. `Navbar`
2. `FriendlyErrorMessage` — "Something went wrong, please try again"
3. `RetryButton` — large CTA: "Try Again" / "Réessayer" → back to checkout
4. `SupportCTA` — "Need help? Contact us" → support channel link
5. `Footer`

---

### `about` (`/about` — optional)

**Role**: Brand credibility deepening. Interest + Desire.

Render order:
1. `Navbar`
2. `BrandStory` — founder story or brand origin
3. `FounderPhoto` — humanizes the brand
4. `Testimonials` — extended social proof with photos if possible
5. `CredentialsBadges` — certifications, press mentions, partner logos
6. `Footer`

---

### `faq` (`/faq` — optional)

**Role**: Objection handling before checkout. Desire stage.

Render order:
1. `Navbar`
2. `FAQHero` — "Have questions? We have answers"
3. `FAQAccordion` — 6–10 questions covering: shipping, returns, payment, product details
4. `CTABanner` — "Still not sure? Try it risk-free" → back to checkout
5. `Footer`

---

## Step 5 — Global Components (Every Page)

| Component | Rule |
|---|---|
| `Navbar` | Logo left, cart icon for product funnels, hamburger on mobile. Always render_order 1. |
| `Footer` | Brand name, contact info, legal mention. Always render_order last. |

---

## Step 6 — Navigation Flows

### Pattern A (single page funnel)
```
/        → form_submit_success → /success
/        → form_submit_fail    → /fail
/fail    → retry_click         → /
```

### Pattern B (multi product)
```
/              → cta_click             → /products
/              → product_card_click    → /products/:id
/products      → product_card_click    → /products/:id
/products/:id  → form_submit_success   → /success
/products/:id  → form_submit_fail      → /fail
/fail          → retry_click           → /products/:id
```

### Pattern C (service)
```
/        → form_submit_success → /success
/        → form_submit_fail    → /fail
/        → about_cta_click     → /about
/about   → cta_click           → /  (back to lead form)
/fail    → retry_click         → /
```

---

## Step 7 — Orchestrator Schema Mapping

```json
{
  "status": "ready",
  "mode": "create_project",
  "project_spec": {
    "type": "single_product | multi_product | service",
    "industry": "tech | fashion | beauty | fitness | food | education | other",
    "goal": "sell_product | generate_leads | book_calls | subscribe",
    "data_source": "mock_data | shop_api",
    "vibe": "modern | minimal | luxury | playful | corporate",
    "color_preference": "#hex or color description",
    "target_audience": "e.g. women 20–35, urban, interested in beauty",
    "brand_name": "optional — Planner generates if null"
  },
  "note": "Routing: Pattern A (single page /) for single_product, Pattern B (/ → /products → /products/:id) for multi_product, Pattern C (/ with lead form) for service. Language: French first, English second, Arabic third. 3–5 pages max. Mobile-first (390px)."
}
```

---

## Step 8 — Full Component Map Reference

| Page | Route | Pattern | AIDA Stage | Key Components |
|---|---|---|---|---|
| `home` | `/` | A | A+I+D+Action | AnnouncementBar, HeroBanner, TrustBar, ProblemStatement, SolutionIntro, FeatureHighlights, SocialProof, GuaranteeBlock, **CheckoutForm** |
| `home` | `/` | B | A+I | AnnouncementBar, HeroBanner, TrustBar, ProblemStatement, FeatureHighlights, **FeaturedProducts**, SocialProof, GuaranteeBlock |
| `home` | `/` | C | A+I+D+Action | AnnouncementBar, HeroBanner, TrustBar, ProblemStatement, SolutionIntro, FeatureHighlights, SocialProof, **LeadForm** |
| `products` | `/products` | B | D | CategoryFilter, ProductGrid |
| `product_detail` | `/products/:id` | B | D+Action | ProductImages, ProductInfo, AddToCartButton, CheckoutForm, OrderSummary, SecurePaymentBadge, SocialProof, GuaranteeBlock |
| `checkout_success` | `/success` | All | Action result | ConfirmationMessage, NextStepsBlock, PassiveUpsell |
| `checkout_fail` | `/fail` | All | Action recovery | FriendlyErrorMessage, RetryButton, SupportCTA |
| `about` | `/about` | B/C optional | I+D | BrandStory, FounderPhoto, Testimonials, CredentialsBadges |
| `faq` | `/faq` | Any optional | D | FAQHero, FAQAccordion, CTABanner 