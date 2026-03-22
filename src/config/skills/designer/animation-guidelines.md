---
name: animation-guidelines
description: >
  Define animation rules, motion tokens, allowed effects, and interaction guidelines for a
  design system. Use this skill whenever motion, transitions, hover effects, scroll animations,
  loading states, or micro-interactions need to be defined. Always trigger for any designer
  agent run — motion is part of brand personality and must be intentional. Defines what is
  allowed, what is forbidden, and exact duration/easing values per vibe.
---
 
# Animation Guidelines
 
Motion design system — defines exactly what moves, how fast, with what easing,
and what is strictly forbidden per brand vibe.
 
---
 
## Motion Philosophy by Vibe
 
| Vibe | Global theme | Feel | Rule |
|---|---|---|---|
| `modern` | `smooth` | Confident, purposeful | Motion serves function, never decoration |
| `minimal` | `subtle` | Invisible, almost imperceptible | If you notice it, it's too much |
| `luxury` | `smooth` | Slow, deliberate, cinematic | Slower = more expensive |
| `playful` | `energetic` | Bouncy, delightful, reactive | Motion is part of the personality |
| `corporate` | `subtle` | Reliable, calm, professional | Motion = competence, not style |
 
---
 
## Duration Tokens
 
```
instant:    0ms      — immediate feedback (checkbox toggle visual)
fast:       100ms    — micro feedback (button press state)
normal:     200ms    — default transition (hover, focus)
moderate:   300ms    — panel open, dropdown, tooltip
slow:       400ms    — modal open, page section reveal
deliberate: 600ms    — hero entrance, feature reveal
cinematic:  800–1200ms — luxury only: full-screen transitions, image reveals
```
 
### Duration by vibe:
- `minimal`: fast (100ms) for interactions, moderate (300ms) max for reveals
- `luxury`: slow (400ms) minimum, cinematic (800–1200ms) for hero/page transitions
- `playful`: normal (200ms) interactions, moderate (300ms) for bouncy effects
- `modern`: normal (200ms) interactions, slow (400ms) for reveals
- `corporate`: fast (100ms) interactions, moderate (300ms) for reveals
 
---
 
## Easing Tokens
 
```
linear:         cubic-bezier(0, 0, 1, 1)          — progress bars only
ease-out:       cubic-bezier(0, 0, 0.2, 1)        — elements entering screen (default)
ease-in:        cubic-bezier(0.4, 0, 1, 1)        — elements leaving screen
ease-in-out:    cubic-bezier(0.4, 0, 0.2, 1)      — position changes, transitions
spring:         cubic-bezier(0.34, 1.56, 0.64, 1) — playful bouncy entrance
decelerate:     cubic-bezier(0, 0, 0.2, 1)        — luxury: objects settling
anticipate:     cubic-bezier(0.36, 0, 0.66, -0.56)— playful: slight pull-back before action
```
 
### Easing by vibe:
- `luxury`: `decelerate` exclusively — never spring or bounce
- `playful`: `spring` for enters, `ease-out` for exits, `anticipate` for CTAs
- `minimal`: `ease-out` only — no spring, no anticipate
- `modern`: `ease-out` enters, `ease-in-out` position changes
- `corporate`: `ease-in-out` only — predictable, professional
 
---
 
## Allowed Effects Per Vibe
 
### `minimal`
✅ Allowed:
- Opacity fade in: 0→1, 300ms ease-out
- Very subtle translateY: 0→4px on hover (almost imperceptible)
- Border color transition on focus/hover
- Color transition on interactive elements (200ms)
 
❌ Forbidden:
- Scale transforms
- Rotation
- Bounce / spring easing
- Blur transitions
- Parallax
- Any animation > 300ms on UI interactions
 
---
 
### `modern`
✅ Allowed:
- Opacity + translateY on scroll reveal: `opacity: 0→1, translateY: 20px→0`
- Scale on CTA hover: `scale(1.02–1.03)` max
- Background color transitions on cards: 200ms
- Smooth underline on nav links: width 0→100%, 200ms
- Skeleton loading pulses
- Number counter animations on stats
 
❌ Forbidden:
- Scale > 1.05
- Rotation on UI elements
- Long delays (stagger max 50ms per item)
- Parallax on text
 
---
 
### `luxury`
✅ Allowed:
- Slow opacity reveals: 0→1, 800ms decelerate
- Horizontal image pan: `translateX(-2%→0)`, 1200ms decelerate (hero images)
- Thin underline draw on hover: 600ms
- Letter-spacing expansion on heading hover: 0→+0.02em, 400ms
- Cursor custom style (large dot that follows)
- Image zoom on hover: `scale(1.02)`, 600ms decelerate
 
❌ Forbidden:
- Spring / bounce easing (ever)
- Anything under 400ms (cheapens the feel)
- Particle effects, confetti
- Bounce, wobble, shake
- Background video with motion effects stacked on top
 
---
 
### `playful`
✅ Allowed:
- Spring bounce on CTA: `scale(1.0→1.1→1.05)`, spring easing
- Wiggle on error: `rotate(-3deg→3deg→0)`, 400ms
- Confetti on success actions
- Color cycle on hover (hue rotation)
- Float animation on icons: `translateY(-6px→0)` loop
- Stagger reveal on lists: 50–80ms per item
 
❌ Forbidden:
- Slow cinematic transitions (never > 500ms for playful)
- Heavy blur effects
- Parallax depth illusions
 
---
 
### `corporate`
✅ Allowed:
- Smooth opacity + translateY: 0→1 + 12px→0, 300ms ease-in-out
- Clean hover state on cards: border color + shadow, 200ms
- Progress bar animations: linear, exact duration
- Subtle skeleton loading
 
❌ Forbidden:
- Spring / bounce easing
- Scale transforms on interactive elements > 1.02
- Anything that draws attention away from content
 
---
 
## Scroll Reveal Rules
 
Use Intersection Observer. Trigger when element is 15% in view.
 
```
Standard reveal:   opacity 0→1 + translateY 24px→0, 400ms ease-out
Stagger multiplier: 60ms per item (max 6 items staggered, then sync)
Distance:          24px max translateY — never more (not a parallax)
Once:              true — never re-animate on scroll-back
```
 
---
 
## Hover State Rules
 
| Element | Effect | Duration |
|---|---|---|
| Button (primary) | `scale(1.02)` + `brightness(1.05)` | 150ms ease-out |
| Button (ghost/outline) | background fill to 10% opacity | 150ms ease-out |
| Card | `translateY(-2px)` + shadow lift | 200ms ease-out |
| Link | underline draw left-to-right | 200ms ease-out |
| Image | `scale(1.02)` inside container (overflow hidden) | 300ms ease-out |
| Nav item | color shift + underline | 150ms ease-out |
| Icon button | `scale(1.1)` | 150ms spring (playful) or ease-out (others) |
 
---
 
## Focus State Rules
- Never remove focus ring (accessibility)
- Focus ring: `ring-2` (2px) + `ring-offset-2` (2px) + `ring-brand-500`
- Duration: instant (0ms) — focus must be immediate
- Dark mode: ring color shifts to brand-400
 
---
 
## Loading States
- Skeleton: pulse animation, 1.5s ease-in-out infinite, neutral-200→neutral-100
- Spinner: rotate 360deg, 600ms linear infinite
- Progress: width 0→100%, linear, exact duration
- Dots bounce: translateY -6px→0, spring, stagger 120ms
 
---
 
## Output Format
 
```json
{
  "global_theme": "smooth",
  "durations": {
    "fast": "100ms", "normal": "200ms",
    "moderate": "300ms", "slow": "400ms", "deliberate": "600ms"
  },
  "easings": {
    "default": "cubic-bezier(0, 0, 0.2, 1)",
    "exit": "cubic-bezier(0.4, 0, 1, 1)",
    "position": "cubic-bezier(0.4, 0, 0.2, 1)"
  },
  "effects": [
    {
      "element": "hero_section",
      "animation": "opacity 0→1 + translateY 24px→0",
      "trigger": "load",
      "duration": "600ms",
      "easing": "ease-out",
      "delay": "0ms"
    },
    {
      "element": "cta_button",
      "animation": "scale(1.02) + brightness(1.05)",
      "trigger": "hover",
      "duration": "150ms",
      "easing": "ease-out",
      "delay": "0ms"
    },
    {
      "element": "feature_cards",
      "animation": "opacity 0→1 + translateY 24px→0, stagger 60ms",
      "trigger": "scroll",
      "duration": "400ms",
      "easing": "ease-out",
      "delay": "stagger"
    }
  ],
  "forbidden": [
    "spring easing on any element",
    "scale > 1.03",
    "rotation on UI elements",
    "parallax on text"
  ]
}
```
 