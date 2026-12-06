#!/usr/bin/env python3
"""Known-bad-first and known-good tests for verify_re_dossier.py."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = SKILL_ROOT / "scripts" / "verify_re_dossier.py"
sys.path.insert(0, str(SKILL_ROOT / "scripts"))

import verify_re_dossier  # noqa: E402


class TestVerifyReDossier(unittest.TestCase):
    def test_known_bad_dossier_fails_strict(self) -> None:
        bad = {
            "target": {"name": "Demo", "domain": "invalid_domain", "source_ref": "", "captured_at": "", "access_method": "eye"},
            "core_thesis": "short",
            "claims": [
                {"id": "C-1", "layer": "type", "tier": "guessed", "statement": "Looks clean TODO", "evidence": ""},
                {"id": "C-2", "layer": "color", "tier": "measured", "statement": "Dark background", "evidence": ""},
            ],
            "mechanisms": [],
            "what_transfers": [],
            "what_stays_behind": [],
            "unknowns_not_checked": [],
            "verification_plan": {},
        }
        rep = verify_re_dossier.validate_dossier(bad)
        codes = {e["code"] for e in rep["errors"]}
        self.assertFalse(rep["passed"])
        for expected in (
            "INVALID_DOMAIN",
            "MISSING_TARGET_FIELD",
            "MISSING_THESIS",
            "INSUFFICIENT_CLAIMS",
            "INVALID_EPISTEMIC_TIER",
            "UNSUPPORTED_MEASURED_CLAIM",
            "MISSING_MECHANISMS",
            "MISSING_TRANSFERS",
            "MISSING_STAYS_BEHIND",
            "MISSING_UNKNOWNS",
            "MISSING_VERIFICATION_PLAN",
            "PLACEHOLDER_FOUND",
        ):
            self.assertIn(expected, codes, f"Missing expected error code {expected}; got {codes}")

        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "bad.json"
            f.write_text(json.dumps(bad), encoding="utf-8")
            proc = subprocess.run([sys.executable, str(SCRIPT), str(f), "--strict"], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 1)

    def test_known_good_dossier_passes_strict(self) -> None:
        good = {
            "target": {
                "name": "Reference Editorial Site",
                "domain": "web_ui",
                "source_ref": "https://example.org",
                "captured_at": "2026-12-06",
                "access_method": "browser_playwright",
            },
            "core_thesis": "Warm paper ground with 1px hairlines and a single high-contrast editorial serif focal moment.",
            "claims": [
                {"id": "C-1", "layer": "color", "tier": "measured", "statement": "Ground #F2EEE6 covers 84% of viewport.", "evidence": "desktop-1440.json"},
                {"id": "C-2", "layer": "type", "tier": "measured", "statement": "H1 is 64px/68px at -0.025em tracking.", "evidence": "computed-styles.json"},
                {"id": "C-3", "layer": "motion", "tier": "inferred", "statement": "180ms ease-out hover prevents jitter on dense lists.", "evidence": "Derived from C-1 and C-2 + hover capture."},
            ],
            "mechanisms": [
                {
                    "name": "Hairline surface hierarchy",
                    "layers_in_order": ["Warm paper body", "1px 8%-ink divider", "400-weight body copy"],
                    "key_values": ["8% opacity border", "24px inner / 48px outer rhythm"],
                    "job": "Separates dense metadata without card-in-card box clutter.",
                }
            ],
            "what_transfers": ["Warm tinted paper ground", "1px hairline grouping rhythm", "Tight display tracking"],
            "what_stays_behind": ["Original brand logo", "Licensed serif font files", "Client photography"],
            "unknowns_not_checked": ["Authenticated settings screens behind login"],
            "verification_plan": {
                "method": "side_by_side_diff",
                "pass_criterion": "Type size, ground contrast, and hairline hierarchy match within 5% on an original Application piece.",
            },
        }
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "good.json"
            f.write_text(json.dumps(good), encoding="utf-8")
            proc = subprocess.run([sys.executable, str(SCRIPT), str(f), "--strict"], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
