---
name: component-distribution
description: >
  Define how components are visually distributed, spaced, and composed across page sections.
  Use this skill to determine layout patterns per section, component placement order, visual
  weight balance, grid area assignments for bento layouts, and how sections flow into each other.
  Always use this skill when generating page_layouts in the designer output — it determines
  which shadcn components map to which sections and how they are arranged spatially.
---
 
# Component Distribution
 
How to distribute components across page sections for maximum visual impact and conversion.
 
---
 
## Section-to-Component Mapping
 
For each AIDA stage, define which shadcn components to use and how to arrange them:
 
### AWARENESS sections
 
#### HeroBanner
```
Layout:    2-column on desktop (lg:grid-cols-2), stacked on mobile
Left col:  AnnouncementBadge → Headline (h1) → Subtext → CTA group → TrustMicro
Right col: ProductImage (aspect-4/3, rounded-xl, shadow-xl)
Gap:       xl (32px) between cols
Max-width: 1280px centered
 
shadcn components:
- Badge (AnnouncementBadge — using variant="outline" with custom color)
- Typography h1 (custom, not a shadcn component)
- Button (primary CTA — lg size)
- Button (secondary/ghost CTA — lg size, optional)
- AvatarGroup (trust micro: customer faces)
```
 
#### AnnouncementBar
```
Layout:    full-width, fixed top or sticky
Content:   centered text + optional dismiss button
Height:    40px
Background: brand primary or accent
 
shadcn components:
- (custom div — no direct shadcn match)
- Button variant="ghost" size="sm" for dismiss
```
 
---
 
### INTEREST sections
 
#### TrustBar
```
Layout:    3–4 col flex row on desktop, 2-col on mobile
Each item: icon (lucide) + short label
Dividers:  vertical separator between items on desktop
Background: muted/secondary surface (slight contrast from page)
Padding:   lg (24px) vertical
 
shadcn components:
- Separator (vertical dividers)
- Icons from lucide-react
```
 
#### FeatureHighlights
```
Layout options (by grid_type):
  standard: 3-col grid (md:grid-cols-3)
  bento:    CSS grid named areas — 1 large feature (spans 2) + 2 small
  stacked:  alternating 2-col rows (icon left / text right, swapped each row)
 
Each card: icon (top, 48px) → h3 → description → optional link
Card padding: lg (24px)
Gap: xl (32px)
 
shadcn components:
- Card, CardHeader, CardContent
- Custom icon wrapper (bg-accent rounded-lg p-3)
- Button variant="link" for optional CTA
```
 
#### ProblemStatement + SolutionIntro
```
Layout:    centered single column, max-width 680px
Structure: eyebrow label → h2 → description → optional separator
Spacing:   generous (2xl padding vertical)
Visual:    slight background tint to create section break
 
shadcn components:
- Badge (eyebrow label)
- Separator (decorative horizontal rule)
```
 
---
 
### DESIRE sections
 
#### SocialProof (Testimonials)
```
Layout:    3-col grid desktop, horizontal scroll mobile (overflow-x: auto)
Each card: quote (body-lg) → author row (avatar + name + location)
Location:  real DZ wilaya name (Alger, Oran, Constantine, Annaba…)
Style:     WhatsApp screenshot aesthetic OR minimal card
Background: muted surface (creates visual break)
 
shadcn components:
- Card, CardContent (testimonial card)
- Avatar, AvatarFallback, AvatarImage
- ScrollArea (mobile horizontal scroll)
```
 
#### PricingBlock
```
Layout:    centered, max-width 480px (single product) OR 3-col (tiers)
Content:   old price (strikethrough, muted) → new price (large, primary) → save badge
Below:     scarcity text ("باقي 12 قطعة فقط") → CTA button
Background: full-width brand-color section (creates visual urgency break)
 
shadcn components:
- Badge (save amount, scarcity)
- Button (primary, xl size — largest CTA on page)
- Separator
```
 
#### BeforeAfter
```
Layout:    2-col comparison OR CSS clip-path slider
Images:    aspect-square or aspect-video
Labels:    "قبل" / "بعد" or "Avant" / "Après" overlaid on images
Radius:    matches card radius
 
shadcn components:
- AspectRatio
- Slider (if interactive before/after)
- Badge (before/after labels)
```
 
#### GuaranteeBlock
```
Layout:    centered, max-width 560px OR inline below CTA
Content:   shield icon → guarantee headline → description
Style:     bordered card with muted background
 
shadcn components:
- Card, CardContent
- Alert variant="default" (alternative)
```
 
---
 
### ACTION sections
 
#### CheckoutForm / LeadForm
```
Layout:    single column, max-width 480px, centered OR 2-col (form left, summary right)
Fields:    full-width inputs, labeled, required markers
Wilaya:    Select component with all 58 DZ wilayas as options
Payment:   RadioGroup with payment method cards (CIB, Dahabiya, BaridiMob)
Submit:    full-width Button (primary, xl) — most prominent element on page
Below CTA: SecurePaymentBadge + terms micro-text
 
shadcn components:
- Form (react-hook-form integration)
- Input, Label
- Select, SelectTrigger, SelectContent, SelectItem (wilaya)
- RadioGroup, RadioGroupItem (payment method)
- Button (submit — primary, full-width, xl)
- Separator
- Badge (SecurePaymentBadge)
```
 
#### OrderSummary (alongside checkout)
```
Layout:    sticky right column on desktop (lg:sticky lg:top-24)
Content:   product thumbnail + name + variant + price + total
Style:     Card with muted background
 
shadcn components:
- Card, CardHeader, CardContent, CardFooter
- Separator
- AspectRatio (product image)
```
 
---
 
### POST-ACTION sections
 
#### ConfirmationMessage (checkout_success)
```
Layout:    centered, max-width 600px, generous padding
Content:   success icon → headline → order number → description → WhatsApp CTA
Icon:      CheckCircle (lucide) in success/brand color, large (64px)
 
shadcn components:
- Alert variant="default" with success styling
- Button (WhatsApp CTA — green #25D366 override)
```
 
#### PassiveUpsell
```
Layout:    horizontal scroll OR 3-col grid, below confirmation
Style:     compact product cards — no checkout form, just "Ajouter" button
 
shadcn components:
- Card, CardContent (compact variant)
- Button variant="outline" size="sm"
- ScrollArea
```
 
---
 
## Bento Grid Layouts
 
For `grid_type: bento` on landing pages:
 
```
Named areas (12-col):
"hero  hero  hero  hero  hero  trust trust trust trust trust trust trust"
"feat1 feat1 feat1 feat1 feat2 feat2 feat2 feat3 feat3 feat3 feat3 feat3"
"proof proof proof proof proof cta   cta   cta   cta   cta   cta   cta  "
 
feat1: large feature card (spans 4 cols, 2 rows)
feat2: medium feature card (spans 3 cols)
feat3: medium feature card (spans 5 cols)
proof: testimonials (spans 5 cols)
cta:   checkout or lead form (spans 7 cols)
```
 
---
 
## Responsive Distribution Rules
 
```
Mobile  (<640px):  All sections stack vertically. Max 1 column.
                   Hero: image above fold, text below.
                   Features: 1-col cards.
                   Testimonials: horizontal scroll.
 
Tablet  (640–1024px): 2-col for hero and features.
                       3-col for testimonials.
 
Desktop (>1024px): Full multi-column layouts.
                   Sticky order summary at checkout.
                   Bento grid enabled.
```
 
---
 
## Output Format
 
```json
{
  "page_layouts": [
    {
      "page_type": "landing",
      "sections": [
        {
          "name": "HeroBanner",
          "purpose": "Awareness — hook and first impression",
          "shadcn_components": ["Badge", "Button", "Avatar", "AspectRatio"],
          "layout_pattern": "grid",
          "grid_cols": "lg:grid-cols-2",
          "spacing": {
            "padding": "96px 48px",
            "gap": "32px"
          }
        }
      ]
    }
  ]
}
```
 