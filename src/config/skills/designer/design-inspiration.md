---
name: design-inspiration
description: >
  Search global design platforms (Dribbble, Behance, Awwwards, Land-book, Godly, Mobbin,
  Collectui) for visual inspiration before making design decisions. Output: structured InspirationReport.
---

# Design Inspiration Skill

Extract design signals — layouts, colors, typography, motion — from high-quality work.  
Runs before any design decision to guide creative direction.

---

## Core Idea

**Goal:** "What are top designers globally doing for this product type?"  
Focus on patterns, quality, and inspiration, not copying.

---

## Steps

1. **Build Queries**  
   Combine `industry + funnel_type + vibe + optional brand_name`.  
   Examples:  
   - single_product → "product landing page"  
   - multi_product → "ecommerce store"  
   - beauty → "skincare"  
   Query example: `site:dribbble.com skincare luxury product landing page`

2. **Search & Collect**  
   Use DuckDuckGo for all queries. Extract: `title`, `href`, `body`.  
   Detect platform from URL:  
   - dribbble.com → Dribbble (Medium)  
   - behance.net → Behance (Medium)  
   - awwwards.com → Awwwards (Highest)  
   - land-book.com → Land-book (High)  
   - godly.website → Godly (High)  
   - mobbin.com → Mobbin (Medium)  
   - collectui.com → Collectui (Lower)

3. **Optional Deep Extraction**  
   For top results, use smartscraper to extract:  
   - headlines, images, colors, layout patterns, typography, motion  

4. **Signal Extraction**  
   Classify signals from search + scraper:  
   - Color, Layout, Typography, Motion, Emotional/Aesthetic, Unexpected patterns  

5. **Weight Signals by Source**  
   Trust high-weight sources first (Awwwards, Land-book, Godly)  

6. **Synthesize Directions**  
   - Trending: safe, high-quality, on-trend  
   - Unexpected: creative, memorable  
   Choose based on brand vibe.

---

## InspirationReport Structure

```json
{
  "inspiration_report": {
    "search_queries_used": ["site:dribbble.com skincare luxury product landing page"],
    "top_sources": [
      {
        "url": "<href>",
        "title": "<title>",
        "platform": "<platform>",
        "weight": "highest|high|medium|lower",
        "signals_extracted": ["dark mode", "bento layout", "serif typography"],
        "smartscraper_data": {
          "images": ["https://..."],
          "color_palettes": ["#1E1E2E, #89B4FA"],
          "typography": ["Playfair Display"],
          "layout_patterns": ["bento grid"],
          "motion": ["scroll-triggered fade"]
        }
      }
    ],
    "extracted_signals": {
      "color": "dark mode + gold accents",
      "layout": "bento grid",
      "typography": "serif headings",
      "motion": "scroll-triggered reveals",
      "emotional_tone": "premium minimal"
    },
    "creative_directions": {
      "trending": {"summary": "Dark mode + bento grid + serif headings + subtle scroll animations"},
      "unexpected": {"summary": "Monochrome + asymmetric layout + kinetic typography + 3D renders"}
    },
    "chosen_direction": "trending"
  }
}