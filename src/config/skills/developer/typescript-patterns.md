---
name: typescript-patterns
description: >
  Define and fix TypeScript types for the project. Trigger for: missing interfaces, any usage,
  API response typing, form data types, store types, or setting up response.d.ts. Zero any
  is a hard rule. Use generics and unknown with narrowing instead.
---

# TypeScript Patterns

## response.d.ts
```typescript
// src/types/response.d.ts
export interface HTTPResponse<T> {
  data:        T;
  message?:    string;
  success:     boolean;
  pagination?: PaginationMeta;
}

export interface PaginationMeta {
  total:      number;
  page:       number;
  limit:      number;
  totalPages: number;
}
```

## Domain types
```typescript
// src/types/product.ts
export interface Product {
  id:          string;
  title:       string;
  price:       number;
  description: string;
  category:    string;
  image:       string;
  stock?:      number;
}

export interface ProductFilters {
  category?: string;
  limit?:    number;
  page?:     number;
  sortBy?:   "price-asc" | "price-desc" | "newest";
}

// src/types/order.ts
export interface OrderItem    { productId: string; quantity: number; price: number; }
export interface OrderCustomer { name: string; phone: string; }

export interface OrderPayload {
  customer: OrderCustomer;
  items:    OrderItem[];
  wilaya:   string;
  address:  string;
}

export interface OrderResponse {
  id:        string;
  status:    "pending" | "confirmed" | "shipped" | "delivered" | "cancelled";
  customer:  OrderCustomer;
  items:     OrderItem[];
  total:     number;
  wilaya:    string;
  createdAt: string;
}

// src/types/checkout.ts
import type { DZPaymentMethod } from "@/components/shared/PaymentMethodSelector";
import type { OrderItem } from "./order";

export interface CheckoutFormData {
  name:          string;
  phone:         string;
  wilaya:        string;
  address:       string;
  paymentMethod: DZPaymentMethod;
  items:         OrderItem[];
  total:         number;
}
```

## Zero any rule
```typescript
// ❌ Never
const data: any = response.data;
function handle(e: any) {}

// ✅ Generics
api.get<Product[]>("/products")

// ✅ unknown + narrowing
function handle(err: unknown) {
  if (err instanceof AxiosError) { err.message }
}

// ✅ as unknown as T (only for external API shape mismatch)
return res.data as unknown as Product[];
```

## Component prop interfaces
```typescript
// Always above the component, exported if reused
interface ProductCardProps {
  product:    Product;
  onAddToCart?: (id: string) => void;
  className?: string;
}

export function ProductCard({ product, onAddToCart, className }: ProductCardProps) {
```