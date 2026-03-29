---
name: spacing-system
description: >
  Create consistent spacing tokens with contextual application rules.
  Always trigger before any layout or component spacing. Never use arbitrary values.
---

# Spacing System

## Base Unit

- luxury · minimal → 4px base (refined, tighter)
- modern · corporate → 8px base (standard)
- playful → 8px base with +1 step generosity throughout

## Scale

```
2xs:  2px   (0.125rem) — hairline, icon nudges
xs:   4px   (0.25rem)  — badge internal, tight icon padding
sm:   8px   (0.5rem)   — input internal, list gap, tag padding
md:   16px  (1rem)     — default component padding, button padding
lg:   24px  (1.5rem)   — card padding, section internal gap
xl:   32px  (2rem)     — section padding mobile, component stack gap
2xl:  48px  (3rem)     — section padding desktop, hero padding
3xl:  64px  (4rem)     — large section, page breathing
4xl:  96px  (6rem)     — hero top padding, full-bleed section
5xl:  128px (8rem)     — max section padding for luxury/minimal
```

## Density Modes

| Vibe | Mode | Adjustment |
|---|---|---|
| luxury · minimal | Spacious | +1 step throughout |
| modern · corporate | Comfortable | default scale |
| playful | Comfortable+ | generous internal, tighter external |

## Section Spacing by Breakpoint

```
Mobile  <640px:   py-12 (48px)  px-4 (16px)
Tablet  640–1024: py-16 (64px)  px-8 (32px)
Desktop >1024px:  py-24 (96px)  px-12 (48px)
Wide    >1280px:  py-32 (128px) px-16 (64px)
```

Luxury/minimal: add one extra step (py-32 desktop, py-40 wide).

## Component-Level Spacing

| Component | Padding | Internal gap |
|---|---|---|
| Button sm | 6px 12px | — |
| Button md | 8px 20px | — |
| Button lg | 12px 28px | — |
| Card | 24px (lg) | 16px between elements |
| Input | 8–12px vertical · 12–16px horizontal | — |
| Badge | 2px 8px | — |
| Modal | 32px (xl) | 24px between sections |
| Navbar | 16–24px vertical | 32px between items |
| Hero section | 96–128px vertical | 32px between elements |
| Feature grid | 48px section padding | 32px gap |
| Footer | 48px top · 32px bottom | 32px between columns |
| Cart sheet items | 16px padding | 12px gap between items |

## Grid Gaps

```
Compact (data/tables):   8px  (sm)
Standard card grid:      24px (lg)
Feature section:         32px (xl)
Bento grid:              32–48px (xl–2xl)
Footer columns:          32px (xl)
```

## Stack Rules

```
Micro stack:   4px  — label + input
Tight stack:   8px  — list items, icon + text
Default stack: 16px — form fields, card elements
Section stack: 24–32px — content blocks on page
Page stack:    48–64px — page sections
Hero stack:    32px — badge → h1 → subtext → CTA
```

## Output Format

```json
{
  "base_unit": "8px",
  "density": "comfortable",
  "scale": {
    "2xs": "2px", "xs": "4px", "sm": "8px", "md": "16px",
    "lg": "24px", "xl": "32px", "2xl": "48px",
    "3xl": "64px", "4xl": "96px", "5xl": "128px"
  },
  "section_spacing": {
    "mobile":   { "py": "48px", "px": "16px" },
    "tablet":   { "py": "64px", "px": "32px" },
    "desktop":  { "py": "96px", "px": "48px" },
    "wide":     { "py": "128px", "px": "64px" }
  },
  "component_spacing": {
    "card_padding": "24px",
    "button_md": "8px 20px",
    "input_padding": "10px 14px",
    "grid_gap": "24px",
    "stack_default": "16px",
    "hero_stack": "32px",
    "footer_col_gap": "32px"
  }
}
```