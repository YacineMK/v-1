---
name: fetching
description: >
  Fix and implement all data fetching. Trigger immediately for: useEffect fetching, missing
  loading/error/empty states, broken pagination, stale cache, mutation failures, API unwrapping
  bugs, 401 loops, payment flow sequencing, or any TanStack Query issue. Always use —
  useQuery and useMutation are the ONLY allowed data patterns.
---

# Fetching Skill

## F1 — Replace useEffect with useQuery (always)
```typescript
// ❌ BROKEN
useEffect(() => { fetch("/products").then(r=>r.json()).then(setData) }, []);

// ✅ FIXED
const { data, isLoading, isError, refetch } = useQuery({
  queryKey: productKeys.list(filters),
  queryFn:  () => productService.getAll(filters),
  staleTime: 1000 * 60 * 5,
});
```

## F2 — Always handle all three states
```typescript
if (isLoading) return <ProductGridSkeleton />;
if (isError)   return <ErrorState onRetry={refetch} />;
if (!data?.length) return <EmptyState title={t("products.empty")} />;
return <ProductGrid products={data} />;
```

## F3 — keepPreviousData on ALL paginated queries
```typescript
import { keepPreviousData } from "@tanstack/react-query";
const { data } = useQuery({
  queryKey: productKeys.list(filters),
  queryFn:  () => productService.getAll(filters),
  placeholderData: keepPreviousData,
});
```

## F4 — Query key factory (prevents stale cache)
```typescript
export const productKeys = {
  all:        ["products"] as const,
  lists:      () => [...productKeys.all, "list"] as const,
  list:       (f: ProductFilters) => [...productKeys.lists(), f] as const,
  detail:     (id: string) => [...productKeys.all, "detail", id] as const,
  categories: () => [...productKeys.all, "categories"] as const,
};
export const orderKeys   = { all: ["orders"] as const, detail: (id: string) => [...orderKeys.all, id] as const };
export const paymentKeys = { verify: (ref: string) => ["payment", "verify", ref] as const };
```

## F5 — Service layer pattern
```typescript
import api from "@/utils/http";
import type { Product, ProductFilters } from "@/types/product";

export const productService = {
  getAll: async (filters?: ProductFilters) => {
    const res = await api.get<Product[]>("/products", { params: filters });
    return res.data as unknown as Product[]; // unwrap if API returns raw array
  },
  getById: async (id: string) => {
    const res = await api.get<Product>(`/products/${id}`);
    return res.data as unknown as Product;
  },
};
```

## F6 — Mutation with navigation
```typescript
const { mutate: submitOrder, isPending } = useMutation({
  mutationFn: (payload: OrderPayload) => orderService.create(payload),
  onSuccess: (data) => {
    queryClient.invalidateQueries({ queryKey: orderKeys.all });
    navigate("/checkout/success", { state: { orderId: data.data?.id } });
  },
  onError: () => navigate("/checkout/fail"),
});
```

## F7 — Payment flow sequence
```typescript
// src/hooks/useCheckout.ts
export function useCheckout() {
  const navigate = useNavigate();
  const { mutate: checkout, isPending } = useMutation({
    mutationFn: async (form: CheckoutFormData) => {
      const order = await orderService.create({
        customer: form.customer, items: form.items, wilaya: form.wilaya,
      });
      const payment = await paymentService.initiate({
        orderId: order.data.id, method: form.paymentMethod, amount: form.total,
      });
      return payment.data;
    },
    onSuccess: (paymentData) => {
      if (paymentData.redirect_url) {
        window.location.href = paymentData.redirect_url; // gateway redirect
      } else {
        navigate("/checkout/success", { state: { ref: paymentData.ref } });
      }
    },
    onError: () => navigate("/checkout/fail"),
  });
  return { checkout, isPending };
}

// On gateway return: /checkout/success?ref=XXXX
const [searchParams] = useSearchParams();
const ref = searchParams.get("ref");
const { data, isLoading } = useQuery({
  queryKey: paymentKeys.verify(ref ?? ""),
  queryFn:  () => paymentService.verify(ref!),
  enabled:  !!ref,
  retry: false,
});
```

## F8 — mock_data mode (no HTTP)
```typescript
// When data_source === "mock_data" from Orchestrator
export const productService = {
  getAll: async (): Promise<Product[]> => {
    const { products } = await import("@/assets/mock/products.json");
    return products as Product[];
  },
};
```

## F9 — Axios interceptors (auth + 401)
```typescript
// Append to http.ts ONLY — never overwrite the file
apiInstance.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token;
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});
apiInstance.interceptors.response.use(
  (res) => res,
  (err: AxiosError) => {
    if (err.response?.status === 401) {
      useAuthStore.getState().logout();
      window.location.href = "/login";
    }
    return Promise.reject(err);
  }
);
```

## F10 — Client-side pagination
```typescript
const { data: all = [] } = useQuery({ queryKey: productKeys.lists(), queryFn: productService.getAll, staleTime: Infinity });
const PAGE_SIZE = 8;
const [page, setPage] = useState(0);
const totalPages = Math.ceil(all.length / PAGE_SIZE);
const paginated  = all.slice(page * PAGE_SIZE, (page + 1) * PAGE_SIZE);
```