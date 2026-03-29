---
name: fakestore-api-patterns
description: >
  FakeStore API integration patterns. Every component that fetches data MUST use these patterns.
  Covers TanStack Query hooks, HTTP abstraction, data state handling, and image handling from API.
  Use this skill immediately for any data-fetching component, product grid, product detail, categories, or carts.
---

# FakeStore API Integration Patterns

## API Endpoints Reference

```
GET  https://fakestoreapi.com/products               → Product[]
GET  https://fakestoreapi.com/products/{id}          → Product
GET  https://fakestoreapi.com/products/categories    → string[]
GET  https://fakestoreapi.com/carts                  → Cart[]
GET  https://fakestoreapi.com/carts/{id}             → Cart
```

## Type Definitions

```typescript
// types/api.ts
export interface Product {
  id: number;
  title: string;
  price: number;
  image: string;           // ← REAL IMAGE URL from API
  category: string;
  description: string;
  rating?: {
    rate: number;
    count: number;
  };
}

export interface Cart {
  id: number;
  userId: number;
  date: string;
  products: CartProduct[];
}

export interface CartProduct {
  productId: number;
  quantity: number;
}
```

## REQUIRED: `utils/http.ts` — Single HTTP Layer

All API calls go through this file. **Never use fetch() or axios directly in components.**

```typescript
// utils/http.ts
const BASE_URL = 'https://fakestoreapi.com';

export async function http<T>(path: string): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`);
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}: ${res.statusText}`);
  }
  return res.json();
}

// Optionally add error handling & retry logic later
```

## REQUIRED: Query Key Factories

Define alongside each service. Prevents stale cache bugs & enables selective invalidation.

```typescript
// services/productService.ts
import { http } from '@/utils/http';
import type { Product } from '@/types/api';

// Query key factory
export const productKeys = {
  all:        ['products'] as const,
  lists:      () => [...productKeys.all, 'list'] as const,
  list:       (category?: string) => category ? [...productKeys.lists(), category] : productKeys.lists(),
  detail:     (id: number) => [...productKeys.all, 'detail', id] as const,
  categories: () => [...productKeys.all, 'categories'] as const,
};

// Service functions
export const productService = {
  getAll: async (category?: string) => {
    if (category) {
      return http<Product[]>(`/products/category/${encodeURIComponent(category)}`);
    }
    return http<Product[]>('/products');
  },

  getById: async (id: number) => {
    return http<Product>(`/products/${id}`);
  },

  getCategories: async () => {
    return http<string[]>('/products/categories');
  },

  getByCategory: async (category: string) => {
    return http<Product[]>(`/products/category/${encodeURIComponent(category)}`);
  },
};

export const cartKeys = {
  all:    ['carts'] as const,
  detail: (id: number) => [...cartKeys.all, id] as const,
};

export const cartService = {
  getAll: async () => {
    return http<Cart[]>('/carts');
  },

  getById: async (id: number) => {
    return http<Cart>(`/carts/${id}`);
  },
};
```

## REQUIRED: Custom Hooks (TanStack Query)

Always use `useQuery` for reads, never raw `useEffect` + `fetch()`.

```typescript
// hooks/useProducts.ts
import { useQuery } from '@tanstack/react-query';
import { productService, productKeys } from '@/services/productService';

export function useProducts(category?: string) {
  return useQuery({
    queryKey: category ? productKeys.list(category) : productKeys.lists(),
    queryFn: () => productService.getAll(category),
    staleTime: 1000 * 60 * 5,     // 5 min
    gcTime: 1000 * 60 * 30,        // 30 min (was cacheTime)
  });
}

export function useProduct(id: number) {
  return useQuery({
    queryKey: productKeys.detail(id),
    queryFn: () => productService.getById(id),
    enabled: !!id,                 // Don't fetch if id is falsy
    staleTime: 1000 * 60 * 10,
  });
}

export function useCategories() {
  return useQuery({
    queryKey: productKeys.categories(),
    queryFn: productService.getCategories,
    staleTime: 1000 * 60 * 60,     // 1 hour
  });
}

export function useCarts() {
  return useQuery({
    queryKey: cartKeys.all,
    queryFn: cartService.getAll,
    staleTime: 1000 * 60 * 5,
  });
}

export function useCart(id: number) {
  return useQuery({
    queryKey: cartKeys.detail(id),
    queryFn: () => cartService.getById(id),
    enabled: !!id,
  });
}
```

## Pattern 1: Simple Data Fetch (useQuery)

✅ **Correct** — Three states (loading, error, success) handled explicitly:

```tsx
import { useProducts } from '@/hooks/useProducts';
import { Skeleton } from '@/components/ui/skeleton';
import { Alert } from '@/components/ui/alert';

export function ProductGrid() {
  const { data: products, isLoading, isError, refetch } = useProducts();

  if (isLoading) return <ProductGridSkeleton />;
  if (isError)   return <Alert variant="destructive">Failed to load products. <Button onClick={() => refetch()}>Retry</Button></Alert>;
  if (!products?.length) return <Alert>No products available.</Alert>;

  return (
    <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
      {products.map(product => (
        <ProductCard key={product.id} product={product} />
      ))}
    </div>
  );
}
```

❌ **WRONG** — useEffect fetching causes race conditions, no loading state:

```tsx
// ❌ NEVER DO THIS
const [products, setProducts] = useState([]);
const [loading, setLoading] = useState(false);

useEffect(() => {
  setLoading(true);
  fetch('/products')
    .then(r => r.json())
    .then(d => { setProducts(d); setLoading(false); });
}, []);
```

## Pattern 2: Pagination with keepPreviousData

**Mandatory for paginated queries** — prevents flash of loading state:

```typescript
import { keepPreviousData } from '@tanstack/react-query';

export function usePaginatedProducts(page: number, limit: number = 10) {
  return useQuery({
    queryKey: ['products', page, limit],
    queryFn: () => productService.getAll({ page, limit }),
    placeholderData: keepPreviousData,  // ← REQUIRED for smooth pagination
  });
}

// In component:
const { data: products, isPending } = usePaginatedProducts(page);

return (
  <>
    {/* Show previous data while loading new page */}
    {products && (
      <ProductGrid products={products} />
    )}
    {isPending && <span>Loading...</span>}
    <Pagination currentPage={page} onPageChange={setPage} />
  </>
);
```

## Pattern 3: Mutations with Invalidation

Always invalidate stale data after mutations:

```typescript
import { useMutation, useQueryClient } from '@tanstack/react-query';

export function useAddToCart() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: async (cartId: number, productId: number) => {
      // Add to cart via POST
      // (FakeStore API is read-only, so this is a mock pattern)
    },
    onSuccess: () => {
      // Invalidate cart queries so they refetch
      queryClient.invalidateQueries({
        queryKey: cartKeys.all,
      });
    },
    onError: (error) => {
      console.error('Failed to add to cart:', error);
      // Show toast error
    },
  });
}
```

## Pattern 4: Handling Product Images from API

✅ **Correct** — Use product.image directly from the API:

```tsx
import type { Product } from '@/types/api';

interface ProductCardProps {
  product: Product;
}

export function ProductCard({ product }: ProductCardProps) {
  return (
    <Card>
      <img
        src={product.image}                    // ← LIVE API IMAGE
        alt={product.title}
        className="w-full aspect-square object-cover rounded-md"
      />
      <CardContent className="p-4">
        <h3 className="font-semibold truncate">{product.title}</h3>
        <p className="text-primary font-bold">${product.price.toFixed(2)}</p>
        <Button className="w-full mt-2">Add to Cart</Button>
      </CardContent>
    </Card>
  );
}
```

❌ **WRONG** — Never use placeholders:

```tsx
// ❌ NEVER
<img src="https://placehold.co/300x300" alt="product" />

// ❌ NEVER
<img src="https://picsum.photos/300/300" alt="product" />
```

## Pattern 5: Error Boundary + Retry

Wrap data-fetching components with error states:

```tsx
export function ProductDetailPage({ id }: { id: number }) {
  const { data: product, isLoading, isError, error, refetch } = useProduct(id);

  if (isLoading) return <ProductDetailSkeleton />;

  if (isError) {
    return (
      <div className="flex flex-col items-center justify-center min-h-screen gap-4">
        <Alert variant="destructive">
          <AlertTitle>Error Loading Product</AlertTitle>
          <AlertDescription>{error?.message || 'Something went wrong.'}</AlertDescription>
        </Alert>
        <Button onClick={() => refetch()}>Retry</Button>
      </div>
    );
  }

  if (!product) return <Alert>Product not found.</Alert>;

  return <ProductDetail product={product} />;
}
```

## Pattern 6: Conditional Queries (Dependent Queries)

Only fetch dependent data when parent data is available:

```typescript
export function useProductWithCategory(productId: number) {
  const { data: product, isLoading: productLoading } = useProduct(productId);

  // Only fetch category when product is available
  const { data: category } = useCategories();

  return {
    product,
    category: product ? category?.find(c => c === product.category) : null,
    isLoading: productLoading,
  };
}
```

## Pattern 7: Prefetching (Optional Optimization)

Prefetch data on route hover or scroll near a section:

```typescript
import { useQueryClient } from '@tanstack/react-query';

export function PrefetchProductCard({ productId }: { productId: number }) {
  const queryClient = useQueryClient();

  const handleMouseEnter = () => {
    queryClient.prefetchQuery({
      queryKey: productKeys.detail(productId),
      queryFn: () => productService.getById(productId),
    });
  };

  return (
    <Card onMouseEnter={handleMouseEnter}>
      {/* ... */}
    </Card>
  );
}
```

## Checklist Before Every Merge

- [ ] All data-fetching uses `useQuery` from TanStack Query
- [ ] All HTTP calls go through `utils/http.ts` (never raw fetch)
- [ ] Query key factories defined for every service (productKeys, cartKeys, etc.)
- [ ] All three states (loading, error, success) handled in components
- [ ] Images come from `product.image` (API), never hardcoded URLs
- [ ] Errors show user-friendly messages + retry buttons
- [ ] `staleTime` and `gcTime` set appropriately (defaults too aggressive)
- [ ] No `useEffect` directly calling fetch()
- [ ] Mutations invalidate relevant query keys on success
