---
name: zustand-stores
description: >
  Implement Zustand stores for client state. Trigger for: cart state, UI state (modals, theme,
  language), auth token storage. Zustand is for CLIENT state only — never cache server/API
  data here. Server data goes in TanStack Query cache.
---
 
# Zustand Stores
 
## Cart store (always needed for product funnels)
```typescript
// src/store/cartStore.ts
import { create } from "zustand";
import { persist } from "zustand/middleware";
import type { OrderItem } from "@/types/order";
 
interface CartState {
  items:       OrderItem[];
  addItem:     (item: OrderItem) => void;
  removeItem:  (productId: string) => void;
  updateQty:   (productId: string, qty: number) => void;
  clearCart:   () => void;
  totalItems:  () => number;
  totalPrice:  () => number;
}
 
export const useCartStore = create<CartState>()(
  persist(
    (set, get) => ({
      items: [],
      addItem: (item) => set((s) => {
        const exists = s.items.find((i) => i.productId === item.productId);
        if (exists) {
          return { items: s.items.map((i) =>
            i.productId === item.productId
              ? { ...i, quantity: i.quantity + item.quantity }
              : i
          )};
        }
        return { items: [...s.items, item] };
      }),
      removeItem:  (id)  => set((s) => ({ items: s.items.filter((i) => i.productId !== id) })),
      updateQty:   (id, qty) => set((s) => ({
        items: s.items.map((i) => i.productId === id ? { ...i, quantity: qty } : i)
      })),
      clearCart:  () => set({ items: [] }),
      totalItems: () => get().items.reduce((n, i) => n + i.quantity, 0),
      totalPrice: () => get().items.reduce((n, i) => n + i.price * i.quantity, 0),
    }),
    { name: "cart-dz" }
  )
);
```
 
## UI store (modals, theme, sheet)
```typescript
// src/store/uiStore.ts
import { create } from "zustand";
 
interface UIState {
  cartOpen:    boolean;
  theme:       "light" | "dark";
  toggleCart:  () => void;
  setTheme:    (t: "light" | "dark") => void;
}
 
export const useUIStore = create<UIState>()((set) => ({
  cartOpen:   false,
  theme:      "light",
  toggleCart: () => set((s) => ({ cartOpen: !s.cartOpen })),
  setTheme:   (theme) => {
    set({ theme });
    document.documentElement.classList.toggle("dark", theme === "dark");
  },
}));
```
 
## Rules
- persist() only for data that survives page refresh (cart, auth token)
- Never put: products, orders, categories, payment data → use TanStack Query
- Selectors prevent re-renders: `useCartStore((s) => s.totalItems())`