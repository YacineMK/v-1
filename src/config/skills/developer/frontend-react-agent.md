---
name: frontend-react-agent
description: >
  Use this skill for ANY frontend task in the React 19 + TypeScript + Vite 8 +
  TanStack Query v5 + Zustand v5 + shadcn/ui + Framer Motion v12 + i18next stack.
  Triggers on: building pages, components, services, stores, routes, fixing fetching bugs,
  responsive layout, UI quality, integrating REST APIs, or applying planner/designer JSON.
  Template: https://github.com/YacineMK/template-test
---

# SKILL: Frontend React Agent

> **GOLDEN RULES — read before every file you write**
> 1. ALL HTTP calls → `src/utils/http.ts` only. Zero exceptions.
> 2. ALL data fetching → `useQuery` / `useMutation`. Zero `useEffect` for data.
> 3. ALL animations → `motion.*` components with variants from `src/utils/motionVariants.ts`.
> 4. ALL colors → CSS token vars (`bg-primary`, `text-foreground`). Zero hardcoded hex/hsl.
> 5. ALL strings → i18n keys. Zero raw string literals in JSX.
> 6. Manifest wins over skill when they conflict.

---

## SKILL 0 — Template Contract

This project starts from `https://github.com/YacineMK/template-test`.

**What is already installed — DO NOT reinstall:**
```
react@19          react-dom@19        typescript~5.9
vite@8            @vitejs/plugin-react@6
tailwindcss@4     @tailwindcss/vite
framer-motion@12  @tanstack/react-query@5
zustand@5         axios@1             react-router-dom@7
lucide-react      clsx                tailwind-merge
i18next           react-i18next
@hugeicons/react  @hugeicons/core-free-icons
shadcn@4          tw-animate-css
babel-plugin-react-compiler (React Compiler active)
```

**Tailwind v4 rules (no tailwind.config.js allowed):**
- Config lives exclusively in `src/index.css` inside `@theme {}`
- Use `@import "tailwindcss"` at top — never `@tailwind base/components/utilities`
- All color tokens must be OKLCH: `oklch(L C H)` format

**Path alias:** `@/` → `./src/`

**React Compiler is active** — do NOT add `useMemo`/`useCallback` manually.
The compiler handles memoization. Adding them manually causes double renders.

---

## SKILL 1 — HTTP Layer (Most Critical)

### The only allowed HTTP file: `src/utils/http.ts`

```typescript
// src/utils/http.ts
import axios, { type AxiosRequestConfig } from "axios";
import { useAuthStore } from "@/store/authStore";

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 10_000,
  headers: { "Content-Type": "application/json" },
});

api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token;
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      useAuthStore.getState().logout();
      window.location.href = "/login";
    }
    return Promise.reject(err);
  }
);

// Typed helpers — ONLY these are imported in service files
export async function get<T>(url: string, config?: AxiosRequestConfig): Promise<T> {
  const res = await api.get<T>(url, config);
  return res.data as unknown as T;
}

export async function post<T, B = unknown>(url: string, body: B, config?: AxiosRequestConfig): Promise<T> {
  const res = await api.post<T>(url, body, config);
  return res.data as unknown as T;
}

export async function put<T, B = unknown>(url: string, body: B, config?: AxiosRequestConfig): Promise<T> {
  const res = await api.put<T>(url, body, config);
  return res.data as unknown as T;
}

export async function del<T>(url: string, config?: AxiosRequestConfig): Promise<T> {
  const res = await api.delete<T>(url, config);
  return res.data as unknown as T;
}
```

### Forbidden patterns — reject on sight:

```typescript
// NEVER import axios directly in a component or service
import axios from "axios";
axios.get("/products");           // FORBIDDEN

// NEVER use native fetch anywhere
fetch("/products");               // FORBIDDEN

// NEVER call api.get directly outside http.ts
import { api } from "@/utils/http";
api.get("/products");             // FORBIDDEN in components — use service layer

// ONLY allowed pattern in service files:
import { get, post } from "@/utils/http";
export const productService = {
  getAll: () => get<Product[]>("/products"),
};
```

### Service files

```typescript
// src/services/productService.ts
import { get } from "@/utils/http";
import type { Product, ProductFilters } from "@/types/product";

export const productKeys = {
  all:        ["products"] as const,
  lists:      () => [...productKeys.all, "list"] as const,
  list:       (f: ProductFilters) => [...productKeys.lists(), f] as const,
  detail:     (id: number) => [...productKeys.all, "detail", id] as const,
  categories: () => [...productKeys.all, "categories"] as const,
};

export const productService = {
  getAll:        (filters?: ProductFilters) =>
    get<Product[]>("/products", { params: { limit: filters?.limit } }),
  getById:       (id: number) => get<Product>(`/products/${id}`),
  getCategories: () => get<string[]>("/products/categories"),
  getByCategory: (category: string) =>
    get<Product[]>(`/products/category/${encodeURIComponent(category)}`),
};

// src/services/cartService.ts
import { get, post } from "@/utils/http";
import type { Cart, CreateCartPayload } from "@/types/cart";

export const cartKeys = {
  all:    ["carts"] as const,
  detail: (id: number) => [...cartKeys.all, id] as const,
};

export const cartService = {
  getAll:  () => get<Cart[]>("/carts"),
  getById: (id: number) => get<Cart>(`/carts/${id}`),
  create:  (payload: CreateCartPayload) => post<Cart, CreateCartPayload>("/carts", payload),
};

// src/services/authService.ts
import { post } from "@/utils/http";
import type { LoginPayload, AuthResponse } from "@/types/auth";

export const authService = {
  login: (payload: LoginPayload) => post<AuthResponse, LoginPayload>("/auth/login", payload),
};
```

---

## SKILL 2 — Fetching with TanStack Query v5

### Hooks

```typescript
// src/hooks/useProducts.ts
import { useQuery, keepPreviousData } from "@tanstack/react-query";
import { productService, productKeys } from "@/services/productService";

export function useProducts(filters?: ProductFilters) {
  return useQuery({
    queryKey: productKeys.list(filters ?? {}),
    queryFn: () => productService.getAll(filters),
    staleTime: 1000 * 60 * 5,
    placeholderData: keepPreviousData,
  });
}

export function useProduct(id: number) {
  return useQuery({
    queryKey: productKeys.detail(id),
    queryFn: () => productService.getById(id),
    enabled: !!id,
    staleTime: 1000 * 60 * 10,
  });
}

export function useCategories() {
  return useQuery({
    queryKey: productKeys.categories(),
    queryFn: productService.getCategories,
    staleTime: Infinity,
  });
}

// src/hooks/useAddToCart.ts
import { useMutation, useQueryClient } from "@tanstack/react-query";
import { cartService, cartKeys } from "@/services/cartService";

export function useAddToCart() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (payload: CreateCartPayload) => cartService.create(payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: cartKeys.all });
    },
  });
}
```

### Always handle all three states

```typescript
const { data, isLoading, isError, refetch } = useProducts(filters);

if (isLoading) return <ProductGridSkeleton />;
if (isError)   return <ErrorState onRetry={refetch} />;
if (!data?.length) return <EmptyState title={t("products.empty")} />;
return <ProductGrid products={data} />;
```

### Client-side pagination (FakeStore has no server total)

```typescript
const { data: all = [] } = useQuery({
  queryKey: productKeys.lists(),
  queryFn: productService.getAll,
  staleTime: Infinity,
});

const PAGE_SIZE = 8;
const [page, setPage] = useState(0);
const totalPages = Math.ceil(all.length / PAGE_SIZE);
const paginated = all.slice(page * PAGE_SIZE, (page + 1) * PAGE_SIZE);
```

---

## SKILL 3 — Animations with Framer Motion v12

> Always import from `"framer-motion"` — never subpaths.
> Always read variants from `src/utils/motionVariants.ts` — never write inline variants.

### Step 1: Write `src/utils/motionVariants.ts` at project start

```typescript
// src/utils/motionVariants.ts
import type { Variants, Transition } from "framer-motion";

// ─── Transitions ──────────────────────────────────────────────
export const smooth: Transition    = { duration: 0.45, ease: [0.25, 0.46, 0.45, 0.94] };
export const snappy: Transition    = { duration: 0.25, ease: [0.4, 0, 0.2, 1] };
export const springBounce: Transition = { type: "spring", stiffness: 400, damping: 30 };
export const springSmooth: Transition = { type: "spring", stiffness: 200, damping: 25 };

// ─── Fade ─────────────────────────────────────────────────────
export const fadeIn: Variants = {
  hidden:  { opacity: 0 },
  visible: { opacity: 1, transition: smooth },
  exit:    { opacity: 0, transition: snappy },
};

export const fadeUp: Variants = {
  hidden:  { opacity: 0, y: 32 },
  visible: { opacity: 1, y: 0, transition: smooth },
  exit:    { opacity: 0, y: -16, transition: snappy },
};

export const fadeDown: Variants = {
  hidden:  { opacity: 0, y: -32 },
  visible: { opacity: 1, y: 0, transition: smooth },
};

export const fadeLeft: Variants = {
  hidden:  { opacity: 0, x: -48 },
  visible: { opacity: 1, x: 0, transition: smooth },
};

export const fadeRight: Variants = {
  hidden:  { opacity: 0, x: 48 },
  visible: { opacity: 1, x: 0, transition: smooth },
};

// ─── Scale ────────────────────────────────────────────────────
export const scaleIn: Variants = {
  hidden:  { opacity: 0, scale: 0.85 },
  visible: { opacity: 1, scale: 1, transition: springSmooth },
  exit:    { opacity: 0, scale: 0.9, transition: snappy },
};

export const scaleUp: Variants = {
  rest:  { scale: 1 },
  hover: { scale: 1.04, transition: springBounce },
  tap:   { scale: 0.97, transition: snappy },
};

export const scaleUpSm: Variants = {
  rest:  { scale: 1 },
  hover: { scale: 1.02, transition: snappy },
  tap:   { scale: 0.98, transition: snappy },
};

// ─── Stagger containers ───────────────────────────────────────
export const staggerFast: Variants = {
  hidden:  {},
  visible: { transition: { staggerChildren: 0.05, delayChildren: 0.1 } },
};

export const staggerMed: Variants = {
  hidden:  {},
  visible: { transition: { staggerChildren: 0.08, delayChildren: 0.1 } },
};

export const staggerSlow: Variants = {
  hidden:  {},
  visible: { transition: { staggerChildren: 0.12, delayChildren: 0.1 } },
};

// ─── Card item (child of stagger container) ───────────────────
export const cardItem: Variants = {
  hidden:  { opacity: 0, y: 24, scale: 0.97 },
  visible: { opacity: 1, y: 0, scale: 1, transition: { ...smooth, duration: 0.4 } },
};

// ─── Hero ─────────────────────────────────────────────────────
export const heroText: Variants = {
  hidden:  { opacity: 0, y: 40, filter: "blur(8px)" },
  visible: { opacity: 1, y: 0, filter: "blur(0px)", transition: { ...smooth, duration: 0.6 } },
};

export const heroBadge: Variants = {
  hidden:  { opacity: 0, scale: 0.8, y: 16 },
  visible: { opacity: 1, scale: 1, y: 0, transition: springBounce },
};

export const heroImage: Variants = {
  hidden:  { opacity: 0, scale: 1.08, clipPath: "inset(0 100% 0 0)" },
  visible: {
    opacity: 1, scale: 1,
    clipPath: "inset(0 0% 0 0)",
    transition: { duration: 0.8, ease: [0.76, 0, 0.24, 1] },
  },
};

// ─── Drawers / overlays ───────────────────────────────────────
export const drawerRight: Variants = {
  hidden:  { x: "100%", opacity: 0 },
  visible: { x: 0, opacity: 1, transition: { ...springSmooth, damping: 30 } },
  exit:    { x: "100%", opacity: 0, transition: snappy },
};

export const drawerLeft: Variants = {
  hidden:  { x: "-100%", opacity: 0 },
  visible: { x: 0, opacity: 1, transition: { ...springSmooth, damping: 30 } },
  exit:    { x: "-100%", opacity: 0, transition: snappy },
};

export const overlay: Variants = {
  hidden:  { opacity: 0 },
  visible: { opacity: 1, transition: { duration: 0.2 } },
  exit:    { opacity: 0, transition: { duration: 0.15 } },
};

// ─── Page transition ──────────────────────────────────────────
export const pageEnter: Variants = {
  hidden:  { opacity: 0, y: 16 },
  visible: { opacity: 1, y: 0, transition: { ...smooth, duration: 0.35 } },
  exit:    { opacity: 0, y: -8, transition: snappy },
};

// ─── Scroll reveal ────────────────────────────────────────────
export const revealUp: Variants = {
  hidden:  { opacity: 0, y: 48 },
  visible: { opacity: 1, y: 0, transition: smooth },
};

export const revealLeft: Variants = {
  hidden:  { opacity: 0, x: -56 },
  visible: { opacity: 1, x: 0, transition: smooth },
};

export const revealRight: Variants = {
  hidden:  { opacity: 0, x: 56 },
  visible: { opacity: 1, x: 0, transition: smooth },
};
```

### Step 2: useScrollReveal hook

```typescript
// src/hooks/useScrollReveal.ts
import { useAnimation } from "framer-motion";
import { useEffect, useRef } from "react";

export function useScrollReveal(threshold = 0.15) {
  const ref = useRef<HTMLElement>(null);
  const controls = useAnimation();

  useEffect(() => {
    const el = ref.current;
    if (!el) return;

    // Respect prefers-reduced-motion
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      controls.start("visible");
      return;
    }

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          controls.start("visible");
          observer.unobserve(el);
        }
      },
      { threshold }
    );

    observer.observe(el);
    return () => observer.disconnect();
  }, [controls, threshold]);

  return { ref, controls };
}
```

### Step 3: Animation usage patterns

**Product grid with stagger:**
```tsx
import { motion } from "framer-motion";
import { staggerMed, cardItem } from "@/utils/motionVariants";

<motion.div
  className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4"
  variants={staggerMed}
  initial="hidden"
  animate="visible"
>
  {products.map((product) => (
    <motion.div key={product.id} variants={cardItem}>
      <ProductCard product={product} />
    </motion.div>
  ))}
</motion.div>
```

**Card hover:**
```tsx
import { motion } from "framer-motion";
import { scaleUp } from "@/utils/motionVariants";

<motion.div
  variants={scaleUp}
  initial="rest"
  whileHover="hover"
  whileTap="tap"
  className="group cursor-pointer rounded-lg border border-border bg-card overflow-hidden"
>
  <div className="relative aspect-square overflow-hidden bg-muted">
    <motion.img
      src={product.image}
      alt={product.title}
      className="w-full h-full object-contain p-4"
      whileHover={{ scale: 1.08 }}
      transition={{ duration: 0.4, ease: "easeOut" }}
      loading="lazy"
    />
  </div>
</motion.div>
```

### Image URL Helper — LoremFlickr Integration

```typescript
// src/utils/loremFlickr.ts
/**
 * Generate LoremFlickr image URLs with keywords
 * Used for hero sections, product placeholders, and dynamic content
 */
export interface FlickrImageParams {
  width?: number;        // Default: 1920
  height?: number;       // Default: 1080
  keywords?: string[];   // e.g., ["technology", "design", "startup"]
  cacheBreaker?: boolean; // Add timestamp to prevent caching (default: false)
}

export function generateFlickrUrl({
  width = 1920,
  height = 1080,
  keywords = ["technology", "design"],
  cacheBreaker = false,
}: FlickrImageParams = {}): string {
  // Validate and clean keywords
  const cleanKeywords = keywords
    .map((kw) => kw.toLowerCase().trim())
    .filter((kw) => kw.length > 0)
    .join(",");

  const baseUrl = `https://loremflickr.com/${width}/${height}/${cleanKeywords || "technology"}`;

  // Add cache buster for dynamic content (timestamps don't work with LoremFlickr, use random)
  if (cacheBreaker) {
    const random = Math.random().toString(36).substring(7);
    return `${baseUrl}?random=${random}`;
  }

  return baseUrl;
}

// Usage examples:
// generateFlickrUrl() → default 1920x1080 tech image
// generateFlickrUrl({ keywords: ["travel", "beach", "sunset"] })
// generateFlickrUrl({ width: 800, height: 600, keywords: ["product", "tech"] })
```

**Hero section with LoremFlickr:**
```tsx
import { motion } from "framer-motion";
import { useState, useEffect } from "react";
import { staggerFast, heroBadge, heroText, fadeUp } from "@/utils/motionVariants";
import { generateFlickrUrl } from "@/utils/loremFlickr";
import { ArrowRight, Play } from "lucide-react";

interface HeroProps {
  badge?: string;
  title: string;
  subtitle: string;
  ctaText: string;
  ctaSecondary?: string;
  imageKeywords?: string[];
  onCTAClick?: () => void;
  onSecondaryClick?: () => void;
}

export function HeroSection({
  badge = "New Release",
  title,
  subtitle,
  ctaText,
  ctaSecondary,
  imageKeywords = ["technology", "innovation", "design"],
  onCTAClick,
  onSecondaryClick,
}: HeroProps) {
  const [heroImage, setHeroImage] = useState("");

  useEffect(() => {
    // Generate LoremFlickr URL on mount
    setHeroImage(generateFlickrUrl({
      width: 1920,
      height: 1080,
      keywords: imageKeywords,
    }));
  }, [imageKeywords]);

  return (
    <section className="relative min-h-screen overflow-hidden bg-gradient-to-br from-background via-background to-primary/5">
      {/* Background grid pattern */}
      <div className="absolute inset-0 bg-grid-pattern opacity-5" />

      <div className="relative mx-auto max-w-7xl grid grid-cols-1 lg:grid-cols-2 items-center gap-8 lg:gap-12 px-4 sm:px-6 lg:px-8 py-20 lg:py-32 min-h-screen">
        {/* Left: Content */}
        <motion.div
          className="flex flex-col gap-8 lg:gap-10"
          variants={staggerFast}
          initial="hidden"
          animate="visible"
        >
          {/* Badge */}
          <motion.div variants={heroBadge}>
            <div className="inline-flex items-center gap-2 rounded-full border border-primary/20 bg-primary/10 px-4 py-1.5 backdrop-blur-sm">
              <div className="h-2 w-2 rounded-full bg-primary animate-pulse" />
              <span className="text-xs font-semibold uppercase tracking-widest text-primary">
                {badge}
              </span>
            </div>
          </motion.div>

          {/* Heading */}
          <motion.div variants={heroText} className="space-y-4">
            <h1 className="text-5xl font-bold leading-tight sm:text-6xl lg:text-7xl xl:text-8xl text-foreground">
              {title}
            </h1>
            {/* Accent line */}
            <motion.div
              className="h-1 w-24 rounded-full bg-gradient-to-r from-primary to-primary/40"
              initial={{ width: 0 }}
              animate={{ width: 96 }}
              transition={{ duration: 0.8, delay: 0.2 }}
            />
          </motion.div>

          {/* Description */}
          <motion.p variants={fadeUp} className="max-w-lg text-lg leading-relaxed text-muted-foreground">
            {subtitle}
          </motion.p>

          {/* CTA Buttons */}
          <motion.div variants={fadeUp} className="flex flex-col gap-4 sm:flex-row sm:gap-6">
            <button
              onClick={onCTAClick}
              className="group relative inline-flex items-center justify-center gap-2 rounded-lg bg-primary px-8 py-4 font-semibold text-primary-foreground transition-all duration-300 hover:shadow-lg hover:shadow-primary/50 active:scale-95"
            >
              {ctaText}
              <ArrowRight className="h-5 w-5 transition-transform group-hover:translate-x-1" />
            </button>

            {ctaSecondary && (
              <button
                onClick={onSecondaryClick}
                className="group inline-flex items-center justify-center gap-2 rounded-lg border border-border bg-card px-8 py-4 font-semibold text-foreground transition-all duration-300 hover:border-primary/50 hover:bg-primary/5 active:scale-95"
              >
                <Play className="h-5 w-5 fill-current" />
                {ctaSecondary}
              </button>
            )}
          </motion.div>

          {/* Stats row (optional) */}
          <motion.div variants={fadeUp} className="flex gap-8 pt-8 border-t border-border/50">
            {[
              { label: "Happy Clients", value: "10K+" },
              { label: "Projects Done", value: "500+" },
            ].map((stat) => (
              <div key={stat.label}>
                <div className="text-2xl font-bold text-foreground">{stat.value}</div>
                <div className="text-sm text-muted-foreground">{stat.label}</div>
              </div>
            ))}
          </motion.div>
        </motion.div>

        {/* Right: Image with animations */}
        <motion.div
          className="relative h-[500px] sm:h-[600px] lg:h-[700px] w-full"
          initial={{ opacity: 0, scale: 1.1 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.8, ease: [0.25, 0.46, 0.45, 0.94] }}
        >
          {/* Image container with parallax effect */}
          <div className="relative h-full w-full overflow-hidden rounded-2xl border border-border/50 bg-muted shadow-2xl">
            {/* Animated image */}
            <motion.img
              src={heroImage}
              alt="Hero visual"
              className="h-full w-full object-cover"
              initial={{ scale: 1.2, filter: "blur(10px)" }}
              animate={{ scale: 1, filter: "blur(0px)" }}
              transition={{ duration: 0.6, ease: "easeOut" }}
              loading="lazy"
            />

            {/* Overlay gradient */}
            <div className="absolute inset-0 bg-gradient-to-br from-transparent via-transparent to-background/20" />

            {/* Animated accent borders */}
            <motion.div
              className="absolute inset-0 rounded-2xl border-2 border-primary/20"
              animate={{
                borderColor: ["rgba(var(--color-primary), 0.2)", "rgba(var(--color-primary), 0.4)", "rgba(var(--color-primary), 0.2)"],
              }}
              transition={{ duration: 3, repeat: Infinity }}
            />

            {/* Floating badge on image */}
            <motion.div
              className="absolute bottom-8 left-8 rounded-lg bg-background/80 backdrop-blur-md border border-border/50 px-4 py-3"
              animate={{ y: [0, -10, 0] }}
              transition={{ duration: 3, repeat: Infinity }}
            >
              <p className="text-sm font-semibold text-foreground">
                ✨ Premium Quality
              </p>
            </motion.div>
          </div>

          {/* Background glow effect */}
          <motion.div
            className="absolute -inset-4 -z-10 rounded-2xl bg-gradient-to-r from-primary/30 to-primary/10 blur-3xl"
            animate={{ opacity: [0.5, 1, 0.5] }}
            transition={{ duration: 4, repeat: Infinity }}
          />
        </motion.div>
      </div>

      {/* Scroll indicator */}
      <motion.div
        className="absolute bottom-8 left-1/2 -translate-x-1/2 flex flex-col items-center gap-2"
        animate={{ y: [0, 8, 0] }}
        transition={{ duration: 2, repeat: Infinity }}
      >
        <span className="text-xs uppercase tracking-widest text-muted-foreground">Scroll to explore</span>
        <div className="h-6 w-1 rounded-full border border-muted-foreground/50" />
      </motion.div>
    </section>
  );
}
```

**Usage in page component:**
```tsx
import { HeroSection } from "@/components/sections/HeroSection";

export function HomePage() {
  return (
    <HeroSection
      badge="Featured Project"
      title="Build Amazing Things"
      subtitle="Create stunning digital experiences with our modern toolkit and cutting-edge components."
      ctaText="Get Started"
      ctaSecondary="Watch Demo"
      imageKeywords={["startup", "technology", "innovation", "design"]}
      onCTAClick={() => navigate("/products")}
      onSecondaryClick={() => setShowDemo(true)}
    />
  );
}
```

**Scroll reveal section:**
```tsx
import { motion } from "framer-motion";
import { useScrollReveal } from "@/hooks/useScrollReveal";
import { staggerMed, revealUp, cardItem } from "@/utils/motionVariants";

export function FeaturesSection() {
  const { ref, controls } = useScrollReveal();

  return (
    <motion.section
      ref={ref as React.Ref<HTMLElement>}
      variants={staggerMed}
      initial="hidden"
      animate={controls}
      className="py-20 px-4 lg:px-8"
    >
      <motion.h2 className="text-3xl font-bold text-center mb-12" variants={revealUp}>
        {t("features.title")}
      </motion.h2>
      <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
        {features.map((f) => (
          <motion.div key={f.id} variants={cardItem}><FeatureCard feature={f} /></motion.div>
        ))}
      </div>
    </motion.section>
  );
}
```

**Cart drawer with AnimatePresence:**
```tsx
import { motion, AnimatePresence } from "framer-motion";
import { drawerRight, overlay } from "@/utils/motionVariants";
import { useUIStore } from "@/store/uiStore";

export function CartDrawer() {
  const { cartOpen, toggleCart } = useUIStore();

  return (
    <AnimatePresence>
      {cartOpen && (
        <>
          <motion.div
            className="fixed inset-0 z-40 bg-black/50"
            variants={overlay}
            initial="hidden" animate="visible" exit="exit"
            onClick={toggleCart}
          />
          <motion.aside
            className="fixed inset-y-0 end-0 z-50 w-full max-w-sm bg-background shadow-xl p-6 overflow-y-auto"
            variants={drawerRight}
            initial="hidden" animate="visible" exit="exit"
          >
            {/* cart items */}
          </motion.aside>
        </>
      )}
    </AnimatePresence>
  );
}
```

**Page transition wrapper:**
```tsx
// src/components/layout/PageTransition.tsx
import { motion, AnimatePresence } from "framer-motion";
import { pageEnter } from "@/utils/motionVariants";
import { useLocation } from "react-router-dom";

export function PageTransition({ children }: { children: React.ReactNode }) {
  const location = useLocation();
  return (
    <AnimatePresence mode="wait">
      <motion.div
        key={location.pathname}
        variants={pageEnter}
        initial="hidden" animate="visible" exit="exit"
      >
        {children}
      </motion.div>
    </AnimatePresence>
  );
}
```

---

## SKILL 4 — Responsive Layout

```tsx
// Container — on every page
<div className="mx-auto w-full max-w-7xl px-4 sm:px-6 lg:px-8">

// Grid presets
"grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4"  // products
"grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3"                 // features
"grid grid-cols-2 gap-4 sm:grid-cols-4"                                // stats

// Images
<div className="relative aspect-square w-full overflow-hidden rounded-md bg-muted">
  <img src={product.image} alt={product.title}
    className="h-full w-full object-contain p-4 transition-transform duration-300 group-hover:scale-105"
    loading="lazy" />
</div>

// Buttons
<Button className="w-full sm:w-auto" size="lg">

// Typography
<h1 className="text-2xl font-bold sm:text-3xl lg:text-5xl xl:text-6xl">
<p  className="text-sm sm:text-base leading-relaxed text-muted-foreground">
```

**Navbar pattern:**
```tsx
import { motion } from "framer-motion";
import { fadeDown } from "@/utils/motionVariants";
import { useUIStore } from "@/store/uiStore";

export function Navbar() {
  const [scrolled, setScrolled] = useState(false);
  const { toggleCart } = useUIStore();

  useEffect(() => {
    const fn = () => setScrolled(window.scrollY > 80);
    window.addEventListener("scroll", fn, { passive: true });
    return () => window.removeEventListener("scroll", fn);
  }, []);

  return (
    <motion.header
      variants={fadeDown} initial="hidden" animate="visible"
      className={cn(
        "sticky top-0 z-50 w-full transition-all duration-300",
        scrolled ? "border-b border-border bg-background/95 backdrop-blur-md" : "bg-transparent"
      )}
    >
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
        <Link to="/" className="font-heading text-xl font-bold text-primary">Brand</Link>

        {/* Desktop nav */}
        <nav className="hidden md:flex items-center gap-6">
          {navLinks.map(({ to, label }) => (
            <NavLink key={to} to={to}
              className={({ isActive }) =>
                cn("text-sm font-medium transition-colors hover:text-primary",
                   isActive ? "text-primary" : "text-muted-foreground")}
            >{label}</NavLink>
          ))}
        </nav>

        <div className="flex items-center gap-2">
          <Button variant="ghost" size="icon" onClick={toggleCart} aria-label={t("nav.cart")}>
            <ShoppingCart className="h-5 w-5" />
          </Button>
          <Sheet>
            <SheetTrigger asChild className="md:hidden">
              <Button variant="ghost" size="icon" aria-label={t("nav.menu")}>
                <Menu className="h-5 w-5" />
              </Button>
            </SheetTrigger>
            <SheetContent side="left" className="w-72">
              <nav className="flex flex-col gap-4 pt-8">
                {navLinks.map(({ to, label }) => (
                  <NavLink key={to} to={to}
                    className="text-base font-medium text-foreground hover:text-primary transition-colors"
                  >{label}</NavLink>
                ))}
              </nav>
            </SheetContent>
          </Sheet>
        </div>
      </div>
    </motion.header>
  );
}
```

---

## SKILL 5 — TypeScript Types

```typescript
// src/types/product.ts
export interface Product {
  id: number; title: string; price: number;
  description: string; category: string; image: string;
  rating: { rate: number; count: number };
}
export interface ProductFilters {
  category?: string; limit?: number;
  sortBy?: "price-asc" | "price-desc" | "rating";
}

// src/types/cart.ts
export interface CartProduct { productId: number; quantity: number; }
export interface Cart { id: number; userId: number; date: string; products: CartProduct[]; }
export interface CreateCartPayload { userId: number; date: string; products: CartProduct[]; }

// src/types/auth.ts
export interface LoginPayload { username: string; password: string; }
export interface AuthResponse { token: string; }
export interface AuthUser { username: string; token: string; }
```

---

## SKILL 6 — Zustand Stores (v5)

```typescript
// src/store/authStore.ts
import { create } from "zustand";
import { persist } from "zustand/middleware";
import type { AuthUser } from "@/types/auth";

interface AuthState {
  token: string | null; user: AuthUser | null; isAuthenticated: boolean;
  setAuth: (token: string, user: AuthUser) => void;
  logout: () => void;
}
export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      token: null, user: null, isAuthenticated: false,
      setAuth: (token, user) => set({ token, user, isAuthenticated: true }),
      logout: () => set({ token: null, user: null, isAuthenticated: false }),
    }),
    { name: "auth" }
  )
);

// src/store/uiStore.ts
import { create } from "zustand";
interface UIState {
  cartOpen: boolean;
  toggleCart: () => void;
}
export const useUIStore = create<UIState>()((set) => ({
  cartOpen: false,
  toggleCart: () => set((s) => ({ cartOpen: !s.cartOpen })),
}));

// src/store/cartStore.ts
import { create } from "zustand";
import { persist } from "zustand/middleware";
import type { Product } from "@/types/product";

interface CartItem extends Product { quantity: number; }
interface CartState {
  items: CartItem[];
  addItem: (p: Product) => void;
  removeItem: (id: number) => void;
  updateQty: (id: number, qty: number) => void;
  clearCart: () => void;
  total: () => number;
}
export const useCartStore = create<CartState>()(
  persist(
    (set, get) => ({
      items: [],
      addItem: (p) => set((s) => {
        const ex = s.items.find((i) => i.id === p.id);
        return ex
          ? { items: s.items.map((i) => i.id === p.id ? { ...i, quantity: i.quantity + 1 } : i) }
          : { items: [...s.items, { ...p, quantity: 1 }] };
      }),
      removeItem: (id) => set((s) => ({ items: s.items.filter((i) => i.id !== id) })),
      updateQty: (id, qty) => set((s) => ({
        items: qty <= 0
          ? s.items.filter((i) => i.id !== id)
          : s.items.map((i) => i.id === id ? { ...i, quantity: qty } : i),
      })),
      clearCart: () => set({ items: [] }),
      total: () => get().items.reduce((sum, i) => sum + i.price * i.quantity, 0),
    }),
    { name: "cart" }
  )
);
```

---

## SKILL 7 — UI Quality

```typescript
// src/lib/utils.ts — currency formatter
export function formatDZD(amount: number): string {
  return new Intl.NumberFormat(
    import.meta.env.VITE_CURRENCY_LOCALE ?? "en-DZ",
    { style: "currency", currency: import.meta.env.VITE_CURRENCY_CODE ?? "DZD",
      minimumFractionDigits: 0, maximumFractionDigits: 0 }
  ).format(amount);
}
// Output: "1,250 DZD"
```

**Skeleton (must mirror real layout):**
```tsx
export function ProductCardSkeleton() {
  return (
    <div className="rounded-lg border border-border bg-card overflow-hidden">
      <Skeleton className="aspect-square w-full" />
      <div className="p-4 space-y-3">
        <Skeleton className="h-3 w-1/3" />
        <Skeleton className="h-4 w-full" />
        <Skeleton className="h-4 w-2/3" />
        <div className="flex items-center justify-between pt-1">
          <Skeleton className="h-5 w-16" />
          <Skeleton className="h-4 w-10" />
        </div>
        <Skeleton className="h-9 w-full" />
      </div>
    </div>
  );
}
```

**Loading mutation button:**
```tsx
import { motion } from "framer-motion";

<Button onClick={() => mutate(payload)} disabled={isPending} className="w-full sm:w-auto min-w-[140px]">
  {isPending ? (
    <span className="flex items-center gap-2">
      <motion.span animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 0.8, ease: "linear" }}>
        <Loader2 className="h-4 w-4" />
      </motion.span>
      {t("common.loading")}
    </span>
  ) : t("cart.addToCart")}
</Button>
```

**ErrorState:**
```tsx
import { motion } from "framer-motion";
import { scaleIn } from "@/utils/motionVariants";

export function ErrorState({ message, onRetry }: { message?: string; onRetry?: () => void }) {
  return (
    <motion.div variants={scaleIn} initial="hidden" animate="visible"
      className="flex flex-col items-center justify-center gap-4 py-20 text-center px-4"
    >
      <AlertCircle className="h-12 w-12 text-destructive" />
      <div className="space-y-1">
        <h3 className="font-medium text-foreground">{t("errors.title")}</h3>
        <p className="text-sm text-muted-foreground">{message ?? t("errors.generic")}</p>
      </div>
      {onRetry && <Button variant="outline" onClick={onRetry}>{t("common.retry")}</Button>}
    </motion.div>
  );
}
```

---

## SKILL 8 — index.css (Tailwind v4 + OKLCH)

```css
/* src/index.css */
@import "tailwindcss";
@import "tw-animate-css";

@theme {
  --color-background:           oklch(1 0 0);
  --color-foreground:           oklch(0.09 0 0);
  --color-primary:              oklch(0.45 0.18 250);
  --color-primary-foreground:   oklch(0.99 0 0);
  --color-secondary:            oklch(0.96 0 0);
  --color-secondary-foreground: oklch(0.09 0 0);
  --color-muted:                oklch(0.96 0 0);
  --color-muted-foreground:     oklch(0.55 0 0);
  --color-accent:               oklch(0.96 0 0);
  --color-accent-foreground:    oklch(0.09 0 0);
  --color-destructive:          oklch(0.55 0.22 27);
  --color-border:               oklch(0.92 0 0);
  --color-input:                oklch(0.92 0 0);
  --color-ring:                 oklch(0.45 0.18 250);
  --color-card:                 oklch(1 0 0);
  --color-card-foreground:      oklch(0.09 0 0);

  --font-heading: "Geist Variable", sans-serif;
  --font-body:    "Figtree Variable", sans-serif;
  --font-mono:    ui-monospace, monospace;

  --radius: 0.5rem;
}

.dark {
  --color-background:       oklch(0.07 0 0);
  --color-foreground:       oklch(0.97 0 0);
  --color-card:             oklch(0.1 0 0);
  --color-border:           oklch(0.2 0 0);
  --color-muted:            oklch(0.15 0 0);
  --color-muted-foreground: oklch(0.65 0 0);
}

@layer base {
  * { @apply border-border; }
  body { @apply bg-background text-foreground font-body antialiased; }
  h1, h2, h3, h4, h5, h6 { @apply font-heading; }
}
```

---

## SKILL 9 — Quality Checklist

```
HTTP Layer
☐ Zero direct fetch() calls anywhere in source
☐ Zero axios imports outside src/utils/http.ts
☐ All services import only { get, post, put, del } from "@/utils/http"
☐ No api.get / api.post calls outside http.ts

Fetching
☐ useQuery for all reads — zero useEffect for data
☐ useMutation for all writes
☐ keepPreviousData on all paginated queries
☐ Query key factories in service files
☐ isLoading / isError / empty all handled

Animations
☐ src/utils/motionVariants.ts written at project start
☐ All variants imported from motionVariants.ts — zero inline variants
☐ Stagger containers on all grids and lists
☐ Hero uses heroBadge / heroText / heroImage
☐ Cart drawer uses drawerRight + AnimatePresence
☐ Pages wrapped in PageTransition
☐ Scroll sections use useScrollReveal + revealUp
☐ Cards use scaleUp whileHover + whileTap
☐ prefers-reduced-motion respected in useScrollReveal
☐ No useMemo/useCallback added manually (React Compiler active)

Responsive
☐ Mobile-first: base → sm → md → lg → xl
☐ Container on every page
☐ Nav collapses to Sheet on mobile (md:hidden hamburger)
☐ Images: aspect-square + object-contain + loading="lazy"
☐ Buttons: w-full mobile → w-auto sm
☐ RTL logical props: ms-/ps-/start-/end- (not ml-/pl-/left-/right-)

UI
☐ Skeletons mirror real component shape exactly
☐ formatDZD() for all prices — zero $ symbols
☐ Colors from CSS vars — zero hardcoded hex/hsl/oklch inline
☐ aria-label on all icon-only buttons
☐ All strings via i18n keys

Tailwind v4
☐ No tailwind.config.js in project root
☐ src/index.css starts with @import "tailwindcss"
☐ All colors in @theme use oklch() format
```