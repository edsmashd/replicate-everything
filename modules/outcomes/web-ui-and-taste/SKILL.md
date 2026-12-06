---
name: rea-web-ui-and-taste
description: "Reverse-engineer live websites, UI effects, animations, Framer/scroll pages, and visual taste into Measured/Derived/Inferred paint stacks, live code taste canvases, or faithful local clones. Not for backend binaries or SEO traffic analysis."
---

# Websites, UI Effects & Visual Taste Extraction

## When to invoke
Use when answering "how was this site/gradient/animation built?", extracting a visual reference's taste (URL, screenshot, app, PDF, video, or physical object) into live reusable code (`taste/<slug>/index.html`), or cloning an authorized live website cleanly into local code.

## When NOT to invoke
Do NOT invoke for greenfield original web design without a reference target (use your design skill), binary decompilation (`software-and-binaries`), or traffic/backlink teardowns (`seo-growth-and-marketing`).

## 1. Choose the Mode & Access Route

| Mode | Goal | Deliverable |
|---|---|---|
| **Explain Effect / System (Scope B)** | Explain how one effect or frontend system works | Paint-order layer stack + generating mechanism + verbal transferable recipe (no raw copy-paste code dump) |
| **Extract Taste (Scope A)** | Capture a reference's design language to apply to new work | Live editable `taste/<slug>/index.html` canvas (`:root` tokens + numeric rules + Palette/Fonts/Type scale/Signature/Elements + **Application** piece on a new subject) |
| **Clone Website (Scope A)** | Faithful local code rebuild of an authorized URL | Working local app with real assets, responsive breakpoints, interactions, and same-viewport side-by-side comparison |

**Access hierarchy:** prefer a scriptable real browser (Playwright / Chrome DevTools) PLUS fetched HTML/CSS. Browser gives what actually paints (computed styles, pseudo-elements, `getAnimations()`, canvas/WebGL presence, resolved winners); fetched CSS gives raw `:root` tokens and media/state rules. From a static screenshot alone, explicitly label the output a **reconstruction** (`[INFERRED]`) and express sizes as ratios unless pixel scale is stated.

## 2. Forensic Inspection Rules (Probe Rules, Not Single Samples)
1. **Treat every view as one sample of a generating rule.** Sweep viewport widths from `390px` past desktop (`1920px+`) to expose `max-width` caps, nav flips, and responsive swaps. Drive the page with **real inputs** (wheel, pointer, touch, keyboard)—scripted `window.scrollTo` bypasses Lenis/wheel listeners.
2. **Distinguish motion drivers:** classify every change as **Time**, **Scroll reveal**, **Continuous scroll progress**, **Click/hover**, or **Pointer/canvas**. Never mistake a pinned scroll scene for click tabs.
3. **Avoid the 6 classic web-forensics traps:**
   - Read `::before` and `::after` pseudo-elements on every candidate, not just `getComputedStyle(el)`.
   - Drop idle animation-library values (`opacity: 1`, `blur(0px)`, `transform: none`) and reload/scroll to catch live `getAnimations()` mid-reveal.
   - Recognize compiled multi-stop gradients (`9.99%, 19.07%...`) as an easing-gradient technique rather than listing 20 raw stops.
   - On Framer/Hydrated sites, inspect only **visible** breakpoint nodes (Framer duplicates desktop/mobile trees), verify actual CDN image bytes (`.png` URLs often serve AVIF), check real font file weights before writing `@font-face`, and detect `html.lenis` / `window.lenis` options.
   - If a region has no CSS hits and a `<canvas>` covers it, state honestly it is Canvas/WebGL—never invent fake CSS behind it.
   - Keep `source.<ext>` (for comparison only) inside `.gitignore` and never reuse source logos, copy, or photos inside Taste Extraction builds.

## 3. Mode-Specific Synthesis

### A. Explaining an Effect or System
- Scope strictly to what was asked (do not dump a full type scale for a gradient question).
- Report layers in **paint order**, naming the exact declaration doing the work AND the **perceptual job** (e.g., `"85% of fade lands in first 300ms, final 15% stretches 1200ms so entry feels immediate yet unhurried"`).
- Close with: (1) transferable recipe in words, (2) what stays behind (licensed fonts, pre-rendered raster shadows, viewport-specific blur radii), and (3) what could not be read (cross-origin CSS, WebGL shaders).

### B. Extracting Taste Into Live Code (`taste/<slug>/index.html`)
- **`:root` role tokens (4–12):** `--taste-ground`, `--taste-ink`, `--taste-ink-soft`, `--taste-line`, `--taste-accent`, `--taste-sans`, `--taste-radius`, `--taste-ease` (named by role, never the source brand).
- **Header rules (3–6 lines, `<= 130` chars each):** every rule carries an exact number or layout proportion (`"text column ~45% width"`, never `"x = 752"`) plus `Feels:`, `Swaps:` (open-license font swaps), and `Avoid:`.
- **Mandatory live pieces (6–14, real size `200–720px`, `Signature` up to `960px`):**
  1. `Source` (the single `.gitignore`d reference shown once for comparison).
  2. `Palette` (proportional color strip + hex + role), `Fonts` (live specimen + weights), `Type scale` (real copy at real size + weight/size/line/tracking).
  3. `Signature` (the memorable hero/moment rebuilt in CSS/SVG/Canvas—never a grey placeholder box or stolen screenshot).
  4. Medium-true elements with real `:hover`/`:active`/`:focus-visible` states (and looping motion + Pause + `prefers-reduced-motion` if animated).
  5. **`Application` piece (`<= 640px`):** apply the extracted taste to something the source **never had** (e.g., settings card, dialog, ticket, empty state) using ONLY `:root` tokens and rules.

### C. Verification Diff Loop (Max 3 Rounds)
Shoot source and local build at the **exact same viewport, scroll position, and interaction state**. Fix discrepancies in strict priority order: (1) largest type size/weight, (2) line-height & tracking, (3) ink/ground contrast, (4) hairlines & radii, (5) spacing & alignment, (6) states & timing. Stop when mechanism parity holds and list remaining gaps explicitly.
