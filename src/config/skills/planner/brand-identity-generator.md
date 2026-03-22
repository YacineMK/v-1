---
name: brand-identity-generator
description: >
  Use this skill whenever a brand identity needs to be generated or completed for an e-commerce
  project. Trigger for ANY of these: "generate brand", "create brand identity", "brand name missing",
  "no brand info", "generate brand name", "what should my brand be called", "create color palette",
  "define vibe", "brand for my store", "brand for my product", "choose colors for funnel",
  "brand identity for DZ store", or any time `brand_name`, `vibe`, `color_preference`, or
  `target_audience` are null or missing in a `project_spec`.
  Always use this skill before running the funnel-blueprint-generator if brand info is incomplete.
  Never skip this — a blueprint without brand identity produces generic, unconvincing content.
---
 
# Brand Identity Generator
 
This skill generates a **complete, unique, and market-adapted brand identity** when brand
information is missing or incomplete in a `project_spec`. It produces brand name, vibe,
full color palette, typography direction, tone of voice, and target audience — all aligned
to the Algerian market and the project's industry and funnel type.
 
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
- Single evocative word: "Velora", "Nura", "Zaydan", "Lumio"
- Arabic/Darija root + modern suffix: "Warda+", "DarNour", "SoukDZ"
- French-Arabic hybrid: "Belle DZ", "MaghrebStyle", "ChezNous"
- Acronym or abstract: "LUXO", "ORYN", "KAZA"
 
**By industry:**
- `beauty`: Soft, feminine, radiant — "Nura", "Velora", "Bloom DZ", "Zahia"
- `tech`: Sharp, confident, modern — "Nexio", "ByteDZ", "Voltex", "Taskr"
- `fashion`: Stylish, aspirational — "Rafina", "Maison DZ", "Couture+", "Azur"
- `fitness`: Energetic, strong — "Forte", "PulseX", "Athkar", "Iron DZ"
- `food`: Warm, appetizing, local — "DarSabor", "Zitoun", "MaïdaDZ", "BaytiFood"
- `education`: Trustworthy, empowering — "Nour Academy", "Fahm", "SkillDZ", "Rawda"
- `other`: Neutral, flexible — use abstract modern name
 
**DZ market naming rules:**
- Easy to pronounce in Darija AND French
- Max 2 syllables preferred for recall
- Avoid names that sound like existing popular DZ brands
- Domain-friendly: no special characters
- Tagline in Darija or French must be generatable from the name
 
**Select the name that is:** most memorable, easiest to say, most aligned with vibe.
 
---
 
## Step 3 — Vibe Definition
 
If `vibe` is null, select from `VibeEnum` based on industry + audience signals:
 
| Vibe | Best for | DZ Context |
|---|---|---|
| `modern` | Tech, education, multi-product stores | Urban 20–35, aspirational buyers |
| `minimal` | Premium fashion, niche beauty | Quality-conscious, Instagram audience |
| `luxury` | High-end beauty, exclusive fashion | Upper-middle class DZ, Alger/Oran |
| `playful` | Food, youth fashion, casual products | 16–28, TikTok-native audience |
| `corporate` | B2B services, professional education | Businesses, HR decision-makers |
 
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
- `tech`: blue, electric, dark navy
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
 
**DZ language note**: All fonts must support Arabic + Latin character sets simultaneously.
Recommended safe pairs: Cairo + Inter, Tajawal + Poppins, IBM Plex Arabic + IBM Plex Sans.
 
---
 
## Step 6 — Tone of Voice
 
Define the brand's communication style for the Planner's content generation:
 
```json
{
  "register": "formal | semi-formal | casual | friendly | aspirational",
  "language_mix": "Darija dominant | French dominant | bilingual equal",
  "personality_traits": ["trait1", "trait2", "trait3"],
  "avoid": ["generic phrases", "overpromising", "formal academic tone"]
}
```
 
**By vibe:**
- `modern`: Semi-formal, confident, direct — "On vous simplifie la vie"
- `minimal`: Calm, assured, less is more — "Qualité. Toujours."
- `luxury`: Elegant, exclusive, first-person plural — "Nous créons pour ceux qui exigent le meilleur"
- `playful`: Darija-forward, fun, emoji-friendly — "راك في المكان الصح 🔥"
- `corporate`: Clear, professional, results-oriented — "Des solutions qui performent"
 
---
 
## Step 7 — Target Audience Definition
 
If `target_audience` is null, generate a specific audience profile:
 
```json
{
  "age_range": "e.g. 20–35",
  "gender": "all | female | male",
  "location": "Algeria — Alger, Oran, Constantine, Annaba (urban focus)",
  "income": "lower-middle | middle | upper-middle",
  "digital_behavior": "Facebook daily | TikTok native | Instagram browser",
  "pain_points": ["pain1", "pain2"],
  "desires": ["desire1", "desire2"],
  "buying_trigger": "price | trust | social proof | FOMO | recommendation"
}
```
 
**By industry defaults:**
- `beauty`: Women 18–40, urban, Instagram + Facebook, buying trigger = before/after results
- `tech`: Men 20–40, urban + semi-urban, Facebook + YouTube, trigger = price + spec value
- `fashion`: Women + men 18–35, urban, Instagram + TikTok, trigger = style + exclusivity
- `fitness`: Men + women 20–35, gym-adjacent, TikTok + Instagram, trigger = results timeline
- `food`: All ages, family-oriented, Facebook dominant, trigger = taste + homemade trust
- `education`: Students + young professionals 18–30, Facebook + YouTube, trigger = job outcome
- `service` (B2C): Depends on service type — default to urban 25–45, Facebook + WhatsApp
 
---
 
## Step 8 — Brand Identity Output
 
Return the complete brand identity object:
 
```json
{
  "brand_name": "...",
  "tagline": "Short brand tagline in Darija or French — max 6 words",
  "vibe": "modern | minimal | luxury | playful | corporate",
  "color_palette": {
    "primary": "#hex",
    "secondary": "#hex",
    "accent": "#hex",
    "background": "#hex",
    "text": "#hex"
  },
  "typography_direction": {
    "heading": "Bold geometric sans-serif (Arabic + Latin support)",
    "body": "Clean regular sans",
    "recommended_pairs": ["Cairo + Inter", "Tajawal + Poppins"]
  },
  "tone_of_voice": {
    "register": "...",
    "language_mix": "...",
    "personality_traits": ["...", "...", "..."],
    "avoid": ["...", "..."]
  },
  "target_audience": {
    "age_range": "...",
    "gender": "...",
    "location": "Algeria — urban focus",
    "income": "...",
    "digital_behavior": "...",
    "pain_points": ["...", "..."],
    "desires": ["...", "..."],
    "buying_trigger": "..."
  },
  "brand_story_seed": "1–2 sentence origin/mission statement the Planner can use as brand story content"
}
```
 
---
 
## Quality Checklist Before Output
 
- [ ] Brand name is memorable, pronounceable in Darija + French, max 2 syllables preferred
- [ ] Color palette has 5 colors with correct hex values
- [ ] Vibe is one of the 5 valid `VibeEnum` values
- [ ] Tone of voice matches vibe and DZ audience
- [ ] Target audience is specific — not generic ("all Algerians")
- [ ] Typography direction supports Arabic + Latin
- [ ] `brand_story_seed` gives the Planner a real starting point
- [ ] No fields left null in output