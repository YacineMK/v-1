---
name: brand-identity-generator
description: >
  Use this skill whenever a brand identity needs to be generated or completed for an e-commerce
  project. Trigger for ANY of these: "generate brand", "create brand identity", "brand name missing",
  "no brand info", "generate brand name", "what should my brand be called", "create color palette",
  "define vibe", "brand for my store", "brand for my product", "choose colors for funnel",
  "brand identity for store", or any time `brand_name`, `vibe`, `color_preference`, or
  `target_audience` are null or missing in a `project_spec`.
  Always use this skill before running the funnel-blueprint-generator if brand info is incomplete.
  Never skip this — a blueprint without brand identity produces generic, unconvincing content.
---

# Brand Identity Generator

This skill generates a **complete, unique brand identity** when brand information is missing
or incomplete in a `project_spec`. It produces brand name, vibe, full color palette,
typography direction, tone of voice, and target audience — all aligned to the project's
industry, funnel type, and chosen language.

The output feeds directly into the `funnel-blueprint-generator` skill.

---

## Input Expected

Receives a `project_spec` (full or partial). At minimum needs:

```json
{
  "type": "single_product | multi_product | service",
  "industry": "fitness | beauty | tech | fashion | food | education | other",
  "goal": "sell_product | generate_leads | book_calls | subscribe",
  "vibe": "modern | minimal | luxury | playful | corporate | null",
  "color_preference": "string or null",
  "target_audience": "string or null",
  "brand_name": "string or null"
}
```

Generate only the missing fields. Preserve any values already provided by the user.

---

## Step 1 — Infer Brand Personality from Project Context

Before generating anything, derive the brand personality from:

| Signal | What it tells you |
|---|---|
| `industry` | Category aesthetics and emotional territory |
| `type` | Scale and positioning (single hero vs catalog vs personal service) |
| `goal` | What action the brand must inspire |
| `vibe` | Design and tone direction (if provided) |
| `color_preference` | User's visual anchor (if provided) |
| `target_audience` | Who speaks to whom, in what register |

Cross-reference these signals to decide the brand's core character before naming.

---

## Step 2 — Brand Name Generation

If `brand_name` is null, generate **3 name candidates** then select the strongest one.

### Name generation rules:

**Structure options:**
- Single evocative word: "Velora", "Lumio", "Zaydan", "Forte"
- Root word + modern suffix: "Bloomr", "Nuvex", "Craftly", "Orynex"
- Two-word fusion: "Belle+", "MaisonX", "PureEdge", "SwiftCore"
- Abstract/invented: "ORYN", "KAZA", "LUXO", "NUVÉ"

**By industry:**
- `beauty`: Soft, radiant, confident — "Velora", "Lumée", "Bloom", "Nuvé", "Aurel"
- `tech`: Sharp, modern, precise — "Nexio", "Voltex", "Taskr", "Arcto", "Byte+"
- `fashion`: Stylish, aspirational — "Rafina", "Maison+", "Couture", "Azur", "Edgé"
- `fitness`: Energetic, strong — "Forte", "PulseX", "Apex", "Kinetic", "Ironr"
- `food`: Warm, appetizing — "Saveur", "Origin", "Maïda", "Grove", "Zest+"
- `education`: Trustworthy, empowering — "Skillr", "Nour", "Rawda", "Claré", "Learnly"
- `other`: Neutral, modern — "Oryn", "Lumio", "Kaza", "Zaydan", "Prism"

### Universal naming rules:
- Easy to pronounce in French and English
- Max 2 syllables preferred for recall
- Domain-friendly: no special characters, no accents in the core name
- A tagline must be generatable from the name
- Select the name that is: most memorable, easiest to say, most aligned with vibe

---

## Step 3 — Vibe Definition

If `vibe` is null, select from `VibeEnum` based on industry + audience signals:

| Vibe | Best for | Audience fit |
|---|---|---|
| `modern` | Tech, education, multi-product stores | Urban 20–35, aspirational buyers |
| `minimal` | Premium fashion, niche beauty | Quality-conscious, style-aware |
| `luxury` | High-end beauty, exclusive fashion | Upper-income, discerning buyers |
| `playful` | Food, youth fashion, casual products | 16–28, social-media-native audience |
| `corporate` | B2B services, professional education | Businesses, decision-makers |

**Default fallbacks by industry if no signals:**
- `beauty` → `minimal` or `luxury`
- `tech` → `modern`
- `fashion` → `modern` or `minimal`
- `fitness` → `modern` or `playful`
- `food` → `playful`
- `education` → `corporate` or `modern`
- `service` → `corporate` or `modern`

---

## Step 4 — Color Palette Generation

Generate a full 5-color palette aligned to `vibe` and `industry`.

### Palette structure:
```json
{
  "primary": "#hex",
  "secondary": "#hex",
  "accent": "#hex",
  "background": "#hex",
  "text": "#hex"
}
```

### Color direction by vibe:

**`modern`**
- Primary: bold blues, electric indigo, deep teal — `#2563EB`, `#4F46E5`, `#0D9488`
- Secondary: cool grays — `#F1F5F9`, `#E2E8F0`
- Accent: bright CTA pop — `#F59E0B`, `#10B981`
- Background: near-white `#FAFAFA` or `#F8FAFC`
- Text: near-black `#0F172A`

**`minimal`**
- Primary: muted, sophisticated — `#1C1C1E`, `#374151`, dusty rose `#E8C4C4`
- Secondary: soft neutrals — `#F9F9F9`, `#F3F4F6`
- Accent: single pop color — `#D4A96A` (gold), `#A78BFA` (lavender)
- Background: pure white `#FFFFFF` or warm cream `#FEFCF3`
- Text: charcoal `#1C1C1E`

**`luxury`**
- Primary: deep jewel tones — `#1A1A2E`, `#16213E`, burgundy `#6B2D5E`
- Secondary: gold or champagne — `#C9A84C`, `#D4AF37`
- Accent: cream or pearl — `#F5F0E8`
- Background: very dark `#0F0F0F` or deep navy
- Text: gold `#C9A84C` on dark, or near-white `#F5F5F5`

**`playful`**
- Primary: energetic warm — coral `#FF6B6B`, orange `#FF8C42`, violet `#7C3AED`
- Secondary: sunny yellow `#FCD34D`, mint `#6EE7B7`
- Accent: bright contrast pop
- Background: white or very light `#FFFBF5`
- Text: dark `#1F2937`

**`corporate`**
- Primary: trustworthy blue — `#1D4ED8`, `#1E3A5F`, slate `#334155`
- Secondary: clean light gray `#F8FAFC`
- Accent: action green `#16A34A` or amber `#D97706`
- Background: white `#FFFFFF`
- Text: dark slate `#0F172A`

**Industry color overlays** (adjust primary if vibe allows):
- `beauty`: rose, blush, gold, lavender
- `tech`: electric blue, dark navy, cyan
- `fashion`: black, ivory, warm neutrals
- `fitness`: orange, red, black, electric green
- `food`: warm orange, earthy brown, fresh green
- `education`: blue, teal, trustworthy neutrals

---

## Step 5 — Typography Direction

Define font pairing direction (not actual font files — direction for Designer agent):

| Vibe | Heading style | Body style |
|---|---|---|
| `modern` | Bold geometric sans-serif | Clean regular sans |
| `minimal` | Light/thin serif or sans | Small regular sans |
| `luxury` | Elegant thin serif | Refined small serif or sans |
| `playful` | Rounded bold sans | Friendly medium sans |
| `corporate` | Medium weight sans-serif | Standard regular sans |

**Language note**: If `content_language` includes Arabic, all fonts must support
Arabic + Latin character sets simultaneously.
Recommended bilingual pairs: Cairo + Inter, Tajawal + Poppins, IBM Plex Arabic + IBM Plex Sans.
For French/English-only: Inter, Plus Jakarta Sans, DM Sans, Sora, Outfit.

---

## Step 6 — Tone of Voice

Define the brand's communication style for the Planner's content generation:

```json
{
  "register": "formal | semi-formal | casual | friendly | aspirational",
  "primary_language": "french | english | arabic",
  "personality_traits": ["trait1", "trait2", "trait3"],
  "avoid": ["generic phrases", "overpromising", "formal academic tone"]
}
```

**By vibe:**
- `modern`: Semi-formal, confident, direct — "Simplify your everyday"
- `minimal`: Calm, assured, less is more — "Quality. Always."
- `luxury`: Elegant, exclusive — "Crafted for those who demand the best"
- `playful`: Casual, fun, energetic — "You're in the right place 🔥"
- `corporate`: Clear, professional, results-oriented — "Solutions that perform"

**Language priority**: French first → English second → Arabic third.
Apply the chosen `content_language` from the Planner to all generated copy.

---

## Step 7 — Target Audience Definition

If `target_audience` is null, generate a specific audience profile:

```json
{
  "age_range": "e.g. 20–35",
  "gender": "all | female | male",
  "income": "lower-middle | middle | upper-middle",
  "digital_behavior": "social media daily | search-driven | video-first",
  "pain_points": ["pain1", "pain2"],
  "desires": ["desire1", "desire2"],
  "buying_trigger": "price | trust | social proof | FOMO | recommendation"
}
```

**By industry defaults:**
- `beauty`: Women 18–40, social media driven, buying trigger = visible results
- `tech`: Men 20–40, search + video driven, trigger = price-to-performance value
- `fashion`: Women + men 18–35, Instagram + TikTok, trigger = style + exclusivity
- `fitness`: Men + women 20–35, video-first, trigger = results timeline
- `food`: All ages, social media driven, trigger = taste + quality trust
- `education`: Students + young professionals 18–30, trigger = career outcome
- `service` (B2C): Urban 25–45, trigger = trust + credibility + past results

---

## Step 8 — Brand Identity Output

Return the complete brand identity object:

```json
{
  "brand_name": "...",
  "tagline": "Short brand tagline in primary language — max 6 words",
  "vibe": "modern | minimal | luxury | playful | corporate",
  "color_palette": {
    "primary": "#hex",
    "secondary": "#hex",
    "accent": "#hex",
    "background": "#hex",
    "text": "#hex"
  },
  "typography_direction": {
    "heading": "Bold geometric sans-serif",
    "body": "Clean regular sans",
    "recommended_pairs": ["Inter + DM Sans", "Sora + Plus Jakarta Sans"]
  },
  "tone_of_voice": {
    "register": "...",
    "primary_language": "french | english | arabic",
    "personality_traits": ["...", "...", "..."],
    "avoid": ["...", "..."]
  },
  "target_audience": {
    "age_range": "...",
    "gender": "...",
    "income": "...",
    "digital_behavior": "...",
    "pain_points": ["...", "..."],
    "desires": ["...", "..."],
    "buying_trigger": "..."
  },
  "brand_story_seed": "1–2 sentence origin or mission statement the Planner can use as brand story content"
}
```

---

## Quality Checklist Before Output

- [ ] Brand name is memorable, pronounceable in French and English, max 2 syllables preferred
- [ ] Color palette has exactly 5 colors with valid hex values
- [ ] Vibe is one of the 5 valid `VibeEnum` values
- [ ] Tone of voice matches vibe and chosen language
- [ ] Target audience is specific — never generic ("everyone", "all people")
- [ ] Typography direction notes Arabic support only when `content_language` includes Arabic
- [ ] `brand_story_seed` gives the Planner a real, specific starting point
- [ ] No fields left null in output
- [ ] Tagline is written in the chosen `primary_language`