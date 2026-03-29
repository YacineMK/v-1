---
name: component-mapping
description: >
  Map each component from the Planner's output EXACTLY to a design specification.
  Honor page names, component names, render_order, and AIDA stages.
  Generate concrete visual treatments, not adjectives.
  DO NOT add components. DO NOT remove components. DO NOT reorder.
---

# Component Mapping: Planner → Designer

## Core Principle

For every page in `pages[]` from the Planner's CreateWebsiteOutput:
1. Take the page name + purpose as-is
2. Take the components array as the EXACT section list (respect render_order)
3. For each component, generate a design spec that is CONCRETE and IMPLEMENTABLE

**NEVER:**
- ❌ Add a component the Planner didn't include
- ❌ Remove a component from the Planner's list
- ❌ Reorder components (render_order is sacred)

**ALWAYS:**
- ✅ Honor every component's name (never rename)
- ✅ Preserve AIDA stage from Planner
- ✅ Map purpose to visual_treatment
- ✅ Provide shadcn component references
- ✅ Write concrete, not adjective-based descriptions

## Component Design Spec Schema

Every component must have this exact structure:

```json
{
  "render_order": 1,
  "name": "ComponentName",
  "page": "page name",
  "aida_stage": "awareness|interest|desire|action",
  "purpose": "exact purpose from Planner",
  
  "shadcn_components": ["Badge", "Button", "Card"],
  "layout_pattern": "grid|bento|stack|full-bleed|split",
  "grid_spec": "lg:grid-cols-3 gap-8 items-center",
  
  "visual_treatment": "Concrete 2-3 sentence description",
  "spacing": {
    "padding": "var(--spacing-4xl) var(--spacing-2xl)",
    "gap": "var(--spacing-xl)"
  },
  "typography_note": "Specific font size, weight, tracking",
  "motion_note": "Entry animation, hover effects, scroll triggers",
  "dark_mode_note": "Dark mode surface and color behavior",
  "accessibility_note": "Contrast ratio, focus states, aria roles"
}
```

## Concrete Visual Treatment Examples

### ❌ BAD (Adjectives Only)

```
"visual_treatment": "Clean and modern hero section with nice spacing and great typography."
```

### ✅ GOOD (Concrete Implementation)

```
"visual_treatment": "Two-column split: left side stacks Badge (-12px offset) → h1 Headline → p Subtext → Button Row (Primary + Ghost). Right side: full-height LoremFlickr image (1200x800px). Vertical 2px brand-color rule at center boundary. Gap 48px. Padding 64px. Background: oklch(0.98 0 0)."
```

**Specificity Checklist:**
- [ ] Which elements? (left/right, top/bottom, stacked/horizontal?)
- [ ] Exact widths? (60/40 split, full-width, max-width?)
- [ ] Border/rule details? (2px color, position, only on desktop?)
- [ ] Floating/offset elements? (Badge -12px above h1?)
- [ ] Spacing between zones? (Gap 48px, Padding 64px?)
- [ ] Background color? (Which OKLCH variable?)
- [ ] Responsive behavior? (What changes on mobile?)

## Component Library Reference

### Navigation Components

**Navbar:**
- Planner provides: "logo LEFT ──── NavigationMenu CENTER ──── cart Button RIGHT"
- Design spec:
  ```
  "shadcn_components": ["NavigationMenu", "Drawer", "Badge", "Button"],
  "layout_pattern": "split",
  "grid_spec": "flex justify-between items-center sticky top-0 z-50",
  "visual_treatment": "Logo 48x48px left. NavigationMenu centered. Cart Drawer trigger (icon Button) right with qty Badge top-right corner (-8px offset). Transparent until scroll >80px → bg-background/95 backdrop-blur border-b. Transition 200ms.",
  "motion_note": "Slide-down fade-in on load. Link hover: underline 200ms. Cart badge pulse when count updates (300ms)."
  ```

### Hero Components (Use LoremFlickr ONLY)

**Hero Banner:**
- Planner provides: "Two-column split, image + text, scroll animation"
- Design spec:
  ```
  "visual_treatment": "[VIBE-SPECIFIC] Left column (40%): Badge + h1 Headline + p Subtext + Button Row (Primary + Secondary). Right column (60%): LoremFlickr image 1200x800px, full-height bleed. Vertical 2px brand rule at 40% boundary. Badge floats -12px above h1. Gap 32px outer padding, 48px column gap. Background: oklch(primary vibe color).",
  "motion_note": "Image clip-path inset(0 100% 0 0)→inset(0 0% 0 0) 800ms cubic-bezier(0.34,1.56,0.64,1) on load. Badge fade-in 300ms delay-0. h1 scale 0.9→1 opacity 0→1 600ms ease-out delay-200. p opacity + slide 500ms delay-400. CTAs stagger 100ms delay-600 each."
  ```

### Product Grid Components

**FeaturedProducts:**
- Planner provides: "8 products, grid layout, hover effects"
- Design spec:
  ```
  "shadcn_components": ["Card", "CardContent", "Badge", "Button", "AspectRatio", "Skeleton"],
  "layout_pattern": "grid",
  "grid_spec": "grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6",
  "visual_treatment": "4 cards per row (responsive). Per card: AspectRatio 1/1 image top, Badge 'Sale' top-right corner (absolute -8px), h4 product name, p price with rating Badge, 'Add to Cart' Button (variant default) spans full width. Card has subtle border-border, hover: border shifts to primary/30. Padding: var(--spacing-4).",
  "motion_note": "Stagger each card 60ms. Entry: opacity 0→1 + translateY(24px)→0 400ms ease-out on scroll. Hover: scale 1.03 + shadow-lg. Once: true (no re-trigger)."
  ```

### Form Components

**CheckoutForm:**
- Planner provides: "Full Name, Phone, Address, Wilaya, Submit"
- Design spec:
  ```
  "shadcn_components": ["Form", "FormField", "FormControl", "FormLabel", "Input", "Select", "Button"],
  "layout_pattern": "stack",
  "grid_spec": "flex flex-col gap-4 max-w-md",
  "visual_treatment": "Stack of labeled inputs: Full Name (Input text), Phone (Input tel), Address (Textarea 4 rows), Wilaya (Select dropdown). Each label: h4 font-semibold text-sm. Input style: bg-input border-border rounded-md. Submit Button: variant default, full-width, text 'Proceed to Checkout'. Padding: var(--spacing-4). Background: oklch(background).",
  "motion_note": "Fade-in 400ms on page load. Each input stagger 100ms. Input focus: ring-2 ring-primary. Success state: checkmark icon fade-in, disable inputs.",
  "accessibility_note": "All inputs have associated labels (for attribute). Focus: ring-2 ring-offset-2. Error states: border-destructive text-destructive for validation feedback."
  ```

### Layout Components

**Footer:**
- Planner provides: "4-column grid, brand + links + support + newsletter"
- Design spec:
  ```
  "shadcn_components": ["Separator", "Input", "Button", "Accordion"],
  "layout_pattern": "grid",
  "grid_spec": "grid-cols-4 gap-8 md:grid-cols-1 md:gap-4 (mobile uses Accordion)",
  "visual_treatment": "Desktop: 4-column grid (Brand | Links | Support | Newsletter). Each col: h4 headline + ul links (text-sm). Bottom row: Separator full-width, left: copyright text-xs text-muted-foreground, right: payment icons (Visa/MC/Amex SVGs). Mobile: Accordion (each column = item, collapsed by default). Padding: var(--spacing-6) top/bottom, var(--spacing-4) sides.",
  "motion_note": "Fade-in 300ms on scroll. Link hover: underline 200ms ease. Accordion smooth expand/collapse 300ms."
  ```

## Vibe-Specific Guidance

Apply consistent design language per vibe across ALL components.

### Luxury
- Primary color: jewel tones (oklch(0.50 0.15 280–310))
- Spacing: generous, breathing room (var(--spacing-4xl) minimum)
- Fonts: serif headings (Prata, Playfair), serif body (Crimson Text)
- Motion: slow, smooth (600–800ms), ease-in-out
- Imagery: LoremFlickr high-end product photography
- Borders: thin, gold accents (oklch(0.60 0.15 50))
- Visual treatment: minimal elements, maximum whitespace

### Modern
- Primary color: tech blue/teal (oklch(0.55 0.22 250))
- Spacing: tight, efficient (var(--spacing-2xl) standard)
- Fonts: geometric sans (Inter, Poppins)
- Motion: crisp, snappy (300–400ms), ease-out
- Imagery: abstract, minimalist, gradients
- Borders: none or 1px primary/20
- Visual treatment: grid-based, bold typography

### Minimal
- Primary color: desaturated earth (oklch(0.60 0.08 70))
- Spacing: consistent rhythm (var(--spacing-lg))
- Fonts: neutral sans (Inter, Outfit)
- Motion: subtle, slow (500–600ms), ease-in
- Imagery: white/grayscale, high contrast
- Borders: none, color separation via background
- Visual treatment: monochrome, breathing space

### Playful
- Primary color: vibrant, bold (oklch(0.70 0.28 20–40))
- Spacing: mixed rhythm (some tight, some generous)
- Fonts: rounded sans (Raleway, Sora), occasional serif
- Motion: dynamic, bouncy (400–500ms), cubic-bezier with overshoot
- Imagery: colorful, LoremFlickr with warm tones
- Borders: rounded corners, colored accents
- Visual treatment: asymmetric layouts, playful shapes

### Corporate
- Primary color: trust blue/green (oklch(0.55 0.18 250–270))
- Spacing: professional, aligned grid
- Fonts: classic sans (Roboto, Open Sans)
- Motion: professional, measured (400–500ms), ease-in-out
- Imagery: team photos, professional product shots
- Borders: subtle, neutral
- Visual treatment: hierarchy-driven, clear sections

## Data Source Declarations

If component renders data, declare in visual_treatment:

```
"visual_treatment": "... Grid renders 8 products from GET /products endpoint via useProducts() hook. Each product.image displays via AspectRatio 1/1. Prices in DZD format: '1,500 DZD'. ..."
```

## Mobile Responsive Notes

Every visual_treatment must address mobile behavior.

Example additions:
```
"visual_treatment": "[Desktop] Two-column 60/40. [Tablet] Stack vertically, image 80%, text 100%. [Mobile] Full-width stack, image first, padding: var(--spacing-2xl)."
```

## Accessibility Requirements

Every accessibility_note must include:

- Contrast ratio: AA or AAA (WCAG 2.1)
- Focus states: ring-2 ring-primary for all interactive elements
- ARIA roles: button, navigation, main, contentinfo, etc.
- Keyboard navigation: Tab through all interactive elements
- Alt text: images have descriptive alt (handled by alt prop)
- Reduced motion: @media (prefers-reduced-motion) { animation: none; }

Example:
```
"accessibility_note": "Contrast: h1 oklch(0.15) on oklch(0.98) = 13.5:1 (AAA). Button focus: ring-2 ring-primary. Navigation: role='navigation' aria-label='Main navigation'. Links: all have descriptive text (no 'click here'). Reduced motion: animations disable if prefers-reduced-motion is true."
```

## Checklist Before Output

For each component:
- [ ] name matches Planner exactly
- [ ] render_order matches Planner exactly
- [ ] aida_stage matches Planner exactly
- [ ] shadcn_components listed (no commercn)
- [ ] visual_treatment is CONCRETE (not adjectives)
- [ ] layout_pattern is one of: grid | bento | stack | full-bleed | split
- [ ] grid_spec has Tailwind classes (lg:grid-cols-3, etc.)
- [ ] typography_note specifies font-size, weight, tracking
- [ ] motion_note describes animation duration, easing, triggers
- [ ] dark_mode_note describes color/surface behavior in dark mode
- [ ] accessibility_note includes contrast + focus + aria
- [ ] spacing padding/gap use var(--spacing-*) tokens
- [ ] Images sourced from API (product.image) or LoremFlickr (hero only)
- [ ] Prices in DZD format if commerce section
- [ ] No adjectives in visual_treatment (concrete only)
