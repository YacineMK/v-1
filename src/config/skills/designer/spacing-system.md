---
name: spacing-system
description: >
  Create a consistent spacing system based on a base unit with contextual application rules.
  Use this skill whenever spacing tokens, padding values, gap sizes, section margins, or layout
  rhythm need to be defined. Always trigger before generating any layout rules or component
  spacing — never use arbitrary spacing values. Essential for any design system generation.
---
 
# Spacing System
 
Expert spacing system generation for consistent, harmonious interfaces.
 
---
 
## Base Unit Selection
 
Choose base unit based on vibe:
- `minimal`, `luxury` → **4px base** (tighter, more refined)
- `modern`, `corporate` → **8px base** (standard, clean)
- `playful` → **8px base** with looser application (+1 step up throughout)
 
## Scale
 
```
2xs:  2px   (0.125rem)  — hairline, icon internal nudges
xs:   4px   (0.25rem)   — tight icon padding, badge internal
sm:   8px   (0.5rem)    — input internal, tag padding, tight list gap
md:   16px  (1rem)      — default component padding, button padding
lg:   24px  (1.5rem)    — card padding, section internal gap
xl:   32px  (2rem)      — section padding mobile, component stack gap
2xl:  48px  (3rem)      — section padding desktop, hero padding
3xl:  64px  (4rem)      — large section padding, page-level breathing
4xl:  96px  (6rem)      — hero top padding, full-bleed section padding
5xl:  128px (8rem)      — maximum section padding for luxury/minimal
```
 
---
 
## Spacing Types
 
### Inset (padding inside containers)
- **Equal**: same on all sides — use for cards, badges, chips
- **Squish**: vertical < horizontal — use for buttons: `8px 16px`, `12px 24px`
- **Stretch**: vertical > horizontal — use for tall callout blocks
 
### Stack (vertical space between stacked elements)
- Micro stack: xs (4px) — between label and input
- Tight stack: sm (8px) — between list items, between icon and text
- Default stack: md (16px) — between form fields, between card elements
- Section stack: lg–xl (24–32px) — between distinct content blocks on a page
- Page stack: 2xl–3xl (48–64px) — between page sections
 
### Inline (horizontal space between inline elements)
- Icon + label: xs–sm (4–8px)
- Button group: sm–md (8–16px)
- Nav items: md–lg (16–24px)
- Card grid gap: lg–xl (24–32px)
 
### Grid Gap
- Compact grid (data/table): sm (8px)
- Standard card grid: lg (24px)
- Feature section grid: xl (32px)
- Bento grid: xl–2xl (32–48px)
 
---
 
## Density Modes
 
| Mode | Adjustment | Use when |
|---|---|---|
| Compact | −1 step throughout | Data-heavy, dashboard, product grid |
| Comfortable | Default scale | Standard pages, landing |
| Spacious | +1 step throughout | Reading pages, about, luxury brand |
 
Apply to vibe:
- `luxury`, `minimal` → Spacious by default
- `corporate` → Comfortable by default
- `playful` → Comfortable+ (generous internal padding)
- `modern` → Comfortable by default
 
---
 
## Section Spacing by Breakpoint
 
```
Mobile  (< 640px):  section py = 2xl (48px),  section px = md (16px)
Tablet  (640–1024): section py = 3xl (64px),  section px = xl (32px)
Desktop (> 1024px): section py = 4xl (96px),  section px = 2xl (48px)
Wide    (> 1280px): section py = 5xl (128px), section px = 3xl (64px)
```
 
---
 
## Component-Level Spacing Rules
 
| Component | Padding | Internal gap |
|---|---|---|
| Button (sm) | 6px 12px | — |
| Button (md) | 8px 20px | — |
| Button (lg) | 12px 28px | — |
| Card | lg (24px) | md (16px) between elements |
| Input | sm–md (8–12px vertical, 12–16px horizontal) | — |
| Badge/Tag | 2px 8px | — |
| Modal | xl (32px) | lg (24px) between sections |
| Navbar | md–lg (16–24px vertical) | xl (32px) between items |
| Hero section | 4xl–5xl (96–128px vertical) | xl (32px) between elements |
| Feature grid | 2xl (48px) section padding | xl (32px) gap |
 
---
 
## Output Format
 
```json
{
  "base_unit": "8px",
  "density_mode": "comfortable",
  "scale": {
    "2xs": "2px", "xs": "4px", "sm": "8px", "md": "16px",
    "lg": "24px", "xl": "32px", "2xl": "48px", "3xl": "64px",
    "4xl": "96px", "5xl": "128px"
  },
  "section_spacing": {
    "mobile": { "py": "48px", "px": "16px" },
    "tablet": { "py": "64px", "px": "32px" },
    "desktop": { "py": "96px", "px": "48px" }
  },
  "component_spacing": {
    "card_padding": "24px",
    "button_md": "8px 20px",
    "input_padding": "10px 14px",
    "grid_gap": "24px",
    "stack_default": "16px"
  }
}
```
 