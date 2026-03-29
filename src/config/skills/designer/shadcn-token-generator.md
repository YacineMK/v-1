---
name: shadcn-token-generator
description: >
  Generate complete shadcn/ui + Tailwind v4 config files from resolved design system.
  Produces globals.css (with scroll reveal keyframes), components.json, and component overrides.
  Final step — runs after all other design skills complete.
---

# shadcn Token Generator

Converts resolved design system → production-ready shadcn/ui + Tailwind v4 config files.

## Input Required
All resolved outputs from: color-system · typography-scale · spacing-system · design-principles · animation-guidelines · dark-mode-design

## File 1 — globals.css

```css
@import "tailwindcss";
@import "tw-animate-css";

@custom-variant dark (&:is(.dark *));

@theme inline {
  --radius-sm:  calc(var(--radius) - 4px);
  --radius-md:  calc(var(--radius) - 2px);
  --radius-lg:  var(--radius);
  --radius-xl:  calc(var(--radius) + 4px);

  --color-background:           var(--background);
  --color-foreground:           var(--foreground);
  --color-card:                 var(--card);
  --color-card-foreground:      var(--card-foreground);
  --color-popover:              var(--popover);
  --color-popover-foreground:   var(--popover-foreground);
  --color-primary:              var(--primary);
  --color-primary-foreground:   var(--primary-foreground);
  --color-secondary:            var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted:                var(--muted);
  --color-muted-foreground:     var(--muted-foreground);
  --color-accent:               var(--accent);
  --color-accent-foreground:    var(--accent-foreground);
  --color-destructive:          var(--destructive);
  --color-border:               var(--border);
  --color-input:                var(--input);
  --color-ring:                 var(--ring);

  --font-sans:    var(--font-body), system-ui, sans-serif;
  --font-heading: var(--font-heading), var(--font-sans);
  --font-mono:    var(--font-mono), monospace;

  --duration-fast:       100ms;
  --duration-normal:     200ms;
  --duration-moderate:   300ms;
  --duration-slow:       400ms;
  --duration-deliberate: 600ms;
  --ease-default:   cubic-bezier(0, 0, 0.2, 1);
  --ease-in:        cubic-bezier(0.4, 0, 1, 1);
  --ease-in-out:    cubic-bezier(0.4, 0, 0.2, 1);
  --ease-spring:    cubic-bezier(0.34, 1.56, 0.64, 1);
  --ease-decelerate:cubic-bezier(0.16, 1, 0.3, 1);
}

:root {
  --radius: [RESOLVED];
  --background: [H S% L%];   /* ALL tokens resolved — ZERO placeholders */
  --foreground: [H S% L%];
  --card: [H S% L%];
  --card-foreground: [H S% L%];
  --popover: [H S% L%];
  --popover-foreground: [H S% L%];
  --primary: [H S% L%];
  --primary-foreground: [H S% L%];
  --secondary: [H S% L%];
  --secondary-foreground: [H S% L%];
  --muted: [H S% L%];
  --muted-foreground: [H S% L%];
  --accent: [H S% L%];
  --accent-foreground: [H S% L%];
  --destructive: [H S% L%];
  --destructive-foreground: [H S% L%];
  --border: [H S% L%];
  --input: [H S% L%];
  --ring: [H S% L%];
  --surface-0: [H S% L%];
  --surface-1: [H S% L%];
  --surface-2: [H S% L%];
  --surface-3: [H S% L%];
  --shadow-sm:    0 1px 3px hsl(0 0% 0% / 0.08);
  --shadow-md:    0 4px 12px hsl(0 0% 0% / 0.10);
  --shadow-lg:    0 8px 24px hsl(0 0% 0% / 0.12);
  --glow-primary: 0 0 32px hsl([brand-H] [brand-S%] 60% / 0.2);
}

.dark {
  --background: [dark H S% L%];
  /* ... all dark tokens resolved */
  --shadow-sm: 0 0 0 1px hsl([H] [S%] 18%);
  --shadow-md: 0 4px 12px hsl(0 0% 0% / 0.4);
}

@layer base {
  * { @apply border-border; }
  body { @apply bg-background text-foreground; font-family: var(--font-sans); }
  [dir="rtl"] body { font-family: var(--font-arabic), var(--font-sans); }

  @keyframes reveal-up    { from { opacity:0; transform:translateY(24px) } to { opacity:1; transform:translateY(0) } }
  @keyframes reveal-fade  { from { opacity:0 } to { opacity:1 } }
  @keyframes clip-reveal  { from { clip-path:inset(0 100% 0 0) } to { clip-path:inset(0 0% 0 0) } }
  @keyframes float        { 0%,100% { transform:translateY(0) } 50% { transform:translateY(-6px) } }
  @keyframes glow-pulse   { 0%,100% { box-shadow:var(--glow-primary) } 50% { box-shadow:none } }

  .animate-reveal-up    { animation: reveal-up var(--duration-slow) var(--ease-default) both; }
  .animate-reveal-fade  { animation: reveal-fade var(--duration-deliberate) var(--ease-default) both; }
  .animate-clip-reveal  { animation: clip-reveal 800ms var(--ease-decelerate) both; }
  .animate-float        { animation: float 3s var(--ease-in-out) infinite; }
  .animate-glow-pulse   { animation: glow-pulse 2s var(--ease-in-out) infinite; }

  /* Stagger delays */
  .stagger-1 { animation-delay: 200ms; }
  .stagger-2 { animation-delay: 400ms; }
  .stagger-3 { animation-delay: 600ms; }
  .stagger-4 { animation-delay: 800ms; }
}
```

## File 2 — components.json

```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "default",
  "rsc": true,
  "tsx": true,
  "tailwind": {
    "config": "tailwind.config.ts",
    "css": "app/globals.css",
    "baseColor": "[slate|zinc|stone|neutral — by vibe]",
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

Base color by vibe: luxury→stone · minimal→zinc · modern→slate · playful→neutral · corporate→slate

## File 3 — component_overrides_css (@layer components)

```css
@layer components {
  .btn-primary {
    @apply bg-primary text-primary-foreground;
    border-radius: var(--radius);
    transition: all var(--duration-normal) var(--ease-default);
  }
  .btn-primary:hover { filter: brightness(1.05); transform: scale(1.02); }

  .card-base {
    @apply bg-card text-card-foreground;
    border-radius: calc(var(--radius) + 4px);
    border: 1px solid hsl(var(--border));
    box-shadow: var(--shadow-sm);
    transition: box-shadow var(--duration-normal) var(--ease-default),
                transform var(--duration-normal) var(--ease-default);
  }
  .card-base:hover { box-shadow: var(--shadow-md); transform: translateY(-2px); }

  .input-base {
    @apply bg-background text-foreground;
    border: 1px solid hsl(var(--border));
    border-radius: var(--radius);
    transition: border-color var(--duration-fast) var(--ease-default);
  }
  .input-base:focus { border-color: hsl(var(--ring)); outline: none; box-shadow: 0 0 0 2px hsl(var(--ring) / 0.2); }

  .section-base { padding-block: var(--spacing-4xl); padding-inline: var(--spacing-2xl); max-width: 1280px; margin-inline: auto; }

  /* Navbar */
  .navbar-base { @apply fixed top-0 left-0 right-0 z-50 flex items-center justify-between px-6 h-16; transition: background var(--duration-normal), border-color var(--duration-normal); }
  .navbar-scrolled { @apply bg-background/95 border-b border-border backdrop-blur-md; }

  /* Hero brand rule */
  .hero-brand-rule { @apply absolute right-0 top-0 bottom-0 w-0.5 bg-primary; }

  /* Product gallery */
  .gallery-main { @apply overflow-hidden rounded-xl; }
  .gallery-main img { transition: transform 300ms var(--ease-default); }
  .gallery-main:hover img { transform: scale(1.05); }
  .gallery-thumb { @apply overflow-hidden rounded-lg border-2 border-transparent cursor-pointer; transition: border-color var(--duration-fast); }
  .gallery-thumb.active, .gallery-thumb:hover { border-color: hsl(var(--ring)); }
}
```

## Output Format

```json
{
  "files": {
    "globals_css": "/* full resolved CSS — zero placeholders */",
    "components_json": "{ /* complete shadcn config */ }",
    "component_overrides_css": "/* @layer components block */"
  },
  "shadcn_base_color": "slate",
  "font_imports": ["https://fonts.googleapis.com/css2?family=...&display=swap"],
  "notes": "Any deviations from standard shadcn defaults"
}
```