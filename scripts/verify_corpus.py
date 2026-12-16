#!/usr/bin/env python3
"""Verify committed corpus XML against the provenance hashes in data/sources.json.

Run at the start of the pipeline and in CI. Checks, for every Cap in
`data/scope_education.json` and both languages:
  * data/sources.json records the Cap/language;
  * the committed XML file exists under corpus/raw/xml/<lang>/;
  * its byte size and SHA-256 match the recorded official values;
  * the extracted JSON (if present) records the same XML SHA-256.

Exit 0 = verified; non-zero = mismatch.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, EXTRACTED, LANG_CODES, ROOT, load_scope, read_json, sha256_file  # noqa: E402


def main() -> int:
    scope = load_scope()
    caps = scope.get("phase1") or []
    sources = read_json(DATA / "sources.json", {}) or {}
    errors: list[str] = []
    checked = 0
    for cap in caps:
        sc = (sources.get("caps") or {}).get(cap)
        if not sc:
            errors.append(f"Cap {cap}: missing from data/sources.json")
            continue
        for lang in LANG_CODES:
            meta = sc.get(lang)
            if not meta:
                errors.append(f"Cap {cap} [{lang}]: missing from data/sources.json")
                continue
            rel = meta.get("xml_file") or ""
            xml_path = ROOT / rel
            if not rel or not xml_path.exists():
                errors.append(f"Cap {cap} [{lang}]: XML file missing: {rel or '(no xml_file)'}")
                continue
            actual_sha = sha256_file(xml_path)
            actual_bytes = xml_path.stat().st_size
            if actual_sha != meta.get("xml_sha256"):
                errors.append(f"Cap {cap} [{lang}]: sha256 mismatch for {rel}: "
                              f"{actual_sha} vs sources.json {meta.get('xml_sha256')}")
            if actual_bytes != meta.get("xml_bytes"):
                errors.append(f"Cap {cap} [{lang}]: byte size mismatch for {rel}: "
                              f"{actual_bytes} vs sources.json {meta.get('xml_bytes')}")
            ext = EXTRACTED / f"cap_{cap}_{lang}.json"
            if ext.exists():
                d = read_json(ext, {}) or {}
                if d.get("xml_sha256") != actual_sha:
                    errors.append(f"Cap {cap} [{lang}]: extracted JSON was built from a different XML "
                                  f"(sha {d.get('xml_sha256')} vs {actual_sha}) — re-run extract_sections.py")
            checked += 1
    if errors:
        print("CORPUS VERIFY FAILED:")
        for e in errors:
            print(" -", e)
        return 1
    print(f"CORPUS VERIFIED: {checked} XML files match data/sources.json (sha256 + size)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
