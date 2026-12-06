---
name: rea-product-voice-and-systems
description: "Reverse-engineer any SaaS product feature, pricing/onboarding loop, writing style/voice, physical object, presentation deck, or operational system into measured structural DNA and first-principles original rebuilds. Not for binary decompilation or SEO pulls."
---

# Products, Features, Writing/Voice & Physical Systems

## When to invoke
Use when reverse-engineering a product workflow or paid SaaS feature to rebuild cleanly, analyzing a writer/creator/brand's voice, tone, and rhetoric, dissecting a physical product/3D object's proportions and materials, or deconstructing a pitch deck, newsletter, or operational system.

## When NOT to invoke
Do NOT invoke when a specialized forensic module fits directly: binaries/APKs (`software-and-binaries`), videos (`video-and-media`), live web UI/CSS (`web-ui-and-taste`), or SEO/growth/marketing (`seo-growth-and-marketing`).

## 1. Select Artifact Teardown Lens

| Artifact Class | Raw Primary Material | Load-Bearing Layers to Measure |
|---|---|---|
| **SaaS App / Paid Feature** | Live public walkthroughs, docs, public pricing/changelog, real user screenshots, network/state transitions | Core job-to-be-done, state machine (idle/loading/empty/error/edge), data schema, input-to-value latency, pricing/limit triggers, viral/sharing hooks |
| **Writing, Copy, Tone & Rhetoric** | `5–15` unedited primary pieces from the author (never summaries) | Sentence length distribution (median, IQR, short-punch ratio), opening hook mechanics (first 25 words), paragraph cadence, lexical concreteness vs abstraction, rhetorical turns, taboo words, punctuation/formatting habits |
| **Physical Object / 3D Product** | Orthographic/multi-angle photos (`front`, `side`, `top`, `3/4`), spec sheets, teardown views | Exact dimensions (`parts.json` in mm/cm), attachment topology, silhouette ratios, chamfer/bevel radii, surface materials & roughness contrast, ergonomic touchpoints |
| **Presentation Deck / Essay / Course** | Full slide sequence or complete module tree | Information density per unit (words/slide), claim-to-evidence ratio, visual vs verbal split, narrative tension curve (setup -> tension -> turn -> payoff), closing CTA mechanics |

## 2. Four-Step Extraction & First-Principles Rebuild Protocol

### Step 1: Measure Before Describing
- **For writing/voice:** run a quick Python script over the primary corpus to compute exact quantitative fingerprints (`[MEASURED]`/`[DERIVED]`): mean/median sentence length, sentence-length variance (burstiness), opening-line patterns, question/imperative frequency, concrete-noun density, and recurring structural templates. Never summarize a voice with empty adjectives (`"punchy and authentic"`).
- **For SaaS features:** map the exact **Input -> State Transitions -> Output -> Failure Modes** table and identify which 20% of the feature delivers 80% of user value vs legacy enterprise bloat.
- **For physical/3D objects:** write `parts.json` first (every component's dimensions in cm/mm, coordinate origin, parent attachment, and material class) before modeling or designing anything.

### Step 2: Separate Essential Invariants from Inherited Baggage
Run a **Three-Bucket Audit** on every observed mechanism:
1. **Hard Load-Bearing Invariant:** remove it and the experience/feature collapses. Keep and transfer.
2. **Incidental Style / House Habit:** contributes flavor; adapt intentionally to the new brand/subject.
3. **Accidental Bloat / Flaw:** legacy workarounds, dark patterns, over-complicated menus, or weak accessibility. Delete ruthlessly during rebuild.

### Step 3: First-Principles Rebuild (Optional 3-Way Divergence for Scope A)
When rebuilding a feature or system ("imagine the existing product never existed, keeping only the verified user job"):
- Compare **Radical Simplicity** (minimum viable mechanism that preserves 100% of core value), **Maximum Craft/Speed** (10x faster latency or sharper UX feel), and **Production Ideal** (maintainable architecture with explicit edge-case handling).
- Build on **100% original code, data, brand, and copy**—never copy proprietary source, trademarks, or exact phrasing.

### Step 4: Transfer Verification (Blind Parity Check)
- **Writing/Voice:** write a brand-new 200-word test piece on an **unrelated topic** using ONLY the extracted DNA rules, then verify quantitative cadence metrics (sentence length distribution, taboo-word count = `0`) and run a fresh-context blind check: *"Does this match the structural cadence and precision of the reference without copying its phrasing or subject?"*
- **Product Feature:** verify every state in the extracted state machine (`empty`, `loading`, `happy`, `error`, `edge`) works end-to-end with deterministic tests and zero dead controls.
- **Physical/3D Object:** verify `0` floating gaps/overlaps against `parts.json` and compare renders side-by-side from matching camera angles (max `3` fix rounds).
