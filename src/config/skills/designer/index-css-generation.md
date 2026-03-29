---
name: index-css-generation
description: >
  Generate complete index.css for Tailwind v4. This is the single source of truth for
  color tokens, typography, spacing, animations, and dark mode.
  Output raw CSS string ready to be saved to src/index.css in the React project.
---

# Index.CSS Generation for Tailwind v4

## File Structure

The designer generates the complete `index.css` file as part of the DesignerManifest output.

**Destination:** `src/index.css` in the generated React project
**Framework:** Tailwind CSS v4
**Features:** OKLCH colors, dark mode (conditional), animations, typography

## Mandatory Structure

All index.css files must follow this exact structure:

```css
@import "tailwindcss";
@custom-variant dark (&:is(.dark *));

:root {
  /* Light mode color variables */
  --background: oklch(...);
  --foreground: oklch(...);
  --primary: oklch(...);
  --secondary: oklch(...);
  --accent: oklch(...);
  --destructive: oklch(...);
  --muted: oklch(...);
  --muted-foreground: oklch(...);
  --border: oklch(...);
  --input: oklch(...);
  --ring: oklch(...);
  --card: oklch(...);
  --card-foreground: oklch(...);
  --popover: oklch(...);
  --popover-foreground: oklch(...);
  
  /* Spacing tokens */
  --spacing-xs: 0.25rem;
  --spacing-sm: 0.5rem;
  --spacing-md: 1rem;
  --spacing-lg: 1.5rem;
  --spacing-xl: 2rem;
  --spacing-2xl: 3rem;
  --spacing-3xl: 4rem;
  --spacing-4xl: 6rem;
  --spacing-6xl: 8rem;
}

/* Dark mode only if dark_mode: true in project_spec */
.dark {
  --background: oklch(...);
  --foreground: oklch(...);
  --primary: oklch(...);
  /* ...all variables with dark values... */
}

@theme {
  --colors-background: var(--background);
  --colors-foreground: var(--foreground);
  --colors-primary: var(--primary);
  --colors-secondary: var(--secondary);
  --colors-accent: var(--accent);
  --colors-destructive: var(--destructive);
  --colors-muted: var(--muted);
  --colors-muted-foreground: var(--muted-foreground);
  --colors-card: var(--card);
  --colors-card-foreground: var(--card-foreground);
  --colors-popover: var(--popover);
  --colors-popover-foreground: var(--popover-foreground);
  --colors-border: var(--border);
  --colors-input: var(--input);
  --colors-ring: var(--ring);
}

@layer base {
  * {
    @apply border-border outline-ring/50;
  }
  
  body {
    @apply bg-background text-foreground font-sans;
  }
  
  /* Typography scale */
  h1 {
    @apply text-5xl font-bold tracking-tight;
  }
  
  h2 {
    @apply text-4xl font-bold tracking-tight;
  }
  
  h3 {
    @apply text-2xl font-semibold tracking-tight;
  }
  
  h4 {
    @apply text-xl font-semibold;
  }
  
  p {
    @apply text-base leading-relaxed;
  }
}

@layer components {
  /* Custom component classes if needed */
}

@layer utilities {
  /* Custom animations */
  @keyframes reveal-up {
    from {
      opacity: 0;
      transform: translateY(24px);
    }
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }
  
  @keyframes reveal-fade {
    from {
      opacity: 0;
    }
    to {
      opacity: 1;
    }
  }
  
  @keyframes clip-reveal {
    from {
      clip-path: inset(0 100% 0 0);
    }
    to {
      clip-path: inset(0 0% 0 0);
    }
  }
  
  @keyframes scale-in {
    from {
      opacity: 0;
      transform: scale(0.95);
    }
    to {
      opacity: 1;
      transform: scale(1);
    }
  }
  
  @keyframes bounce-in {
    0%, 100% {
      opacity: 0;
      transform: scale(0.3);
    }
    50% {
      opacity: 1;
    }
  }
  
  @keyframes slide-in-right {
    from {
      opacity: 0;
      transform: translateX(-24px);
    }
    to {
      opacity: 1;
      transform: translateX(0);
    }
  }
  
  @keyframes shake {
    0%, 100% { transform: translateX(0); }
    10%, 30%, 50%, 70%, 90% { transform: translateX(-5px); }
    20%, 40%, 60%, 80% { transform: translateX(5px); }
  }
  
  /* Utility classes for animations */
  .animate-reveal-up {
    animation: reveal-up 400ms ease-out;
  }
  
  .animate-clip-reveal {
    animation: clip-reveal 800ms cubic-bezier(0.34, 1.56, 0.64, 1);
  }
  
  .animate-scale-in {
    animation: scale-in 500ms ease-out;
  }
}
```

## Color Token Guidelines

**OKLCH Format ONLY:**
```
oklch(L C H)
  L = Lightness 0–1 (0=black, 1=white)
  C = Chroma 0–0.37 (saturation)
  H = Hue 0–360 (angle)
```

**Light Mode Defaults (if not overridden by vibe):**
```
--background: oklch(0.98 0.01 0)        ← nearly white
--foreground: oklch(0.15 0.02 220)      ← nearly black
--primary: oklch(0.55 0.2 250)          ← blue-ish
--secondary: oklch(0.65 0.15 280)       ← lighter blue
--accent: oklch(0.70 0.25 30)           ← warm accent
--destructive: oklch(0.55 0.2 10)       ← red-ish
--muted: oklch(0.85 0.05 0)             ← light gray
--muted-foreground: oklch(0.45 0 0)     ← medium gray
--border: oklch(0.90 0.02 0)            ← very light gray
--input: oklch(0.97 0 0)                ← white-ish
--ring: oklch(0.55 0.2 250)             ← primary focus ring
--card: oklch(0.99 0.01 0)              ← slightly white than bg
```

**Dark Mode (if dark_mode: true):**
```
.dark {
  --background: oklch(0.12 0 0)         ← nearly black
  --foreground: oklch(0.99 0 0)         ← nearly white
  --primary: oklch(0.65 0.2 250)        ← lighter blue for contrast
  --secondary: oklch(0.75 0.15 280)     ← lighter secondary
  --muted: oklch(0.20 0.05 0)           ← dark gray
  --muted-foreground: oklch(0.65 0 0)   ← lighter foreground gray
  --border: oklch(0.20 0.02 0)          ← dark border
  --input: oklch(0.15 0 0)              ← very dark input
}
```

## Typography Scale

Define font families and sizes in @layer base.

**Font Stacks:**

```css
/* Body font (system stack for performance) */
font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;

/* Serif (if used in design) */
font-serif: Georgia, "Times New Roman", serif;

/* Mono (for code) */
font-mono: "Menlo", "Monaco", monospace;
```

**Size Scale (clamp for responsive):**

```
h1: clamp(2.5rem, 8vw, 4.5rem)
h2: clamp(2rem, 6vw, 3.5rem)
h3: clamp(1.5rem, 4vw, 2rem)
h4: clamp(1.25rem, 3vw, 1.5rem)
body: clamp(0.875rem, 1vw, 1rem)
```

## Animation Utilities

Define custom animations in @layer utilities. Common patterns:

- `animate-reveal-up`: Fade-in + slide up (404ms ease-out)
- `animate-clip-reveal`: Clip-path reveal (800ms cubic-bezier)
- `animate-scale-in`: Scale 0.95→1 + fade (500ms)
- `animate-slide-in-right`: Slide from left (400ms)
- `animate-bounce-in`: Bounce entrance (600ms)

Attach to HTML elements with `data-animation="reveal-up"` or class names.

## Spacing System

Define consistent spacing using CSS variables:

```
--spacing-xs:  0.25rem   (4px)
--spacing-sm:  0.5rem    (8px)
--spacing-md:  1rem      (16px)
--spacing-lg:  1.5rem    (24px)
--spacing-xl:  2rem      (32px)
--spacing-2xl: 3rem      (48px)
--spacing-3xl: 4rem      (64px)
--spacing-4xl: 6rem      (96px)
```

Use in component visual_treatment:
```
padding: var(--spacing-4xl) var(--spacing-2xl);
gap: var(--spacing-xl);
```

## Dark Mode Activation

**Only if project_spec.dark_mode: true**

- Generate `.dark {}` color overrides
- Include media query: `@media (prefers-color-scheme: dark) { .dark { ... } }`
- If dark_mode: false, omit entire `.dark` block
- App will toggle `.dark` class on `<html>` element

## Validation Checklist

- [ ] @import "tailwindcss" is FIRST line
- [ ] @custom-variant dark defined
- [ ] :root block has all 11+ color variables in oklch(L C H) format
- [ ] @theme block maps all colors to CSS variables
- [ ] @layer base has h1–h4 + p + body defaults
- [ ] @layer utilities includes animation keyframes
- [ ] Dark mode (.dark {}) present ONLY if dark_mode: true
- [ ] No @tailwind directives (Tailwind v4 uses @import only)
- [ ] No hex/hsl/rgb colors (OKLCH only)
- [ ] Font-family stack defined (or use system default)
- [ ] All variables wrapped: `--name: oklch(...);` NOT just values
