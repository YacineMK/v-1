---
name: typography-scale
description: >
  Create a modular typography scale with size, weight, line-height, and font pairing decisions.
  Use this skill whenever fonts, type scales, heading sizes, body text, or typographic tokens
  need to be defined for a design system. Always trigger before assigning any font values —
  never pick fonts randomly. Must be used for every designer agent run. Supports Arabic + Latin
  dual-script requirements for DZ market projects.
---

# Typography Scale

Modular typography system generation for readable, harmonious, brand-aligned interfaces.

---

## Step 1 — Font Selection by Vibe

### Latin / French primary fonts

| Vibe | Heading font | Body font | Personality |
|---|---|---|---|
| `modern` | Inter, Geist, DM Sans | Inter, DM Sans | Clean, geometric, neutral |
| `minimal` | Instrument Serif, Playfair Display | Inter, Libre Baskerville | Editorial, refined |
| `luxury` | Cormorant Garamond, Abril Fatface | Jost, Lato | Elegant, high-fashion |
| `playful` | Nunito, Fredoka, Righteous | Nunito, Poppins | Rounded, friendly, fun |
| `corporate` | IBM Plex Sans, Sora | IBM Plex Sans | Structured, trustworthy |

### Arabic / Dual-script requirements (DZ market)
All fonts must support Arabic + Latin simultaneously.

| Vibe | Arabic font | Latin companion |
|---|---|---|
| `modern` | Cairo, IBM Plex Arabic | Inter, IBM Plex Sans |
| `minimal` | Tajawal | Inter |
| `luxury` | Scheherazade New | Cormorant Garamond |
| `playful` | Harmattan, Reem Kufi | Nunito |
| `corporate` | IBM Plex Arabic | IBM Plex Sans |

**Rule**: Always use `font-family: 'ArabicFont', 'LatinFont', sans-serif` — Arabic first for RTL.

---

## Step 2 — Size Scale (Perfect Fourth ratio: ×1.333)

Base = 16px (1rem)

```
xs:      12px  (0.75rem)   — caption, badge label, fine print
sm:      14px  (0.875rem)  — secondary body, helper text, meta
base:    16px  (1rem)      — primary body text
lg:      18px  (1.125rem)  — large body, card descriptions
xl:      20px  (1.25rem)   — sub-heading, section intro
2xl:     24px  (1.5rem)    — h3, card title
3xl:     30px  (1.875rem)  — h2, section heading
4xl:     36px  (2.25rem)   — h1 mobile
5xl:     48px  (3rem)      — h1 desktop
6xl:     60px  (3.75rem)   — display, hero heading desktop
7xl:     72px  (4.5rem)    — max display, luxury hero
```

### Mobile scale (scale down by 2 steps for headings):
- h1 mobile: 36px (4xl)
- h2 mobile: 24px (2xl)
- h3 mobile: 20px (xl)
- Display mobile: 48px (5xl)

---

## Step 3 — Weight Scale

```
thin:       100  — decorative only (luxury display)
light:      300  — large display, luxury subheadings
regular:    400  — body text, descriptions
medium:     500  — emphasized body, nav items, labels
semibold:   600  — subheadings, card titles, buttons
bold:       700  — headings, strong emphasis
extrabold:  800  — hero headings (playful, modern)
black:      900  — maximum impact display (playful only)
```

### Weight by vibe:
- `luxury`: light (300) for display, regular (400) for body — restraint = elegance
- `minimal`: regular (400) body, semibold (600) max — never bold
- `modern`: semibold (600) headings, regular (400) body
- `playful`: bold (700)–extrabold (800) headings, medium (500) body
- `corporate`: semibold (600) headings, regular (400) body

---

## Step 4 — Line Height & Letter Spacing

### Line Height
```
none:     1     — single-line UI elements (buttons, labels)
tight:    1.2   — large headings (h1, display)
snug:     1.3   — h2, h3
normal:   1.5   — body text (default)
relaxed:  1.6   — long-form reading
loose:    1.8   — Arabic body text (always use for Arabic)
```

**Arabic rule**: Arabic text always needs +0.2–0.3 more line-height than Latin equivalent.
Use `leading-loose` (1.8) minimum for any Arabic body text.

### Letter Spacing
```
tighter:  -0.04em  — large display headings (40px+)
tight:    -0.02em  — h1, h2
normal:    0       — body text
wide:     +0.02em  — subheadings, card titles
wider:    +0.05em  — uppercase labels, badges, captions
widest:   +0.1em   — all-caps short labels only
```

---

## Step 5 — Responsive Typography Breakpoints

```css
/* Mobile first */
.display: clamp(2.5rem, 8vw, 4.5rem)
.h1:      clamp(2rem,   6vw, 3.75rem)
.h2:      clamp(1.5rem, 4vw, 2.5rem)
.h3:      clamp(1.25rem,3vw, 1.875rem)
.body:    clamp(1rem,   2vw, 1.125rem)  /* never below 16px */
```

---

## Step 6 — Named Type Styles (Semantic Roles)

```
display-2xl: 7xl / light / tight / -0.04em      — hero, maximum impact
display-xl:  6xl / light–regular / tight / -0.02em — section hero
h1:          5xl / bold / tight / -0.02em
h2:          3xl / semibold / snug / -0.01em
h3:          2xl / semibold / snug / 0
h4:          xl  / semibold / normal / 0
h5:          lg  / semibold / normal / +0.01em
body-lg:     lg  / regular / relaxed / 0
body:        base / regular / normal / 0
body-sm:     sm  / regular / normal / 0
label:       sm  / medium / none / +0.05em       — ALL CAPS optional
caption:     xs  / regular / normal / +0.02em
code:        sm  / regular / normal / 0          — monospace font
```

---

## Output Format

```json
{
  "fonts": {
    "heading": "Cormorant Garamond",
    "body": "Jost",
    "arabic": "Scheherazade New",
    "mono": "JetBrains Mono"
  },
  "scale": {
    "xs": "0.75rem", "sm": "0.875rem", "base": "1rem",
    "lg": "1.125rem", "xl": "1.25rem", "2xl": "1.5rem",
    "3xl": "1.875rem", "4xl": "2.25rem", "5xl": "3rem",
    "6xl": "3.75rem", "7xl": "4.5rem"
  },
  "weights": {
    "heading": "300",
    "subheading": "400",
    "body": "400",
    "label": "500",
    "button": "500"
  },
  "line_heights": {
    "display": "1.2",
    "heading": "1.3",
    "body": "1.5",
    "arabic_body": "1.8"
  },
  "letter_spacing": {
    "display": "-0.04em",
    "heading": "-0.02em",
    "body": "0",
    "label": "0.05em"
  },
  "responsive": {
    "display": "clamp(2.5rem, 8vw, 4.5rem)",
    "h1": "clamp(2rem, 6vw, 3.75rem)",
    "h2": "clamp(1.5rem, 4vw, 2.5rem)"
  }
}
```