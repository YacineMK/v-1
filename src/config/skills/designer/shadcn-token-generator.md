---
name: shadcn-token-generator
description: >
  Generate complete shadcn/ui + Tailwind v4 configuration files from a resolved design system.
  Use this skill to produce globals.css with CSS custom properties, tailwind.config.ts,
  components.json for shadcn, and all custom token overrides. Always use after all other design
  system skills have run — this is the final code generation step that converts design decisions
  into actual config files. Produces a TweakCN-style custom component library config from scratch.
---
 
# shadcn Token Generator
 
Converts a fully resolved design system (colors, typography, spacing, radius, motion)
into complete, production-ready shadcn/ui + Tailwind v4 configuration files.
 
---
 
## Input Expected
 
This skill receives the resolved outputs from ALL previous design skills:
- Color system (HSL tokens, light + dark mode)
- Typography scale (fonts, sizes, weights)
- Spacing system (scale, component spacing)
- Design principles (radius, shadows, grid)
- Animation guidelines (durations, easings, effects)
- Dark mode rules (surface levels, glow)
 
---
 
## File 1 — `globals.css`
 
Generate the complete CSS file with all custom properties:
 
```css
@import "tailwindcss";
@import "tw-animate-css";
 
@custom-variant dark (&:is(.dark *));
 
@theme inline {
  /* ── RADIUS ─────────────────────────────── */
  --radius-sm:   calc(var(--radius) - 4px);
  --radius-md:   calc(var(--radius) - 2px);
  --radius-lg:   var(--radius);
  --radius-xl:   calc(var(--radius) + 4px);
  --radius-2xl:  calc(var(--radius) + 8px);
 
  /* ── COLORS (map from CSS vars to Tailwind) ── */
  --color-background:          var(--background);
  --color-foreground:          var(--foreground);
  --color-card:                var(--card);
  --color-card-foreground:     var(--card-foreground);
  --color-popover:             var(--popover);
  --color-popover-foreground:  var(--popover-foreground);
  --color-primary:             var(--primary);
  --color-primary-foreground:  var(--primary-foreground);
  --color-secondary:           var(--secondary);
  --color-secondary-foreground:var(--secondary-foreground);
  --color-muted:               var(--muted);
  --color-muted-foreground:    var(--muted-foreground);
  --color-accent:              var(--accent);
  --color-accent-foreground:   var(--accent-foreground);
  --color-destructive:         var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
  --color-border:              var(--border);
  --color-input:               var(--input);
  --color-ring:                var(--ring);
 
  /* ── TYPOGRAPHY ─────────────────────────── */
  --font-sans:   var(--font-body), system-ui, sans-serif;
  --font-heading:var(--font-heading), var(--font-sans);
  --font-mono:   var(--font-mono), monospace;
  --font-arabic: var(--font-arabic), var(--font-sans);
 
  /* ── SPACING ─────────────────────────────── */
  --spacing-2xs: 0.125rem;
  --spacing-xs:  0.25rem;
  --spacing-sm:  0.5rem;
  --spacing-md:  1rem;
  --spacing-lg:  1.5rem;
  --spacing-xl:  2rem;
  --spacing-2xl: 3rem;
  --spacing-3xl: 4rem;
  --spacing-4xl: 6rem;
  --spacing-5xl: 8rem;
 
  /* ── ANIMATION ───────────────────────────── */
  --duration-fast:      100ms;
  --duration-normal:    200ms;
  --duration-moderate:  300ms;
  --duration-slow:      400ms;
  --duration-deliberate:600ms;
  --ease-default:       cubic-bezier(0, 0, 0.2, 1);
  --ease-in:            cubic-bezier(0.4, 0, 1, 1);
  --ease-in-out:        cubic-bezier(0.4, 0, 0.2, 1);
  --ease-spring:        cubic-bezier(0.34, 1.56, 0.64, 1);
}
 
/* ── LIGHT MODE TOKENS ───────────────────── */
:root {
  --radius: [RESOLVED_VALUE];
 
  --background:         [H S% L%];
  --foreground:         [H S% L%];
  --card:               [H S% L%];
  --card-foreground:    [H S% L%];
  --popover:            [H S% L%];
  --popover-foreground: [H S% L%];
  --primary:            [H S% L%];
  --primary-foreground: [H S% L%];
  --secondary:          [H S% L%];
  --secondary-foreground:[H S% L%];
  --muted:              [H S% L%];
  --muted-foreground:   [H S% L%];
  --accent:             [H S% L%];
  --accent-foreground:  [H S% L%];
  --destructive:        [H S% L%];
  --destructive-foreground:[H S% L%];
  --border:             [H S% L%];
  --input:              [H S% L%];
  --ring:               [H S% L%];
 
  /* Surface elevation (for dark-mode-first luxury) */
  --surface-0: [H S% L%];
  --surface-1: [H S% L%];
  --surface-2: [H S% L%];
  --surface-3: [H S% L%];
 
  /* Brand glow (dark mode CTA effect) */
  --glow-primary: 0 0 32px hsl([brand-H] [brand-S%] 60% / 0.2);
 
  /* Shadows */
  --shadow-sm:      0 1px 3px hsl(0 0% 0% / 0.08);
  --shadow-md:      0 4px 12px hsl(0 0% 0% / 0.10);
  --shadow-lg:      0 8px 24px hsl(0 0% 0% / 0.12);
  --shadow-xl:      0 20px 60px hsl(0 0% 0% / 0.15);
}
 
/* ── DARK MODE TOKENS ────────────────────── */
.dark {
  --background:         [dark H S% L%];
  --foreground:         [dark H S% L%];
  --card:               [dark H S% L%];
  --card-foreground:    [dark H S% L%];
  --popover:            [dark H S% L%];
  --popover-foreground: [dark H S% L%];
  --primary:            [dark H S% L%];  /* LIGHTER than light mode */
  --primary-foreground: [dark H S% L%];
  --secondary:          [dark H S% L%];
  --secondary-foreground:[dark H S% L%];
  --muted:              [dark H S% L%];
  --muted-foreground:   [dark H S% L%];
  --accent:             [dark H S% L%];
  --accent-foreground:  [dark H S% L%];
  --destructive:        [dark H S% L%];
  --destructive-foreground:[dark H S% L%];
  --border:             [dark H S% L%];
  --input:              [dark H S% L%];
  --ring:               [dark H S% L%];
 
  --surface-0: [dark H S% L% level-0];
  --surface-1: [dark H S% L% level-1];
  --surface-2: [dark H S% L% level-2];
  --surface-3: [dark H S% L% level-3];
 
  --shadow-sm: 0 0 0 1px hsl([dark-H] [dark-S%] 18%);
  --shadow-md: 0 4px 12px hsl(0 0% 0% / 0.4);
  --shadow-lg: 0 8px 24px hsl(0 0% 0% / 0.5);
}
 
/* ── BASE STYLES ─────────────────────────── */
@layer base {
  * {
    @apply border-border;
  }
  body {
    @apply bg-background text-foreground;
    font-family: var(--font-sans);
    font-feature-settings: "rlig" 1, "calt" 1;
  }
  [dir="rtl"] body {
    font-family: var(--font-arabic);
  }
 
  /* ── SCROLL REVEAL ANIMATION ── */
  @keyframes reveal-up {
    from { opacity: 0; transform: translateY(24px); }
    to   { opacity: 1; transform: translateY(0); }
  }
  @keyframes reveal-fade {
    from { opacity: 0; }
    to   { opacity: 1; }
  }
  @keyframes float {
    0%, 100% { transform: translateY(0); }
    50%       { transform: translateY(-6px); }
  }
  @keyframes brand-glow-pulse {
    0%, 100% { box-shadow: var(--glow-primary); }
    50%       { box-shadow: none; }
  }
 
  .animate-reveal-up {
    animation: reveal-up var(--duration-slow) var(--ease-default) both;
  }
  .animate-reveal-fade {
    animation: reveal-fade var(--duration-deliberate) var(--ease-default) both;
  }
  .animate-float {
    animation: float 3s var(--ease-in-out) infinite;
  }
  .animate-glow-pulse {
    animation: brand-glow-pulse 2s var(--ease-in-out) infinite;
  }
}
```
 
---
 
## File 2 — `components.json`
 
```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "default",
  "rsc": true,
  "tsx": true,
  "tailwind": {
    "config": "tailwind.config.ts",
    "css": "app/globals.css",
    "baseColor": "[RESOLVED_BASE_COLOR: slate|gray|zinc|neutral|stone]",
    "cssVariables": true,
    "prefix": ""
  },
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils",
    "ui": "@/components/ui",
    "lib": "@/lib",
    "hooks": "@/hooks"
  },
  "iconLibrary": "lucide"
}
```
 
**Base color selection by vibe:**
- `luxury` → `stone` (warm neutrals)
- `minimal` → `zinc` (cool neutrals)
- `modern` → `slate` (slightly blue-gray)
- `playful` → `neutral` (balanced)
- `corporate` → `slate`
 
---
 
## File 3 — Custom Component Overrides
 
For each shadcn component, generate the CSS class overrides that apply the design system.
Format as a `@layer components` block:
 
```css
@layer components {
 
  /* ── BUTTON ─────────── */
  .btn-primary {
    @apply bg-primary text-primary-foreground;
    border-radius: var(--radius);
    padding: [from spacing system];
    transition: all var(--duration-normal) var(--ease-default);
  }
  .btn-primary:hover {
    filter: brightness(1.05);
    transform: scale(1.02);
  }
 
  /* ── CARD ───────────── */
  .card-base {
    @apply bg-card text-card-foreground;
    border-radius: calc(var(--radius) + 4px);
    border: 1px solid hsl(var(--border));
    box-shadow: var(--shadow-sm);
    transition: box-shadow var(--duration-normal) var(--ease-default),
                transform var(--duration-normal) var(--ease-default);
  }
  .card-base:hover {
    box-shadow: var(--shadow-md);
    transform: translateY(-2px);
  }
 
  /* ── INPUT ──────────── */
  .input-base {
    @apply bg-background text-foreground;
    border: 1px solid hsl(var(--border));
    border-radius: var(--radius);
    transition: border-color var(--duration-fast) var(--ease-default);
  }
  .input-base:focus {
    border-color: hsl(var(--ring));
    outline: none;
    box-shadow: 0 0 0 2px hsl(var(--ring) / 0.2);
  }
 
  /* ── BADGE ──────────── */
  .badge-base {
    border-radius: calc(var(--radius) - 2px);
    /* playful vibe: border-radius: 9999px */
  }
 
  /* ── SECTION ────────── */
  .section-base {
    padding-block: var(--spacing-4xl);
    padding-inline: var(--spacing-2xl);
    max-width: [RESOLVED_MAX_WIDTH];
    margin-inline: auto;
  }
}
```
 
---
 
## Output Format (JSON)
 
Return the full config as a structured JSON with all three files as strings:
 
```json
{
  "files": {
    "globals_css": "/* full CSS content as string */",
    "components_json": "{ /* full JSON content as string */ }",
    "component_overrides_css": "/* full @layer components CSS */"
  },
  "shadcn_base_color": "slate",
  "font_imports": [
    "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
    "https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;500;600;700&display=swap"
  ],
  "tailwind_plugins": [],
  "notes": "Any deviations from standard shadcn defaults explained here"
}
```
 