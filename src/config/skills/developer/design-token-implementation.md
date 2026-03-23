---
name: design-token-implementation
description: >
  Implement designer manifest tokens into index.css (Tailwind v4) and components.json.
  Trigger whenever design tokens need to be applied, index.css needs to be written from
  the designer manifest, or when CSS color/typography/spacing/radius tokens are missing
  or incorrectly formatted. HSL values only — never hex in CSS vars.
---

# Design Token Implementation Skill

## The rule: designer_manifest → index.css → Tailwind utilities

All tokens flow from `designer_manifest.design_system.tokens` into CSS custom properties.
Tailwind v4 reads `@theme inline` and generates utility classes automatically.
`apply_designer_manifest()` calls this process — but you must verify every output
against the rules below before writing any component.

---

## Step 1 — Read ALL required fields from designer_manifest

Before writing a single line of CSS, extract and verify these fields exist:

```
tokens.light_mode.colors_hsl         → :root {} color block
tokens.dark_mode.colors_hsl          → .dark {} color block
tokens.dark_mode.surface_levels      → --surface-0 through --surface-3 in .dark {}
tokens.light_mode.surface_elevation  → --surface-0 through --surface-3 in :root {}
tokens.light_mode.typography
  .font_heading                       → @theme --font-heading
  .font_body                          → @theme --font-body
  .font_mono                          → @theme --font-mono
  .font_arabic                        → @theme --font-arabic (only if non-null)
  .scale                              → @theme --text-* size vars
  .weights                            → @theme --font-weight-* vars
  .responsive.display/h1/h2          → @theme --text-display/h1/h2 with clamp()
tokens.light_mode.spacing.scale      → @theme --spacing-* vars
tokens.light_mode.shadows            → :root --shadow-sm/md/lg/xl/brand-glow
tokens.dark_mode.shadows             → .dark --shadow-sm/md/lg/xl/brand-glow
tokens.light_mode.radius             → :root --radius
config_files.globals_css             → base for index.css (paste + extend)
config_files.component_overrides_css → paste into @layer components
config_files.components_json         → write to components.json
font_imports[]                       → <link> tags in index.html
shadcn_base_color                    → base field in components.json
```

If any field is missing or null (except `font_arabic`): stop and log the missing
field before writing anything.

---

## Step 2 — Format HSL values correctly

Designer outputs: `"--primary": "220 65% 42%"`
Write as:         `--primary: 220 65% 42%;`
Used via:         `hsl(var(--primary))` in @theme, `bg-primary` in JSX

**NEVER write:**
```css
--primary: #2B5CE6;              /* ❌ hex — breaks dark mode computation */
--primary: hsl(220, 65%, 42%);   /* ❌ hsl() inside var — double-wraps when consumed */
--primary: 220, 65%, 42%;        /* ❌ commas — Tailwind v4 uses space-separated HSL */
```

**Always write:**
```css
--primary: 220 65% 42%;          /* ✅ space-separated, no hsl() wrapper */
```

---

## Step 3 — Complete index.css structure

Write `src/index.css` in this exact order — no sections omitted:

```css
@import "tailwindcss";

/* ─── 1. Raw HSL tokens — light mode ─────────────────────────────────────── */
:root {
  /* Colors */
  --background:           H S% L%;
  --foreground:           H S% L%;
  --primary:              H S% L%;
  --primary-foreground:   H S% L%;
  --secondary:            H S% L%;
  --secondary-foreground: H S% L%;
  --muted:                H S% L%;
  --muted-foreground:     H S% L%;
  --accent:               H S% L%;
  --accent-foreground:    H S% L%;
  --destructive:          H S% L%;
  --destructive-foreground: H S% L%;
  --border:               H S% L%;
  --input:                H S% L%;
  --ring:                 H S% L%;
  --card:                 H S% L%;
  --card-foreground:      H S% L%;
  --popover:              H S% L%;
  --popover-foreground:   H S% L%;

  /* Surface elevation — light mode */
  --surface-0: H S% L%;   /* page background */
  --surface-1: H S% L%;   /* card */
  --surface-2: H S% L%;   /* elevated card / modal */
  --surface-3: H S% L%;   /* tooltip / popover */

  /* Shadows — light mode (rgba-based) */
  --shadow-sm:         ...;
  --shadow-md:         ...;
  --shadow-lg:         ...;
  --shadow-xl:         ...;
  --shadow-brand-glow: ...;

  /* Radius */
  --radius: ...;
}

/* ─── 2. Dark mode overrides ──────────────────────────────────────────────── */
.dark {
  /* All color vars overridden */
  --background:           H S% L%;
  /* ... all tokens repeated ... */

  /* Surface elevation — dark mode (mathematically spaced, 4–6% lightness steps) */
  --surface-0: H S% L%;
  --surface-1: H S% L%;
  --surface-2: H S% L%;
  --surface-3: H S% L%;

  /* Shadows — dark mode (hsl glow-based) */
  --shadow-sm:         ...;
  --shadow-brand-glow: ...;
}

/* ─── 3. @theme inline — maps vars to Tailwind utility classes ────────────── */
@theme inline {
  /* Colors → generates bg-*, text-*, border-*, ring-* utilities */
  --color-background:           hsl(var(--background));
  --color-foreground:           hsl(var(--foreground));
  --color-primary:              hsl(var(--primary));
  --color-primary-foreground:   hsl(var(--primary-foreground));
  --color-secondary:            hsl(var(--secondary));
  --color-secondary-foreground: hsl(var(--secondary-foreground));
  --color-muted:                hsl(var(--muted));
  --color-muted-foreground:     hsl(var(--muted-foreground));
  --color-accent:               hsl(var(--accent));
  --color-accent-foreground:    hsl(var(--accent-foreground));
  --color-destructive:          hsl(var(--destructive));
  --color-border:               hsl(var(--border));
  --color-input:                hsl(var(--input));
  --color-ring:                 hsl(var(--ring));
  --color-card:                 hsl(var(--card));
  --color-card-foreground:      hsl(var(--card-foreground));
  --color-popover:              hsl(var(--popover));
  --color-popover-foreground:   hsl(var(--popover-foreground));

  /* Typography — generates font-heading, font-body utilities */
  --font-heading: "Font Name", serif;
  --font-body:    "Font Name", sans-serif;
  --font-mono:    "Font Name", monospace;
  /* Only include if font_arabic is non-null: */
  /* --font-arabic: "Cairo", "Tajawal", sans-serif; */

  /* Font sizes — from tokens.light_mode.typography.scale */
  --text-xs:   0.75rem;
  --text-sm:   0.875rem;
  --text-base: 1rem;
  --text-lg:   1.125rem;
  --text-xl:   1.25rem;
  --text-2xl:  1.5rem;
  --text-3xl:  1.875rem;
  --text-4xl:  2.25rem;
  --text-5xl:  3rem;
  --text-6xl:  3.75rem;
  --text-7xl:  4.5rem;

  /* Responsive display sizes — from tokens.light_mode.typography.responsive */
  --text-display: clamp(...);   /* from tokens.responsive.display */
  --text-h1:      clamp(...);   /* from tokens.responsive.h1 */
  --text-h2:      clamp(...);   /* from tokens.responsive.h2 */

  /* Spacing — from tokens.light_mode.spacing.scale */
  --spacing-xs:  0.25rem;
  --spacing-sm:  0.5rem;
  --spacing-md:  1rem;
  --spacing-lg:  1.5rem;
  --spacing-xl:  2rem;
  --spacing-2xl: 3rem;
  --spacing-3xl: 4rem;
  --spacing-4xl: 6rem;
  --spacing-5xl: 8rem;

  /* Radius */
  --radius-sm: calc(var(--radius) - 4px);
  --radius-md: var(--radius);
  --radius-lg: calc(var(--radius) + 4px);
  --radius-xl: calc(var(--radius) + 8px);
  --radius-full: 9999px;
}

/* ─── 4. Base resets ──────────────────────────────────────────────────────── */
@layer base {
  * {
    @apply border-border;
  }
  html {
    @apply scroll-smooth;
  }
  body {
    @apply bg-background text-foreground font-body antialiased;
  }
  h1, h2, h3, h4, h5, h6 {
    @apply font-heading;
  }
  /* Reduced motion */
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      transition-duration: 0.01ms !important;
    }
  }
}

/* ─── 5. Component overrides — from config_files.component_overrides_css ─── */
@layer components {
  /* Paste designer_manifest.config_files.component_overrides_css here */
}
```

---

## Step 4 — Write components.json

```bash
read_file("components.json")   # inspect current state first
write_file("components.json", <designer_manifest.config_files.components_json>)
```

The `style`, `baseColor`, and `cssVariables` fields in `components.json` determine
shadcn component default rendering. `baseColor` must match `designer_manifest.shadcn_base_color`.

Correct format:
```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "default",
  "rsc": false,
  "tsx": true,
  "tailwind": {
    "config": "",
    "css": "src/index.css",
    "baseColor": "slate",
    "cssVariables": true,
    "prefix": ""
  },
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils",
    "ui": "@/components/ui",
    "lib": "@/lib",
    "hooks": "@/hooks"
  }
}
```

---

## Step 5 — Inject Google Fonts into index.html

Read `designer_manifest.font_imports[]` and inject into `<head>` of `index.html`.
Always include `preconnect` before font links. Never hardcode font URLs — use
exactly what the manifest provides.

```html
<!-- Inject from designer_manifest.font_imports[] -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="[EXACT URL FROM font_imports[0]]" rel="stylesheet">
<link href="[EXACT URL FROM font_imports[1]]" rel="stylesheet">
```

---

## Step 6 — Verify zero placeholders and zero errors

After `write_file("src/index.css")`, run two checks:

```bash
# Check 1 — no unreplaced placeholders
run_command("grep -n '\\[' src/index.css")
# Expected: no output

# Check 2 — no raw hex values in custom properties
run_command("grep -n 'var(--.*): #' src/index.css")
# Expected: no output

# Check 3 — no hsl() wrappers inside :root declarations
run_command("grep -n ': hsl(' src/index.css | grep -v '@theme'")
# Expected: no output (hsl() belongs only inside @theme, not in :root)
```

If any check returns output → fix before calling `apply_planner_blueprint()`.

---

## Step 7 — Token usage in components

Once tokens are in `index.css`, components consume them only via Tailwind utilities.
Never access CSS vars directly in JSX.

```tsx
// ✅ Correct — use generated Tailwind utilities
<div className="bg-primary text-primary-foreground rounded-md shadow-md">

// ❌ Wrong — never inline CSS vars in JSX
<div style={{ backgroundColor: 'hsl(var(--primary))' }}>

// ✅ Correct — spacing via Tailwind
<section className="py-[--spacing-4xl] px-[--spacing-2xl]">

// ✅ Correct — responsive typography using @theme vars
<h1 className="text-[--text-display] font-heading font-bold leading-tight">
```

---

## Common errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `bg-primary` renders wrong color | `--color-primary` missing from `@theme` | Add `--color-primary: hsl(var(--primary))` to `@theme inline` block |
| Dark mode not switching | `.dark` class not applied to `<html>` | Verify ThemeProvider wraps app root and toggles `document.documentElement.classList` |
| Font not loading | `font_imports` URL not in `index.html` | Re-read `designer_manifest.font_imports[]` and inject all links |
| `font-heading` has no effect | `--font-heading` not in `@theme` | Add `--font-heading: "Name", fallback` to `@theme inline` block |
| Radius utilities missing | `--radius-*` not in `@theme` | Add all `--radius-sm/md/lg/xl/full` calc variants to `@theme inline` |
| Shadow not applying | Shadow uses hex instead of rgba/hsl | Rewrite shadow values using rgba() or `hsl(var(--primary) / 0.2)` format |