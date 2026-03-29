---
name: design-principles
description: >
  Govern border radius, shadows, whitespace, grid selection, visual hierarchy.
  Always use — it's the difference between mediocre and exceptional UI.
  Applies to every section, every component.
---

# Design Principles

## 1. Border Radius System (binding — no exceptions)

| Vibe | Button | Card | Input | Badge | Pill |
|---|---|---|---|---|---|
| luxury | 0–2px | 0–4px | 0px | 0px | Never |
| minimal | 4–6px | 8–12px | 6px | 4px | Avatars only |
| modern | 8px | 12–16px | 8px | 6px | Icon buttons |
| playful | 24px (pill) | 20–24px | 16px | 9999px | Always |
| corporate | 4–6px | 8px | 4px | 4px | Never |

Rules: buttons ≥ cards radius · inputs = button radius · luxury means sharp = premium

```css
:root { --radius: 0.5rem; }
/* Derived: card = calc(var(--radius) + 4px) · button = var(--radius) · input = var(--radius) */
```

## 2. Visual Hierarchy

One element dominates per section. Two elements at equal weight = confusion.

```
Dominant:   bold(700) + high contrast color  (hero h1, primary CTA)
Supporting: medium(500) + secondary color    (section headings, labels)
Background: regular(400) + muted color       (body text, descriptions)
Meta:       regular(400) + muted-foreground  (captions, placeholders)
```

Size hierarchy: hero h1 → section h2 (60%) → card title (50% of h2) → body → caption

Color rule: ONE brand-color element per section. Never two competing brand items.

## 3. Shadow System

| Vibe | Style | Values |
|---|---|---|
| minimal | flat only | none — use border instead |
| luxury | dramatic on images, flat cards | 0 20px 60px hsl(0 0% 0% / 0.15) |
| modern | raised cards + elevated hover | raised: 0 1px 3px · elevated: 0 4px 12px |
| playful | elevated + colored shadow | 0 8px 24px hsl(brand-H S% 50% / 0.15) |
| corporate | flat to raised only | 0 1px 3px max |

```
flat:     none
raised:   0 1px 3px hsl(0 0% 0% / 0.08)
elevated: 0 4px 12px hsl(0 0% 0% / 0.10)
high:     0 8px 24px hsl(0 0% 0% / 0.12)
dramatic: 0 20px 60px hsl(0 0% 0% / 0.15)
brand-glow (dark mode CTA only): 0 0 32px hsl(H S% 60% / 0.2)
```

## 4. Grid Type Selection

| Type | Use when | Tailwind |
|---|---|---|
| standard | product lists, services | grid-cols-1 md:grid-cols-2 lg:grid-cols-3 |
| bento | feature showcase, tech landing | CSS grid named areas, mixed heights |
| asymmetric | luxury, editorial, storytelling | grid-cols-5 (3+2 or 2+3) |
| full-bleed | beauty, fashion, image-first | w-full relative, content absolute overlay |

## 5. Whitespace Strategy

Breathing room: every section needs min py-24 (96px) on desktop.
Luxury/minimal → py-32 (128px) minimum. Content should breathe.
Grouping: related elements 8–16px gap · distinct groups 24–32px · sections 64–96px.

Isolation rule: the most important element has MORE whitespace than anything else.

## 6. Page-Level Component Order (AIDA conversion flow)

```
0–100vh:    Navbar (sticky) + AnnouncementBar + HeroBanner
100–200vh:  TrustBar + FeatureHighlights / ProblemStatement
200–350vh:  Testimonials + PricingBlock + BeforeAfter
350–450vh:  GuaranteeBlock + FAQ
450vh+:     CheckoutForm / LeadForm (repeat CTA)
Footer
```

CTA appears minimum twice: near fold AND bottom.
Trust signals appear BEFORE pricing. Never show price before 3 benefit points.

## 7. Section Composition Patterns

Hero (image-left layout):
```
grid grid-cols-2 min-h-[90vh] overflow-hidden
left: relative overflow-hidden [image fills completely, object-cover]
      2px brand-color vertical rule absolute right-0
right: flex flex-col justify-center px-12 lg:px-16 max-w-2xl
       Badge (position relative top-[-12px])→ h1 → p → Button group → trust micro
```

Feature cards (3-col bento):
```
standard: grid grid-cols-1 md:grid-cols-3 gap-8
bento:    grid-cols-5 → [col-span-3 large card] + [col-span-2 stack of 2 small]
each card: p-6 · icon (48px, bg-accent rounded-lg p-3) → h3 → p → optional Button link
```

Testimonials:
```
desktop: grid-cols-3 gap-6
mobile:  ScrollArea horizontal (flex gap-4 w-max)
card:    Card p-6 · quote → Separator → Avatar+name+location
background: bg-muted (section break visual)
```

Checkout section:
```
background: bg-primary dark section (urgency visual break)
content:    text-primary-foreground
layout:     max-w-2xl mx-auto lg:grid lg:grid-cols-2 gap-12
left:       Form (Input, Select, RadioGroup)
right:      OrderSummary Card (sticky lg:sticky lg:top-24)
```

## Output Format

```json
{
  "radius": {
    "base": "0.5rem", "card": "0.75rem", "button": "0.5rem",
    "input": "0.5rem", "badge": "0.375rem"
  },
  "shadows": {
    "flat": "none",
    "raised": "0 1px 3px hsl(0 0% 0% / 0.08)",
    "elevated": "0 4px 12px hsl(0 0% 0% / 0.10)",
    "brand_glow": "0 0 32px hsl(220 65% 60% / 0.2)"
  },
  "grid_type": "standard",
  "max_width": "1280px",
  "whitespace": "comfortable",
  "hero_pattern": "image-left content-right"
}
```