# Hero Section Enhancement Guide

## Overview

Enhanced the Frontend React Agent skill with a premium hero section component that includes:
- **LoremFlickr Integration** for dynamic image generation
- **Framer Motion animations** for smooth, professional entrance effects
- **Responsive design** that works on mobile, tablet, and desktop
- **Reusable component** with customizable props
- **Accessibility features** including proper ARIA labels

---

## 📦 Files Added/Modified

### 1. **src/utils/loremFlickr.ts** — Image URL Generator
Utility function to generate LoremFlickr URLs with flexible parameters.

```typescript
// Generate a hero image URL
generateFlickrUrl({
  width: 1920,
  height: 1080,
  keywords: ["technology", "innovation", "design"]
})
// → https://loremflickr.com/1920/1080/technology,innovation,design
```

**Presets included:**
- `FlickrPresets.heroDefault()` — 1920×1080 hero image
- `FlickrPresets.productDefault()` — 600×600 square product image
- `FlickrPresets.blogCover()` — 1200×675 blog article cover
- `FlickrPresets.avatar()` — 200×200 profile avatar
- `FlickrPresets.socialPost()` — 1080×1080 social media post
- `FlickrPresets.bgHero()` — 2560×1440 ultra-wide background

### 2. **src/components/sections/HeroSection.tsx** — Main Component
Premium hero section with:
- Animated badge with pulse effect
- Staggered text entrance animations
- Animated accent underline
- Primary and secondary CTA buttons
- Optional stats display
- Hero image with multiple animation layers
- Floating badge overlay on image
- Animated border and glow effects
- Scroll indicator at bottom

---

## 🎨 Animation Features

### Entrance Animations
- **Badge**: Scale and fade in with slight delay
- **Heading**: Text fade-up with blur effect + accent line animation
- **Subtitle**: Smooth fade-up animation
- **Buttons**: Staggered entrance with fade-up
- **Image**: Scale-down and blur-out fade-in effect

### Interactive Elements
- **Buttons**: Hover scale, tap scale-down, shadow effects
- **Border**: Animated primary color pulse
- **Floating badge**: Vertical bounce animation (3s loop)
- **Background glow**: Opacity breathing effect (4s loop)
- **Scroll indicator**: Vertical bounce (2s loop)

---

## 💡 Usage

### Basic Usage
```tsx
import { HeroSection } from "@/components/sections/HeroSection";

export function HomePage() {
  return (
    <HeroSection
      title="Build Amazing Things"
      subtitle="Create stunning digital experiences with our modern toolkit."
      ctaText="Get Started"
      imageKeywords={["startup", "technology", "innovation"]}
      onCTAClick={() => navigate("/products")}
    />
  );
}
```

### Full Configuration
```tsx
<HeroSection
  badge="Featured Release"
  title="Next Generation Design"
  subtitle="Experience the future of web design with cutting-edge animations and responsive layouts."
  ctaText="Explore Now"
  ctaSecondary="Watch Demo"
  imageKeywords={["design", "technology", "innovation", "startup"]}
  stats={[
    { label: "Happy Clients", value: "10K+" },
    { label: "Projects Done", value: "500+" },
    { label: "Years of Experience", value: "15+" },
  ]}
  onCTAClick={() => handlePrimaryClick()}
  onSecondaryClick={() => setShowDemoModal(true)}
/>
```

---

## 🎯 LoremFlickr URL Format

### Basic Structure
```
https://loremflickr.com/[width]/[height]/[keyword1],[keyword2],[keyword3]
```

### Parameters
- **Width**: Image width in pixels (e.g., 1920)
- **Height**: Image height in pixels (e.g., 1080)
- **Keywords**: Comma-separated search terms (no spaces, lowercase)

### Examples

**Technology hero image:**
```
https://loremflickr.com/1920/1080/technology,innovation,design
```

**Product showcase:**
```
https://loremflickr.com/600/600/product,showcase,professional
```

**Travel blog cover:**
```
https://loremflickr.com/1200/675/travel,beach,vacation
```

**Art portfolio background:**
```
https://loremflickr.com/2560/1440/art,gallery,creative
```

---

## 🎓 How the Hero Component Works

### Data Flow
1. **Props receive configuration** (title, keywords, callbacks)
2. **useEffect generates LoremFlickr URL** on mount
3. **Framer Motion applies animations** on component render
4. **User interactions trigger callbacks** (CTA clicks)

### Animation Sequence
```
Component Mount (0ms)
├─ Stagger container starts (staggerFast: 5ms between children)
├─ Badge: heroBadge variant (scale + fade)
├─ Heading: heroText variant (fade-up + blur)
├─ Subtitle: fadeUp variant (smooth rise)
├─ Buttons: fadeUp variant (staggered)
├─ Stats: fadeUp variant (staggered)
└─ Image: Custom (scale-down + blur-out fade-in)

After Mount (300ms+)
├─ Border: Color pulse animation (infinite 3s)
├─ Floating badge: Y-axis bounce (infinite 3s)
├─ Glow effect: Opacity breathing (infinite 4s)
└─ Scroll indicator: Y-axis bounce (infinite 2s)
```

---

## 🔧 Customization Tips

### Change Animation Speed
Edit transition durations in the component:
```tsx
// Image entrance duration
transition={{ duration: 0.6, ease: "easeOut" }}  // Change 0.6 to desired speed
```

### Customize Color Scheme
Uses CSS variables from Tailwind v4:
```tsx
bg-primary           // Primary color
text-primary-foreground   // Text on primary
border-border        // Border color
bg-muted            // Muted background
```

### Add More Keywords Dynamically
```tsx
const [keywords, setKeywords] = useState(["technology", "design"]);

<HeroSection
  imageKeywords={keywords}
  // Update keywords programmatically:
  onCTAClick={() => setKeywords(["startup", "innovation", "tech"])}
/>
```

### Disable Stats
```tsx
<HeroSection
  title="..."
  stats={[]}  // Empty array hides stats section
/>
```

### Disable Secondary Button
```tsx
<HeroSection
  title="..."
  ctaSecondary={undefined}  // Hides secondary button
/>
```

---

## ✅ Quality Checklist

- ✅ All images via `generateFlickrUrl()` — no hardcoded URLs
- ✅ All animations from `motionVariants.ts` or inline Framer Motion
- ✅ Responsive design: mobile-first (base → sm → md → lg)
- ✅ Accessibility: `aria-label` on buttons, semantic HTML
- ✅ i18n ready: Uses `useTranslation()` for labels
- ✅ Dark mode support: Uses CSS variables
- ✅ No hardcoded colors: All via Tailwind CSS tokens
- ✅ Loading optimized: `loading="lazy"` on image
- ✅ Respects `prefers-reduced-motion`

---

## 🚀 Integration Checklist

When adding hero section to a page:

1. **Create the component file:**
   ```bash
   cp src/tmp/HeroSection.component src/components/sections/HeroSection.tsx
   ```

2. **Create the utility file:**
   ```bash
   cp src/tmp/loremFlickr.template src/utils/loremFlickr.ts
   ```

3. **Import and use in page:**
   ```tsx
   import { HeroSection } from "@/components/sections/HeroSection";
   
   export function HomePage() {
     return <HeroSection title="..." />;
   }
   ```

4. **Update translations** (if using i18n):
   ```json
   {
     "common.scrollExplore": "Scroll to explore"
   }
   ```

5. **Test responsive design:**
   - Mobile (320px)
   - Tablet (768px)
   - Desktop (1920px)

---

## 📝 Key Design Decisions

### Why LoremFlickr?
- ✅ No API key required
- ✅ Real, varied images based on keywords
- ✅ Supports multiple image sizes
- ✅ CDN-backed, fast delivery
- ✅ Perfect for demos and prototypes

### Why Framer Motion?
- ✅ Already in the stack
- ✅ Smooth, performant animations
- ✅ Variants system for reusability
- ✅ Respects accessibility preferences

### Why Component Props?
- ✅ Highly reusable across pages
- ✅ Customizable without code changes
- ✅ Easy to integrate with forms/data
- ✅ Callback functions for CTA interactions

---

## 🎬 Example Page Structure

```tsx
import { Navbar } from "@/components/layout/Navbar";
import { HeroSection } from "@/components/sections/HeroSection";
import { FeaturesSection } from "@/components/sections/FeaturesSection";
import { Footer } from "@/components/layout/Footer";

export function HomePage() {
  return (
    <>
      <Navbar />
      <HeroSection
        title="Your Next Big Idea"
        subtitle="Build it with our platform"
        ctaText="Start Building"
        imageKeywords={["startup", "innovation", "technology"]}
        onCTAClick={() => navigate("/create")}
      />
      <FeaturesSection />
      <Footer />
    </>
  );
}
```

---

## 📚 Related Skills

- **SKILL 3**: Animations with Framer Motion v12
- **SKILL 1**: HTTP Layer & Service Layer
- **SKILL 4**: Responsive Layout
- **SKILL 7**: UI Quality (colors, spacing, typography)

---

## 🔗 Reference Links

- LoremFlickr: https://loremflickr.com/
- Framer Motion Docs: https://www.framer.com/motion/
- React 19 Docs: https://react.dev/
- Tailwind CSS v4: https://tailwindcss.com/
