# Developer Agent: Ultimate Comprehensive Skills Guide

**Last Updated:** 2024  
**Purpose:** Complete reference for creating production-ready React/TypeScript websites with responsive design, animations, internationalization, and accessibility.

---

## ⚠️ CRITICAL RULE: Project Cloning & Setup

**ONLY clone and setup this project:**
```
https://github.com/YacineMK/template-test.git
```

**DO NOT clone, setup, or work with any other project repository.**

**This is the ONLY approved project repository for this development workflow.**

---

## Table of Contents

1. [React Best Practices & Patterns](#react-best-practices--patterns)
2. [FakeStore API Reference](#fakestore-api-reference)
3. [Tailwind CSS v4 Complete Setup](#tailwind-css-v4-complete-setup)
4. [Production-Ready Pages & Responsive Design](#production-ready-pages--responsive-design)
5. [Modern UI Patterns & Components](#modern-ui-patterns--components)
6. [Complete Workflow: 11-Step Process](#complete-workflow-11-step-process)
7. [Implementation Guide & Quality Standards](#implementation-guide--quality-standards)

---

# React Best Practices & Patterns

## Component Architecture

### Props Interface Pattern

Always define props as an interface, not inline:

```typescript
interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "secondary" | "ghost";
  size?: "sm" | "md" | "lg";
  isLoading?: boolean;
  children: React.ReactNode;
}

export function Button({
  variant = "primary",
  size = "md",
  isLoading = false,
  children,
  className,
  ...props
}: ButtonProps) {
  return (
    <button
      className={cn(
        "font-semibold transition-colors",
        // Variants
        {
          "bg-primary text-white hover:bg-primary/90": variant === "primary",
          "border border-border hover:bg-muted": variant === "secondary",
          "hover:bg-muted": variant === "ghost",
        },
        // Sizes
        {
          "px-3 py-1 text-sm": size === "sm",
          "px-4 py-2 text-base": size === "md",
          "px-6 py-3 text-lg": size === "lg",
        },
        className
      )}
      disabled={isLoading}
      {...props}
    >
      {isLoading ? "Loading..." : children}
    </button>
  );
}
```

### Compound Components Pattern

For complex components with multiple parts:

```typescript
// Define namespace
export function Card({ children }: { children: React.ReactNode }) {
  return <div className="rounded-lg border border-border bg-background">{children}</div>;
}

Card.Header = function CardHeader({ children }: { children: React.ReactNode }) {
  return <div className="px-6 py-5 border-b border-border">{children}</div>;
};

Card.Content = function CardContent({ children }: { children: React.ReactNode }) {
  return <div className="px-6 py-5">{children}</div>;
};

Card.Footer = function CardFooter({ children }: { children: React.ReactNode }) {
  return <div className="px-6 py-4 border-t border-border bg-muted/30">{children}</div>;
};

// Usage
<Card>
  <Card.Header>
    <h2>Title</h2>
  </Card.Header>
  <Card.Content>
    <p>Content</p>
  </Card.Content>
  <Card.Footer>
    <Button>Action</Button>
  </Card.Footer>
</Card>
```

### Render Props vs Custom Hooks

Prefer custom hooks for logic reuse:

```typescript
// ❌ Avoid: Render props (harder to compose)
<DataFetcher render={(data) => <Component data={data} />} />

// ✅ Prefer: Custom hooks (cleaner, composable)
function useData() {
  const [data, setData] = useState(null);
  // Logic here
  return { data, isLoading, error };
}

export function Component() {
  const { data } = useData();
  return <div>{data}</div>;
}
```

## Data Fetching with TanStack Query

### Basic useQuery Pattern

```typescript
import { useQuery } from "@tanstack/react-query";
import { productService } from "@/services/productService";
import { productKeys } from "@/queryKeys";

export function ProductList() {
  // Automatic caching, refetching, deduplication
  const { data: products, isLoading, isError, refetch } = useQuery({
    queryKey: productKeys.list(),
    queryFn: () => productService.getAll(),
    staleTime: 1000 * 60 * 5, // 5 minutes
    gcTime: 1000 * 60 * 10, // 10 minutes (was cacheTime)
  });

  if (isLoading) return <LoadingState />;
  if (isError) return <ErrorState onRetry={refetch} />;

  return (
    <ul>
      {products?.map((p) => (
        <li key={p.id}>{p.title}</li>
      ))}
    </ul>
  );
}
```

### Dependent Queries

```typescript
// Wait for userId before fetching cart
const { data: user } = useQuery({
  queryKey: ["user"],
  queryFn: () => userService.get(1),
});

const { data: cart } = useQuery({
  queryKey: ["cart", user?.id],
  queryFn: () => cartService.get(user!.id),
  enabled: !!user, // Only run when user exists
});
```

### Mutations with Optimistic Updates

```typescript
const { mutate, isPending } = useMutation({
  mutationFn: (product: Product) => productService.create(product),
  
  onMutate: async (newProduct) => {
    // Cancel outgoing queries
    await queryClient.cancelQueries({ queryKey: productKeys.all });
    
    // Snapshot current data
    const prevData = queryClient.getQueryData(productKeys.list());
    
    // Optimistically update UI
    queryClient.setQueryData(productKeys.list(), (old: Product[] | undefined) => [
      ...(old || []),
      { ...newProduct, id: Date.now() },
    ]);
    
    return { prevData };
  },
  
  onError: (err, newProduct, context) => {
    // Revert on error
    queryClient.setQueryData(productKeys.list(), context?.prevData);
    toast("Failed to create product", "error");
  },
  
  onSuccess: () => {
    // Refetch fresh data
    queryClient.invalidateQueries({ queryKey: productKeys.all });
    toast("Product created", "success");
  },
});
```

### Query Key Factory Pattern

```typescript
// src/queryKeys.ts
export const productKeys = {
  all: ["products"] as const,
  lists: () => [...productKeys.all, "list"] as const,
  list: (limit?: number) => [...productKeys.lists(), limit] as const,
  details: () => [...productKeys.all, "detail"] as const,
  detail: (id: number) => [...productKeys.details(), id] as const,
  categories: () => [...productKeys.all, "categories"] as const,
};

// Usage
useQuery({
  queryKey: productKeys.list(12),
  queryFn: () => productService.getAll(12),
});

// Invalidate all lists when adding product
queryClient.invalidateQueries({ queryKey: productKeys.lists() });
```

## Error Handling

### Service Layer Errors

```typescript
// src/services/productService.ts
export const productService = {
  getAll: async (limit?: number) => {
    try {
      const { data } = await api.get<Product[]>("/products", {
        params: limit ? { limit } : {},
      });
      return data;
    } catch (error) {
      if (axios.isAxiosError(error)) {
        console.error("API Error:", error.response?.status, error.message);
      }
      throw error; // Let useQuery handle it
    }
  },
};
```

### Component Level Error Handling

```typescript
export function ProductPage() {
  const { data, isError, error, refetch } = useQuery({
    queryKey: ["product"],
    queryFn: () => productService.getById(1),
  });

  if (isError) {
    return (
      <ErrorState
        title="Failed to load product"
        message={error instanceof Error ? error.message : "Unknown error"}
        onRetry={refetch}
      />
    );
  }

  return <div>{data?.title}</div>;
}
```

## State Management with Zustand

### Client-Only State Pattern

Always use Zustand for client state ONLY. Never cache server data (use React Query instead).

```typescript
// ✅ GOOD: UI state only
export const useUIStore = create<UIState>((set) => ({
  isDark: localStorage.getItem("theme") === "dark",
  isCartOpen: false,
  toggleDark: () => {
    set((s) => {
      const isDark = !s.isDark;
      localStorage.setItem("theme", isDark ? "dark" : "light");
      return { isDark };
    });
  },
  toggleCart: () => set((s) => ({ isCartOpen: !s.isCartOpen })),
}));

// ✅ GOOD: Auth tokens (user doesn't change server-side often)
export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      userId: null,
      token: null,
      setAuth: (userId, token) => set({ userId, token }),
      logout: () => set({ userId: null, token: null }),
    }),
    { name: "auth-storage" }
  )
);

// ❌ WRONG: Never cache server data in Zustand
// Instead use useQuery + React Query
// const { data: products } = useQuery(...) // DO THIS
// NOT: useProductStore() with cached products
```

### Persist Middleware

```typescript
export const useCartStore = create<CartStore>()(
  persist(
    (set) => ({
      items: [],
      addItem: (item) => set((s) => ({ items: [...s.items, item] })),
      clear: () => set({ items: [] }),
    }),
    {
      name: "cart-storage", // Key in localStorage
      storage: localStorage, // Or sessionStorage
      partialize: (state) => ({ items: state.items }), // Only persist items
    }
  )
);
```

## Accessibility (WCAG 2.1 AA)

### Semantic HTML

```typescript
// ✅ DO: Use semantic elements
<header>Navigation</header>
<nav>Links</nav>
<main>Content</main>
<section>Group of content</section>
<article>Self-contained content</article>
<aside>Related content</aside>
<footer>Footer</footer>

// ❌ DON'T: Overuse divs
<div>Navigation</div>
<div>Links</div>
<div>Content</div>
```

### ARIA Labels

```typescript
// Icon buttons must have labels
<button aria-label="Close modal">
  <X className="w-5 h-5" />
</button>

// Active navigation
<Link
  to="/products"
  aria-current={isActive ? "page" : undefined}
>
  Products
</Link>

// Form labels
<label htmlFor="email">Email</label>
<input id="email" type="email" />

// List landmarks
<ul role="list">
  {items.map((item) => (
    <li key={item.id}>{item.name}</li>
  ))}
</ul>
```

### Focus Management

```typescript
// Focus on error
const firstErrorRef = useRef<HTMLInputElement>(null);

function onSubmit(data: FormData) {
  const errors = validate(data);
  if (errors.length > 0) {
    firstErrorRef.current?.focus();
  }
}

return <input ref={firstErrorRef} />;

// Focus on modal open
const modalRef = useRef<HTMLDivElement>(null);

useEffect(() => {
  if (isOpen) {
    modalRef.current?.focus();
  }
}, [isOpen]);

return (
  <div ref={modalRef} role="dialog" tabIndex={-1}>
    {children}
  </div>
);
```

### Color Contrast & Readability

```css
/* ✅ Good contrast: >4.5:1 for text */
.text-foreground {
  /* Dark text on light background */
  color: rgb(0, 0, 0);
}

.dark .text-foreground {
  /* Light text on dark background */
  color: rgb(255, 255, 255);
}

/* Avoid: Insufficient contrast */
/* ❌ Light gray on white: too low */
```

## TypeScript Best Practices

### No `any` Type

```typescript
// ❌ NEVER use any
function process(data: any) {}

// ✅ Always type explicitly
function process(data: Product): void {}

// ✅ For unknown external data
function process(data: unknown): void {
  if (isProduct(data)) {
    // Now typed as Product
  }
}
```

### Generics for Reusability

```typescript
// Generic API response type
interface ApiResponse<T> {
  data: T;
  success: boolean;
  message?: string;
}

// Reuse for any data type
async function get<T>(url: string): Promise<ApiResponse<T>> {
  const response = await fetch(url);
  return response.json();
}

// Usage
const { data: products } = await get<Product[]>("/products");
```

### Typed Imports

```typescript
// ✅ Type-safe imports
import type { Product } from "@/types/product";
import { productService } from "@/services/productService";

// ✅ Import interfaces as types
import type { FC, ReactNode } from "react";
```

## Performance Optimization

### Code Splitting with React.lazy()

```typescript
// src/routes.tsx
const HomePage = lazy(() => import("@/pages/Home"));
const ProductsPage = lazy(() => import("@/pages/Products"));
const CartPage = lazy(() => import("@/pages/Cart"));

export const router = createBrowserRouter([
  {
    path: "/",
    element: <RootLayout />,
    children: [
      {
        index: true,
        element: (
          <Suspense fallback={<PageLoader />}>
            <HomePage />
          </Suspense>
        ),
      },
      {
        path: "products",
        element: (
          <Suspense fallback={<PageLoader />}>
            <ProductsPage />
          </Suspense>
        ),
      },
    ],
  },
]);

// Each page loads only when needed
// Main bundle reduced by 60%
```

### Memoization: useMemo

```typescript
// Don't recalculate expensive operations
function ProductFilter({ products, category }: Props) {
  // Without useMemo: recalculates every render
  // const filtered = products.filter(p => p.category === category);

  // With useMemo: only when products/category changes
  const filtered = useMemo(() => {
    return products.filter((p) => p.category === category);
  }, [products, category]);

  return <div>{filtered.map((p) => <Card key={p.id} product={p} />)}</div>;
}
```

### Memoization: React.memo

```typescript
// Prevent re-render when props haven't changed
interface ProductCardProps {
  product: Product;
  onAddToCart: (productId: number) => void;
}

export const ProductCard = React.memo(
  ({ product, onAddToCart }: ProductCardProps) => {
    return (
      <Card>
        <h3>{product.title}</h3>
        <button onClick={() => onAddToCart(product.id)}>Add to Cart</button>
      </Card>
    );
  },
  // Custom comparison
  (prev, next) => {
    return prev.product.id === next.product.id;
  }
);
```

### Lazy Image Loading

```typescript
// Load images only when visible
<img
  src={product.image}
  alt={product.title}
  loading="lazy"
  className="w-full h-64 object-cover"
/>

// Or with intersection observer
import { LazyLoadImage } from "react-lazy-load-image-component";

<LazyLoadImage
  src={product.image}
  alt={product.title}
  effect="blur"
/>
```

## Dark Mode Implementation

### Setup in index.css

```css
/* src/index.css */

:root {
  color-scheme: light;
  --color-primary: oklch(59.74% 0.15 276.21);
  --color-background: rgb(255, 255, 255);
  --color-foreground: rgb(0, 0, 0);
}

.dark {
  color-scheme: dark;
  --color-primary: oklch(79.97% 0.15 276.21);
  --color-background: rgb(15, 15, 15);
  --color-foreground: rgb(255, 255, 255);
}

@layer base {
  body {
    background-color: var(--color-background);
    color: var(--color-foreground);
    transition: background-color 0.3s, color 0.3s;
  }
}
```

### Toggle Dark Mode

```typescript
// src/store/uiStore.ts
export const useUIStore = create<UIState>((set) => ({
  isDark: localStorage.getItem("theme") === "dark",
  toggleDark: () => {
    set((s) => {
      const isDark = !s.isDark;
      localStorage.setItem("theme", isDark ? "dark" : "light");
      
      // Update DOM
      if (isDark) {
        document.documentElement.classList.add("dark");
      } else {
        document.documentElement.classList.remove("dark");
      }
      
      return { isDark };
    });
  },
}));

// src/App.tsx
export function App() {
  const { isDark } = useUIStore();

  useEffect(() => {
    if (isDark) {
      document.documentElement.classList.add("dark");
    } else {
      document.documentElement.classList.remove("dark");
    }
  }, [isDark]);

  return <RouterProvider router={router} />;
}
```

### Use in Components

```typescript
// ✅ Tailwind dark: prefix
<div className="bg-white dark:bg-slate-950 text-black dark:text-white">
  Content
</div>

// ✅ CSS custom properties
<div style={{ color: "var(--color-foreground)" }}>
  Content
</div>
```

## Internationalization (i18n)

### Setup with i18next

```typescript
// src/config/i18n.ts
import i18n from "i18next";
import { initReactI18next } from "react-i18next";
import enTranslations from "@/locales/en.json";
import arTranslations from "@/locales/ar.json";
import frTranslations from "@/locales/fr.json";

i18n.use(initReactI18next).init({
  defaultLanguage: "en",
  language: localStorage.getItem("language") || "en",
  fallbackLng: "en",
  resources: {
    en: { translation: enTranslations },
    ar: { translation: arTranslations },
    fr: { translation: frTranslations },
  },
  interpolation: {
    escapeValue: false,
  },
});

export default i18n;
```

### Translation File Structure

```json
{
  "home": {
    "hero": {
      "headline": "Welcome to our store",
      "subheadline": "Find premium products",
      "cta": "Shop Now"
    }
  },
  "products": {
    "title": "All Products",
    "empty": "No products found",
    "add_to_cart": "Add to Cart",
    "adding": "Adding..."
  },
  "cart": {
    "title": "Shopping Cart",
    "empty": "Your cart is empty",
    "total": "Total",
    "checkout": "Checkout"
  },
  "nav": {
    "home": "Home",
    "products": "Products",
    "cart": "Cart"
  }
}
```

### Usage in Components

```typescript
import { useTranslation } from "react-i18next";

export function ProductCard({ product }: { product: Product }) {
  const { t, i18n } = useTranslation();

  const handleAddToCart = () => {
    toast(t("products.added"), "success");
  };

  return (
    <Card>
      <h3>{product.title}</h3>
      <p>${product.price}</p>
      <Button onClick={handleAddToCart}>
        {t("products.add_to_cart")}
      </Button>
    </Card>
  );
}
```

### Language Switcher

```typescript
export function LanguageSwitcher() {
  const { i18n } = useTranslation();

  const languages = ["en", "ar", "fr"];

  return (
    <select
      value={i18n.language}
      onChange={(e) => {
        i18n.changeLanguage(e.target.value);
        localStorage.setItem("language", e.target.value);
      }}
    >
      {languages.map((lang) => (
        <option key={lang} value={lang}>
          {lang.toUpperCase()}
        </option>
      ))}
    </select>
  );
}
```

### RTL Support for Arabic

```typescript
// src/App.tsx
export function App() {
  const { i18n } = useTranslation();

  useEffect(() => {
    if (i18n.language === "ar") {
      document.documentElement.dir = "rtl";
    } else {
      document.documentElement.dir = "ltr";
    }
  }, [i18n.language]);

  return <RouterProvider router={router} />;
}
```

---

# FakeStore API Reference

## API Overview

**Base URL:** `https://fakestoreapi.com`  
**No authentication required**  
**Rate limiting:** None  
**Response format:** JSON  
**CORS:** Enabled

## Product Endpoints

### Get All Products

```
GET /products
```

**Parameters:**
- `limit` (optional): Number of items to return (1-20), default 20

**Response:**
```json
[
  {
    "id": 1,
    "title": "Fjallraven Backpack",
    "price": 109.95,
    "description": "Your perfect pack...",
    "category": "electronics",
    "image": "https://fakestoreapi.com/img/81fPKd-2AzL._AC_SL1500_.jpg",
    "rating": {
      "rate": 3.9,
      "count": 120
    }
  }
]
```

**Usage:**
```typescript
const { data: products } = await api.get("/products?limit=12");
```

### Get Single Product

```
GET /products/{id}
```

**Example:** `/products/1`

**Response:**
```json
{
  "id": 1,
  "title": "Fjallraven Backpack",
  "price": 109.95,
  "description": "...",
  "category": "electronics",
  "image": "https://...",
  "rating": { "rate": 3.9, "count": 120 }
}
```

### Get Product Categories

```
GET /products/categories
```

**Response:**
```json
["electronics", "jewelery", "men's clothing", "women's clothing"]
```

### Get Products by Category

```
GET /products/category/{categoryName}
```

**Example:** `/products/category/electronics`

**Response:** Array of products in that category

## Cart Endpoints

### Get Cart by User ID

```
GET /carts/{userId}
```

**Example:** `/carts/1`

**Response:**
```json
{
  "id": 1,
  "userId": 1,
  "date": "2020-02-03",
  "products": [
    {
      "productId": 5,
      "quantity": 1
    }
  ]
}
```

### Add to Cart

```
POST /carts
```

**Body:**
```json
{
  "userId": 1,
  "date": "2020-02-03",
  "products": [
    {
      "productId": 5,
      "quantity": 1
    }
  ]
}
```

**Response:** Same as request + `id` field

### Update Cart

```
PUT /carts/{id}
```

**Body:** Same as add (replaces entire cart)

### Delete Cart

```
DELETE /carts/{id}
```

**Response:** 200 OK

## User Endpoints

### Get All Users

```
GET /users
```

**Response:**
```json
[
  {
    "id": 1,
    "email": "john@gmail.com",
    "username": "johnd",
    "password": "m38rmF$",
    "name": {
      "firstname": "john",
      "lastname": "doe"
    },
    "address": {
      "city": "kilcoole",
      "street": "new road",
      "number": 48,
      "zipcode": "12926-3874",
      "geolocation": {
        "lat": "-37.3159",
        "long": "81.1496"
      }
    },
    "phone": "1-570-236-7033"
  }
]
```

### Get Single User

```
GET /users/{id}
```

**Response:** Single user object

## TypeScript Types

### Product Type

```typescript
export interface Product {
  id: number;
  title: string;
  price: number;
  description: string;
  category: string;
  image: string;
  rating: {
    rate: number;
    count: number;
  };
}
```

### Cart Type

```typescript
export interface CartProduct {
  productId: number;
  quantity: number;
}

export interface Cart {
  id: number;
  userId: number;
  date: string;
  products: CartProduct[];
}
```

### User Type

```typescript
export interface User {
  id: number;
  email: string;
  username: string;
  password: string;
  name: {
    firstname: string;
    lastname: string;
  };
  address: {
    city: string;
    street: string;
    number: number;
    zipcode: string;
    geolocation: {
      lat: string;
      long: string;
    };
  };
  phone: string;
}
```

## Common Service Patterns

### Product Service

```typescript
import api from "@/utils/http";
import type { Product } from "@/types/product";

export const productService = {
  /**
   * Fetch all products with optional limit
   * @param limit Max items to return (1-20)
   */
  getAll: async (limit?: number) => {
    const { data } = await api.get<Product[]>("/products", {
      params: limit ? { limit } : {},
    });
    return data;
  },

  /**
   * Fetch single product by ID
   */
  getById: async (id: number) => {
    const { data } = await api.get<Product>(`/products/${id}`);
    return data;
  },

  /**
   * Fetch products by category
   */
  getByCategory: async (category: string) => {
    const { data } = await api.get<Product[]>(
      `/products/category/${category}`
    );
    return data;
  },

  /**
   * Fetch all available categories
   */
  getCategories: async () => {
    const { data } = await api.get<string[]>("/products/categories");
    return data;
  },
};
```

### Cart Service

```typescript
export const cartService = {
  /**
   * Get user's cart
   */
  get: async (userId: number) => {
    const { data } = await api.get<Cart>(`/carts/${userId}`);
    return data;
  },

  /**
   * Add products to cart
   */
  add: async (userId: number, products: CartProduct[]) => {
    const { data } = await api.post<Cart>("/carts", {
      userId,
      date: new Date().toISOString(),
      products,
    });
    return data;
  },

  /**
   * Update entire cart
   */
  update: async (cartId: number, products: CartProduct[]) => {
    const { data } = await api.put<Cart>(`/carts/${cartId}`, {
      products,
    });
    return data;
  },

  /**
   * Delete cart
   */
  delete: async (cartId: number) => {
    await api.delete(`/carts/${cartId}`);
  },
};
```

### User Service

```typescript
export const userService = {
  /**
   * Get user by ID
   */
  get: async (id: number) => {
    const { data } = await api.get<User>(`/users/${id}`);
    return data;
  },

  /**
   * Get all users
   */
  getAll: async () => {
    const { data } = await api.get<User[]>("/users");
    return data;
  },
};
```

## Error Handling Strategy

All API errors should be handled at the service level:

```typescript
export const productService = {
  getAll: async (limit?: number) => {
    try {
      const { data } = await api.get<Product[]>("/products", {
        params: limit ? { limit } : {},
      });
      return data;
    } catch (error) {
      if (axios.isAxiosError(error)) {
        const status = error.response?.status;
        const message = error.response?.data?.message || "Failed to fetch products";
        
        switch (status) {
          case 404:
            throw new Error("Products not found");
          case 500:
            throw new Error("Server error, please try again");
          default:
            throw new Error(message);
        }
      }
      throw error;
    }
  },
};
```

---

# Tailwind CSS v4 Complete Setup

## Mandatory File Structure

Tailwind v4 requires `@import "tailwindcss"` at the top of `index.css`:

```css
/* src/index.css - MUST start with this */
@import "tailwindcss";

/* Define color tokens in :root */
:root {
  color-scheme: light;
  --color-primary: oklch(59.74% 0.15 276.21);
  --color-primary-foreground: rgb(255, 255, 255);
  --color-secondary: oklch(64.91% 0.158 340.26);
  --color-secondary-foreground: rgb(255, 255, 255);
  --color-accent: oklch(82.36% 0.246 140.46);
  --color-accent-foreground: rgb(0, 0, 0);
  --color-destructive: oklch(65.11% 0.194 27.01);
  --color-destructive-foreground: rgb(255, 255, 255);
  --color-background: rgb(255, 255, 255);
  --color-foreground: rgb(0, 0, 0);
  --color-muted: rgb(229, 231, 235);
  --color-muted-foreground: rgb(107, 114, 128);
  --color-border: rgb(229, 231, 235);
  --color-input: rgb(229, 231, 235);
  --color-ring: rgb(59, 130, 246);
}

/* Dark mode overrides */
.dark {
  color-scheme: dark;
  --color-primary: oklch(79.97% 0.15 276.21);
  --color-primary-foreground: rgb(0, 0, 0);
  --color-background: rgb(0, 0, 0);
  --color-foreground: rgb(255, 255, 255);
  --color-muted: rgb(39, 39, 42);
  --color-muted-foreground: rgb(161, 161, 170);
  --color-border: rgb(39, 39, 42);
}

/* Base layer: semantic HTML styling */
@layer base {
  body {
    background-color: var(--color-background);
    color: var(--color-foreground);
    transition: background-color 0.3s, color 0.3s;
  }

  h1 {
    font-size: clamp(1.875rem, 5vw, 3.75rem);
    line-height: 1.1;
    font-weight: 700;
  }

  h2 {
    font-size: clamp(1.5rem, 4vw, 2.25rem);
    line-height: 1.2;
    font-weight: 700;
  }

  h3 {
    font-size: clamp(1.25rem, 3vw, 1.875rem);
    line-height: 1.3;
    font-weight: 600;
  }

  p {
    font-size: clamp(0.875rem, 2.5vw, 1.125rem);
    line-height: 1.6;
  }
}

/* Extend Tailwind theme */
@theme {
  --font-sans: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont,
    "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif;

  --color-primary: var(--color-primary);
  --color-primary-foreground: var(--color-primary-foreground);
  --color-secondary: var(--color-secondary);
  --color-secondary-foreground: var(--color-secondary-foreground);
  --color-accent: var(--color-accent);
  --color-accent-foreground: var(--color-accent-foreground);
  --color-background: var(--color-background);
  --color-foreground: var(--color-foreground);
  --color-muted: var(--color-muted);
  --color-muted-foreground: var(--color-muted-foreground);
  --color-border: var(--color-border);
  --color-destructive: var(--color-destructive);
  --color-destructive-foreground: var(--color-destructive-foreground);
}

/* Custom dark mode variant */
@custom-variant dark (&.dark);

/* Animation definitions */
@keyframes fadeUp {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes slideInRight {
  from {
    opacity: 0;
    transform: translateX(-20px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes pulse-subtle {
  0%,
  100% {
    opacity: 1;
  }
  50% {
    opacity: 0.8;
  }
}

@layer utilities {
  .animate-fadeUp {
    animation: fadeUp 0.6s ease-out;
  }

  .animate-slideInRight {
    animation: slideInRight 0.6s ease-out;
  }

  .animate-pulse-subtle {
    animation: pulse-subtle 2s ease-in-out infinite;
  }
}
```

## OKLCH Color Format

Tailwind v4 uses OKLCH for better color perception:

```css
/* oklch(lightness saturation hue) */

/* Primary (Blue) */
--color-primary-light: oklch(59.74% 0.15 276.21);
--color-primary-dark: oklch(79.97% 0.15 276.21);

/* Secondary (Pink) */
--color-secondary: oklch(64.91% 0.158 340.26);

/* Accent (Green) */
--color-accent: oklch(82.36% 0.246 140.46);

/* Common OKLCH values */
oklch(lightness% saturation hue)
- Lightness: 0-100% (0=black, 100=white)
- Saturation: 0-0.4 (0=gray, 0.4=vibrant)
- Hue: 0-360° (color wheel)
```

## Responsive Design with Tailwind

Mobile-first by default: write mobile styles first, then add breakpoints:

```typescript
// Mobile: 1 column
// Tablet: 2 columns
// Desktop: 3-4 columns
// Wide: 4+ columns with max-width

<div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 sm:gap-6 lg:gap-8">
  {items.map((item) => (
    <Card key={item.id}>{item.name}</Card>
  ))}
</div>

/* Responsive padding */
<div className="container mx-auto px-4 sm:px-6 lg:px-8">
  Content
</div>

/* Responsive text */
<h1 className="text-3xl sm:text-4xl md:text-5xl lg:text-6xl font-bold">
  Heading
</h1>

/* Responsive flex direction */
<div className="flex flex-col lg:flex-row gap-8">
  <div className="flex-1">Left</div>
  <div className="flex-1">Right</div>
</div>
```

### Breakpoints

- `sm`: 640px
- `md`: 768px
- `lg`: 1024px
- `xl`: 1280px
- `2xl`: 1536px

## Dark Mode with Tailwind

Enable dark mode in tailwind.config.js:

```javascript
export default {
  darkMode: "class", // Uses .dark class
  theme: {
    extend: {},
  },
};
```

Usage in components:

```typescript
// ✅ DO: Use dark: prefix
<div className="bg-white dark:bg-slate-950 text-black dark:text-white">
  Content adapts to dark mode
</div>

// ✅ DO: Use color tokens
<div className="bg-background text-foreground">
  Automatically uses dark values when .dark class is on
</div>

// ✅ Use CSS variables
<div style={{ color: "var(--color-foreground)" }}>
  Always respects dark mode
</div>
```

## Common Tailwind Utilities

```typescript
/* Spacing */
className="p-4 m-2 gap-6"

/* Typography */
className="text-lg font-semibold line-clamp-2"

/* Colors */
className="bg-primary text-primary-foreground"

/* Layout */
className="flex items-center justify-between"
className="grid grid-cols-3 gap-4"

/* Responsive */
className="hidden md:block"  /* Hide on mobile, show on desktop */
className="w-full md:w-1/2"   /* Full width mobile, half on desktop */

/* Animations */
className="transition-colors duration-300"
className="hover:bg-primary/90"

/* Borders & Shadows */
className="border border-border rounded-lg shadow-lg"

/* Positioning */
className="absolute top-4 right-4"
className="sticky top-0 z-40"

/* Flex & Grid */
className="flex-1"            /* Take remaining space */
className="flex-shrink-0"     /* Don't shrink */
className="col-span-2"        /* Span 2 grid columns */
```

## Component Examples

### Button Component

```typescript
<button className="bg-primary text-primary-foreground hover:bg-primary/90 px-4 py-2 rounded-lg transition-colors duration-200">
  Click me
</button>
```

### Card Component

```typescript
<div className="rounded-lg border border-border bg-background shadow-sm hover:shadow-md transition-shadow duration-300">
  <div className="px-6 py-5 border-b border-border">
    <h2 className="font-semibold">Title</h2>
  </div>
  <div className="px-6 py-5">Content</div>
  <div className="px-6 py-4 border-t border-border bg-muted/30">Footer</div>
</div>
```

### Product Grid (Responsive)

```typescript
<div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 sm:gap-6 lg:gap-8">
  {products.map((product) => (
    <div key={product.id} className="rounded-lg border border-border overflow-hidden hover:shadow-lg transition-shadow">
      <img
        src={product.image}
        alt={product.title}
        className="w-full h-48 sm:h-56 md:h-64 object-cover"
        loading="lazy"
      />
      <div className="p-3 sm:p-4 md:p-5">
        <h3 className="font-semibold line-clamp-2">{product.title}</h3>
        <p className="text-lg font-bold text-primary mt-2">${product.price}</p>
      </div>
    </div>
  ))}
</div>
```

---

# Production-Ready Pages & Responsive Design

## Screen Size Strategy

Build mobile-first, test on all breakpoints. All pages must work perfectly on:

```
Mobile:    375px (iPhone SE)
Tablet:    768px (iPad)
Desktop:   1024px-1440px (laptop)
Wide:      1920px+ (large monitors)
```

## Page Architecture: Orchestrator Pattern

Every page follows this structure:

```typescript
// src/pages/[PageName].tsx
import { useTranslation } from "react-i18next";
import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";

// Component imports (lazy)
import { Hero } from "@/components/layout/Hero";
import { ProductGrid } from "@/components/products/ProductGrid";
import { ErrorState } from "@/components/shared/ErrorState";
import { PageLoader } from "@/components/shared/PageLoader";

// Services & utilities
import { productService } from "@/services/productService";
import { productKeys } from "@/queryKeys";
import { animations } from "@/utils/motionVariants";

export default function HomePage() {
  const { t } = useTranslation();

  // Data fetching at page level only
  const { data: products, isLoading, isError, refetch } = useQuery({
    queryKey: productKeys.list(12),
    queryFn: () => productService.getAll(12),
    staleTime: 1000 * 60 * 5,
  });

  // Loading state
  if (isLoading) return <PageLoader />;

  // Error state with retry
  if (isError) {
    return <ErrorState onRetry={refetch} />;
  }

  // Render
  return (
    <motion.main initial="hidden" animate="visible" className="space-y-16">
      <Hero
        headline={t("home.hero.headline")}
        subheadline={t("home.hero.subheadline")}
        cta={t("home.hero.cta")}
        imageUrl="https://loremflickr.com/1920/600?lock=1"
      />

      <section className="container mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <motion.h2
          className="text-3xl md:text-4xl lg:text-5xl font-bold mb-12 text-center"
          variants={animations.fadeUp}
        >
          {t("home.featured")}
        </motion.h2>

        {products && products.length > 0 ? (
          <ProductGrid products={products} />
        ) : (
          <EmptyState title={t("products.empty")} />
        )}
      </section>
    </motion.main>
  );
}
```

## Responsive Container Pattern

Every page uses this container structure:

```tsx
// Mobile-first: full width, add padding
// Tablet+: constrained width with auto margins

<div className="container mx-auto px-4 sm:px-6 lg:px-8">
  {/* Content */}
</div>

/* Tailwind v4 defaults: */
container {
  width: 100%;
  margin-left: auto;
  margin-right: auto;
  padding-left: 1rem;
  padding-right: 1rem;
}

@media (min-width: 640px) {
  container {
    max-width: 640px;
  }
}

@media (min-width: 768px) {
  container {
    max-width: 768px;
    padding-left: 1.5rem;
    padding-right: 1.5rem;
  }
}

@media (min-width: 1024px) {
  container {
    max-width: 1024px;
    padding-left: 2rem;
    padding-right: 2rem;
  }
}

@media (min-width: 1280px) {
  container {
    max-width: 1280px;
  }
}
```

## Grid System

Use Tailwind's grid utilities for responsive layouts:

```tsx
// 2-column layout on mobile, 3 on tablet, 4 on desktop
<div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-6">
  {items.map((item) => (
    <Card key={item.id}>{item.name}</Card>
  ))}
</div>

// Hero section: stack on mobile, side-by-side on desktop
<section className="flex flex-col lg:flex-row gap-8 lg:gap-12 items-center">
  <div className="flex-1 order-2 lg:order-1">
    <h1 className="text-4xl lg:text-6xl font-bold">Title</h1>
  </div>
  <img
    src="..."
    alt="..."
    className="flex-1 order-1 lg:order-2 w-full h-auto"
  />
</section>

// Filter bar: vertical on mobile, horizontal on tablet+
<div className="flex flex-col md:flex-row gap-4 md:items-center md:justify-between">
  <FilterPanel />
  <SortDropdown />
</div>
```

## Typography Responsive Scaling

Use clamp() for fluid typography:

```css
/* src/index.css @layer base */

h1 {
  font-size: clamp(1.875rem, 5vw, 3.75rem);  /* 30px → 60px */
  line-height: 1.1;
  font-weight: 700;
}

h2 {
  font-size: clamp(1.5rem, 4vw, 2.25rem);   /* 24px → 36px */
  line-height: 1.2;
}

h3 {
  font-size: clamp(1.25rem, 3vw, 1.875rem); /* 20px → 30px */
}

p {
  font-size: clamp(0.875rem, 2.5vw, 1.125rem); /* 14px → 18px */
  line-height: 1.6;
}
```

## Component Example: Product Card (Responsive)

```typescript
// src/components/products/ProductCard.tsx
import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import { Star, ShoppingCart } from "lucide-react";
import type { Product } from "@/types/product";
import { animations } from "@/utils/motionVariants";
import { useTranslation } from "react-i18next";
import { useAddToCart } from "@/hooks/useAddToCart";

interface ProductCardProps {
  product: Product;
}

export function ProductCard({ product }: ProductCardProps) {
  const { t } = useTranslation();
  const userId = 1; // Get from auth store
  const { addToCart, isPending } = useAddToCart(userId);

  const handleAddToCart = () => {
    addToCart({ productId: product.id, quantity: 1 });
  };

  return (
    <motion.div
      variants={animations.fadeUpStagger}
      className="group h-full rounded-lg border border-border bg-background hover:shadow-lg transition-shadow duration-300"
    >
      {/* Image Container - Responsive aspect ratio */}
      <div className="relative overflow-hidden rounded-t-lg bg-muted h-48 sm:h-56 md:h-64 w-full">
        <motion.img
          src={product.image}
          alt={product.title}
          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
          loading="lazy"
          whileHover={{ scale: 1.05 }}
        />

        {/* Badge - Positioned absolutely, responsive sizing */}
        {product.rating.count > 100 && (
          <motion.div
            className="absolute top-2 sm:top-3 right-2 sm:right-3 bg-primary text-primary-foreground rounded-full px-2 sm:px-3 py-1 text-xs sm:text-sm font-semibold"
            initial={{ opacity: 0, scale: 0 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ delay: 0.2 }}
          >
            {t("products.popular")}
          </motion.div>
        )}
      </div>

      {/* Content Container - Responsive padding */}
      <div className="flex flex-col p-3 sm:p-4 md:p-5 space-y-3 h-[calc(100%-12rem)] sm:h-[calc(100%-14rem)] md:h-[calc(100%-16rem)]">
        {/* Category - Responsive text size */}
        <p className="text-xs sm:text-sm text-muted-foreground uppercase tracking-wider">
          {product.category}
        </p>

        {/* Title - Responsive line clamping */}
        <h3 className="text-sm sm:text-base md:text-lg font-semibold line-clamp-2 group-hover:text-primary transition-colors">
          {product.title}
        </h3>

        {/* Rating - Responsive layout */}
        <div className="flex items-center gap-1 sm:gap-2">
          <div className="flex items-center gap-0.5">
            {Array.from({ length: 5 }).map((_, i) => (
              <Star
                key={i}
                className={`w-3 sm:w-4 h-3 sm:h-4 ${
                  i < Math.floor(product.rating.rate)
                    ? "fill-accent text-accent"
                    : "text-muted-foreground"
                }`}
              />
            ))}
          </div>
          <span className="text-xs sm:text-sm text-muted-foreground">
            ({product.rating.count})
          </span>
        </div>

        {/* Spacer - Pushes button to bottom */}
        <div className="flex-1" />

        {/* Price and Button - Responsive layout */}
        <div className="space-y-2 pt-2 border-t border-border">
          <p className="text-lg sm:text-xl md:text-2xl font-bold text-primary">
            {new Intl.NumberFormat("en-DZ", {
              style: "currency",
              currency: "DZD",
            }).format(product.price)}
          </p>

          {/* Button - Full width on mobile, responsive padding */}
          <Button
            onClick={handleAddToCart}
            disabled={isPending}
            className="w-full gap-2 text-xs sm:text-sm"
          >
            <ShoppingCart className="w-3 sm:w-4 h-3 sm:h-4" />
            <span className="hidden sm:inline">
              {isPending ? t("products.adding") : t("products.add_to_cart")}
            </span>
            <span className="sm:hidden">{isPending ? "..." : "Add"}</span>
          </Button>
        </div>
      </div>
    </motion.div>
  );
}
```

## Component Example: Product Grid (Responsive)

```typescript
// src/components/products/ProductGrid.tsx
import { motion } from "framer-motion";
import { ProductCard } from "./ProductCard";
import type { Product } from "@/types/product";
import { animations } from "@/utils/motionVariants";

interface ProductGridProps {
  products: Product[];
  columns?: number;
}

export function ProductGrid({ products, columns = 4 }: ProductGridProps) {
  return (
    <motion.div
      initial="hidden"
      whileInView="visible"
      viewport={{ once: true, amount: 0.15 }}
      variants={{
        visible: {
          transition: {
            staggerChildren: 0.06,
          },
        },
      }}
      className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 sm:gap-6 lg:gap-8"
    >
      {products.map((product) => (
        <ProductCard key={product.id} product={product} />
      ))}
    </motion.div>
  );
}
```

## Component Example: Hero Section (Responsive)

```typescript
// src/components/layout/Hero.tsx
import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import { animations } from "@/utils/motionVariants";
import { useNavigate } from "react-router-dom";

interface HeroProps {
  headline: string;
  subheadline: string;
  cta: string;
  imageUrl: string;
}

export function Hero({ headline, subheadline, cta, imageUrl }: HeroProps) {
  const navigate = useNavigate();

  return (
    <motion.section
      initial="hidden"
      animate="visible"
      className="relative w-full overflow-hidden"
    >
      {/* Background pattern/gradient on mobile */}
      <div className="absolute inset-0 bg-gradient-to-br from-primary/10 via-transparent to-accent/10 pointer-events-none" />

      {/* Container: stack on mobile, side-by-side on desktop */}
      <div className="relative container mx-auto px-4 sm:px-6 lg:px-8 py-12 sm:py-16 md:py-20 lg:py-24">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 lg:gap-12 items-center">
          {/* Text Content - Order 2 on mobile, 1 on desktop */}
          <motion.div
            variants={animations.fadeUp}
            className="order-2 lg:order-1 space-y-4 sm:space-y-6"
          >
            {/* Headline - Responsive typography */}
            <motion.h1
              variants={animations.fadeUpStagger}
              className="text-3xl sm:text-4xl md:text-5xl lg:text-6xl font-bold text-foreground leading-tight"
            >
              {headline}
            </motion.h1>

            {/* Subheadline - Responsive text size */}
            <motion.p
              variants={animations.fadeUpStagger}
              className="text-base sm:text-lg md:text-xl text-muted-foreground leading-relaxed max-w-lg"
            >
              {subheadline}
            </motion.p>

            {/* Button with animation */}
            <motion.div variants={animations.fadeUpStagger} className="pt-4">
              <Button
                size="lg"
                onClick={() => navigate("/products")}
                className="w-full sm:w-auto text-base px-8"
              >
                {cta}
              </Button>
            </motion.div>
          </motion.div>

          {/* Image - Order 1 on mobile, 2 on desktop */}
          <motion.div
            variants={animations.fadeUp}
            className="order-1 lg:order-2"
          >
            <motion.img
              src={imageUrl}
              alt={headline}
              className="w-full h-auto rounded-lg shadow-lg object-cover"
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.6, ease: "easeOut" }}
              whileHover={{ scale: 1.02 }}
            />
          </motion.div>
        </div>
      </div>
    </motion.section>
  );
}
```

## Component Example: Navbar (Responsive Mobile Menu)

```typescript
// src/components/layout/Navbar.tsx
import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Link, useLocation } from "react-router-dom";
import { Menu, X, Moon, Sun } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useUIStore } from "@/store/uiStore";
import { useTranslation } from "react-i18next";

export function Navbar() {
  const { t } = useTranslation();
  const [isOpen, setIsOpen] = useState(false);
  const { isDark, toggleDark } = useUIStore();
  const location = useLocation();

  const navItems = [
    { label: t("nav.home"), href: "/" },
    { label: t("nav.products"), href: "/products" },
    { label: t("nav.cart"), href: "/cart" },
  ];

  const isActive = (path: string) => location.pathname === path;

  return (
    <motion.header
      className="sticky top-0 z-40 w-full border-b border-border bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60"
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <nav className="container mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
        {/* Logo */}
        <Link
          to="/"
          className="text-xl sm:text-2xl font-bold text-primary hover:text-primary/80 transition-colors"
        >
          Store
        </Link>

        {/* Desktop Navigation */}
        <div className="hidden md:flex items-center gap-8">
          {navItems.map((item) => (
            <Link
              key={item.href}
              to={item.href}
              className={`text-sm font-medium transition-colors ${
                isActive(item.href)
                  ? "text-primary"
                  : "text-muted-foreground hover:text-foreground"
              }`}
            >
              {item.label}
            </Link>
          ))}
        </div>

        {/* Right Section */}
        <div className="flex items-center gap-2 sm:gap-4">
          {/* Theme Toggle */}
          <Button
            variant="ghost"
            size="sm"
            onClick={toggleDark}
            aria-label="Toggle theme"
          >
            {isDark ? (
              <Sun className="w-5 h-5" />
            ) : (
              <Moon className="w-5 h-5" />
            )}
          </Button>

          {/* Mobile Menu Button */}
          <Button
            variant="ghost"
            size="sm"
            onClick={() => setIsOpen(!isOpen)}
            className="md:hidden"
            aria-label="Toggle menu"
          >
            {isOpen ? (
              <X className="w-5 h-5" />
            ) : (
              <Menu className="w-5 h-5" />
            )}
          </Button>
        </div>

        {/* Mobile Navigation */}
        <AnimatePresence>
          {isOpen && (
            <motion.div
              initial={{ opacity: 0, y: -10 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -10 }}
              className="absolute top-full left-0 right-0 md:hidden bg-background border-b border-border"
            >
              <div className="container mx-auto px-4 py-4 flex flex-col gap-4">
                {navItems.map((item) => (
                  <Link
                    key={item.href}
                    to={item.href}
                    onClick={() => setIsOpen(false)}
                    className={`px-4 py-2 rounded-lg transition-colors ${
                      isActive(item.href)
                        ? "bg-primary text-primary-foreground"
                        : "hover:bg-muted"
                    }`}
                  >
                    {item.label}
                  </Link>
                ))}
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </nav>
    </motion.header>
  );
}
```

## Service Layer Pattern

Every service is pure functions, no hooks, no state:

```typescript
// src/services/productService.ts
import api from "@/utils/http";
import type { Product } from "@/types/product";

export const productService = {
  /**
   * Fetch all products with optional limit
   * @param limit Max items to return (1-20)
   */
  getAll: async (limit?: number) => {
    const response = await api.get<Product[]>("/products", {
      params: limit ? { limit } : {},
    });
    return response.data;
  },

  /**
   * Fetch single product by ID
   * @param id Product ID
   */
  getById: async (id: number) => {
    const response = await api.get<Product>(`/products/${id}`);
    return response.data;
  },

  /**
   * Fetch products by category
   * @param category Category name
   */
  getByCategory: async (category: string) => {
    const response = await api.get<Product[]>(
      `/products/category/${category}`
    );
    return response.data;
  },

  /**
   * Fetch all available categories
   */
  getCategories: async () => {
    const response = await api.get<string[]>("/products/categories");
    return response.data;
  },
};
```

---

# Modern UI Patterns & Components

## Cards as Primary Container

Every reusable component is a Card:

```typescript
// src/components/shared/Card.tsx
import { cn } from "@/utils/cn";

interface CardProps extends React.HTMLAttributes<HTMLDivElement> {
  children: React.ReactNode;
}

export function Card({ className, children, ...props }: CardProps) {
  return (
    <div
      className={cn(
        "rounded-lg border border-border bg-background shadow-sm hover:shadow-md transition-shadow duration-300",
        className
      )}
      {...props}
    >
      {children}
    </div>
  );
}

export function CardHeader({ className, ...props }: CardProps) {
  return <div className={cn("px-6 py-5 border-b border-border", className)} {...props} />;
}

export function CardContent({ className, ...props }: CardProps) {
  return <div className={cn("px-6 py-5", className)} {...props} />;
}

export function CardFooter({ className, ...props }: CardProps) {
  return <div className={cn("px-6 py-4 border-t border-border bg-muted/30", className)} {...props} />;
}
```

Usage:
```typescript
<Card>
  <CardHeader>
    <h2>Title</h2>
  </CardHeader>
  <CardContent>
    <p>Content goes here</p>
  </CardContent>
  <CardFooter>
    <Button>Action</Button>
  </CardFooter>
</Card>
```

## Skeleton Loading Pattern

Match component shape during loading:

```typescript
// src/components/shared/Skeleton.tsx
export function Skeleton({ className, ...props }: { className?: string }) {
  return (
    <div
      className={cn(
        "animate-pulse rounded-md bg-muted",
        className
      )}
      {...props}
    />
  );
}

// Product Grid Skeleton
export function ProductGridSkeleton({ count = 12 }: { count?: number }) {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 sm:gap-6">
      {Array.from({ length: count }).map((_, i) => (
        <div key={i} className="space-y-4">
          <Skeleton className="w-full h-48 sm:h-56 md:h-64 rounded-lg" />
          <Skeleton className="w-3/4 h-4" />
          <Skeleton className="w-1/2 h-4" />
          <Skeleton className="w-full h-10 rounded-lg" />
        </div>
      ))}
    </div>
  );
}

// Hero Skeleton
export function HeroSkeleton() {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-center py-16">
      <div className="space-y-4">
        <Skeleton className="w-3/4 h-12" />
        <Skeleton className="w-full h-6" />
        <Skeleton className="w-full h-6" />
        <Skeleton className="w-1/3 h-10 rounded-lg" />
      </div>
      <Skeleton className="w-full h-96 rounded-lg" />
    </div>
  );
}
```

## Empty State Pattern

When no data, show meaningful empty state:

```typescript
// src/components/shared/EmptyState.tsx
import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import type { LucideIcon } from "lucide-react";

interface EmptyStateProps {
  icon?: LucideIcon;
  title: string;
  description?: string;
  action?: {
    label: string;
    onClick: () => void;
  };
}

export function EmptyState({
  icon: Icon,
  title,
  description,
  action,
}: EmptyStateProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="flex flex-col items-center justify-center py-16 px-4 text-center"
    >
      {Icon && (
        <Icon className="w-16 h-16 text-muted-foreground mb-4 opacity-50" />
      )}
      <h2 className="text-2xl font-semibold text-foreground mb-2">{title}</h2>
      {description && (
        <p className="text-muted-foreground max-w-md mb-6">{description}</p>
      )}
      {action && (
        <Button onClick={action.onClick} variant="default">
          {action.label}
        </Button>
      )}
    </motion.div>
  );
}

// Usage
<EmptyState
  icon={ShoppingCart}
  title="Cart is empty"
  description="Start shopping to add items to your cart"
  action={{ label: "Browse Products", onClick: () => navigate("/products") }}
/>
```

## Error State Pattern

Handle errors with recovery options:

```typescript
// src/components/shared/ErrorState.tsx
import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import { AlertCircle } from "lucide-react";

interface ErrorStateProps {
  title?: string;
  message?: string;
  onRetry: () => void;
  showDetails?: boolean;
  error?: Error | null;
}

export function ErrorState({
  title = "Something went wrong",
  message = "An unexpected error occurred. Please try again.",
  onRetry,
  showDetails,
  error,
}: ErrorStateProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="flex flex-col items-center justify-center py-16 px-4 text-center"
    >
      <AlertCircle className="w-16 h-16 text-destructive mb-4" />
      <h2 className="text-2xl font-semibold text-foreground mb-2">{title}</h2>
      <p className="text-muted-foreground max-w-md mb-6">{message}</p>

      {showDetails && error && (
        <details className="mb-6 w-full max-w-md text-left">
          <summary className="cursor-pointer text-sm text-muted-foreground hover:text-foreground">
            Error details
          </summary>
          <pre className="mt-2 p-4 bg-muted rounded-lg text-xs overflow-auto">
            {error.message}
          </pre>
        </details>
      )}

      <Button onClick={onRetry} variant="default">
        Try Again
      </Button>
    </motion.div>
  );
}
```

## Loading Button Pattern

Provide feedback during async operations:

```typescript
// src/components/ui/LoadingButton.tsx
import { Button } from "@/components/ui/button";
import { Loader2 } from "lucide-react";

interface LoadingButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  isLoading?: boolean;
  loadingText?: string;
}

export function LoadingButton({
  isLoading,
  loadingText = "Loading...",
  children,
  disabled,
  ...props
}: LoadingButtonProps) {
  return (
    <Button disabled={isLoading || disabled} {...props}>
      {isLoading && <Loader2 className="w-4 h-4 mr-2 animate-spin" />}
      {isLoading ? loadingText : children}
    </Button>
  );
}

// Usage
const { mutate, isPending } = useMutation({...});

<LoadingButton
  isLoading={isPending}
  loadingText="Adding to cart..."
  onClick={() => mutate(...)}
>
  Add to Cart
</LoadingButton>
```

## Modal/Dialog Pattern

For user interactions:

```typescript
// src/components/shared/Modal.tsx
import { useEffect, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Button } from "@/components/ui/button";
import { X } from "lucide-react";

interface ModalProps {
  isOpen: boolean;
  onClose: () => void;
  title: string;
  children: React.ReactNode;
  footer?: React.ReactNode;
}

export function Modal({ isOpen, onClose, title, children, footer }: ModalProps) {
  const modalRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!isOpen) return;

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };

    document.addEventListener("keydown", handleKeyDown);
    return () => document.removeEventListener("keydown", handleKeyDown);
  }, [isOpen, onClose]);

  return (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          onClick={onClose}
          className="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4"
        >
          <motion.div
            ref={modalRef}
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.95 }}
            onClick={(e) => e.stopPropagation()}
            role="dialog"
            aria-modal="true"
            aria-labelledby="modal-title"
            className="bg-background rounded-lg shadow-lg max-w-md w-full overflow-hidden"
          >
            {/* Header */}
            <div className="flex items-center justify-between p-6 border-b border-border">
              <h2 id="modal-title" className="text-lg font-semibold">
                {title}
              </h2>
              <button
                onClick={onClose}
                aria-label="Close modal"
                className="p-1 hover:bg-muted rounded-lg transition-colors"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Content */}
            <div className="p-6">{children}</div>

            {/* Footer */}
            {footer && (
              <div className="px-6 py-4 border-t border-border bg-muted/30 flex gap-2 justify-end">
                {footer}
              </div>
            )}
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}

// Usage
const [isOpen, setIsOpen] = useState(false);

<Modal
  isOpen={isOpen}
  onClose={() => setIsOpen(false)}
  title="Confirm Action"
  footer={
    <>
      <Button variant="outline" onClick={() => setIsOpen(false)}>
        Cancel
      </Button>
      <Button onClick={handleConfirm}>
        Confirm
      </Button>
    </>
  }
>
  <p>Are you sure you want to proceed?</p>
</Modal>
```

## Toast/Notification Pattern

Minimal notifications without external library:

```typescript
// src/hooks/useToast.ts
import { useState, useCallback } from "react";

export interface Toast {
  id: string;
  message: string;
  type: "success" | "error" | "info" | "warning";
  duration?: number;
}

export function useToast() {
  const [toasts, setToasts] = useState<Toast[]>([]);

  const toast = useCallback(
    (message: string, type: "success" | "error" | "info" | "warning" = "info", duration = 5000) => {
      const id = Math.random().toString(36).substr(2, 9);
      setToasts((prev) => [...prev, { id, message, type, duration }]);

      if (duration > 0) {
        setTimeout(() => {
          setToasts((prev) => prev.filter((t) => t.id !== id));
        }, duration);
      }

      return id;
    },
    []
  );

  const dismiss = useCallback((id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  return { toasts, toast, dismiss };
}

// Toast Container
export function ToastContainer() {
  const { toasts, dismiss } = useToast();

  return (
    <div className="fixed bottom-4 right-4 space-y-2 z-50">
      <AnimatePresence>
        {toasts.map((toast) => (
          <motion.div
            key={toast.id}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: 10 }}
            className={`px-4 py-3 rounded-lg text-sm font-medium text-white ${
              toast.type === "success"
                ? "bg-green-500"
                : toast.type === "error"
                ? "bg-red-500"
                : "bg-blue-500"
            }`}
          >
            <div className="flex items-center justify-between gap-4">
              {toast.message}
              <button
                onClick={() => dismiss(toast.id)}
                className="hover:opacity-80"
              >
                ✕
              </button>
            </div>
          </motion.div>
        ))}
      </AnimatePresence>
    </div>
  );
}
```

## Badge/Tag Pattern

For categorization and labeling:

```typescript
// src/components/ui/Badge.tsx
interface BadgeProps {
  variant?: "primary" | "secondary" | "accent" | "destructive";
  children: React.ReactNode;
}

export function Badge({ variant = "primary", children }: BadgeProps) {
  const styles = {
    primary: "bg-primary text-primary-foreground",
    secondary: "bg-secondary text-secondary-foreground",
    accent: "bg-accent text-accent-foreground",
    destructive: "bg-destructive text-destructive-foreground",
  };

  return (
    <span className={cn("inline-block px-2.5 py-0.5 rounded-full text-xs font-semibold", styles[variant])}>
      {children}
    </span>
  );
}

// Usage
<Badge variant="primary">Electronics</Badge>
<Badge variant="accent">Popular</Badge>
```

## Pagination Pattern

For lists with many items:

```typescript
interface PaginationProps {
  currentPage: number;
  totalPages: number;
  onPageChange: (page: number) => void;
}

export function Pagination({
  currentPage,
  totalPages,
  onPageChange,
}: PaginationProps) {
  return (
    <div className="flex items-center justify-center gap-2 mt-8">
      <Button
        onClick={() => onPageChange(currentPage - 1)}
        disabled={currentPage === 1}
        variant="outline"
      >
        ← Previous
      </Button>

      {Array.from({ length: Math.min(5, totalPages) }).map((_, i) => {
        const page = i + 1;
        return (
          <Button
            key={page}
            onClick={() => onPageChange(page)}
            variant={currentPage === page ? "default" : "outline"}
          >
            {page}
          </Button>
        );
      })}

      <Button
        onClick={() => onPageChange(currentPage + 1)}
        disabled={currentPage === totalPages}
        variant="outline"
      >
        Next →
      </Button>
    </div>
  );
}
```

---

# Complete Workflow: 11-Step Process

## Single Command: Create Everything

When the Developer agent receives DesignerManifest + CreateWebsiteOutput, it executes this exact workflow:

## STEP 1: Extract Design System (5 minutes)

**Input:** designer_manifest.index_css string  
**Output:** src/index.css (complete file replacement)

```bash
# Step 1a: Read designer_manifest.index_css
# Step 1b: Write to src/index.css (replaces entire file)
# Step 1c: Verify: file starts with @import "tailwindcss"
```

This gives you:
- ✅ All Tailwind v4 configuration
- ✅ All color tokens (OKLCH format)
- ✅ All typography scales (clamp())
- ✅ All animations (@keyframes)
- ✅ Dark mode support

## STEP 2: Create Types (10 minutes)

**Input:** FakeStore API documentation  
**Output:** src/types/*.ts

```typescript
// src/types/product.ts
export interface Product {
  id: number;
  title: string;
  price: number;
  description: string;
  category: string;
  image: string;
  rating: { rate: number; count: number };
}

// src/types/cart.ts
export interface CartProduct {
  productId: number;
  quantity: number;
}

export interface Cart {
  id: number;
  userId: number;
  date: string;
  products: CartProduct[];
}

// src/types/user.ts
export interface User {
  id: number;
  email: string;
  username: string;
  name: { firstname: string; lastname: string };
  address: { /* ... */ };
  phone: string;
}
```

## STEP 3: Create Services (15 minutes)

**Input:** FakeStore API endpoints  
**Output:** src/services/[domain]Service.ts

**Rules:**
- Pure functions only (no hooks, no state)
- Return raw API response.data
- All HTTP goes through utils/http.ts (MANDATORY)
- One file per API domain

```typescript
// src/services/productService.ts
import api from "@/utils/http";
import type { Product } from "@/types/product";

export const productService = {
  getAll: async (limit?: number) => {
    const { data } = await api.get<Product[]>("/products", {
      params: limit ? { limit } : {},
    });
    return data;
  },

  getById: async (id: number) => {
    const { data } = await api.get<Product>(`/products/${id}`);
    return data;
  },

  getByCategory: async (category: string) => {
    const { data } = await api.get<Product[]>(
      `/products/category/${category}`
    );
    return data;
  },

  getCategories: async () => {
    const { data } = await api.get<string[]>("/products/categories");
    return data;
  },
};

// src/services/cartService.ts
export const cartService = {
  get: async (userId: number) => {
    const { data } = await api.get<Cart>(`/carts/${userId}`);
    return data;
  },

  add: async (userId: number, products: CartProduct[]) => {
    const { data } = await api.post<Cart>(`/carts`, {
      userId,
      date: new Date().toISOString(),
      products,
    });
    return data;
  },

  delete: async (cartId: number) => {
    await api.delete(`/carts/${cartId}`);
  },
};

// src/services/userService.ts
export const userService = {
  get: async (id: number) => {
    const { data } = await api.get<User>(`/users/${id}`);
    return data;
  },

  getAll: async () => {
    const { data } = await api.get<User[]>("/users");
    return data;
  },
};
```

## STEP 4: Create Stores (10 minutes)

**Input:** Client state needs (auth, ui, cart)  
**Output:** src/store/*Store.ts

**Rules:**
- Client-side ONLY (never cache server data)
- Use Zustand with create()
- Add persist() middleware for localStorage
- Include getters + setters

```typescript
// src/store/authStore.ts
import { create } from "zustand";
import { persist } from "zustand/middleware";

interface AuthState {
  userId: number | null;
  token: string | null;
  setAuth: (userId: number, token: string) => void;
  logout: () => void;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      userId: null,
      token: null,
      setAuth: (userId, token) => set({ userId, token }),
      logout: () => set({ userId: null, token: null }),
    }),
    { name: "auth-storage" }
  )
);

// src/store/uiStore.ts
interface UIState {
  isDark: boolean;
  toggleDark: () => void;
}

export const useUIStore = create<UIState>((set) => ({
  isDark: localStorage.getItem("theme") === "dark",
  toggleDark: () => {
    set((s) => {
      const isDark = !s.isDark;
      localStorage.setItem("theme", isDark ? "dark" : "light");
      return { isDark };
    });
  },
}));

// src/store/cartStore.ts (UI state only, not server cache)
interface CartState {
  isOpen: boolean;
  toggle: () => void;
}

export const useCartUIStore = create<CartState>((set) => ({
  isOpen: false,
  toggle: () => set((s) => ({ isOpen: !s.isOpen })),
}));
```

## STEP 5: Create Locales (10 minutes)

**Input:** planner_blueprint.pages[*].copywriting (en/ar/fr)  
**Output:** src/locales/*.json

```json
{
  "home": {
    "hero": {
      "headline": "Welcome to our store",
      "subheadline": "Find premium products",
      "cta": "Shop Now"
    }
  },
  "products": {
    "title": "All Products",
    "empty": "No products found",
    "filters": "Filters",
    "add_to_cart": "Add to Cart"
  },
  "cart": {
    "title": "Shopping Cart",
    "empty": "Your cart is empty",
    "total": "Total"
  }
}
```

Create: en.json, ar.json, fr.json (identical structure)

## STEP 6: Create Query Keys (5 minutes)

**Input:** API domains  
**Output:** src/queryKeys.ts

```typescript
export const productKeys = {
  all: ["products"] as const,
  lists: () => [...productKeys.all, "list"] as const,
  list: (limit?: number) => [...productKeys.lists(), limit] as const,
  details: () => [...productKeys.all, "detail"] as const,
  detail: (id: number) => [...productKeys.details(), id] as const,
  categories: () => [...productKeys.all, "categories"] as const,
};

export const cartKeys = {
  all: ["carts"] as const,
  detail: (userId: number) => [...cartKeys.all, userId] as const,
};
```

## STEP 7: Create Pages (Orchestrators) (30 minutes)

**Input:** designer_manifest.pages[] + planner_blueprint.pages[]  
**Output:** src/pages/*.tsx

**Rules:**
- Orchestrator ONLY (fetch + render)
- Handle loading/error/empty states at page level
- Data fetching via useQuery + services
- Pass data as props to components
- Mobile-first responsive layout

```typescript
// src/pages/Home.tsx
import { useTranslation } from "react-i18next";
import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import { Hero } from "@/components/layout/Hero";
import { ProductGrid } from "@/components/products/ProductGrid";
import { ErrorState } from "@/components/shared/ErrorState";
import { PageLoader } from "@/components/shared/PageLoader";
import { EmptyState } from "@/components/shared/EmptyState";
import { productService } from "@/services/productService";
import { productKeys } from "@/queryKeys";
import { animations } from "@/utils/motionVariants";

export default function HomePage() {
  const { t } = useTranslation();

  // Data fetching at page level ONLY
  const { data: products, isLoading, isError, refetch } = useQuery({
    queryKey: productKeys.list(12),
    queryFn: () => productService.getAll(12),
    staleTime: 1000 * 60 * 5, // 5 minutes
  });

  // Loading state
  if (isLoading) return <PageLoader />;

  // Error state
  if (isError) {
    return <ErrorState onRetry={refetch} />;
  }

  // Render (mobile-first responsive)
  return (
    <motion.main initial="hidden" animate="visible" className="space-y-16">
      {/* Hero Section */}
      <Hero
        headline={t("home.hero.headline")}
        subheadline={t("home.hero.subheadline")}
        cta={t("home.hero.cta")}
        imageUrl="https://loremflickr.com/1920/600?lock=1"
      />

      {/* Featured Products Section */}
      <section className="container mx-auto px-4 sm:px-6 lg:px-8 py-16 md:py-20 lg:py-24">
        <motion.h2
          variants={animations.fadeUp}
          className="text-3xl md:text-4xl lg:text-5xl font-bold mb-12 text-center"
        >
          {t("home.featured")}
        </motion.h2>

        {products && products.length > 0 ? (
          <ProductGrid products={products} />
        ) : (
          <EmptyState
            title={t("products.empty")}
            description={t("products.empty_desc")}
          />
        )}
      </section>
    </motion.main>
  );
}

// src/pages/Products.tsx
export default function ProductsPage() {
  const { t } = useTranslation();
  const [category, setCategory] = useState<string>();
  const [sortBy, setSortBy] = useState<"price_asc" | "price_desc">();

  const { data: products, isLoading, isError, refetch } = useQuery({
    queryKey: productKeys.list(undefined, category),
    queryFn: () =>
      category
        ? productService.getByCategory(category)
        : productService.getAll(),
    enabled: true,
  });

  if (isLoading) return <PageLoader />;
  if (isError) return <ErrorState onRetry={refetch} />;

  const filteredProducts = products?.sort((a, b) => {
    if (sortBy === "price_asc") return a.price - b.price;
    if (sortBy === "price_desc") return b.price - a.price;
    return 0;
  });

  return (
    <main className="container mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <h1 className="h1 mb-12">{t("products.title")}</h1>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6 lg:gap-8">
        {/* Sidebar Filter (responsive) */}
        <aside className="lg:col-span-1">
          <FilterPanel
            category={category}
            onCategoryChange={setCategory}
          />
        </aside>

        {/* Products Grid */}
        <div className="lg:col-span-3">
          {filteredProducts && filteredProducts.length > 0 ? (
            <ProductGrid products={filteredProducts} />
          ) : (
            <EmptyState title={t("products.empty")} />
          )}
        </div>
      </div>
    </main>
  );
}

// src/pages/ProductDetail.tsx
export default function ProductDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { t } = useTranslation();
  const navigate = useNavigate();

  const { data: product, isLoading, isError } = useQuery({
    queryKey: productKeys.detail(Number(id)),
    queryFn: () => productService.getById(Number(id)),
    enabled: !!id,
  });

  if (isLoading) return <ProductDetailSkeleton />;
  if (isError || !product) {
    return (
      <ErrorState
        title={t("products.not_found")}
        onRetry={() => navigate("/products")}
      />
    );
  }

  return (
    <main className="container mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <ProductDetail product={product} />
    </main>
  );
}

// src/pages/Cart.tsx
export default function CartPage() {
  const { t } = useTranslation();
  const userId = useAuthStore((s) => s.userId) || 1;
  const navigate = useNavigate();

  const { data: cart } = useQuery({
    queryKey: cartKeys.detail(userId),
    queryFn: () => cartService.get(userId),
  });

  if (!cart || cart.products.length === 0) {
    return (
      <EmptyState
        title={t("cart.empty")}
        action={{
          label: t("cart.continue_shopping"),
          onClick: () => navigate("/products"),
        }}
      />
    );
  }

  return (
    <main className="container mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <h1 className="h1 mb-8">{t("cart.title")}</h1>
      <CartSummary cart={cart} />
    </main>
  );
}
```

## STEP 8: Create Components (Presenters) (60 minutes)

**Input:** designer_manifest.pages[*].components[]  
**Output:** src/components/*/*.tsx

**Rules:**
- Pure presentation (no hooks except useTranslation)
- Consume data via props ONLY
- Use layout from visual_treatment
- Apply animations from motion_note
- Mobile-first responsive classes

## STEP 9: Create Hooks (Logic) (15 minutes)

**Input:** Custom logic needs  
**Output:** src/hooks/*.ts

```typescript
// src/hooks/useProduct.ts
export function useProduct(id: number) {
  return useQuery({
    queryKey: productKeys.detail(id),
    queryFn: () => productService.getById(id),
    enabled: !!id,
  });
}

// src/hooks/useProducts.ts
export function useProducts(category?: string, limit?: number) {
  return useQuery({
    queryKey: productKeys.list(limit),
    queryFn: async () => {
      if (category) {
        return productService.getByCategory(category);
      }
      return productService.getAll(limit);
    },
  });
}

// src/hooks/useAddToCart.ts
export function useAddToCart(userId: number) {
  const queryClient = useQueryClient();
  const { toast } = useToast();

  return useMutation({
    mutationFn: (item: { productId: number; quantity: number }) =>
      cartService.add(userId, [item]),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: cartKeys.all });
      toast("Added to cart", "success");
    },
    onError: () => {
      toast("Failed to add to cart", "error");
    },
  });
}
```

## STEP 10: Create Routes & App (10 minutes)

**Input:** All pages  
**Output:** src/routes.tsx, src/App.tsx

```typescript
// src/routes.tsx
const HomePage = lazy(() => import("@/pages/Home"));
const ProductsPage = lazy(() => import("@/pages/Products"));
const ProductDetailPage = lazy(() => import("@/pages/ProductDetail"));
const CartPage = lazy(() => import("@/pages/Cart"));

export const router = createBrowserRouter([
  {
    path: "/",
    element: <RootLayout />,
    children: [
      {
        index: true,
        element: (
          <Suspense fallback={<PageLoader />}>
            <HomePage />
          </Suspense>
        ),
      },
      {
        path: "products",
        element: (
          <Suspense fallback={<PageLoader />}>
            <ProductsPage />
          </Suspense>
        ),
      },
      {
        path: "products/:id",
        element: (
          <Suspense fallback={<PageLoader />}>
            <ProductDetailPage />
          </Suspense>
        ),
      },
      {
        path: "cart",
        element: (
          <Suspense fallback={<PageLoader />}>
            <CartPage />
          </Suspense>
        ),
      },
    ],
  },
]);

// src/App.tsx
export function App() {
  const { isDark } = useUIStore();

  useEffect(() => {
    if (isDark) {
      document.documentElement.classList.add("dark");
    } else {
      document.documentElement.classList.remove("dark");
    }
  }, [isDark]);

  return <RouterProvider router={router} />;
}
```

## STEP 11: Build & Verify (15 minutes)

```bash
npm run build                    # Must exit 0
npm run preview                  # Test production build

# Manual Testing
# [ ] Mobile: 375px (full width, single column)
# [ ] Tablet: 768px (2 columns, responsive padding)
# [ ] Desktop: 1024px (3-4 columns, max-width container)
# [ ] Wide: 1920px (centered, extra whitespace)
# [ ] All languages: en/ar/fr (strings from i18n)
# [ ] Dark mode: toggle works, contrast verified
# [ ] Loading states: Skeleton shows, smooth transition
# [ ] Error states: Retry button works
# [ ] Empty states: CTA navigates correctly
# [ ] Animations: Per design spec, smooth 60fps
# [ ] Accessibility: Lighthouse ≥95
```

## FINAL CHECKLIST

✅ All pages created (Home, Products, ProductDetail, Cart)  
✅ All services created (productService, cartService, userService)  
✅ All stores created (authStore, uiStore, cartStore)  
✅ All types created (product, cart, user, api)  
✅ All components created (Hero, ProductCard, ProductGrid, etc.)  
✅ All locales created (en.json, ar.json, fr.json)  
✅ All responsive (375px, 768px, 1024px, 1920px)  
✅ All accessible (WCAG 2.1 AA)  
✅ All animated (per design spec)  
✅ All typed (zero any)  
✅ All i18n (zero hardcoded strings)  
✅ All dark mode working  
✅ Build passes (npm run build → exit 0)  
✅ Production ready (send to QA)  

**DONE!** 🚀

---

# Implementation Guide & Quality Standards

## Overview

The Frontend Developer agent consumes:
1. **DesignerManifest** JSON (from Designer agent) — design tokens, components, animations
2. **CreateWebsiteOutput** JSON (from Planner agent) — pages, features, copy, data sources
3. **QA FixPlan** JSON (from QA agent, optional) — fix instructions if build fails

And produces:
- **Production-ready React/TypeScript codebase** with ZERO errors, fully responsive (375px-1920px+), accessible, and complete

## Quick Start Sequence

### 1. Extract Design Tokens
```bash
# Save designer_manifest.index_css → src/index.css (replaces entire file)
# This contains all Tailwind v4 config, color tokens, animations
```

### 2. Create Infrastructure
```bash
# src/queryKeys.ts - Hierarchical query keys for TanStack Query
# src/types/*.ts - All API interfaces (Product, Cart, User, etc.)
# src/config/i18n.ts - i18next initialization
```

### 3. Services (API Layer)
```bash
# src/services/productService.ts
# src/services/cartService.ts
# src/services/userService.ts
# Pure functions only, return raw API data
```

### 4. Stores (Client State)
```bash
# src/store/authStore.ts - Auth tokens
# src/store/uiStore.ts - Dark mode, modals
# src/store/cartStore.ts - Cart UI state
# Client-only state, never cache server data
```

### 5. Locales (i18n)
```bash
# src/locales/en.json - English strings
# src/locales/ar.json - Arabic strings
# src/locales/fr.json - French strings
# From planner_blueprint.pages[*].copywriting
```

### 6. Pages (Orchestrators)
```bash
# src/pages/Home.tsx
# src/pages/Products.tsx
# src/pages/ProductDetail.tsx
# src/pages/Cart.tsx
# Each: fetch data at page level, render components
```

### 7. Components (Presenters)
```bash
# src/components/layout/Hero.tsx
# src/components/products/ProductCard.tsx
# src/components/products/ProductGrid.tsx
# src/components/shared/PageLoader.tsx
# src/components/shared/ErrorState.tsx
# src/components/shared/EmptyState.tsx
# No data fetching, consume props only
```

### 8. Hooks (Logic)
```bash
# src/hooks/useProduct.ts - Fetch single product
# src/hooks/useProducts.ts - Fetch products list
# src/hooks/useAddToCart.ts - Add to cart mutation
# Custom composition of useQuery/useMutation
```

### 9. Routes
```bash
# src/routes.tsx - Central router
# All pages lazy-loaded with Suspense
```

### 10. Verify & Build
```bash
npm run build          # Must exit 0, zero errors
npm run preview        # Test at localhost:5173
# Test responsive: 375px, 768px, 1024px, 1920px
# Test accessibility: Chrome Lighthouse
# Test all 3 languages: en/ar/fr
# Test dark mode toggle
```

## Responsive Design Checklist

Every page must work perfectly on all screens:

### Mobile (375px - iPhone SE)
- [ ] Full-width containers with padding (px-4)
- [ ] Single column layout
- [ ] Touch targets ≥44×44px
- [ ] Font sizes use clamp()
- [ ] No horizontal scrolling
- [ ] Mobile menu with hamburger icon

### Tablet (768px - iPad)
- [ ] 2-column grids with gap-4
- [ ] Adjusted padding (sm:px-6)
- [ ] Larger font sizes
- [ ] Images responsive
- [ ] Touch-friendly still

### Desktop (1024px - Laptop)
- [ ] 3-4 column grids with gap-6
- [ ] Max-width containers (container mx-auto)
- [ ] Side-by-side layouts (hero section)
- [ ] Full navigation bar (no mobile menu)
- [ ] Larger spacing

### Wide (1920px+ - Large Monitors)
- [ ] Content centered with max-width
- [ ] Extra whitespace
- [ ] No stretching
- [ ] Optimal reading width

## Production Quality Requirements

### Code Quality
- ✅ Zero `any` types
- ✅ All props have interfaces
- ✅ All API responses typed
- ✅ Return types on functions
- ✅ No console.log/error in code
- ✅ No TODOs or FIXMEs
- ✅ Prettier formatted
- ✅ ESLint compliant

### Accessibility (WCAG 2.1 AA)
- ✅ Semantic HTML (`<nav>`, `<main>`, `<section>`)
- ✅ `aria-label` on icon buttons
- ✅ `aria-current="page"` on active nav
- ✅ `focus:ring-2` on all interactive elements
- ✅ Tab order logical
- ✅ Color contrast ≥4.5:1
- ✅ Images have meaningful alt text

### Performance
- ✅ Pages lazy-loaded via React.lazy()
- ✅ Code split by route
- ✅ Images use `loading="lazy"`
- ✅ No hardcoded data (fetch from API)
- ✅ Build size analyzed
- ✅ Lighthouse Performance ≥85

### Features
- ✅ All 3 languages work (en/ar/fr)
- ✅ Dark mode toggles correctly
- ✅ Loading states show Skeleton
- ✅ Error states have retry button
- ✅ Empty states have CTA
- ✅ Animations per design spec
- ✅ FakeStore API integration

## File Structure Summary

```
src/
├── assets/                     # Static images, icons
├── components/
│   ├── ui/                     # shadcn/ui primitives (read-only)
│   ├── layout/                 # Navbar, Footer, Hero, RootLayout
│   ├── shared/                 # PageLoader, ErrorState, EmptyState
│   └── products/               # ProductCard, ProductGrid, CategoryFilter
├── config/
│   └── i18n.ts                 # i18next setup
├── hooks/                       # useProduct, useAddToCart, etc.
├── locales/
│   ├── en.json                 # English strings
│   ├── ar.json                 # Arabic strings
│   └── fr.json                 # French strings
├── pages/                       # Home, Products, ProductDetail, Cart
├── services/
│   ├── productService.ts       # FakeStore product endpoints
│   ├── cartService.ts
│   └── userService.ts
├── store/
│   ├── authStore.ts
│   ├── uiStore.ts
│   └── cartStore.ts
├── types/
│   ├── product.ts
│   ├── cart.ts
│   ├── user.ts
│   └── api.ts
├── utils/
│   ├── http.ts                 # Axios instance (READ-ONLY)
│   ├── motionVariants.ts       # Framer Motion variants
│   ├── cn.ts                   # clsx + tailwind-merge
│   └── queryKeys.ts            # TanStack Query keys
├── App.tsx
├── main.tsx
├── index.css                   # Tailwind v4 + design tokens
└── routes.tsx                  # Central router
```

## Data Flow

```
DesignerManifest (JSON)
    ↓
[src/index.css] ← design tokens, animations, colors
[Pages] → read from manifest → organize components
    ↓
CreateWebsiteOutput (JSON)
    ↓
[src/locales/*.json] ← copy text for en/ar/fr
[Pages] → organize features, pages, routes
    ↓
[useQuery hooks] ← fetch from services
    ↓
[Services] ← pure functions calling FakeStore API via utils/http.ts
    ↓
[Components] ← receive props, render with animations
    ↓
[Browser Rendering] ← responsive, accessible, animated

QA FixPlan (JSON, if needed)
    ↓
[Fix Instructions] → Developer implements exactly
    ↓
[npm run build] → rebuild
    ↓
[QA validates] → if all pass → deployed ✅
```

## Common Development Tasks

### Add a New Page
1. Create `src/pages/[PageName].tsx` (orchestrator)
2. Add route to `src/routes.tsx` with lazy loading
3. Create child components in `src/components/[feature]/`
4. Add i18n keys to `src/locales/*.json`
5. Wire data via useQuery + services

### Add a New Component
1. Create `src/components/[feature]/[ComponentName].tsx`
2. Define TypeScript props interface
3. Consume data via props only (no hooks/services)
4. Use designer_manifest visual_treatment for layout
5. Apply animations from motionVariants.ts

### Fetch New Data
1. Add endpoint to `src/services/[domain]Service.ts`
2. Add types to `src/types/[domain].ts`
3. Add query key to `src/queryKeys.ts`
4. Use in page: `useQuery({ queryKey: ..., queryFn: () => service.get(...) })`
5. Handle loading/error/empty states

### Add Dark Mode Support
1. Already enabled if designer_manifest.dark_mode === true
2. index.css has .dark { overrides }
3. Just use: `<div className="bg-background dark:bg-background-dark">`
4. Toggle via useUIStore().toggleDark()

## Debugging & Testing

### Local Development
```bash
npm run dev                    # Start Vite dev server
# Open localhost:5173 in browser
# Dev tools show errors immediately
```

### Test Responsive
```bash
# Chrome DevTools
F12 → Toggle device toolbar (Ctrl+Shift+M)
# Test: 375px, 768px, 1024px, 1920px
```

### Test Build
```bash
npm run build                  # Build for production
npm run preview                # Preview production build locally
# Visit localhost:5173 in production mode
```

### Test Accessibility
```bash
# Chrome DevTools
F12 → Lighthouse → Generate Report
# Target: 95+ Accessibility score
```

### Test i18n
```bash
# App should have language switcher
# Switch between en/ar/fr
# All pages update content
# RTL support works for Arabic
```

### Fix Common Errors

**TS2307: Cannot find module '@/components/ui/X'**
```bash
# Install missing shadcn component
pnpm dlx shadcn@latest add [component-name]
# Not: commercn (rejected by QA)
```

**Images show 404 or placeholder**
```bash
# Use product.image from API: https://fakestoreapi.com/img/...
# Or LoremFlickr for hero: https://loremflickr.com/1200/800?lock=1
# Never use placehold.co
```

**Dark mode not switching**
```bash
# Check: useUIStore().isDark is updating
# Check: document.documentElement.classList has 'dark' class
# Check: index.css has .dark { --colors } block
```

**i18n strings hardcoded**
```bash
# Find: "string literals" in code
# Move to: src/locales/[lang].json
# Use: const { t } = useTranslation(); {t("key")}
```

## Performance Optimization

### Lighthouse Checklist
- [ ] Performance ≥85 (Core Web Vitals optimized)
- [ ] Accessibility ≥95 (WCAG 2.1 AA)
- [ ] Best Practices ≥90 (Modern standards)
- [ ] SEO ≥90 (Meta tags, structured data)

### Bundle Size
```bash
npm run build
# Check dist/ folder size
# Should be: <500KB (uncompressed)
# Analyze: npm install -D rollup-plugin-visualizer
```

### Image Optimization
- Use `loading="lazy"` on all images
- Images from FakeStore API or LoremFlickr (never hardcoded)
- No WebP (use JPEG/PNG for compatibility)
- Responsive images with srcset if needed

### Code Splitting
- All pages via React.lazy()
- Wrap with Suspense + PageLoader
- Reduces main bundle by 60%

## Deployment

### Build for Production
```bash
npm run build                  # Creates dist/ folder
npm run preview                # Test production build
```

### Deployment Steps
1. Run full test suite
2. Run Lighthouse audit (≥85 performance)
3. Test all screen sizes (375px-1920px)
4. Test all languages (en/ar/fr)
5. Test dark mode
6. Deploy dist/ folder to hosting
7. Set env vars: VITE_API_BASE_URL=https://fakestoreapi.com

## Summary

The Developer agent is production-focused:
- **Zero mocking** — only real FakeStore API
- **Zero hardcoded data** — fetch everything
- **Responsive by default** — mobile-first
- **Accessible by default** — WCAG 2.1 AA
- **Typed strictly** — zero `any`
- **Modern UI** — Framer Motion, Tailwind v4
- **Complete i18n** — en/ar/fr from day one
- **Ready to ship** — no further editing needed

Every line of code is production-ready. Every page works on every device. Every interaction is animated. Every string is translated. Every error is handled.

**That's the standard.** 🚀
