---
name: responsive-layout
description: >
  Fix and implement responsive layouts. Trigger immediately for: desktop-only layouts breaking
  on mobile, missing hamburger nav, broken grid columns, sidebar overflow, oversized text on
  mobile, stretched images, or any layout that doesn't work 375px→1440px. Mobile-first always.
  Use logical properties (ms/me/start/end) for RTL/Arabic support.
---

# Responsive Layout Skill

## The rule: mobile-first, logical properties, designer_manifest grid_spec

Every layout decision flows from `designer_manifest.page_layouts[].sections[].grid_spec`.
Read the manifest before writing any layout. The `grid_spec` field contains the exact
Tailwind classes to use — do not invent your own column counts.

---

## R1 — Mobile-first always

```tsx
// ❌ BROKEN — desktop-only, no mobile fallback
<div className="grid grid-cols-4 gap-8 px-16">

// ✅ FIXED — mobile-first, scales up
<div className="grid grid-cols-1 gap-4 px-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
```

---

## R2 — Breakpoints

```
base (no prefix) → 375px+   mobile phones
sm:              → 640px+   large phones / small tablets
md:              → 768px+   tablets
lg:              → 1024px+  laptops / small desktops
xl:              → 1280px+  large desktops
2xl:             → 1536px+  wide screens
```

---

## R3 — Container — wrap every page section

Every section must have a container. Never let content touch viewport edges.

```tsx
// Standard container
<div className="mx-auto w-full max-w-7xl px-4 sm:px-6 lg:px-8">

// Narrow content (forms, centered copy)
<div className="mx-auto w-full max-w-2xl px-4 sm:px-6">

// Full-bleed section with contained content inside
<section className="w-full bg-primary">
  <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-16">
    ...
  </div>
</section>
```

---

## R4 — Navbar with mobile sheet

Always implement both desktop nav and mobile sheet. Never show only one.

```tsx
import { Sheet, SheetContent, SheetTrigger } from "@/components/ui/sheet";
import { Button } from "@/components/ui/button";
import { Menu } from "lucide-react";
import { NavLink, Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { cn } from "@/lib/utils";

const NAV_LINKS = [
  { to: "/", key: "nav.home" },
  { to: "/products", key: "nav.products" },
];

export function Navbar() {
  const { t } = useTranslation();

  return (
    <header className="sticky top-0 z-50 border-b border-border bg-background/80 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">

        {/* Logo */}
        <Link to="/" className="font-heading text-xl font-bold text-foreground">
          {t("brand.name")}
        </Link>

        {/* Desktop nav */}
        <nav className="hidden md:flex items-center gap-6">
          {NAV_LINKS.map(({ to, key }) => (
            <NavLink
              key={to}
              to={to}
              className={({ isActive }) =>
                cn(
                  "text-sm font-medium transition-colors hover:text-primary",
                  isActive ? "text-primary" : "text-muted-foreground"
                )
              }
            >
              {t(key)}
            </NavLink>
          ))}
        </nav>

        {/* Mobile nav */}
        <Sheet>
          <SheetTrigger asChild className="md:hidden">
            <Button variant="ghost" size="icon" aria-label={t("nav.open_menu")}>
              <Menu className="h-5 w-5" />
            </Button>
          </SheetTrigger>
          <SheetContent side="start" className="w-72">
            <nav className="flex flex-col gap-4 pt-8">
              {NAV_LINKS.map(({ to, key }) => (
                <NavLink
                  key={to}
                  to={to}
                  className="text-base font-medium text-foreground hover:text-primary transition-colors"
                >
                  {t(key)}
                </NavLink>
              ))}
            </nav>
          </SheetContent>
        </Sheet>

      </div>
    </header>
  );
}
```

---

## R5 — Responsive typography

Never use fixed font sizes. Always use responsive scale from the design token system.
For display/h1/h2, use the `clamp()` values from `@theme` via `text-[--text-display]`.

```tsx
// Display — from @theme --text-display clamp()
<h1 className="text-[--text-display] font-heading font-bold leading-tight tracking-tight">

// H1 fallback without clamp token
<h1 className="text-3xl font-bold sm:text-4xl lg:text-5xl xl:text-6xl leading-tight font-heading">

// H2
<h2 className="text-2xl font-semibold sm:text-3xl lg:text-4xl font-heading">

// H3
<h3 className="text-xl font-semibold sm:text-2xl font-heading">

// Body
<p className="text-sm sm:text-base leading-relaxed text-muted-foreground">

// Label / caption
<span className="text-xs font-medium uppercase tracking-widest text-muted-foreground">
```

---

## R6 — Sidebar layout (no overflow)

Always use `min-w-0` on the main content area to prevent flex overflow.

```tsx
<div className="flex flex-col gap-6 lg:flex-row">
  {/* Sidebar */}
  <aside className="w-full lg:w-64 lg:shrink-0">
    <FilterPanel />
  </aside>
  {/* Main — min-w-0 prevents overflow */}
  <main className="min-w-0 flex-1">
    <ProductGrid />
  </main>
</div>
```

---

## R7 — Images constrained and lazy

Always wrap images in an aspect-ratio container. Never let images stretch layout.

```tsx
// Product image — square
<div className="aspect-square w-full overflow-hidden rounded-[--radius-lg] bg-muted">
  <img
    src={src}
    alt={alt}
    className="h-full w-full object-contain p-4 transition-transform duration-300 group-hover:scale-105"
    loading="lazy"
  />
</div>

// Hero image — custom ratio
<div className="aspect-[4/3] md:aspect-[16/9] w-full overflow-hidden rounded-[--radius-lg]">
  <img src={src} alt={alt} className="h-full w-full object-cover" loading="eager" />
</div>

// Avatar — circle
<div className="h-12 w-12 overflow-hidden rounded-full bg-muted shrink-0">
  <img src={src} alt={alt} className="h-full w-full object-cover" loading="lazy" />
</div>
```

---

## R8 — Buttons full-width on mobile

```tsx
// Primary CTA — full width mobile, auto on desktop
<Button className="w-full sm:w-auto" size="lg">
  {t("hero.cta")}
</Button>

// Button group stacking
<div className="flex flex-col gap-3 sm:flex-row sm:gap-4">
  <Button size="lg" className="w-full sm:w-auto">{t("cta.primary")}</Button>
  <Button size="lg" variant="outline" className="w-full sm:w-auto">{t("cta.secondary")}</Button>
</div>
```

---

## R9 — RTL logical properties (always — no exceptions)

These are not optional. Every component must use logical properties for RTL support.

```
REPLACE         WITH
────────────    ────────────
ml-*            ms-*
mr-*            me-*
pl-*            ps-*
pr-*            pe-*
left-*          start-*
right-*         end-*
text-left       text-start
text-right      text-end
rounded-l-*     rounded-s-*
rounded-r-*     rounded-e-*
border-l        border-s
border-r        border-e
float-left      float-start
float-right     float-end
```

```tsx
// ❌ Wrong
<div className="ml-4 pl-6 text-left border-l">

// ✅ Correct
<div className="ms-4 ps-6 text-start border-s">
```

---

## R10 — Grid presets (read grid_spec from manifest first)

Use these presets only when `designer_manifest.page_layouts[].sections[].grid_spec`
does not provide a specific value. Always prefer the manifest's explicit spec.

```tsx
// Products grid
"grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4"

// Feature cards
"grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3"

// Marketing features
"grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3"

// Stats row
"grid grid-cols-2 gap-4 sm:grid-cols-4"

// Testimonials
"grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3"

// Two-column split (hero)
"grid grid-cols-1 gap-8 lg:grid-cols-2 lg:gap-12 items-center"

// Pricing cards
"grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3 max-w-5xl mx-auto"
```

---

## R11 — Bento grid (when designer grid_type = "bento")

Read `designer_manifest.design_system.layout_rules.grid_type`. If `"bento"`,
use this pattern. The first child spans 2 columns on desktop.

```tsx
<div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
  {/* First card — large */}
  <div className="md:col-span-2 lg:row-span-2">
    <FeatureCardLarge />
  </div>
  {/* Regular cards */}
  <FeatureCard />
  <FeatureCard />
  <FeatureCard />
</div>
```

For complex bento from the manifest's `grid_spec`, implement the exact
Tailwind classes as specified. Never simplify to a uniform grid if the
manifest specifies bento.

---

## R12 — Section spacing from design tokens

Always use spacing tokens from `@theme`, not arbitrary values.
Read `designer_manifest.design_system.tokens.light_mode.spacing.section_spacing`.

```tsx
// Section vertical padding — from --spacing-4xl or --spacing-5xl
<section className="py-[--spacing-4xl] sm:py-[--spacing-5xl]">

// Component internal padding
<div className="p-[--spacing-lg] sm:p-[--spacing-xl]">

// Gap between cards
<div className="grid grid-cols-1 gap-[--spacing-md] sm:gap-[--spacing-lg]">
```

---

## R13 — Loading states must be responsive too

Skeleton loaders must match the grid of their live content exactly.

```tsx
// Product grid skeleton — same grid as the live ProductGrid
<div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
  {Array.from({ length: 8 }).map((_, i) => (
    <div key={i} className="space-y-3">
      <Skeleton className="aspect-square w-full rounded-[--radius-lg]" />
      <Skeleton className="h-4 w-3/4" />
      <Skeleton className="h-4 w-1/2" />
    </div>
  ))}
</div>
```

---

## Common layout errors and fixes

| Error | Cause | Fix |
|---|---|---|
| Content overflows on mobile | Fixed `px-16` or `grid-cols-4` at base | Add `px-4` base, responsive column progression |
| Hamburger menu missing | Only desktop nav implemented | Add `Sheet` + `SheetTrigger` with `md:hidden` |
| Sidebar pushes content off-screen | Missing `min-w-0` on flex child | Add `min-w-0 flex-1` to the main content area |
| Images stretch or overflow | No aspect-ratio wrapper | Wrap in `aspect-*` div with `overflow-hidden` |
| Text too large on mobile | Fixed large font size | Use responsive scale: `text-2xl sm:text-4xl lg:text-5xl` |
| RTL layout broken | Using `ml-`, `pl-`, `left-` | Replace all with logical: `ms-`, `ps-`, `start-` |
| Buttons overflow on small screens | Fixed button widths | Add `w-full sm:w-auto` |
| Gap too large on mobile | Fixed `gap-12` | Use `gap-4 sm:gap-6 lg:gap-8` |