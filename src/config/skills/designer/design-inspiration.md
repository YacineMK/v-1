---
name: design-inspiration
description: >
  Search global design platforms (Dribbble, Behance, Awwwards, Land-book, Godly, Mobbin,
  Collectui) for visual inspiration BEFORE making any design decisions. Trigger this skill
  at the very start of every designer agent run — before color, typography, or layout choices.
  Use for ANY of these: "get inspiration", "search design references", "find design trends",
  "look at similar funnels", "what are global designers doing for X", or automatically whenever
  a new funnel blueprint arrives. This skill does NOT scrape — it uses web_search with site:
  filters to query design platforms as a search engine. The output is a structured
  InspirationReport that seeds all downstream design decisions with global creative signals.
---
 
# Design Inspiration Skill
 
Searches global design platforms to extract creative signals — layout patterns,
color palettes, typography trends, motion styles — from real, high-quality work.
 
This skill runs **before any design decision is made**. Its output becomes the
creative seed for the entire design system.
 
---
 
## Core Philosophy
 
The inspiration layer answers: **"What are the best designers in the world doing
for this exact type of product right now?"**
 
It is NOT about copying. It is about:
- Identifying the **visual language** of the product category globally
- Spotting **unexpected creative directions** that could differentiate the brand
- Understanding **what level of design quality** exists in this space
- Extracting **specific patterns** (layout, color, motion, typography) to reference
 
**DZ market note**: The inspiration is always from GLOBAL sources.
The DZ adaptation (language, trust signals, payment UI) is applied later in other skills.
Inspiration = global creative quality. Implementation = DZ-adapted.
 
---
 
## Step 1 — Build Search Queries
 
From the `project_spec`, construct targeted search queries for each platform.
Build queries from: `industry` + `funnel_type` + `vibe` + optional `brand_name`.
 
### Query construction formula:
```
[industry] + [funnel_type synonym] + [vibe] + [platform context]
```
 
### Funnel type synonyms:
- `single_product` → "product landing page", "hero product page", "single product store"
- `multi_product` → "ecommerce store", "product catalog", "online shop"
- `service` → "service landing page", "agency website", "consultant portfolio"
 
### Industry visual keywords:
- `beauty` → "skincare", "cosmetics", "beauty brand", "serum product"
- `tech` → "tech product", "gadget", "electronics", "SaaS tool"
- `fashion` → "fashion brand", "clothing store", "apparel"
- `fitness` → "fitness app", "supplement brand", "workout"
- `food` → "food brand", "restaurant", "delivery app", "packaged food"
- `education` → "online course", "e-learning", "education platform"
 
### Generate 6 queries — 2 per platform group:
 
**Group A — UI/product shots** (Dribbble + Behance):
```
Query 1: site:dribbble.com [industry] [funnel_synonym] [vibe]
Query 2: site:behance.net [industry] ecommerce [vibe] landing page
```
 
**Group B — Live website galleries** (Awwwards + Land-book + Godly):
```
Query 3: site:land-book.com [industry] [vibe]
Query 4: site:godly.website [funnel_synonym] [vibe]
Query 5: site:awwwards.com [industry] website [vibe]
```
 
**Group C — App/mobile UI** (Mobbin + Collectui):
```
Query 6: site:mobbin.com [industry] checkout OR site:collectui.com [industry] [funnel_synonym]
```
 
### Example for `beauty` / `single_product` / `luxury`:
```
Query 1: site:dribbble.com skincare luxury product landing page
Query 2: site:behance.net cosmetics ecommerce luxury landing page
Query 3: site:land-book.com beauty luxury
Query 4: site:godly.website product luxury minimal
Query 5: site:awwwards.com beauty skincare website luxury
Query 6: site:mobbin.com beauty checkout
```
 
---
 
## Step 2 — Execute Searches
 
Use `web_search` tool for each query. Execute all 6 queries.
 
For each result, extract:
- **Title** — what designers name their work (reveals design language)
- **URL** — identifies the platform and project
- **Description snippet** — often contains color mentions, style tags, technique descriptions
 
Do NOT attempt to fetch or download images.
Read the text signals ONLY — titles, descriptions, tags are sufficient.
 
---
 
## Step 3 — Signal Extraction
 
From the 6 search result sets, extract design signals in these categories:
 
### 3A — Color Signals
Look for color mentions in titles/descriptions:
- "dark mode", "midnight", "deep navy" → dark-first design trending
- "gradient", "aurora", "mesh gradient" → gradient trend active
- "monochromatic", "tonal" → single-hue palette trending
- "gold accent", "champagne" → luxury accent direction
- Specific hex mentions or color names
 
### 3B — Layout Signals
Look for layout/structure mentions:
- "bento grid", "bento layout" → bento trending for this category
- "full bleed", "edge to edge" → immersive layout trending
- "floating card", "glassmorphism" → elevated card style trending
- "split screen", "asymmetric" → editorial layout trending
- "sticky", "scroll-driven", "parallax" → scroll interaction level
 
### 3C — Typography Signals
Look for type mentions:
- "editorial", "serif headline" → serif typography trending
- "display", "oversized text" → large type trend
- "variable font", "kinetic type" → motion type trending
- "uppercase", "tracking" → label-heavy style
 
### 3D — Motion Signals
Look for animation/interaction mentions:
- "micro-interaction", "hover effect" → rich interaction level
- "scroll animation", "reveal" → scroll-triggered motion
- "3D", "WebGL", "GSAP" → advanced motion (note: not for DZ implementation)
- "smooth transition", "page transition" → transition style
 
### 3E — Emotional/Aesthetic Signals
Look for feeling words:
- "clean", "minimal", "whitespace" → restraint is valued
- "bold", "impactful", "striking" → visual aggression valued
- "soft", "feminine", "gentle" → softness valued
- "premium", "luxury", "high-end" → elevation valued
- "playful", "fun", "energetic" → energy valued
 
### 3F — Unexpected/Differentiating Signals
Flag anything that appears in results but feels DIFFERENT from the expected:
- A tech product using serif fonts
- A beauty brand using dark mode
- A food brand using brutalist design
- Any pattern that breaks category norms
 
These are the most creatively valuable signals — they represent differentiation opportunities.
 
---
 
## Step 4 — Platform Source Quality Weighting
 
Not all signals are equal. Weight them:
 
| Source | Weight | Why |
|---|---|---|
| `awwwards.com` | 🔴 Highest | Jury-selected, global elite quality |
| `land-book.com` | 🔴 High | Curated, real live sites |
| `godly.website` | 🔴 High | Curated animated sites, motion-forward |
| `behance.net` | 🟡 Medium | Professional but includes student work |
| `dribbble.com` | 🟡 Medium | High visual quality, sometimes impractical |
| `mobbin.com` | 🟡 Medium | Real app UI, highly practical |
| `collectui.com` | 🟢 Lower | Good breadth, lower curation bar |
 
When signals conflict → trust higher-weight sources.
 
---
 
## Step 5 — Inspiration Synthesis
 
After extracting signals from all 6 searches, synthesize into ONE creative direction.
 
Ask: **"What creative direction emerges from what the global design community is doing
for this product type? And what unexpected direction could differentiate this brand?"**
 
Produce TWO directions:
 
### Direction A — "Trending" (safe, high-quality, on-trend)
What the best designers globally are doing for this category right now.
 
### Direction B — "Unexpected" (differentiated, memorable)
A creative direction inspired by the unexpected signals — the pattern that breaks
category norms and could make this brand stand out.
 
The designer agent CHOOSES between these based on brand vibe:
- `luxury` → often benefits from "Unexpected" (differentiation = premium positioning)
- `playful` → often benefits from "Trending" (trends are energizing for playful brands)
- `corporate` → almost always "Trending" (safety = trust for corporate)
- `modern` → hybrid of both
- `minimal` → "Unexpected" if signals show category over-saturation
 
---
 
## Step 6 — InspirationReport Output
 
Return structured output that feeds ALL downstream design skills:
 
```json
{
  "inspiration_report": {
    "search_queries_used": [
      "site:dribbble.com skincare luxury product landing page",
      "..."
    ],
    "signal_count": 24,
    "top_sources": [
      {
        "url": "https://awwwards.com/...",
        "title": "Maison Nura — Luxury Skincare Website",
        "platform": "awwwards",
        "weight": "highest",
        "signals_extracted": ["dark mode", "thin serif headlines", "full-bleed imagery", "slow reveal animations"]
      }
    ],
    "extracted_signals": {
      "color": {
        "dominant_trend": "Dark-first with champagne gold accent",
        "specific_colors": ["deep plum", "ivory", "gold #C9A84C", "near-black"],
        "unexpected": "Several luxury beauty sites using pure white + electric coral — breaks dark luxury norm"
      },
      "layout": {
        "dominant_trend": "Full-bleed hero with centered type, asymmetric feature sections",
        "specific_patterns": ["60/40 split hero", "bento product grid", "sticky product detail"],
        "unexpected": "Horizontal scroll product catalog appearing in 3 high-quality results"
      },
      "typography": {
        "dominant_trend": "Thin serif display (Cormorant, Didot weight) + minimal sans body",
        "specific_mentions": ["variable weight heading", "oversized single word hero"],
        "unexpected": "One SOTD winner using condensed grotesque (not serif) for luxury beauty"
      },
      "motion": {
        "dominant_trend": "Slow opacity + translateY reveals, 800–1200ms",
        "specific_patterns": ["image parallax on scroll", "letter spacing expansion on hover"],
        "unexpected": "Liquid morphing hover effects appearing on product images"
      },
      "emotional_tone": {
        "dominant": "restrained, aspirational, quiet confidence",
        "unexpected": "emerging 'maximalist luxury' — more is more, heavy texture, gold everywhere"
      }
    },
    "creative_directions": {
      "trending": {
        "name": "Quiet Luxury",
        "description": "Deep near-black canvas, thin serif headlines in ivory, single gold accent, slow cinematic motion, full-bleed product photography, maximum whitespace",
        "vibe_match": "luxury",
        "color_seed": "deep plum-black background, ivory text, champagne gold accent",
        "typography_seed": "Cormorant Garamond light 300, Jost regular body",
        "motion_seed": "800–1200ms decelerate, letter-spacing expansion hover"
      },
      "unexpected": {
        "name": "Electric Restraint",
        "description": "Pure white canvas, ultra-compressed grotesque headline, single electric coral CTA that bleeds off-edge, almost no motion — the product image IS the animation",
        "vibe_match": "minimal",
        "color_seed": "white background, near-black text, electric coral #FF4D4D single accent",
        "typography_seed": "Bebas Neue or Archivo Black for headline, Inter light for body",
        "motion_seed": "Image morphs on hover (clip-path), everything else static"
      }
    },
    "chosen_direction": "trending",
    "choice_rationale": "Vibe is luxury + target audience is premium DZ women 25–45 — Quiet Luxury matches brand positioning and audience expectations",
    "design_seeds": {
      "color_hint": "deep plum-black + champagne gold + ivory — feed to color-system skill",
      "typography_hint": "thin serif display + minimal sans body — feed to typography-scale skill",
      "motion_hint": "cinematic slow reveals + letter-spacing hover — feed to animation-guidelines skill",
      "layout_hint": "full-bleed asymmetric + centered product hero — feed to design-principles skill",
      "unexpected_to_keep": "Consider horizontal scroll for product catalog section — differentiates from standard grid"
    }
  }
}
```
 
---
 
## Step 7 — How Downstream Skills Use This
 
After this skill runs, pass `design_seeds` to each subsequent skill:
 
| Downstream skill | Uses from InspirationReport |
|---|---|
| `color-system` | `color_hint` → anchor hue direction |
| `typography-scale` | `typography_hint` → font family direction |
| `animation-guidelines` | `motion_hint` → global theme + specific effects |
| `design-principles` | `layout_hint` → grid type + whitespace strategy |
| `dark-mode-design` | `dominant_trend` color + surface direction |
| `component-distribution` | `layout_hint` + `unexpected_to_keep` patterns |
 
**Rule**: If `design_seeds` contradict the `vibe` from brand_info → **vibe wins**.
Inspiration informs, it never overrides validated brand decisions.
 
---
 
## Fallback: When Searches Return No Useful Results
 
If a query returns 0 relevant design results:
1. Broaden query: remove `vibe` modifier, keep only `industry + funnel_type`
2. Try alternative platforms: add `site:onepagelove.com` or `site:siteinspire.com`
3. If still empty: use Claude's training knowledge of design trends for this category
   Mark as: `"source": "training_knowledge"` in the InspirationReport
 
Never output an empty InspirationReport — always produce a creative direction even from fallback.
 