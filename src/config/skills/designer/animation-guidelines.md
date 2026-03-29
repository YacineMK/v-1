---
name: animation-guidelines
description: >
  Define animation tokens, scroll reveals, hover states, and motion rules per vibe.
  Always trigger on every designer run. Covers scroll animations, navbar smooth scroll,
  hero clip-path reveal, cart sheet slide-in, and all micro-interactions.
---

# Animation Guidelines

## Motion Philosophy by Vibe

| Vibe | Feel | Rule |
|---|---|---|
| modern | Confident, purposeful | Motion serves function |
| minimal | Almost imperceptible | If you notice it, too much |
| luxury | Slow, cinematic | Slower = more expensive |
| playful | Bouncy, reactive | Motion IS the personality |
| corporate | Calm, reliable | Motion = competence |

## Duration Tokens

```
fast:       100ms   — button press, checkbox
normal:     200ms   — hover, focus, color transition
moderate:   300ms   — dropdown, tooltip open
slow:       400ms   — modal, section reveal
deliberate: 600ms   — hero content entrance
cinematic:  800–1200ms — luxury hero, image reveals
```

By vibe: minimal max 300ms · luxury min 400ms · playful 200–300ms · modern 200–400ms · corporate 100–300ms

## Easing Tokens

```
ease-out:    cubic-bezier(0, 0, 0.2, 1)         — default for enters
ease-in:     cubic-bezier(0.4, 0, 1, 1)         — exits
ease-in-out: cubic-bezier(0.4, 0, 0.2, 1)       — position changes
spring:      cubic-bezier(0.34, 1.56, 0.64, 1)  — playful bouncy
decelerate:  cubic-bezier(0.16, 1, 0.3, 1)      — luxury settling
```

By vibe: luxury → decelerate only · playful → spring enters · minimal → ease-out only · corporate → ease-in-out only

## Scroll Reveal System (ALL sections — mandatory)

Implementation: Intersection Observer · threshold 15% · once: true · never re-animate on scroll-back

```
standard-reveal:  opacity 0→1 + translateY 24px→0 · 400ms ease-out
stagger-reveal:   same + 60ms delay per child · max 6 items · then sync
hero-image:       clip-path inset(0 100% 0 0)→inset(0 0% 0 0) · 800ms ease-out
hero-content:     stagger 200ms each: badge → headline → subtext → CTA buttons
card-grid:        stagger 60ms per card · opacity+translateY
```

CSS keyframes (include in globals.css):
```css
@keyframes reveal-up   { from { opacity:0; transform:translateY(24px) } to { opacity:1; transform:translateY(0) } }
@keyframes reveal-fade { from { opacity:0 } to { opacity:1 } }
@keyframes clip-reveal { from { clip-path:inset(0 100% 0 0) } to { clip-path:inset(0 0% 0 0) } }
@keyframes float       { 0%,100% { transform:translateY(0) } 50% { transform:translateY(-6px) } }
```

## Navbar Smooth Scroll

All nav links use `href="#section-id"` with JS smooth scroll behavior:
```js
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    e.preventDefault();
    document.querySelector(a.getAttribute('href'))
      ?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
});
```
Navbar becomes sticky with backdrop-blur-md after scroll > 80px. Transition: background + border-bottom · 200ms ease-out.

## Cart Sheet Animation (shadcn Sheet)

Slide from right · 300ms ease-out · overlay fade-in 200ms
Items inside: stagger reveal 40ms per item on open

## Hover State Rules

| Element | Effect | Duration |
|---|---|---|
| Button primary | scale(1.02) + brightness(1.05) | 150ms ease-out |
| Button ghost | bg fill to 10% opacity | 150ms ease-out |
| Card | translateY(-2px) + shadow lift | 200ms ease-out |
| Nav link | underline draw left-to-right | 200ms ease-out |
| Product image | scale(1.05) inside overflow-hidden | 300ms ease-out |
| Thumbnail | border-color to brand-500 | 150ms ease-out |

## Vibe-Specific Forbidden Rules

- luxury: NO spring · NO bounce · NO scale>1.01 · NOTHING under 400ms
- minimal: NO scale transforms · NO rotation · max translateY 4px · max 300ms
- corporate: NO spring · NO scale>1.02 · NO decorative motion
- modern: NO scale>1.05 · stagger max 50ms per item
- playful: NO slow cinematic (never >500ms) · NO heavy blur

## Output Format

```json
{
  "global_theme": "smooth",
  "scroll_reveal": "opacity+translateY 24px, 400ms ease-out, once:true",
  "hero_image_reveal": "clip-path inset 100%→0%, 800ms ease-out",
  "hero_stagger_delay": "200ms per element",
  "card_stagger_delay": "60ms per card",
  "effects": [
    { "element": "HeroBanner image", "animation": "clip-path reveal", "trigger": "load", "duration": "800ms", "easing": "ease-out" },
    { "element": "HeroBanner content", "animation": "stagger opacity+translateY", "trigger": "load", "duration": "600ms", "easing": "ease-out", "delay": "stagger 200ms" },
    { "element": "all sections", "animation": "opacity+translateY 24px→0", "trigger": "scroll", "duration": "400ms", "easing": "ease-out" },
    { "element": "cta_button", "animation": "scale(1.02)+brightness(1.05)", "trigger": "hover", "duration": "150ms" }
  ],
  "forbidden": ["spring on luxury", "scale>1.05 on modern", "motion>300ms on minimal"]
}
```