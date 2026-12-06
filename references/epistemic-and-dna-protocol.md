# Epistemic Discipline, DNA Schema, and Originality Boundary

Read at Step 4 when compiling `re_dna.json` or auditing a teardown dossier.

---

## 1. Three-Tier Epistemic Contract

Every technical or creative claim in a teardown must carry one explicit tier so downstream builders never confuse a guess for a hard fact:

| Tier | Definition | Evidence Required | Valid Example |
|---|---|---|---|
| **`measured`** | Directly observed from raw bytes, DOM computed styles, pixel sampling, waveform/frame telemetry, binary parser, or live API pull | File path, URL, timestamp, frame number, CSS selector, or Evidence ID | `[MEASURED] Hero H1 computed font-size: 64px/68px, tracking -0.025em (desktop-1440.json)` |
| **`derived`** | Computed deterministically via script (`Python`/`Node`) from `measured` records | Script/formula + sample size `n` | `[DERIVED] Median cut ASL across 0-15s hook = 1.42s, CV = 0.41 (n=11 cuts)` |
| **`inferred`** | Causal hypothesis, directing intent, or visual reconstruction from a static image | Explicit pointer to the measured/derived facts it rests on | `[INFERRED] High cut variance in hook prevents metronomic fatigue before the 15s thesis reveal` |

Hard rules:
- **No fabricated precision:** If you read a blur radius or spacing by eye from a screenshot, write `~40px (eyed, unmeasured)` and tag it `inferred`, never `measured`.
- **Sample-size honesty:** Never call a correlation or statistical pattern below minimum sample counts (e.g., `< 20` social posts, `< 30` web pages, `< 12` months). List the raw rows and state `"sample too small to claim a pattern"`.
- **Correlation != Causation:** Timing alignment between a launch/post and a traffic jump is `[DERIVED]`; claiming the launch *caused* the jump is always `[INFERRED]`.

---

## 2. Canonical `re_dna.json` Schema

Save `re_dna.json` in the working teardown folder before starting any rebuild, then run `python scripts/verify_re_dossier.py <path/to/re_dna.json> --strict`.

```json
{
  "target": {
    "name": "Target Name",
    "domain": "video|web_ui|taste|software|seo_growth|product|writing|object",
    "source_ref": "URL, file path, or binary identifier",
    "captured_at": "YYYY-MM-DD",
    "access_method": "browser_playwright|ffmpeg_forensic|rea_mcp|treg_api|static_image"
  },
  "core_thesis": "One-sentence summary of the load-bearing mechanism that makes the target work.",
  "claims": [
    {
      "id": "C-01",
      "layer": "typography|motion|pacing|audio|architecture|distribution|copy",
      "tier": "measured|derived|inferred",
      "statement": "Concrete finding with exact numbers or ratios.",
      "evidence": "Screenshot path, frame range, DOM selector, API response file, or Evidence ID."
    }
  ],
  "mechanisms": [
    {
      "name": "Mechanism name",
      "layers_in_order": ["Layer 1", "Layer 2"],
      "key_values": ["Value/ratio doing the perceptual or functional work"],
      "job": "What human perceptual, emotional, or engineering job this mechanism performs."
    }
  ],
  "what_transfers": [
    "Structural proportions, pacing curve, token hierarchy, or behavioral rule safe to reapply."
  ],
  "what_stays_behind": [
    "Brand names, logos, copyrighted footage/copy, licensed fonts, specific domain assets, or technical flaws."
  ],
  "unknowns_not_checked": [
    "Cross-origin shaders, private analytics, mobile-only states, or blocked endpoints not inspected."
  ],
  "verification_plan": {
    "method": "side_by_side_diff|frame_diff|metric_benchmark|blind_ab",
    "pass_criterion": "Concrete measurable parity condition."
  }
}
```

---

## 3. Originality vs Plagiarism Boundary (Copy Mechanism, Never Content)

Reverse engineering serves two distinct user intents—never confuse them:
1. **Authorized Exact Rebuild / Clone** (e.g., user's own site/video/app, or explicit faithful clone request): match real layout, timing, and behavior faithfully; keep source screenshots/references isolated and `.gitignore`d; disclose any substituted fonts or approximations.
2. **Taste / Style / Playbook Extraction for New Work** (default for modeling third-party references):
   - **Carry forward:** color ratios and light temperature, typographic proportion and tracking rules, motion easing/duration grammar, cut cadence and audio-visual sync offsets, information architecture, and growth/conversion loops.
   - **Leave behind (`what_stays_behind`):** logos, brand/product names, verbatim copy, photographs, illustrations, copyrighted video/audio clips, proprietary font files, and technical defects (accessibility contrast failures, WCAG `> 3 Hz` flash violations, clipping `> -1.0 dBTP`, broken mobile overflow, or risky black-hat SEO links).
   - **Originality test:** Swap the subject matter completely in an **Application piece** (something the original never had). If the extracted DNA still holds unmistakable character on a totally new subject, you captured the mechanism; if it collapses, you only copied skin.
