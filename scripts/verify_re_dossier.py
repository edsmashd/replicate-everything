#!/usr/bin/env python3
"""Deterministic validator for replicate-everything `re_dna.json` dossiers.

Enforces three-tier epistemic tagging (measured/derived/inferred), primary
evidence citations on measured/derived claims, non-empty mechanism explanations,
explicit what_transfers vs what_stays_behind originality boundaries, explicit
unknowns_not_checked honesty, and zero placeholder tokens.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

VALID_DOMAINS = {
    "video",
    "web_ui",
    "taste",
    "software",
    "seo_growth",
    "product",
    "writing",
    "object",
}
VALID_TIERS = {"measured", "derived", "inferred"}
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME|XXX|PLACEHOLDER)\b|\?\?\?", re.IGNORECASE)
NUMBER_RE = re.compile(r"\d+(?:\.\d+)?")


def validate_dossier(data: Dict[str, Any]) -> Dict[str, Any]:
    errors: List[Dict[str, str]] = []
    warnings: List[Dict[str, str]] = []

    def err(code: str, msg: str) -> None:
        errors.append({"code": code, "message": msg})

    def warn(code: str, msg: str) -> None:
        warnings.append({"code": code, "message": msg})

    # Target metadata
    target = data.get("target")
    if not isinstance(target, dict):
        err("MISSING_TARGET", "Top-level 'target' object is required")
    else:
        for field in ("name", "domain", "source_ref", "captured_at", "access_method"):
            val = str(target.get(field, "") or "").strip()
            if not val:
                err("MISSING_TARGET_FIELD", f"target.{field} must be non-empty")
        dom = str(target.get("domain", "") or "").strip()
        if dom and dom not in VALID_DOMAINS:
            err("INVALID_DOMAIN", f"target.domain '{dom}' not in {sorted(VALID_DOMAINS)}")

    # Core thesis
    thesis = str(data.get("core_thesis", "") or "").strip()
    if len(thesis) < 15:
        err("MISSING_THESIS", "core_thesis must state the load-bearing mechanism (>= 15 chars)")

    # Claims & epistemic tagging
    claims = data.get("claims")
    measured_or_derived = 0
    numeric_claims = 0
    if not isinstance(claims, list):
        err("INSUFFICIENT_CLAIMS", "claims must be a list of >= 3 tagged findings")
    else:
        if len(claims) < 3:
            err("INSUFFICIENT_CLAIMS", "claims must contain >= 3 tagged findings")
        for idx, claim in enumerate(claims):
            if not isinstance(claim, dict):
                err("INVALID_CLAIM", f"claims[{idx}] must be an object")
                continue
            tier = str(claim.get("tier", "") or "").strip().lower()
            stmt = str(claim.get("statement", "") or "").strip()
            evid = str(claim.get("evidence", "") or "").strip()
            if tier not in VALID_TIERS:
                err("INVALID_EPISTEMIC_TIER", f"claims[{idx}] has invalid tier '{tier}' (must be measured|derived|inferred)")
            if not stmt:
                err("EMPTY_CLAIM", f"claims[{idx}].statement must be non-empty")
            if tier in ("measured", "derived"):
                measured_or_derived += 1
                if not evid:
                    err("UNSUPPORTED_MEASURED_CLAIM", f"claims[{idx}] ({tier}) is missing concrete evidence citation")
            if NUMBER_RE.search(stmt):
                numeric_claims += 1

        if measured_or_derived == 0:
            err("NO_EMPIRICAL_CLAIMS", "At least one claim must be tagged 'measured' or 'derived'")
        if numeric_claims == 0:
            warn("NO_NUMERIC_CLAIMS", "No claim contains a concrete measurement, count, or ratio")

    # Mechanisms (mechanism over readout)
    mechs = data.get("mechanisms")
    if not isinstance(mechs, list) or len(mechs) < 1:
        err("MISSING_MECHANISMS", "mechanisms must contain >= 1 layered mechanism explanation")
    else:
        for idx, mech in enumerate(mechs):
            if not isinstance(mech, dict):
                err("INVALID_MECHANISM", f"mechanisms[{idx}] must be an object")
                continue
            if not str(mech.get("name", "") or "").strip():
                err("MISSING_MECHANISM_FIELD", f"mechanisms[{idx}].name required")
            layers = mech.get("layers_in_order")
            if not isinstance(layers, list) or len(layers) < 1:
                err("MISSING_MECHANISM_LAYERS", f"mechanisms[{idx}].layers_in_order must list >= 1 layer")
            if not str(mech.get("job", "") or "").strip():
                err("MISSING_MECHANISM_JOB", f"mechanisms[{idx}].job must explain what perceptual/functional job it performs")

    # Originality & anti-plagiarism boundary
    transfers = data.get("what_transfers")
    stays = data.get("what_stays_behind")
    if not isinstance(transfers, list) or not any(str(x).strip() for x in transfers):
        err("MISSING_TRANSFERS", "what_transfers must list >= 1 transferable mechanism/rule")
    if not isinstance(stays, list) or not any(str(x).strip() for x in stays):
        err("MISSING_STAYS_BEHIND", "what_stays_behind must list >= 1 non-transferable asset, brand element, or flaw")

    # Epistemic honesty
    unknowns = data.get("unknowns_not_checked")
    if not isinstance(unknowns, list) or not any(str(x).strip() for x in unknowns):
        err("MISSING_UNKNOWNS", "unknowns_not_checked must name >= 1 honest limit, blind spot, or unchecked surface")

    # Verification plan
    vp = data.get("verification_plan")
    if not isinstance(vp, dict) or not str(vp.get("method", "")).strip() or not str(vp.get("pass_criterion", "")).strip():
        err("MISSING_VERIFICATION_PLAN", "verification_plan must declare 'method' and 'pass_criterion'")

    # Scan serialized text for forbidden placeholders
    raw = json.dumps(data, ensure_ascii=False)
    for m in PLACEHOLDER_RE.finditer(raw):
        err("PLACEHOLDER_FOUND", f"Unfinished placeholder token found in dossier: '{m.group(0)}'")
        break

    return {
        "passed": len(errors) == 0,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Validate a replicate-everything re_dna.json dossier.")
    ap.add_argument("path", help="Path to re_dna.json")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on any error")
    ap.add_argument("--format", choices=("md", "json"), default="md")
    args = ap.parse_args(argv)

    p = Path(args.path)
    if not p.is_file():
        print(f"Error: file not found: {p}", file=sys.stderr)
        return 2

    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"Error: invalid JSON in {p}: {exc}", file=sys.stderr)
        return 1 if args.strict else 0

    if not isinstance(data, dict):
        print("Error: root JSON must be an object", file=sys.stderr)
        return 1 if args.strict else 0

    rep = validate_dossier(data)
    if args.format == "json":
        print(json.dumps(rep, indent=2))
    else:
        status = "PASS" if rep["passed"] else "FAIL"
        print(f"# RE Dossier Validation: {status}")
        print(f"- Errors: {rep['error_count']} | Warnings: {rep['warning_count']}")
        for e in rep["errors"]:
            print(f"- [ERROR] `{e['code']}`: {e['message']}")
        for w in rep["warnings"]:
            print(f"- [WARN] `{w['code']}`: {w['message']}")

    return 1 if (args.strict and not rep["passed"]) else 0


if __name__ == "__main__":
    sys.exit(main())
