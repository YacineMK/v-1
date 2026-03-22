---
name: funnel-blueprint-generator
description: >
  Use this skill whenever the Planner agent needs to convert a validated `CreateProjectOutput`
  (from the Orchestrator) into a full funnel blueprint JSON. Trigger for ANY of these:
  "generate blueprint", "create funnel blueprint", "build page components", "define funnel pages",
  "planner output", "generate funnel JSON", "build component hierarchy", "map navigation flows",
  "blueprint from project_spec", or any request where a `project_spec` exists and the next step
  is producing the full page → component → content → navigation structure.
  Always use this skill when the Planner agent receives a ready `CreateProjectOutput` and must
  produce the blueprint JSON to pass downstream to the Designer and Coder agents.
---
 
# Funnel Blueprint Generator
 
This skill transforms a validated `CreateProjectOutput` (from the Orchestrator) into a
**complete, structured funnel blueprint JSON** — defining every page, every component,
all content placeholders, button actions, and navigation flows.
 
The output of this skill is consumed by the **Designer** (for visual layout) and
**Coder** (for React component generation).
 
---
 
## Input Expected
 
This skill receives a `CreateProjectOutput` with this shape:
 
```json
{
  "status": "ready",
  "mode": "create_project",
  "project_spec": {
    "type": "single_product | multi_product | service",
    "industry": "fitness | beauty | tech | fashion | food | education | other",
    "goal": "sell_product | generate_leads | book_calls | subscribe",
    "pages_required": ["landing", "checkout_success", "checkout_fail"],
    "data_source": "mock_data | shop_api",
    "vibe": "modern | minimal | luxury | playful | corporate",
    "color_preference": "optional",
    "target_audience": "optional",
    "brand_name": "optional"
  },
  "note": "optional context string from Orchestrator"
}
```
 
If `brand_name`, `vibe`, `color_preference`, or `target_audience` are missing →
**invoke the `brand-identity-generator` skill first**, then continue.
 
---
 
## Step 1 — Parse and Validate Input
 
Before generating anything, verify:
 
- [ ] `status` is `"ready"` and `mode` is `"create_project"`
- [ ] `pages_required` contains `"landing"`
- [ ] If `checkout_success` present → `checkout_fail` also present (and vice versa)
- [ ] If `type = "multi_product"` → `"products"` is in `pages_required`
- [ ] `brand_name`, `vibe`, `color_preference`, `target_audience` are resolved (generate if missing)
 
If any validation fails → stop and return the error reason clearly.
 
---
 
## Step 2 — AIDA Stage Assignment
 
Map every page to its AIDA role before defining components:
 
| Page | AIDA Stage | Role |
|---|---|---|
| `landing` | A + I + D (full journey) | Capture attention, build interest, create desire |
| `products` | D + Action | Desire confirmation + product selection + checkout |
| `checkout_success` | Action result | Confirm, reassure, passive upsell |
| `checkout_fail` | Action recovery | Recover, retry, WhatsApp fallback |
| `about` | I + D | Deepen trust and credibility |
| `other` | varies | Defined per funnel need (upsell, faq, tracking, etc.) |
 
For `single_product`: the `landing` page carries the full AIDA journey including the checkout form.
For `multi_product`: `landing` = A+I, `products` = D+Action (split).
For `service`: `landing` = full A+I+D+Action (lead form at bottom).
 
---
 
## Step 3 — Component Definition Rules
 
For each page, define components in render order (top → bottom). Each component must have:
 
```json
{
  "name": "ComponentName",
  "headline": "...",
  "subtext": "...",
  "cta_text": "...",
  "action_type": "click | submit | scroll | redirect",
  "redirect_page": "target page name or null",
  "other_content": {}
}
```
 
### Universal components (every page must have):
- `Navbar` — logo left, WhatsApp icon right, cart icon if product funnel
- `WhatsAppFloatingButton` — fixed bottom-right, always visible
- `Footer` — brand name, WhatsApp contact, legal/RC mention
 
### Per-page component sets:
 
#### `landing` page
| Component | AIDA | Notes |
|---|---|---|
| `AnnouncementBar` | A | Top banner: promo, urgency, free shipping |
| `HeroBanner` | A | Bold headline + subtext + CTA button + product/service image |
| `TrustBar` | A→I | 3 badges: quality, secure payment, support |
| `ProblemStatement` | I | Relatable pain point description |
| `SolutionIntro` | I | Product/service as the answer |
| `FeatureHighlights` | I | 3–5 benefits, icon + short text |
| `VideoEmbed` | I | Demo or testimonial video |
| `SocialProof` | D | Testimonials (WhatsApp screenshot style for DZ), order counter |
| `BeforeAfter` | D | Visual comparison (beauty/fitness/education especially) |
| `PricingBlock` | D | Price + old price strikethrough + scarcity text |
| `GuaranteeBlock` | D | Money-back or satisfaction guarantee |
| `UrgencyTimer` | D | Countdown (only if real offer) |
| `CheckoutForm` | Action | *single_product only* — Name, Phone, Wilaya, Payment |
| `LeadForm` | Action | *service only* — Name, Phone, Service interest, Message |
 
#### `products` page *(multi_product only)*
| Component | AIDA | Notes |
|---|---|---|
| `CategoryFilter` | D | Filter bar at top |
| `ProductGrid` | D+Action | Cards: image, name, price, "Acheter" button |
| `CheckoutForm` | Action | Triggered after product selection |
| `OrderSummary` | Action | Shown alongside form |
| `SecurePaymentBadge` | Action | Trust reinforcement at checkout |
 
#### `checkout_success` page
| Component | Notes |
|---|---|
| `ConfirmationMessage` | Warm tone, order number, Darija/French |
| `NextStepsBlock` | What happens next: processing, arrival estimate |
| `PassiveUpsell` | "Les clients ont aussi acheté..." — no second form |
| `WhatsAppCTA` | Inline + floating — "تابع طلبك على واتساب" |
 
#### `checkout_fail` page
| Component | Notes |
|---|---|
| `FriendlyErrorMessage` | Never blame user — "حدث خطأ، يرجى المحاولة مجدداً" |
| `RetryButton` | Large, prominent |
| `WhatsAppFallback` | "اطلب مباشرة عبر واتساب" — pre-filled message link |
 
#### `about` page
| Component | Notes |
|---|---|
| `BrandStory` | Origin, mission, founder voice |
| `FounderPhoto` | Face builds trust in DZ market |
| `WhatsAppTestimonials` | Screenshot-style customer reviews |
| `BeforeAfter` | Results proof |
| `CredentialsBadges` | RC number, certifications, years active |
 
---
 
## Step 4 — Content Generation Rules
 
Generate **realistic, brand-specific, DZ-adapted content** for every component field:
 
- `headline`: Short, punchy, in Darija or French. Max 8 words. Address pain or desire directly.
- `subtext`: Benefit statement. Max 2 lines. Expand on headline.
- `cta_text`: Action verb + outcome. e.g. "Commandez maintenant", "اطلب الآن", "Découvrir"
- `other_content`: Image descriptions, badge texts, form field labels, product card content
 
**Language rules:**
- Darija mix for mass DZ reach: "روحي تحسسي بالفرق" / "راك في المكان الصح"
- French for premium/urban feel: "Découvrez la différence"
- Never generic filler like "Lorem ipsum" or "Welcome to our store"
- Align tone to `vibe`: luxury = elegant French, playful = Darija slang, corporate = formal French
 
**Content by industry:**
- `beauty`: Focus on skin transformation, confidence, "قبل وبعد"
- `tech`: Focus on performance, speed, compatibility, price value
- `fashion`: Focus on style, occasion, quality of material, exclusivity
- `fitness`: Focus on results timeline, ease, "وين تكون بعد شهر"
- `food`: Focus on taste, freshness, ingredients, homemade feel
- `education`: Focus on career outcome, skills gained, success stories
 
---
 
## Step 5 — Navigation Flow Mapping
 
Define all navigation flows between pages:
 
```json
"navigation_flows": [
  {
    "from_page": "landing",
    "action": "cta_click | form_submit_success | form_submit_fail",
    "to_page": "products | checkout_success | checkout_fail"
  }
]
```
 
**Standard flow patterns:**
 
For `single_product`:
```
landing (form submit success) → checkout_success
landing (form submit fail)    → checkout_fail
checkout_fail (retry click)   → landing
checkout_success (upsell CTA) → (same page scroll or other)
```
 
For `multi_product`:
```
landing (CTA click)              → products
products (add to cart + submit)  → checkout_success
products (submit fail)           → checkout_fail
checkout_fail (retry)            → products
```
 
For `service`:
```
landing (form submit success) → checkout_success
landing (form submit fail)    → checkout_fail
landing (WhatsApp CTA click)  → external WhatsApp (action_type: redirect)
checkout_fail (retry)         → landing
```
 
---
 
## Step 6 — Full Blueprint JSON Output
 
Produce the complete blueprint in this exact structure:
 
```json
{
  "status": "ready",
  "pages": [
    {
      "name": "landing",
      "aida_stage": "awareness + interest + desire",
      "components": [
        {
          "name": "AnnouncementBar",
          "headline": "...",
          "subtext": "...",
          "cta_text": "...",
          "action_type": "scroll",
          "redirect_page": null,
          "other_content": {
            "badge_text": "توصيل مجاني | Livraison gratuite",
            "urgency_text": "عرض محدود"
          }
        }
      ]
    }
  ],
  "navigation_flows": [
    {
      "from_page": "landing",
      "action": "form_submit_success",
      "to_page": "checkout_success"
    }
  ],
  "emulated_funnel_type": "single_product | multi_product | service",
  "brand_info": {
    "brand_name": "...",
    "vibe": "...",
    "color_preference": "primary: #hex, secondary: #hex, accent: #hex",
    "target_audience": "..."
  },
  "aida_map": {
    "awareness": ["AnnouncementBar", "HeroBanner"],
    "interest": ["TrustBar", "ProblemStatement", "FeatureHighlights", "VideoEmbed"],
    "desire": ["SocialProof", "BeforeAfter", "PricingBlock", "GuaranteeBlock"],
    "action": ["CheckoutForm", "SecurePaymentBadge"]
  },
  "skills_used": [
    "funnel architecture design",
    "AIDA stage mapping",
    "page and component hierarchy planning",
    "brand positioning and tone creation",
    "conversion-driven content creation",
    "navigation flow and CTA placement",
    "UX design and user journey mapping",
    "DZ market adaptation"
  ],
  "note": "..."
}
```
 
---
 
## Quality Checklist Before Output
 
- [ ] Every page in `pages_required` has components defined
- [ ] Every component has `action_type` and `redirect_page` (null if no redirect)
- [ ] `navigation_flows` covers all possible paths (success, fail, retry, external)
- [ ] Content is brand-specific — no generic placeholders
- [ ] AIDA stages correctly assigned per page
- [ ] `aida_map` lists which components serve each stage
- [ ] `brand_info` fully populated
- [ ] `skills_used` list included