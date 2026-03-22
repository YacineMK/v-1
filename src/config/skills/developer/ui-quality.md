---
name: ui-quality
description: >
  Implement and fix UI quality. Trigger for: missing skeletons, no hover states, hardcoded hex
  colors instead of CSS tokens, missing dark mode, no animations on lists, frozen button during
  mutation, unstored price format, missing ErrorState/EmptyState/Pagination. Use for all new
  components and any component that looks generic or incomplete.
---

# UI Quality Skill

## U1 — Skeleton must mirror real layout exactly
```tsx
export function ProductCardSkeleton() {
  return (
    <div className="overflow-hidden rounded-[--radius-xl] border border-border bg-card">
      <Skeleton className="aspect-square w-full skeleton-shimmer" />
      <div className="space-y-2 p-4">
        <Skeleton className="h-3 w-1/3 skeleton-shimmer" />
        <Skeleton className="h-4 w-full skeleton-shimmer" />
        <Skeleton className="h-4 w-2/3 skeleton-shimmer" />
        <div className="flex items-center justify-between pt-1">
          <Skeleton className="h-5 w-16 skeleton-shimmer" />
          <Skeleton className="h-4 w-10 skeleton-shimmer" />
        </div>
        <Skeleton className="h-9 w-full skeleton-shimmer" />
      </div>
    </div>
  );
}

export function ProductGridSkeleton({ count = 8 }: { count?: number }) {
  return (
    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
      {Array.from({ length: count }).map((_, i) => <ProductCardSkeleton key={i} />)}
    </div>
  );
}
```

## U2 — Cards: hover + cursor + group
```tsx
<motion.div
  variants={cardHover} initial="rest" whileHover="hover"
  className="group cursor-pointer overflow-hidden rounded-[--radius-xl]
             border border-border bg-card transition-shadow">
```

## U3 — Colors: always CSS token utilities
```tsx
// ✅ Token utilities — dark mode works automatically
bg-background   text-foreground
bg-primary      text-primary-foreground
bg-secondary    text-secondary-foreground
bg-accent       text-accent-foreground
bg-muted        text-muted-foreground
bg-card         text-card-foreground
border-border   ring-ring

// ❌ Never hardcoded hex
bg-[#ffffff]   text-[#0a0a0a]
```

## U4 — Stagger animation on all lists
```tsx
import { motion } from "framer-motion";
import { containerStagger, fadeUpStagger } from "@/utils/motionVariants";

<motion.div
  className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4"
  variants={containerStagger} initial="hidden" animate="visible">
  {products.map((p, i) => (
    <motion.div key={p.id} custom={i} variants={fadeUpStagger}>
      <ProductCard product={p} />
    </motion.div>
  ))}
</motion.div>
```

## U5 — Loading button during mutation
```tsx
<Button
  onClick={() => mutate(payload)}
  disabled={isPending}
  className="w-full min-w-[140px]"
  size="lg"
>
  {isPending ? (
    <span className="flex items-center gap-2">
      <Loader2 className="h-4 w-4 animate-spin" />
      {t("common.loading")}
    </span>
  ) : t("checkout.submit")}
</Button>
```

## U6 — Price formatting
```typescript
// src/utils/formatPrice.ts
export const formatPrice = (price: number, currency = "DZD") =>
  new Intl.NumberFormat("fr-DZ", { style: "currency", currency }).format(price);
// → "1 500,00 DZD"
```

## U7 — ErrorState
```tsx
export function ErrorState({ message, onRetry }: { message?: string; onRetry?: () => void }) {
  const { t } = useTranslation();
  return (
    <div className="flex flex-col items-center gap-4 py-20 text-center px-4">
      <AlertCircle className="h-12 w-12 text-destructive" />
      <div className="space-y-1">
        <h3 className="font-medium">{t("errors.title")}</h3>
        <p className="text-sm text-muted-foreground">{message ?? t("errors.generic")}</p>
      </div>
      {onRetry && (
        <Button variant="outline" onClick={onRetry}>{t("common.retry")}</Button>
      )}
    </div>
  );
}
```

## U8 — EmptyState
```tsx
export function EmptyState({ title, description, action, icon: Icon = PackageOpen }: {
  title: string; description?: string;
  action?: React.ReactNode; icon?: LucideIcon;
}) {
  return (
    <div className="flex flex-col items-center gap-4 py-20 text-center px-4">
      <div className="rounded-full bg-muted p-4">
        <Icon className="h-8 w-8 text-muted-foreground" />
      </div>
      <div className="space-y-1">
        <h3 className="font-medium">{title}</h3>
        {description && <p className="text-sm text-muted-foreground">{description}</p>}
      </div>
      {action}
    </div>
  );
}
```

## U9 — Pagination
```tsx
export function Pagination({ page, totalPages, onChange }: {
  page: number; totalPages: number; onChange: (p: number) => void;
}) {
  if (totalPages <= 1) return null;
  return (
    <nav className="flex items-center justify-center gap-2 mt-8 flex-wrap" aria-label={t("common.pagination")}>
      <Button variant="outline" size="icon" disabled={page === 0}
        onClick={() => onChange(page - 1)} aria-label={t("common.prev_page")}>
        <ChevronLeft className="h-4 w-4" />
      </Button>
      {Array.from({ length: totalPages }, (_, i) => (
        <Button key={i} variant={i === page ? "default" : "outline"}
          size="icon" className="h-9 w-9 text-sm"
          onClick={() => onChange(i)}
          aria-current={i === page ? "page" : undefined}>
          {i + 1}
        </Button>
      ))}
      <Button variant="outline" size="icon" disabled={page >= totalPages - 1}
        onClick={() => onChange(page + 1)} aria-label={t("common.next_page")}>
        <ChevronRight className="h-4 w-4" />
      </Button>
    </nav>
  );
}
```

## U10 — Dark mode on every component
```tsx
// Always add dark: variant for every color utility
className="bg-white dark:bg-card text-gray-900 dark:text-foreground
           border border-gray-200 dark:border-border"
// Better: use token utilities — they handle dark mode automatically
className="bg-card text-card-foreground border border-border"
```