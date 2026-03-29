---
name: color-system
description: >
  Generate distinctive OKLCH color palettes that match the website's vibe and personality.
  Be creative: choose unexpected color combinations, bold primary colors, or subtle earth tones based on brand intent.
  OKLCH format ONLY: oklch(L C H) where L=lightness, C=chroma, H=hue.
  Light mode is primary. Dark mode only if project_spec.dark_mode: true.
  Your palette should make the website memorable.
---

# Color System — Creative OKLCH Palettes

## Reference: OKLCH Color Space

```
oklch(L C H)
  L = Lightness   0 (black) → 1 (white)
  C = Chroma      0 (gray) → ~0.37 (vivid colors)
  H = Hue angle   0–360° (Red 0 · Yellow 60 · Green 120 · Blue 240 · Violet 300)

HUE QUICK REFERENCE:
  0/360=Red · 30=Orange · 60=Yellow · 90=Lime
  120=Green · 150=Cyan · 180=Teal · 210=Sky
  240=Blue · 270=Violet · 300=Magenta

SATURATION TIPS:
  - Pure gray/neutral: C = 0 or very low (0–0.01)
  - Muted/pastel:      C = 0.08–0.12
  - Normal/standard:   C = 0.15–0.20
  - Vivid/saturated:   C = 0.25–0.37
```

## Step 1 — Anchor Hue from Vibe × Industry

| Vibe | Beauty | Tech | Fashion | Fitness | Food | Education |
|---|---|---|---|---|---|---|
| modern | 330–350 | 220–240 | 200–220 | 15–25 | 25–35 | 210–230 |
| minimal | 340–355 | 215–225 | 0–10 | 20–30 | 30–40 | 220–235 |
| luxury | 280–300 | 240–260 | 35–45 | 345–355 | 45–55 | 250–265 |
| playful | 350–10 | 180–200 | 150–170 | 355–15 | 25–40 | 160–180 |
| corporate | 210–225 | 220–235 | 200–215 | 215–230 | 180–200 | 215–230 |

## Step 2 — Brand Chroma & Lightness by Vibe

```
Chroma (saturation equivalent):
  luxury:     0.12–0.18   (refined, not garish)
  modern:     0.15–0.22   (vibrant but professional)
  minimal:    0.08–0.12   (subtle, desaturated)
  playful:    0.22–0.30   (bold, energetic)
  corporate:  0.12–0.18   (trustworthy, balanced)

Lightness for brand color scale (from darkest to lightest):
  800: L = 0.30–0.40 (dark variant)
  700: L = 0.40–0.50 (darker)
  600: L = 0.50–0.60 (base/standard)
  500: L = 0.60–0.70 (lighter)
  400: L = 0.70–0.80 (light)
  300: L = 0.80–0.90 (very light)
  200: L = 0.90–0.95 (pale)
  100: L = 0.95–0.98 (almost white)
```

## Step 3 — Light Mode Semantic Roles (ALWAYS generate in OKLCH)

Clean, bright, accessible colors for white/light background:

```
--background:          oklch(0.98 0.01 0)     ← near-white
--foreground:          oklch(0.15 0.02 220)   ← near-black + slight blue tint
--card:                oklch(0.99 0.01 0)     ← slightly brighter than background
--card-foreground:     neutral-950
--primary:             brand-600
--primary-foreground:  neutral-50
--secondary:           neutral-100
--secondary-foreground:neutral-900
--muted:               neutral-100
--muted-foreground:    neutral-500
--accent:              brand-100
--accent-foreground:   brand-900
--destructive:         error-600
--destructive-foreground: neutral-50
--border:              neutral-200
--input:               neutral-200
--ring:                brand-500
--popover:             neutral-50
--popover-foreground:  neutral-950
```

Vibe adjustments:
- luxury → --primary: brand-700 · --background: neutral-950 (dark-first)
- minimal → --primary: brand-500 · --border: neutral-150
- playful → --accent: complementary hue (H+120°) at 400

## Step 4 — Dark Mode Tokens (ONLY if dark_mode: true in project_spec)

Skip this step if dark_mode: false (default). If dark mode requested:

```
--background:          neutral-950  ← never pure black
--foreground:          neutral-50
--card:                neutral-900  ← +3% lighter than bg
--primary:             brand-400    ← LIGHTER than light (dark_L = light_L + 20–25%)
--primary-foreground:  neutral-950
--secondary:           neutral-800
--secondary-foreground:neutral-200
--muted:               neutral-800
--muted-foreground:    neutral-400
--accent:              brand-900
--accent-foreground:   brand-100
--border:              neutral-800
--input:               neutral-800
--ring:                brand-400
```

Surface elevation in dark mode (each level +3–4% lightness):
```
--surface-0: H S% 6%   ← page bg
--surface-1: H S% 10%  ← cards
--surface-2: H S% 14%  ← popovers/modals
--surface-3: H S% 18%  ← tooltips/menus
```

## Step 5 — Contrast Validation
Body text on bg: min 4.5:1 (WCAG AA) · Headings: min 3:1 · Buttons: min 3:1
If fail → shift lightness ±5% until pass.

## Output Format

```json
{
  "anchor_hue": 220,
  "saturation": 65,
  "light_mode": {
    "--background": "220 20% 98%",
    "--foreground": "220 15% 8%",
    "--primary": "220 65% 42%",
    "--primary-foreground": "220 20% 98%",
    "--secondary": "220 10% 94%",
    "--secondary-foreground": "220 15% 15%",
    "--muted": "220 10% 94%",
    "--muted-foreground": "220 10% 45%",
    "--accent": "220 65% 90%",
    "--accent-foreground": "220 65% 20%",
    "--destructive": "0 75% 55%",
    "--destructive-foreground": "0 0% 98%",
    "--border": "220 15% 88%",
    "--input": "220 15% 88%",
    "--ring": "220 65% 52%",
    "--card": "220 20% 98%",
    "--card-foreground": "220 15% 8%",
    "--popover": "220 20% 98%",
    "--popover-foreground": "220 15% 8%"
  },
  "dark_mode": {
    "--background": "220 15% 6%",
    "--foreground": "220 10% 96%",
    "--primary": "220 65% 62%",
    "--primary-foreground": "220 15% 6%",
    "--secondary": "220 10% 14%",
    "--secondary-foreground": "220 10% 86%",
    "--muted": "220 10% 14%",
    "--muted-foreground": "220 10% 52%",
    "--accent": "220 65% 16%",
    "--accent-foreground": "220 65% 80%",
    "--destructive": "0 70% 48%",
    "--destructive-foreground": "0 0% 98%",
    "--border": "220 10% 18%",
    "--input": "220 10% 18%",
    "--ring": "220 65% 60%",
    "--card": "220 15% 9%",
    "--card-foreground": "220 10% 94%",
    "--popover": "220 15% 9%",
    "--popover-foreground": "220 10% 94%"
  }
}
```