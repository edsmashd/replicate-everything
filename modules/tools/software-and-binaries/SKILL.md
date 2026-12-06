---
name: rea-software-and-binaries
description: "Reverse-engineer native executables, Electron/ASAR/JS apps, Android APKs, firmware, HAR/PCAP captures, and runtime targets via REA MCP or CLI, and export AgentEnv bundles. Not for ordinary source-repo analysis."
---

# Software, Binaries & Runtime Targets

## When to invoke
Use when claims depend on a shipped binary, compiled package, Electron ASAR, Android APK, firmware image, WASM/GGUF/SQLite/OCI file, live runtime network capture (HAR/SAZ/PCAP), or exporting web/Linux desktop AgentEnv bundles.

## When NOT to invoke
Do NOT invoke for ordinary analysis of an available complete source repository (use standard repo search/read tools), nor for visual design/media/SEO reverse engineering.

## 1. Connect Only When Needed
- If REA MCP tools are connected and responsive, start directly on the target—do not run readiness diagnostics first. Use the connected server's actual tool schemas.
- Never auto-install Node.js, Java, Ghidra, IDA, JADX, Kuna, Binwalk, or Unblob.
- **No-MCP CLI fallback** for an operator-supplied JavaScript tree or Electron ASAR:
  ```bash
  npx -y rea-agents@latest analyze-javascript-application /absolute/path/to/app --json
  ```
- If a provider fails (`cleanup_incomplete`, `configuration_invalid`, capacity limit), surface the exact error and recover cleanly before retrying; never guess binary internals from raw `strings` output when a format parser exists.

## 2. Target-to-Tool Routing

| Target Class | Primary Entry Tool | Output / Discipline |
|---|---|---|
| ASAR / Electron / extracted JS | `analyze_javascript_application` (`detail: "summary"`) | Page retained views; check preload/IPC/main boundaries |
| Native binary, library, archive (PE/ELF/Mach-O, ZIP/IPA/DMG, PyInstaller/Bun/Deno, UEFI/ESP32) | `open_binary` -> `inspect_artifact` / provider (`ghidra`, `ida`, `kuna`) | Close sessions with `close_binary` when done |
| Android APK code & methods | `inspect_android_package` | Trace manifest permissions, exported components, and decompiled handlers |
| Live browser / Electron / native runtime / HAR / SAZ | `list_browser_targets`, `capture_browser_scenario`, `inspect_web_network_capture` | Never imply static analysis observed live execution |
| Format-specific files (WASM, Go, Rust, DWARF, GGUF, SQLite, PCAP, YARA, OCI) | Dedicated `inspect_*` format parser | Always prefer structured parser output over raw hex/string guesses |
| Evidence paging, bundle export, comparisons | `inspect_analysis_view`, `get_evidence_bundle`, `export_evidence_bundle` | Page via `parent_evidence_id`; treat truncated previews as incomplete |
| Web or Linux desktop AgentEnv bundles | `capture_browser_scenario` -> `export_environment_bundle` / `start_build_computer` | Verify bundle completeness before closing session |

## 3. Broad Investigation & Epistemic Hygiene
1. **Ask when target is ambiguous:** never pick an example binary or unrelated saved report on the user's behalf.
2. **Work summary-first:** call tools with `"detail": "summary"`, then drill down via `inspect_analysis_view` on retained `parent_evidence_id` handles instead of dumping huge payloads into context.
3. **Checklist fan-out:** for broad audits, open a concrete question checklist, reuse existing session state, fan out independent questions across parallel read-only subagents when available, and mark every checklist item `ANSWERED`, `PARTIAL`, or `UNRESOLVED`.
4. **Cite Evidence IDs:** every technical claim in `re_dna.json` must cite its exact `evidence_id`, symbol/offset, or runtime capture timestamp. Never conflate static disassembly (`[MEASURED]` code structure) with observed runtime execution.

## 4. Clean Teardown & Persistence
- Close every opened native session via `close_binary`.
- End with `reset_investigation`—pass `save_path` first if the bundle must persist, because in-memory retention is bounded and non-persistent.
