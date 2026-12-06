---
name: rea-video-and-media
description: "Reverse-engineer any video, YouTube channel, ad, motion-graphics edit, or audio track at >=5fps with 10fps transition windows, tri-modal visual/waveform/transcript alignment, audio forensics, and frame-exact rebuild verification. Not for static websites or binaries."
---

# Video, Motion Graphics & Media Forensics

## When to invoke
Use when reverse-engineering a reference video, YouTube channel style, social ad, motion-graphics template, or film/audio mix—either to extract reusable `style_dna.json` / Style Packs or to rebuild a video frame-by-frame in HTML/Remotion/HyperFrames/FFmpeg.

## When NOT to invoke
Do NOT invoke for static images/websites (`web-ui-and-taste`), binary files (`software-and-binaries`), or channel-wide growth/traffic analytics without video craft inspection (`seo-growth-and-marketing`).

## 1. Hard-Won Media Invariants
1. **Never model from 1 fps stills or transcripts alone.** At 1 fps you miss whip pans, 1–3 frame entrances, easing overshoots, J/L-cut audio offsets, and dissolves. Sample at **`>= 5 fps`** dense baseline plus **`10 fps` transition windows (`±0.5s` around every cut)**, and inspect **consecutive individual frames** across every entrance, exit, and graphic switch.
2. **Never model deaf.** Always align **visual frames + RMS waveform + mel-spectrogram + word-level transcript** on one shared clock AND run objective audio analysis (`earshot` timeline/sheet/CLAP or Python RMS/onset/LUFS telemetry) before describing SFX, music ducking, or beat-to-cut lock (`ms`).
3. **Exact frame math prevents 1-frame drift.** Root canvas matches source resolution exactly; keep fractional NTSC rates exact (`30000/1001`); duration = `frames / fps` (not audio stream length); timestamps = `floor(frame / fps)` (frame 83 at 30 fps is `2.766666`, never rounded up to `2.767`).
4. **Work single-threaded on cohesive timeline rebuilds.** One agent holding the entire film maintains temporal continuity better than subagents re-watching isolated slices.

## 2. Choose the Extraction Path

### Path A: Reusable Style DNA (Last Studio / Channel & Directing Modeling)
1. Check cached models first if `studio_kernel` is installed:
   ```bash
   python -m studio_kernel list-models
   ```
2. Run full multi-modal forensic extraction (or standalone `ffmpeg`/`ffprobe` + Python optical-flow/RMS scripts when outside Last Studio):
   ```bash
   python -m studio_kernel model-reference "<video_or_url>" --out ".studio/model_ref/<slug>" --start 0 --end 90 --fps 5 --transition-fps 10 --run-video-motion --run-earshot
   ```
3. Inspect the emitted `<= 1560px` proof sheets directly:
   - `hook_5fps_strip.png` (opening 6s = 30 frames: hook reveal, entry curve, micro-cuts).
   - `transitions_10fps/*.png` (hard cut vs dissolve vs whip pan vs spatial zoom).
   - `trimodal_spine.png` (frames + RMS waveform + audio-onset/cut markers + mel-spectrogram + transcript).
   - `heatmaps_and_palette.png` (optical-flow direction vectors, Sobel lighting/edge density, K-means hex palette + split-tones).
   - `forensic_report.json` & `earshot_sheet.png` (Hook/Body ASL, anti-metronome CV, onset-lock `%` & median `ms`, BPM, LUFS/LRA, WCAG flash check).
4. Save the reusable Style Pack (`python -m studio_kernel save-model ...`) and bind measured targets into `re_dna.json` / `style_dna.json`.

### Path B: Exact Frame-by-Frame Motion-Graphics / Video Rebuild
1. **Probe exact geometry, fps, and cuts:** detect jump cuts and punch-ins (which naive `ffmpeg` scene scores miss) via `hyperframes measure cuts` or frame-difference scripting. Keep original audio intact during exact authorized remakes; mute rebuilt clip layers.
2. **Layer decomposition:**
   - Rebuild vector/UI/typography/charts/captions in code (HTML/CSS/SVG/Remotion/HyperFrames).
   - Cut photographic sub-assets on their exact bounding boxes; fetch/use real brand marks when authorized—never hand-draw logos.
3. **Measure drawn layers from pixels, not by eye:**
   - **Ink-box text sizing:** crop a source line vs rebuilt snapshot, match ink-box height & width, then tune `letter-spacing` and weight darkness until within a few pixels. Disclose substituted fonts.
   - **Caption switch frames:** derive exact enter/exit frames from pixel changes inside the caption ROI, never from ASR timestamps alone (captions often lead/trail speech).
   - **Large-word lifecycle:** inspect consecutive frames across the word's full lifespan (arrival curve -> mid-life sweep/counter/sheen -> exit -> material: solid, gradient, glass displacement, outline, glow).
   - **Seekable rebuild recipes:** sweeping fill = layered `clip-path: inset(...)` tween; directional motion blur = SVG `<feGaussianBlur stdDeviation="X Y">` (never symmetric CSS `blur()`); glass refraction = SVG `feTurbulence` (fixed seed) + `feDisplacementMap`; grain = fixed-seed `feTurbulence` stepped per frame (match look, not raw SSIM).

## 3. Replication & Parity Proof (Max 3 Fix Rounds)
- **Style modeling:** render a 10–15s proof on **original subject matter** (never copying copyrighted clips, watermarks, or flaws like `> 3 Hz` flashes or `> -1.0 dBTP` clipping). Verify parity via `video-motion --mode qa`, `check-flash`, and `earshot ab <new_mix.wav> <ref_slice.wav>`.
- **Frame-exact remake:** run frame diff (`hyperframes diff` or Python SSIM/MSE + cut-alignment check) at worst-scoring timestamps, fix missing cuts/timing/size/color first, re-render once, and log remaining approximations honestly.
