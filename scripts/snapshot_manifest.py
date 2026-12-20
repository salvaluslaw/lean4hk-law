#!/usr/bin/env python3
"""Reviewed snapshot manifest — the independent source of expected values.

`data/snapshot_manifest.json` records the section counts, version dates,
repealed lists and internal-reference counts that a reviewer accepted for the
pinned corpus. `scripts/gen_lean.py` generates the Lean `Checks.lean` theorems
from THIS file (not from the freshly extracted JSON), so if the official text
changes and the pipeline is re-run, the Lean build fails until someone
explicitly reviews and accepts the new snapshot.

Usage:
    python scripts/snapshot_manifest.py                 # show drift, exit 1 if different
    python scripts/snapshot_manifest.py --accept --note "reviewed 2026-12-16 HKeL update"
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    DATA, EXTRACTED, LANG_CODES, internal_ref_edges, load_scope, read_json, write_json,
)

MANIFEST = DATA / "snapshot_manifest.json"
DETAIL_CAPS = ("279", "279A", "486")


def build_manifest() -> dict:
    scope = load_scope()
    sources = read_json(DATA / "sources.json", {}) or {}
    caps_out: dict = {}
    for cap in scope.get("phase1", []):
        src_cap = (sources.get("caps") or {}).get(cap)
        if not src_cap:
            raise SystemExit(f"Cap {cap} is in scope but missing from data/sources.json — run fetch_legislation.py --accept-snapshot")
        entry: dict = {"detail": cap in DETAIL_CAPS}
        for lang in LANG_CODES:
            p = EXTRACTED / f"cap_{cap}_{lang}.json"
            if not p.exists():
                raise SystemExit(f"missing extracted corpus {p} — run scripts/extract_sections.py --all")
            d = read_json(p)
            sm = src_cap.get(lang) or {}
            lang_entry = {
                "sections": len(d["sections"]),
                "doc_date": d.get("doc_date") or "",
                "repealed": [s["num"] for s in d["sections"] if s.get("reason") == "repealed"],
                "internal_refs": len(internal_ref_edges(d)),
            }
            entry[lang] = lang_entry
            if lang == "zh-Hant":
                entry["status"] = sm.get("version_status") or "Unknown"
                entry["version_date"] = sm.get("version_date") or ""
        caps_out[cap] = entry
    return {
        "manifest_version": 1,
        "detail_caps": list(DETAIL_CAPS),
        "caps": caps_out,
    }


def compare(old: dict | None, new: dict) -> list[str]:
    diffs: list[str] = []
    if not old:
        return ["no existing manifest"]
    old_caps = old.get("caps") or {}
    new_caps = new.get("caps") or {}
    for cap in sorted(set(old_caps) | set(new_caps)):
        if cap not in old_caps:
            diffs.append(f"Cap {cap}: added")
            continue
        if cap not in new_caps:
            diffs.append(f"Cap {cap}: removed")
            continue
        for key in ("detail", "status", "version_date"):
            if old_caps[cap].get(key) != new_caps[cap].get(key):
                diffs.append(f"Cap {cap}.{key}: {old_caps[cap].get(key)!r} -> {new_caps[cap].get(key)!r}")
        for lang in LANG_CODES:
            o = old_caps[cap].get(lang) or {}
            n = new_caps[cap].get(lang) or {}
            for key in ("sections", "doc_date", "repealed", "internal_refs"):
                if o.get(key) != n.get(key):
                    diffs.append(f"Cap {cap}[{lang}].{key}: {o.get(key)!r} -> {n.get(key)!r}")
    return diffs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--accept", action="store_true", help="write the accepted manifest")
    ap.add_argument("--note", default="", help="review note recorded with the accepted manifest")
    ap.add_argument("--reviewer", default="lean4hk-law (agent review via snapshot_manifest.py --accept)")
    args = ap.parse_args()
    new = build_manifest()
    old = read_json(MANIFEST)
    diffs = compare(old, new)
    if diffs:
        print("snapshot drift:")
        for d in diffs:
            print(" -", d)
    else:
        print("snapshot matches data/snapshot_manifest.json")
    if not args.accept:
        if diffs:
            print("\nReview the official text, then run:\n  python scripts/snapshot_manifest.py --accept --note \"...\"")
            return 1
        return 0
    new["accepted_at"] = date.today().isoformat()
    new["accepted_by"] = args.reviewer
    new["note"] = args.note or (old or {}).get("note", "")
    write_json(MANIFEST, new)
    print(f"accepted -> {MANIFEST} ({len(new['caps'])} caps)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
