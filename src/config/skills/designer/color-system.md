---
name: color-system
description: >
  Use this skill to generate a complete HSL-based color system for a UI project. Trigger whenever
  a design system needs color tokens, palette generation, semantic color roles, dark mode colors,
  brand color derivation, or color contrast validation. Always use this skill before generating
  any design tokens — never invent color values without following these rules. Use for any vibe:
  modern, minimal, luxury, playful, corporate.
---

# Color System

Generates a complete, mathematically coherent HSL color system with semantic roles,
light/dark mode tokens, and brand personality baked into every decision.

---

## Step 1 — Derive Brand Hue from Vibe + Industry

Every palette starts from ONE anchor hue. Derive it from the vibe × industry intersection:

| Vibe | Beauty | Tech | Fashion | Fitness | Food | Education |
|---|---|---|---|---|---|---|
| `modern` | 330–350 (rose) | 220–240 (blue) | 200–220 (slate) | 15–25 (orange) | 25–35 (amber) | 210–230 (indigo) |
| `minimal` | 340–355 (blush) | 215–225 (steel) | 0–10 (warm gray) | 20–30 (terra) | 30–40 (sand) | 220–235 (cool) |
| `luxury` | 280–300 (violet) | 240–260 (deep indigo) | 35–45 (gold) | 345–355 (crimson) | 45–55 (champagne) | 250–265 (sapphire) |
| `playful` | 350–10 (coral) | 180–200 (cyan) | 150–170 (mint) | 355–15 (red) | 25–40 (warm orange) | 160–180 (teal) |
| `corporate` | 210–225 (blue) | 220–235 (navy) | 200–215 (slate) | 215–230 (blue) | 180–200 (teal) | 215–230 (blue) |

---

## Step 2 — Build the Full Palette from Anchor Hue

From anchor hue H, generate the full scale. All values in HSL format: `H S% L%`

### Brand Scale (10 steps)
```
50:  H  saturation×0.3  97%   ← near white tint
100: H  saturation×0.4  94%
200: H  saturation×0.5  87%
300: H  saturation×0.7  76%
400: H  saturation×0.85 64%
500: H  saturation       52%   ← base brand color
600: H  saturation×1.05 42%
700: H  saturation×1.1  33%
800: H  saturation×1.1  23%
900: H  saturation×1.1  15%
950: H  saturation×1.0  10%   ← near black shade
```

### Saturation by vibe:
- `luxury` → 70–85% (rich, saturated)
- `modern` → 55–70% (confident)
- `minimal` → 20–40% (muted, desaturated)
- `playful` → 75–90% (vibrant)
- `corporate` → 50–65% (trustworthy)

### Neutral Scale (always cool-shifted by +5–10° from brand hue)
Same 10-step structure but S = 8–15% (near-gray)

### Semantic Colors
Generate independently from brand:
- `success`: H=142, S=70%, scale 50→950
- `warning`: H=38, S=90%, scale 50→950
- `error`: H=0, S=75%, scale 50→950
- `info`: H=200, S=70%, scale 50→950

---

## Step 3 — Assign Semantic Roles (CSS Variables)

Map scale values to semantic roles for light mode:

```
--background:        neutral-50  (page background)
--foreground:        neutral-950 (primary text)
--card:              neutral-50  (card surface)
--card-foreground:   neutral-950
--popover:           neutral-50
--popover-foreground:neutral-950
--primary:           brand-600   (main CTA, buttons)
--primary-foreground:neutral-50
--secondary:         neutral-100 (secondary surfaces)
--secondary-foreground: neutral-900
--muted:             neutral-100 (disabled, placeholder areas)
--muted-foreground:  neutral-500
--accent:            brand-100   (hover states, highlights)
--accent-foreground: brand-900
--destructive:       error-600
--destructive-foreground: neutral-50
--border:            neutral-200
--input:             neutral-200
--ring:              brand-500
```

### Adjustments by vibe:
- `luxury`: `--primary` = brand-700 (darker, more weight), `--background` = neutral-950 (dark base), swap to dark-default
- `minimal`: `--primary` = brand-500, `--border` = neutral-150 (very subtle)
- `playful`: `--primary` = brand-500, `--accent` = complementary hue (H+120°) at 400
- `corporate`: `--primary` = brand-700, `--ring` uses 3px width

---

## Step 4 — Dark Mode Token Derivation

Dark mode is NOT just inverting light mode. Follow these rules:

```
--background:        neutral-950  ← near-black, NOT pure black
--foreground:        neutral-50
--card:              neutral-900  ← slightly lighter than bg for layering
--card-foreground:   neutral-100
--primary:           brand-400    ← LIGHTER than light mode primary (maintains contrast)
--primary-foreground:neutral-950
--secondary:         neutral-800
--secondary-foreground: neutral-200
--muted:             neutral-800
--muted-foreground:  neutral-400
--accent:            brand-900    ← dark tint of brand
--accent-foreground: brand-100
--border:            neutral-800  ← subtle but visible
--input:             neutral-800
--ring:              brand-400
```

### Dark mode rules:
- Never use pure black (#000) for backgrounds — use neutral-950 (HSL: H 10% 5–7%)
- Never use pure white for text — use neutral-50 (HSL: H 5% 97–98%)
- Surfaces must layer: bg → card → popover each 3–5% lighter
- Colored elements go LIGHTER on dark (brand-400 instead of brand-600)
- Borders become more transparent, not brighter

---

## Step 5 — Contrast Validation

Before finalizing, check all text/background pairs:
- Body text on background: minimum **4.5:1** (WCAG AA)
- Large text / headings: minimum **3:1**
- Interactive elements (buttons): minimum **3:1** for border/background
- Placeholder text on input: minimum **3:1**

Formula for HSL contrast estimate:
- Light L% = 97–80 → relative luminance ≈ 0.85–0.60
- Mid L% = 52–40 → relative luminance ≈ 0.20–0.13
- Dark L% = 15–5 → relative luminance ≈ 0.02–0.005

If contrast fails → shift lightness of the token by ±5% until it passes.

---

## Output Format

```json
{
  "anchor_hue": 220,
  "saturation": 65,
  "vibe_rationale": "Modern tech — confident blue, mid saturation",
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