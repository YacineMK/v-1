---
name: design-token-implementation
description: >
  Implement designer manifest tokens into index.css (Tailwind v4) and components.json.
  Trigger whenever design tokens need to be applied, index.css needs to be written from
  the designer manifest, or when CSS color/typography/spacing/radius tokens are missing
  or incorrectly formatted. HSL values only — never hex in CSS vars.
---
 
# Design Token Implementation
 
## The rule: designer_manifest → index.css → Tailwind utilities
 
All tokens flow from designer_manifest.design_system.tokens into CSS custom properties.
Tailwind v4 reads @theme and generates utility classes automatically.
 
## Step 1 — Read designer_manifest fields
```
tokens.light_mode.colors_hsl   → each "--token": "H S% L%" → :root {} block
tokens.dark_mode.colors_hsl    → each "--token": "H S% L%" → .dark {} block
tokens.dark_mode.surface_levels → --surface-0 through --surface-3
tokens.light_mode.typography
  .font_heading / .font_body / .font_arabic / .font_mono → @theme font vars
tokens.light_mode.spacing.scale → @theme spacing vars
tokens.light_mode.radius        → --radius in :root
tokens.light_mode.shadows       → --shadow-sm/md/lg/xl/brand_glow in :root
config_files.component_overrides_css → paste into @layer components
font_imports[]                  → <link> tags in index.html
```
 
## Step 2 — Format HSL values correctly
Designer outputs: `"--primary": "220 65% 42%"`
Write as:         `--primary: 220 65% 42%;`
Used via:         `hsl(var(--primary))` in @theme, `bg-primary` in JSX
 
NEVER write:
- `--primary: #2B5CE6;`  (hex — breaks dark mode computation)
- `--primary: hsl(220, 65%, 42%);` (hsl() in the var itself — double-wraps)
 
## Step 3 — @theme maps vars to utilities
```css
@theme inline {
  --color-primary: hsl(var(--primary));
  /* generates: bg-primary, text-primary, border-primary, ring-primary */
  --color-background: hsl(var(--background));
  /* generates: bg-background, text-background */
}
```
 
## Step 4 — components.json
```bash
read_file("components.json")
write_file("components.json", <designer_manifest.config_files.components_json>)
```
The base color in components.json determines shadcn component default styles.
 
## Step 5 — Google Fonts in index.html
```html
<!-- From designer_manifest.font_imports[] -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
```
 
## Step 6 — Verify zero placeholders
After write_file("src/index.css"), scan for any remaining `[` characters.
If found → fix before proceeding.
```bash
run_command("grep -n '\\[' src/index.css")
# Should return: no output (zero matches)
```