---
name: design-principles
description: >
  Apply core visual design principles to layout decisions, component hierarchy, border radius
  selection, visual weight distribution, and overall design quality. Use this skill to determine
  border-radius values, shadow styles, visual hierarchy rules, grid type selection, whitespace
  strategy, and section composition. Always use this skill — it governs the overall design
  quality and prevents generic-looking outputs. The difference between a mediocre and
  exceptional UI is almost entirely in these decisions.
---
 
# Design Principles
 
Visual design decision framework — governs hierarchy, radius, shadows,
whitespace, grid selection, and overall aesthetic coherence.
 
---
 
## 1. Border Radius System
 
Radius is one of the strongest personality signals in a UI. Choose deliberately.
 
### Radius by vibe:
 
| Vibe | Base radius | Button | Card | Input | Badge | Full-round |
|---|---|---|---|---|---|---|
| `luxury` | 2px | 0–2px | 0–4px | 0px | 0px | Never |
| `minimal` | 6px | 4–6px | 8–12px | 6px | 4px | Rarely (avatars only) |
| `modern` | 8px | 8px | 12–16px | 8px | 6px | Avatars, icon buttons |
| `playful` | 16px | 24px (pill) | 20–24px | 16px | 24px (pill) | Frequently |
| `corporate` | 4px | 4–6px | 8px | 4px | 4px | Never |
 
**Rules:**
- Radius must be consistent — never mix sharp and rounded on the same page
- Buttons should have SAME or MORE radius than cards (never less)
- Inputs should match button radius
- `luxury`: sharp = expensive. Any rounding = cheaper feel.
- `playful`: pill buttons ONLY. Never square buttons.
 
### Tailwind CSS variable:
```css
--radius: 0.5rem;  /* modern: 8px */
/* All components derive from this: */
/* card: calc(var(--radius) + 4px) */
/* button: var(--radius) */
/* input: var(--radius) */
/* badge: calc(var(--radius) - 2px) */
```
 
---
 
## 2. Visual Hierarchy Rules
 
### Size hierarchy:
1. Primary action / hero headline — largest, most contrast
2. Section heading — 60–70% of hero size
3. Card title — 50% of section heading
4. Body text — baseline
5. Caption / meta — 87.5% of body (14px)
 
**Never have two elements at the same visual weight** competing on the same page.
One element must always dominate per section.
 
### Weight hierarchy:
```
Dominant element:   bold (700) + high contrast color
Supporting element: medium (500) + secondary color
Background element: regular (400) + muted color
Disabled/meta:      regular (400) + muted-foreground color
```
 
### Color hierarchy:
- Only ONE brand color element per section — never two competing brand-colored items
- CTA button: always brand color — never neutral on main conversion elements
- Decorative elements: neutral or very light brand tint (5–10% opacity)
 
---
 
## 3. Shadow Design Rules
 
Shadows create depth and are a PERSONALITY signal.
 
### Light mode shadow scale:
```
flat:     no shadow, only border         — minimal, corporate
raised:   0 1px 3px hsl(0 0% 0% / 0.08)  — subtle lift (cards)
elevated: 0 4px 12px hsl(0 0% 0% / 0.10) — floating elements
high:     0 8px 24px hsl(0 0% 0% / 0.12) — modals, dropdowns
dramatic: 0 20px 60px hsl(0 0% 0% / 0.15) — hero elements (luxury)
```
 
### Shadow by vibe:
- `minimal`: flat only — no shadows, use border instead
- `luxury`: dramatic shadow on feature images, flat on cards
- `modern`: raised on cards, elevated on hover state
- `playful`: elevated + colored shadow (brand color at 20% opacity)
- `corporate`: flat to raised only — no dramatic
 
**Colored shadows (playful/modern only):**
```
box-shadow: 0 8px 24px hsl(brand-H brand-S% 50% / 0.15)
```
 
---
 
## 4. Grid Type Selection
 
| Grid type | When to use | Best for |
|---|---|---|
| `standard` | Regular content flow, product lists | Multi-product, service, corporate |
| `bento` | Feature showcases, mixed-size cards | Modern landing pages, tech products |
| `dashboard` | Data-heavy, structured information | Admin panels, analytics |
| `asymmetric` | Editorial, luxury, storytelling | Luxury brand, minimal editorial |
| `full-bleed` | Image-first, immersive | Beauty, fashion, luxury |
 
### Grid specs:
```
Standard:    12-column, 24–32px gap, max-width 1280px
Bento:       CSS grid with named areas, 24px gap, mixed row heights
Dashboard:   12-column strict, 16px gap, full-width
Asymmetric:  2-column: 60/40 or 65/35 split
Full-bleed:  100vw images, content overlay with text container
```
 
---
 
## 5. Whitespace Strategy
 
Whitespace is not empty — it is a design element.
 
### Rules:
- **Breathing room rule**: Every section needs 4xl (96px) minimum vertical padding on desktop
- **Grouping rule**: Related elements: sm–md gap (8–16px). Distinct groups: lg–xl gap (24–32px)
- **Isolation rule**: The most important element on a page should have MORE whitespace around it than anything else
- **Margin rule**: Never use margin to push content — use padding on the container instead
 
### Negative space by vibe:
- `luxury`: maximum whitespace — content should feel lonely on the page (intentionally)
- `minimal`: generous whitespace — 60%+ of screen should be empty at any given scroll
- `modern`: balanced whitespace — content density is medium
- `playful`: tighter spacing — things can be closer, more energetic
- `corporate`: structured, functional spacing — whitespace serves information hierarchy
 
---
 
## 6. Component Distribution on Page
 
How to arrange components down the page for maximum conversion:
 
```
Above fold (0–100vh):    Awareness — HeroBanner, AnnouncementBar
Near fold (80–150vh):    Interest — TrustBar, ProblemStatement, FeatureHighlights
Mid page (150–300vh):    Desire — SocialProof, BeforeAfter, PricingBlock
Lower mid (300–400vh):   Desire reinforcement — GuaranteeBlock, VideoEmbed
Bottom (400vh+):         Action — CheckoutForm / LeadForm / CTA
```
 
**Rules:**
- CTA must appear at least twice: once near fold, once at bottom
- Trust signals (badges, testimonials) must appear BEFORE pricing
- Never show price before the user has seen at least 3 benefit points
- Social proof should appear immediately before the final CTA
 
---
 
## 7. Section Composition Patterns
 
### Hero section:
```
Layout: 2-column (text left / image right) on desktop, stacked on mobile
Text block: max-width 560px
Image: aspect-ratio 4:3 or 1:1, slight overlap into next section
CTA: below subtext, left-aligned
Trust micro: below CTA ("Trusted by X customers" + avatar stack)
```
 
### Feature section:
```
Layout: 3-column grid (modern) OR alternating 2-col rows (minimal/luxury)
Each card: icon (top) → heading → description → optional CTA
Bento option: 1 large feature (spans 2 cols) + 2 small features
```
 
### Testimonial section:
```
Layout: horizontal scroll on mobile, 3-col grid on desktop
Card content: quote → author name → wilaya/location → avatar
Background: slightly different from page (muted tint) to create section break
```
 
### Pricing / CTA section:
```
Background: brand color (dark) — creates visual break and urgency
Text: white/light on dark brand background
Layout: centered, max-width 700px
Above CTA: last objection handling ("No hidden fees", "Cancel anytime")
```
 
---
 
## Output Format
 
```json
{
  "radius": {
    "base": "0.5rem",
    "card": "0.75rem",
    "button": "0.5rem",
    "input": "0.5rem",
    "badge": "0.375rem",
    "full": "9999px"
  },
  "shadows": {
    "flat": "none",
    "raised": "0 1px 3px hsl(0 0% 0% / 0.08)",
    "elevated": "0 4px 12px hsl(0 0% 0% / 0.10)",
    "high": "0 8px 24px hsl(0 0% 0% / 0.12)"
  },
  "grid_type": "bento",
  "max_width": "1280px",
  "whitespace_strategy": "balanced",
  "component_distribution": "AIDA top-to-bottom with double CTA placement"
}
```