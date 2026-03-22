---
name: responsive-layout
description: >
  Fix and implement responsive layouts. Trigger immediately for: desktop-only layouts breaking
  on mobile, missing hamburger nav, broken grid columns, sidebar overflow, oversized text on
  mobile, stretched images, or any layout that doesn't work 375px→1440px. Mobile-first always.
  Use logical properties (ms/me/start/end) for RTL/Arabic support.
---

# Responsive Layout Skill

## R1 — Mobile-first always
```tsx
// ❌ BROKEN
<div className="grid grid-cols-4 gap-8 px-16">

// ✅ FIXED
<div className="grid grid-cols-1 gap-4 px-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
```

## R2 — Breakpoints
```
base (no prefix) → 375px+ mobile
sm: → 640px+     large phone / small tablet
md: → 768px+     tablet
lg: → 1024px+    laptop/desktop
xl: → 1280px+    large desktop
```

## R3 — Container — every page, every section
```tsx
<div className="mx-auto w-full max-w-7xl px-4 sm:px-6 lg:px-8">
```

## R4 — Navbar with mobile sheet
```tsx
import { Sheet, SheetContent, SheetTrigger } from "@/components/ui/sheet";
import { Menu } from "lucide-react";

export function Navbar() {
  const { t } = useTranslation();
  return (
    <header className="sticky top-0 z-50 border-b border-border bg-background/80 backdrop-blur">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6">
        <Link to="/" className="font-heading text-xl font-bold">{t("brand.name")}</Link>

        {/* Desktop */}
        <nav className="hidden md:flex items-center gap-6">
          {NAV_LINKS.map(({ to, key }) => (
            <NavLink key={to} to={to}
              className={({ isActive }) =>
                cn("text-sm font-medium transition-colors hover:text-primary",
                   isActive ? "text-primary" : "text-muted-foreground")
              }>
              {t(key)}
            </NavLink>
          ))}
        </nav>

        {/* Mobile */}
        <Sheet>
          <SheetTrigger asChild className="md:hidden">
            <Button variant="ghost" size="icon" aria-label={t("nav.open_menu")}>
              <Menu className="h-5 w-5" />
            </Button>
          </SheetTrigger>
          <SheetContent side="start" className="w-72">
            <nav className="flex flex-col gap-4 pt-8">
              {NAV_LINKS.map(({ to, key }) => (
                <NavLink key={to} to={to} className="text-base font-medium hover:text-primary">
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

## R5 — Responsive typography
```tsx
<h1 className="text-2xl font-bold sm:text-3xl lg:text-4xl xl:text-5xl leading-tight">
<h2 className="text-xl font-semibold sm:text-2xl lg:text-3xl">
<p  className="text-sm sm:text-base leading-relaxed">
```

## R6 — Sidebar layout (no overflow)
```tsx
<div className="flex flex-col gap-6 lg:flex-row">
  <aside className="w-full lg:w-64 lg:shrink-0"><FilterPanel /></aside>
  <main className="min-w-0 flex-1"><ProductGrid /></main>
</div>
```

## R7 — Images constrained
```tsx
<div className="aspect-square w-full overflow-hidden rounded-[--radius-lg] bg-muted">
  <img src={src} alt={alt}
    className="h-full w-full object-contain p-4 transition-transform duration-300 group-hover:scale-105"
    loading="lazy" />
</div>
```

## R8 — Buttons full-width mobile
```tsx
<Button className="w-full sm:w-auto" size="lg">{t("hero.cta")}</Button>
```

## R9 — RTL logical properties (always)
```
ms-4 me-4   (replaces ml-4 mr-4)
ps-4 pe-4   (replaces pl-4 pr-4)
start-6 end-6 (replaces left-6 right-6)
text-start text-end (replaces text-left text-right)
rounded-s-* rounded-e-* (replaces rounded-l-* rounded-r-*)
border-s border-e (replaces border-l border-r)
```

## R10 — Grid presets
```tsx
"grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4" // products
"grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3"                // cards
"grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3"                // features
"grid grid-cols-2 gap-4 sm:grid-cols-4"                               // stats
```

## R11 — Bento grid (from designer grid_type: bento)
```tsx
<div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3
                [&>*:first-child]:md:col-span-2 [&>*:first-child]:lg:row-span-2">
  <FeatureCardLarge />
  <FeatureCard />
  <FeatureCard />
  <FeatureCard />
</div>
```