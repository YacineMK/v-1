---
name: hero-design
description: >
  Design memorable hero sections that capture attention and drive action.
  Use LoremFlickr for hero images ONLY. Create unique visual treatments based on vibe.
  Hero is the first impression — make it count with bold typography, strategic images, and compelling CTAs.
---

# Hero Section Design

## Hero Pattern for E-Commerce

The hero section sets the tone for the entire website. Be creative with layout, animations, and visual hierarchy.

### Layout Options

**Option 1: Image-Text Split (60/40)**
- Image: 60% right, bleeds full-height, LoremFlickr API 1200x800px
- Content: 40% left, vertically centered, stacked headline + subtext + CTA
- Vertical brand-color rule (2-3px) at the column boundary
- Background: Solid color from primary palette or subtle gradient

**Option 2: Text Overlay on Image (Full-Bleed)**
- Image: Full-width, 90vh min-height, LoremFlickr
- Content: Centered or left-aligned, overlaid with semi-transparent backdrop
- Headline, subtext, CTA stack on top of image
- Optional: diagonal or curved cutoff at bottom to separate from next section

**Option 3: Asymmetric Grid (Bento-style)**
- Image: Top-right corner, 45% width, clipped or angled edge
- Content: Bottom-left, takes up remaining space
- Badge above headline, floating or offset
- Background: Solid accent color or gradient

**Option 4: Horizontal Scroll (Modern)**
- Hero content scrolls horizontally: Image ← → Headline ← → CTA
- Image: 70% viewport width, parallax effect
- Content enters from left with stagger animations
- Good for product showcases

### Animation Patterns

**On Page Load (PRIORITY):**
- Image: clip-path reveal inset(0 100% 0 0)→inset(0 0% 0 0) · 800ms cubic-bezier(0.34, 1.56, 0.64, 1)
- Badge: fade-in 300ms · delay 0ms
- Headline (h1): opacity 0→1 + scale 0.9→1 · 600ms ease-out · delay 200ms
- Subtext: opacity 0→1 + translateY(24px)→0 · 500ms ease-out · delay 400ms
- Primary CTA: fade-in 300ms · delay 600ms
- Secondary CTA: fade-in 300ms · delay 700ms

**Hover Interactions:**
- CTA buttons: scale 1.05 + shadow-lg on hover
- Image: subtle zoom 1.02 + color shift on hover (if content-forward)
- Badge: background shift to secondary color

### Image Sourcing

**LoremFlickr ONLY for hero images:**
- Tool: `lorem_flickr_util(query, width, height)`
- Recommended query: based on vibe + industry
  - Luxury e-commerce: "premium, elegant, product photography"
  - Tech startup: "modern, minimalist, abstract"
  - Fashion retail: "stylish, clothing, runway"
  - Food delivery: "fresh, food, culinary"
  - Fitness app: "athletic, workout, energy"
- Aspect ratio: 1200x800px (3:2)
- Cache result: image URL is static for session

### Typography in Hero

**Headline (h1):**
- Font size: clamp(2.5rem, 8vw, 4.5rem)
- Font weight: 700–800 (bold)
- Line height: 1.1–1.2
- Letter spacing: -0.02em (tight for impact)
- Color: --primary or --foreground (high contrast)
- Max width: 600px

**Subtext (p):**
- Font size: clamp(1rem, 2vw, 1.25rem)
- Font weight: 400–500
- Line height: 1.5–1.6
- Color: --muted-foreground (60–70% of max contrast)
- Max width: 500px

**CTA Text:**
- Font size: 1rem
- Font weight: 600
- Text transform: none (no ALL CAPS unless brand-specific)
- Padding: 12px 32px (Button component)

### Color Strategy per Vibe

**Luxury:** Dark background (oklch(0.15 0 0)) · white text · gold accent rule
**Modern:** Bright background (oklch(0.98 0 0)) · dark text · bold primary blue
**Minimal:** Off-white (oklch(0.96 0.01 0)) · muted tones · subtle accent
**Playful:** Vibrant background · complementary colors · energetic composition
**Corporate:** Professional (oklch(0.95 0 0)) · trust colors (blue/green) · clear hierarchy

### CTA Button Variants

**Primary CTA (Main action):**
- Variant: default
- Color: --primary
- Size: lg
- Text: Action verb (e.g., "Shop Now", "Explore", "Get Started")

**Secondary CTA (Alternative):**
- Variant: outline
- Color: --foreground with border
- Size: lg
- Text: Lowercase or secondary action (e.g., "Learn more", "Browse collection")

### Mobile Considerations

**On mobile (viewport < 768px):**
- Stack vertically: image ABOVE content
- Image: full-width, 60vh height, clipped bottom
- Content: centered, full-width padding
- Remove: column-boundary rules (only relevant for split layout)
- Typography: reduce h1 to clamp(1.75rem, 6vw, 2.5rem)
- CTA buttons: full-width within content padding

### One Unforgettable Thing

Every hero should have ONE distinctive feature that sticks:
- Rotating badge with animation
- Oversized headline with custom font
- Unexpected color combination
- Diagonal or organic shape cutoff
- Parallax image + text
- Hidden easter egg on hover
- Animated brand shape/icon

Choose ONE and make it memorable.
