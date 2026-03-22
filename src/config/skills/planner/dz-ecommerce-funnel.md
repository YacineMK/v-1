---
name: dz-ecommerce-funnel
description: >
  Use this skill whenever a user wants to build, plan, improve, or understand an e-commerce or
  sales funnel specifically for Algeria 🇩🇿 (DZ market). Trigger for ANY of these:
  "funnel algérie", "vente en ligne algérie", "e-commerce dz", "comment vendre en ligne dz",
  "dropshipping algérie", "boutique en ligne algérie", "comment vendre sur instagram algérie",
  "WhatsApp selling dz", "comment augmenter mes ventes", "single product algérie",
  "multi product dz", "service funnel dz", AIDA funnel dz, or any request about selling online
  in the Algerian market. Always use this skill — even without the word "funnel" — when the user
  is clearly describing an online selling challenge in Algeria.
---
 
# Algeria 🇩🇿 E-Commerce Funnel Skill
 
This skill provides **Algeria-specific market intelligence**, the **AIDA funnel framework**,
and **page architecture guidance** to help the Planner agent define the right components,
pages, and structure for any DZ funnel. It fully understands the `OrchestratorOutput` schema
and produces a valid `CreateProjectOutput`.
 
---
 
## 🔑 DZ Market Reality (Read This First)
 
| Reality | Algeria 🇩🇿 |
|---|---|
| **Dominant payment** | Online checkout — CIB/Satim, Dahabiya, BaridiMob |
| **Main device** | Mobile 75%+ (often 3G/4G only) |
| **Trust level** | Very low — fear of online fraud is high |
| **WhatsApp role** | Support, order confirmation, upsell |
| **Top traffic** | Facebook, TikTok, Instagram |
| **Top categories** | Tech accessories, fashion, beauty, food, education |
| **Language** | Darija + French mix (Arabic for wider reach) |
| **Legal** | RC (physical) or Auto-Entrepreneur via anae.dz (digital, 0.5% IFU) |
 
**The DZ funnel flow**:
**Ad → AIDA Journey → Product(s) → Direct Checkout → Success/Fail**
 
---
 
## Step 1 — Identify the Funnel Type
 
Map the user's request to one of the three `TypeEnum` values:
 
| `type` | When to use | DZ Examples |
|---|---|---|
| `single_product` | One hero product | Gadget, supplement, clothing item |
| `multi_product` | Catalog or brand store | Fashion brand, tech store, beauty line |
| `service` | Selling expertise or digital work | Freelancer, coach, consultant, agency |
 
Also identify `industry` → `fitness` / `beauty` / `tech` / `fashion` / `food` / `education` / `other`
And `goal` → `sell_product` / `generate_leads` / `book_calls` / `subscribe`
 
---
 
## Step 2 — AIDA Framework (Applied to All Funnel Types)
 
Every DZ funnel must be structured around the **AIDA model**. Each stage maps to specific
pages and components the Planner must build.
 
```
الوعي      (Awareness)  →  الاهتمام  (Interest)  →  الرغبة  (Desire)  →  الإجراء  (Action)
```
 
---
 
### 🔴 A — AWARENESS (الوعي)
**Goal**: Make the user stop scrolling and notice the brand/product.
**Where it happens**: Ad creative, Hero section of `landing` page.
 
**Components the Planner must build:**
- `HeroBanner` — Bold headline targeting a pain point or desire. Short, punchy, in Darija or French. Video or product image above the fold. Mobile-first (390px width).
- `BrandBadge` — Brand name + tagline visible immediately
- `AnnouncementBar` — Top of page: promotional offer, free shipping flag, or limited stock alert
 
**Copy direction**: Address the audience's exact frustration or desire in the first 3 words.
Example: "تعبت من...؟" / "Enfin une solution pour..."
 
---
 
### 🟡 B — INTEREST (الاهتمام)
**Goal**: Make the user curious and want to learn more.
**Where it happens**: Sections below the hero on `landing` page.
 
**Components the Planner must build:**
- `ProblemStatement` — Describe the problem the audience faces (relatable, emotional)
- `SolutionIntro` — Introduce the product/service as the answer
- `FeatureHighlights` — 3–5 key features or benefits (icon + short text, scannable on mobile)
- `VideoEmbed` — Product demo or testimonial video (autoplay muted on mobile)
- `TrustBar` — Badges: "مضمون 100%", "دفع آمن", "خدمة عملاء متاحة"
 
---
 
### 🟠 C — DESIRE (الرغبة)
**Goal**: Make the user emotionally want the product and feel they'd be missing out without it.
**Where it happens**: Mid-to-lower sections of `landing` and `products` pages.
 
**Components the Planner must build:**
- `SocialProof` — WhatsApp screenshot-style testimonials with real wilaya names (Alger, Oran, Constantine, Annaba…). Order counter: "أكثر من X طلب تم تسليمه".
- `BeforeAfter` — Visual before/after comparison (especially for beauty, fitness, education)
- `PricingBlock` — Show price with old price strikethrough. Scarcity: "باقي X قطعة فقط" / "Offre valable jusqu'à..."
- `GuaranteeBlock` — Satisfaction guarantee, return policy (reduces fear). "ضمان استرداد المال خلال 7 أيام"
- `UrgencyTimer` — Countdown timer for limited offer (use sparingly — only if real)
 
---
 
### 🟢 D — ACTION (الإجراء)
**Goal**: Get the user to complete the purchase or desired goal.
**Where it happens**: `products` page (for multi/single product), direct checkout form, `checkout_success`, `checkout_fail`.
 
#### For `single_product` and `multi_product`:
 
**The Action stage = Product Listing + Direct Online Checkout**
 
**Components the Planner must build on `products` page:**
- `ProductGrid` *(multi_product only)* — Mobile-optimized product cards. Each card shows: product image, name, price, "Acheter maintenant" / "اشتري الآن" button. Filter by category at top.
- `ProductDetail` *(single_product)* — Full product info: images, description, size/variant selector if applicable, quantity selector, price block
- `AddToCartButton` — Clear, high-contrast, large tap target (min 48px). Leads directly to checkout.
- `CheckoutForm` — **Direct online checkout**. Fields: Full Name, Phone, Wilaya (dropdown 58 wilayas), Address, then Payment section.
  - Payment methods to show: CIB/Satim card, Dahabiya (Algérie Poste), BaridiMob
  - NO Stripe, NO PayPal
  - Submit button: "Confirmer la commande" / "تأكيد الطلب"
- `OrderSummary` — Shown alongside checkout form: product thumbnail, qty, price, total
- `SecurePaymentBadge` — "دفع آمن ومشفر" / "Paiement 100% sécurisé" — critical for DZ trust
 
**On `checkout_success` page:**
- `ConfirmationMessage` — Order confirmed. Clear, warm tone in Darija/French. Order number shown.
- `PassiveUpsell` — "Les clients ont aussi acheté..." — passive product suggestions, no second form
- `WhatsAppCTA` — "تابع طلبك على واتساب" — floating button + inline CTA
- `NextStepsBlock` — What happens next: order processing, estimated arrival
 
**On `checkout_fail` page:**
- `FriendlyErrorMessage` — Never blame the user. "حدث خطأ، يرجى المحاولة مجدداً"
- `RetryButton` — Large, prominent "Réessayer" / "حاول مجدداً"
- `WhatsAppFallback` — "أو اطلب مباشرة عبر واتساب" — link to WhatsApp with pre-filled order message
 
#### For `service`:
 
**The Action stage = Lead capture or booking form**
 
- `LeadForm` — Name, Phone, Service interest (select), Message (optional)
- `BookingCTA` — WhatsApp button as primary CTA, form as secondary
- `checkout_success` — Booking confirmed / form submitted. Next steps. WhatsApp button.
- `checkout_fail` — Form failed. WhatsApp fallback as primary recovery.
 
---
 
## Step 3 — Page Architecture per Funnel Type
 
`PageEnum`: `landing` | `products` | `checkout_success` | `checkout_fail` | `about` | `other`
 
**Validation rules (from Orchestrator schema):**
- `landing` always required
- `checkout_success` and `checkout_fail` must always be included together
- `multi_product` requires `products`
 
### 🟠 SINGLE PRODUCT
```
landing          → Awareness + Interest + Desire (full AIDA journey on one page)
checkout_success → Action result: confirmation + passive upsell + WhatsApp
checkout_fail    → Action recovery: retry + WhatsApp fallback
about            → (optional) Brand trust: story + testimonials
```
 
### 🟢 MULTI PRODUCT
```
landing          → Awareness + Interest (hero + features + social proof)
products         → Desire + Action: product grid + direct checkout
checkout_success → Action result: confirmation + passive upsell + WhatsApp
checkout_fail    → Action recovery: retry + WhatsApp fallback
about            → (optional) Brand story + social proof
```
 
### 🔷 SERVICE
```
landing          → Full AIDA: hook + problem + solution + results + lead form
about            → Deeper trust: portfolio + credentials + case studies
checkout_success → Booking / form confirmed + next steps + WhatsApp
checkout_fail    → Form failed + WhatsApp fallback
```
 
---
 
## Step 4 — Global Components (All Pages)
 
The Planner must include these on every page:
 
| Component | Description |
|---|---|
| `WhatsAppFloatingButton` | Fixed bottom-right, green (#25D366), opens WhatsApp with pre-filled message on mobile |
| `Navbar` | Minimal: logo + WhatsApp icon + cart icon (if product funnel). Mobile hamburger. |
| `Footer` | Brand name, contact WhatsApp, legal mention (RC or AE number for trust) |
 
---
 
## Step 5 — Orchestrator Schema Mapping
 
When generating `CreateProjectOutput`:
 
```json
{
  "status": "ready",
  "mode": "create_project",
  "project_spec": {
    "type": "single_product | multi_product | service",
    "industry": "tech | fashion | beauty | fitness | food | education | other",
    "goal": "sell_product | generate_leads | book_calls | subscribe",
    "pages_required": ["landing", "checkout_success", "checkout_fail"],
    "data_source": "mock_data | shop_api",
    "vibe": "modern | minimal | luxury | playful | corporate",
    "color_preference": "#hex or color description",
    "target_audience": "e.g. femmes 20–35 ans, Algérie, intéressées par la beauté",
    "brand_name": "optional — Planner generates if null"
  },
  "note": "DZ market. AIDA funnel structure: Awareness=Hero, Interest=Features, Desire=SocialProof+Pricing, Action=ProductListing+DirectCheckout. Online payment: CIB/Satim, Dahabiya, BaridiMob only. All pages mobile-first (390px). Wilaya dropdown (58 wilayas) on all forms. WhatsApp floating button on every page. Copy: Darija + French. Trust badges critical."
}
```
 
---
 
## Step 6 — Planner Component Map (Full Reference)
 
| Page | AIDA Stage | Components Planner must include |
|---|---|---|
| `landing` | A + I + D (+ D for single product) | AnnouncementBar, HeroBanner, TrustBar, ProblemStatement, SolutionIntro, FeatureHighlights, VideoEmbed, SocialProof, BeforeAfter, PricingBlock, GuaranteeBlock, UrgencyTimer, CheckoutForm *(single only)* |
| `products` | D + A | ProductGrid *(multi)* / ProductDetail *(single)*, AddToCartButton, CheckoutForm, OrderSummary, SecurePaymentBadge |
| `checkout_success` | A (result) | ConfirmationMessage, NextStepsBlock, PassiveUpsell, WhatsAppCTA |
| `checkout_fail` | A (recovery) | FriendlyErrorMessage, RetryButton, WhatsAppFallback |
| `about` | I + D | BrandStory, FounderPhoto, WhatsAppTestimonials, BeforeAfter, CredentialsBadges |
| `other` | varies | upsell page, faq page, whatsapp_redirect page — defined by funnel need |