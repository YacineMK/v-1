---
name: dark-mode-design
description: >
  Apply dark mode only if explicitly requested. Light/white mode is the PRIMARY design target.
  Dark mode is NOT color inversion — it is a separate surface elevation system.
  Only implement if user requests dark mode or dark-first design explicitly.
---

# Dark Mode Design (Conditional — Light Mode Primary)

⚠️ **Only build if dark_mode: true in project_spec. Default: light/white mode only.**

## Core Principle: Elevation Through Lightness

Higher surfaces = lighter background (not shadows):
```
Level 0 (page bg):   HSL(H S% 6–8%)   ← darkest
Level 1 (cards):     HSL(H S% 10–12%) ← +3–4%
Level 2 (modals):    HSL(H S% 14–16%) ← +4%
Level 3 (tooltips):  HSL(H S% 18–20%) ← +4%
```
Rule: each step = +3–4% lightness · never jump >6% · never pure black · never pure white text.

## Dark Mode Color Rules

Text: primary neutral-50 (L 96%) · secondary neutral-300 (L 78%) · muted neutral-500 (L 52%)

Brand colors go LIGHTER on dark:
```
Formula: dark_primary_L = light_primary_L + 20–25%
Example: light brand-600 (L 42%) → dark brand-400 (L 64%)
```

Borders: default HSL(H S% 18–20%) · hover HSL(H S% 25%) · emphasis HSL(H S% 30%)
Never same color as card background — always +6–8% difference.

## Shadow System

Light mode: opacity-based shadows (0 4px 12px hsl(0 0% 0% / 0.10))
Dark mode: glow-based shadows from brand hue

```
sm:         0 0 0 1px hsl(H S% 20%)
md:         0 4px 12px hsl(0 0% 0% / 0.4)
lg:         0 0 0 1px hsl(H S% 22%), 0 8px 24px hsl(0 0% 0% / 0.5)
brand-glow: 0 0 32px hsl(brand-H brand-S% 60% / 0.2)  ← primary CTA only, max 1 per page
```

## Component Adaptations on Dark

| Component | Dark treatment |
|---|---|
| Card | bg Level-1 · border +2% lighter than bg · shadow: sm glow |
| Input | bg Level-1 · border Level-2 · focus ring brand-400 |
| Button primary | bg brand-400 · text neutral-950 (dark text on light brand) |
| Button secondary | bg Level-2 · text neutral-200 · border Level-3 |
| Button ghost | no bg · text neutral-300 · hover bg Level-1 |
| Navbar | bg Level-1 + backdrop-blur-md · border-b Level-2 |
| Sheet (cart/nav) | bg Level-1 · border Level-2 |

## Vibe-Specific Light Mode (PRIMARY)

| Vibe | Light default | Background | Text Color |
|---|---|---|---|
| luxury | YES (light-first) | near-white HSL(H 5% 98%) with hint of brand | neutral-900 · brand accents |
| modern | YES (light-first) | clean white HSL(0 0% 100%) or slight tint | neutral-950 |
| minimal | YES (light-first) | off-white HSL(H 10% 97%) | neutral-900 |
| playful | YES (light-first) | white with soft accent tint HSL(H S% 98%) | neutral-950 |
| corporate | YES (light-first) | professional white HSL(220 10% 98%) | neutral-900 |

## Vibe-Specific Dark Mode Rules (ONLY if dark_mode: true)

| Vibe | Dark available | Background | Special |
|---|---|---|---|
| luxury | YES | HSL(H 15% 5%) very dark warm | brand-glow on CTA · gold border on cards |
| modern | OPTIONAL | HSL(220 15% 7%) blue-tinted | subtle card gradient Level-1→Level-1+2% |
| minimal | NO | — | Never implement dark for minimal vibe |
| playful | OPTIONAL | HSL(H 20% 8%) brand hint | vivid borders brand-color 30% opacity on cards |
| corporate | OPTIONAL | HSL(220 12% 7%) cool | strict hierarchy · no glow effects |

## Output Format

```json
{
  "dark_default": false,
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
    "primary_button": "bg brand-400, text neutral-950",
    "card": "bg level_1, border +8% lighter than bg",
    "input": "bg level_1, border level_2",
    "navbar": "bg level_1 + backdrop-blur"
  }
}
```