---
name: dark-mode-design
description: >
  Apply dark mode design principles to generate correct dark mode color tokens, surface layering,
  shadow systems, and component adaptations. Use this skill whenever dark mode tokens need to be
  defined, a design system needs both light and dark variants, or components need dark mode
  adaptations. Always use alongside color-system — dark mode is not a color inversion, it is a
  completely different surface layering system. Never skip for luxury or modern vibes.
---

# Dark Mode Design

Dark mode is a distinct visual layer — not a color inversion.
This skill defines the rules for surface hierarchy, shadow behavior,
color adjustments, and component-specific dark mode overrides.

---

## Core Principle: Elevation Through Lightness

In dark mode, higher surfaces are LIGHTER, not through shadows, but through background color:

```
Level 0 (page background):  HSL(H S% 6–8%)   ← darkest
Level 1 (cards, panels):    HSL(H S% 10–12%)  ← +3–4% lighter
Level 2 (popovers, modals): HSL(H S% 14–16%)  ← +4% lighter
Level 3 (tooltips, menus):  HSL(H S% 18–20%)  ← +4% lighter
Level 4 (floating):         HSL(H S% 22–24%)  ← topmost
```

**Rule**: Each elevation step = +3–4% lightness. Never jump more than 6% at once.
**Rule**: Never use pure black (#000000 or hsl(0 0% 0%)) for background.
**Rule**: Never use pure white for text on dark — use hsl(H S% 94–97%).

---

## Dark Mode Color Rules

### Text colors on dark
```
Primary text:    neutral-50  (L% 96–97%) — headings, body
Secondary text:  neutral-300 (L% 75–80%) — descriptions, meta
Muted text:      neutral-500 (L% 50–55%) — placeholders, disabled
Disabled text:   neutral-700 (L% 30–35%) — greyed out content
```

### Brand colors on dark
**ALWAYS go lighter on dark than on light:**
```
light mode primary: brand-600 (L% 42%)
dark mode primary:  brand-400 (L% 64%)  ← +22% lighter to maintain contrast
```

Apply this formula: `dark_primary_L = light_primary_L + 20–25%`

### Border on dark
```
Default border:   HSL(H S% 18–20%)  — subtle, barely visible
Interactive border: HSL(H S% 25%)   — on hover/focus
Emphasis border:  HSL(H S% 30%)    — cards that need definition
```

Never use the same border color as the card background — always +6–8% difference.

---

## Shadow System for Dark Mode

Shadows become almost invisible in dark mode — use glow instead.

### Light mode shadows:
```
sm:   0 1px 2px hsl(0 0% 0% / 0.05)
md:   0 4px 6px hsl(0 0% 0% / 0.07), 0 2px 4px hsl(0 0% 0% / 0.06)
lg:   0 10px 15px hsl(0 0% 0% / 0.10), 0 4px 6px hsl(0 0% 0% / 0.05)
xl:   0 20px 25px hsl(0 0% 0% / 0.10), 0 8px 10px hsl(0 0% 0% / 0.04)
2xl:  0 25px 50px hsl(0 0% 0% / 0.25)
```

### Dark mode shadows (glow-based):
```
sm:   0 0 0 1px hsl(H S% 20%)
md:   0 4px 12px hsl(H S% 0% / 0.4)
lg:   0 0 0 1px hsl(H S% 22%), 0 8px 24px hsl(H S% 0% / 0.5)
xl:   0 0 24px hsl(brand-H brand-S% 50% / 0.15)
brand-glow: 0 0 32px hsl(brand-H brand-S% 60% / 0.2)  ← use on primary CTA
```

**Brand glow rule**: Only use brand glow on the primary CTA button in dark mode.
Creates the "glowing button" effect. Max 1 element per page.

---

## Component Dark Mode Adaptations

### Cards
```
background:   var(--card)        (Level 1 surface)
border:       1px solid var(--border)
shadow:       dark mode sm shadow
hover state:  background shifts to Level 2, border brightens
```

### Input fields
```
background:   Level 1 (slightly lighter than page)
border:       var(--border) default, var(--ring) on focus
text:         var(--foreground)
placeholder:  var(--muted-foreground)
focus ring:   var(--ring) with ring-offset set to background color
```

### Buttons on dark
```
Primary:    background: brand-400 (lighter), text: neutral-950 (dark)
Secondary:  background: Level 2, text: neutral-200, border: Level 3
Ghost:      no background, text: neutral-300, hover: Level 1 bg
Destructive: error-500 bg, white text — slightly less saturated than light
```

### Navigation bar on dark
```
background: Level 1 with backdrop-blur-md
border-bottom: 1px solid var(--border)
logo: use light variant of logo asset
```

---

## Dark Mode Image Treatment

### Photos/product images:
- Wrap in subtle dark overlay: `::after { background: hsl(0 0% 0% / 0.1) }`
- Reduces harsh brightness contrast

### SVG icons:
- Switch fill from `currentColor` to ensure they use foreground token
- Never hardcode `fill="#000"` — will be invisible on dark

### Gradients:
```
Light mode: linear-gradient(to bottom, white, transparent)
Dark mode:  linear-gradient(to bottom, hsl(H S% 6%), transparent)
```
Always match gradient start to actual background color.

---

## Vibe-Specific Dark Mode Rules

### `luxury`:
- Dark mode is the DEFAULT mode (dark-first design)
- Background: HSL(H 15% 5%) — very dark, slightly warm
- Use brand glow on primary CTA
- Cards: HSL(H 12% 9%) with gold border: `1px solid hsl(45 60% 40% / 0.3)`
- Text hierarchy: white → gold → muted

### `modern`:
- Both modes equal quality
- Slightly blue-tinted background: HSL(220 15% 7%)
- Cards have subtle gradient: Level 1 → Level 1 +2%

### `minimal`:
- Dark mode uses near-neutral background with almost no saturation
- Background: HSL(H 5% 8%) — desaturated dark
- Borders extremely subtle: 1px solid hsl(0 0% 16%)

### `playful`:
- Dark mode background: deep but with a hint of brand color
- Background: HSL(H 20% 8%)
- Cards: vivid borders using brand color at 30% opacity
- More saturated than other vibes in dark mode

### `corporate`:
- Cool dark background: HSL(220 12% 7%)
- Strict surface hierarchy, no glow effects
- High contrast text, minimal decoration

---

## Output Format

```json
{
  "dark_mode_defaults": "luxury",
  "surface_levels": {
    "level_0": "220 15% 6%",
    "level_1": "220 14% 10%",
    "level_2": "220 13% 14%",
    "level_3": "220 12% 18%"
  },
  "shadows": {
    "sm": "0 0 0 1px hsl(220 15% 18%)",
    "md": "0 4px 12px hsl(0 0% 0% / 0.4)",
    "brand_glow": "0 0 32px hsl(220 65% 60% / 0.2)"
  },
  "adaptations": {
    "primary_button": "background: brand-400, text: neutral-950",
    "card": "background: level_1, border: level_3",
    "input": "background: level_1, border: level_2"
  }
}
```