#!/usr/bin/env python3
"""Generate Lean data + kernel-checkable theorems from the pinned corpus JSON.

Reads:
  data/scope_education.json
  data/sources.json
  data/extracted/cap_<CAP>_<lang>.json

Writes:
  Lean4HKLaw/Generated/Data.lean
  Lean4HKLaw/Generated/Checks.lean

The generated theorems are checked by the Lean kernel (`decide`), so a change
in the pinned corpus that breaks one of them fails `lake build`.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    EXTRACTED, LEAN_GENERATED, LANG_CODES, load_scope, now_iso, read_json,
    status_code_to_kind,
)

DETAIL_CAPS = ("279", "279A")   # full section + reference tables in Lean
STATUS_MAP = {
    "InEffect": ".inForce",
    "NoLongerInEffect": ".repealed",
    "NotYetInEffect": ".notYetInEffect",
    "Omitted": ".omitted",
}


def lean_str(s: str) -> str:
    s = s or ""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").replace("\t", " ") + '"'


def ident(cap: str) -> str:
    return cap.replace("-", "_")


def load_index() -> dict:
    """Cap -> metadata from data/sources.json plus the cached official index."""
    from common import INDEX_DIR
    en = read_json(INDEX_DIR / "hkel_list_c_all_en.json", {}) or {}
    zh = read_json(INDEX_DIR / "hkel_list_c_all_zh-Hant.json", {}) or {}
    zt = {c.get("CapNo"): c.get("ChapterTitleTraditionalChinese") for c in zh.get("Chapter", []) if c}
    out = {}
    for ch in en.get("Chapter", []):
        if not ch:
            continue
        v = (ch.get("Version") or [{}])[0]
        vd = v.get("VersionDate") or {}
        cap = str(ch.get("CapNo"))
        out[cap] = {
            "titleEn": ch.get("ChapterTitleEnglish") or "",
            "titleZh": zt.get(cap) or "",
            "status": vd.get("statusCategory") or "Unknown",
            "versionDate": (vd.get("value") or "")[:10],
        }
    return out


def gen_data() -> tuple[str, list[str], dict]:
    scope = load_scope()
    caps = scope.get("phase1", [])
    idx = load_index()
    lines = ["import Lean4HKLaw.Core", "",
             "/-! # Generated data (do not edit by hand — run scripts/gen_lean.py) -/", "",
             "namespace Lean4HKLaw.Generated", "", "open Lean4HKLaw", ""]
    lines.append("/-- Phase-1 scope instruments with official status. -/")
    lines.append("def scopeCaps : List Cap := [")
    for cap in caps:
        m = idx.get(cap)
        if not m:
            continue
        st = STATUS_MAP.get(m["status"], ".unknown")
        lines.append(f"  {{ id := {lean_str(cap)}, titleEn := {lean_str(m['titleEn'])}, titleZh := {lean_str(m['titleZh'])}, "
                     f"status := {st}, versionDate := {lean_str(m['versionDate'])} }},")
    lines.append("]")
    lines.append("")
    checks: list[str] = []
    stats = {}
    for cap in caps:
        pair = {}
        for lang in LANG_CODES:
            p = EXTRACTED / f"cap_{cap}_{lang}.json"
            if p.exists():
                pair[lang] = read_json(p)
        if not pair:
            continue
        cid = ident(cap)
        for lang, key in (("zh-Hant", "Zh"), ("en", "En")):
            d = pair.get(lang)
            if not d:
                continue
            nums = [s["num"] for s in d["sections"]]
            lines.append(f"/-- Cap {cap} [{lang}] section numbers ({len(nums)} sections). -/")
            lines.append(f"def cap{cid}Sections{key} : List String := [")
            lines.append("  " + ", ".join(lean_str(n) for n in nums))
            lines.append("]")
            lines.append("")
        if cap in DETAIL_CAPS and "zh-Hant" in pair:
            d = pair["zh-Hant"]
            lines.append(f"/-- Cap {cap} [zh-Hant] sections with headings and statuses. -/")
            lines.append(f"def cap{cid}SectionsDetail : List Section := [")
            for s in d["sections"]:
                lines.append(f"  {{ cap := {lean_str(cap)}, num := {lean_str(s['num'])}, heading := {lean_str(s['heading'])}, "
                             f"reason := {lean_str(s['reason'])}, startPeriod := {lean_str(s['startPeriod'])} }},")
            lines.append("]")
            lines.append("")
            edges = []
            for s in d["sections"]:
                for r in s["refs"]:
                    if r["kind"] != "internal" or r["in_source_note"]:
                        continue
                    tg = r.get("targets") or ([{"section": r.get("target_section")}] if r.get("target_section") else [])
                    for t in tg:
                        sec = (t.get("section") or "")[1:]
                        if sec:
                            edges.append((s["name"], sec))
            # unique edges, keep order
            seen = set(); uedges = []
            for e in edges:
                if e not in seen:
                    seen.add(e); uedges.append(e)
            lines.append(f"/-- Cap {cap} [zh-Hant] internal references (non-note, single-instrument context). -/")
            lines.append(f"def cap{cid}InternalRefs : List RefEdge := [")
            for src, tgt in uedges:
                lines.append(f"  {{ sourceSec := {lean_str(src)}, target := {lean_str(tgt)} }},")
            lines.append("]")
            lines.append("")
            stats[cap] = {"sections_zh": len(d["sections"]), "internal_edges": len(uedges)}
    lines.append("end Lean4HKLaw.Generated")
    lines.append("")
    # ---------- Checks.lean ----------
    chk = ["import Lean4HKLaw.Core", "import Lean4HKLaw.Generated.Data", "",
           "/-! # Generated kernel checks (do not edit — run scripts/gen_lean.py) -/", "",
           "namespace Lean4HKLaw.Generated.Checks", "open Lean4HKLaw", "",
           "set_option maxRecDepth 200000", "set_option maxHeartbeats 800000", ""]
    chk.append(f"/-- {len([c for c in caps if c in idx])} phase-1 instruments in the pinned census. -/")
    chk.append(f"theorem scopeCaps_count : Lean4HKLaw.Generated.scopeCaps.length = {len([c for c in caps if c in idx])} := by decide")
    for cap in caps:
        m = idx.get(cap)
        if not m:
            continue
        st = STATUS_MAP.get(m["status"], ".unknown")
        nm = "cap" + ident(cap) + "_status"
        chk.append(f"theorem {nm} : capStatus? Lean4HKLaw.Generated.scopeCaps {lean_str(cap)} = some {st} := by decide")
    chk.append("")
    for cap in caps:
        pair = {}
        for lang in LANG_CODES:
            p = EXTRACTED / f"cap_{cap}_{lang}.json"
            if p.exists():
                pair[lang] = read_json(p)
        if not pair:
            continue
        cid = ident(cap)
        for lang, key in (("zh-Hant", "Zh"), ("en", "En")):
            d = pair.get(lang)
            if not d:
                continue
            nums = [s["num"] for s in d["sections"]]
            chk.append(f"theorem cap{cid}_section_count_{key.lower()} : Lean4HKLaw.Generated.cap{cid}Sections{key}.length = {len(nums)} := by decide")
        if cap in DETAIL_CAPS:
            d = pair.get("zh-Hant"); de = pair.get("en")
            if d and de:
                chk.append(f"theorem cap{cid}_zh_en_section_parity : "
                           f"Lean4HKLaw.Generated.cap{cid}SectionsZh = Lean4HKLaw.Generated.cap{cid}SectionsEn := by decide")
                rep = [s["num"] for s in d["sections"] if s["reason"] == "repealed"]
                chk.append(f"/-- Repealed sections of Cap {cap} as marked in the official XML. -/")
                chk.append(f"theorem cap{cid}_repealed_sections : "
                           f"(Lean4HKLaw.Generated.cap{cid}SectionsDetail.filter Section.isRepealed).map Section.num = "
                           f"[{', '.join(lean_str(x) for x in rep)}] := by decide")
                chk.append(f"theorem cap{cid}_no_dangling_internal_refs : "
                           f"danglingTargets (Lean4HKLaw.Generated.cap{cid}SectionsDetail.map Section.num) "
                           f"Lean4HKLaw.Generated.cap{cid}InternalRefs = [] := by decide")
                chk.append(f"theorem cap{cid}_no_repealed_internal_targets : "
                           f"repealedTargets Lean4HKLaw.Generated.cap{cid}SectionsDetail "
                           f"Lean4HKLaw.Generated.cap{cid}InternalRefs = [] := by decide")
        chk.append("")
    chk.append("end Lean4HKLaw.Generated.Checks")
    chk.append("")
    return "\n".join(lines), chk, stats


def main() -> None:
    data_src, chk, stats = gen_data()
    LEAN_GENERATED.mkdir(parents=True, exist_ok=True)
    (LEAN_GENERATED / "Data.lean").write_text(data_src, encoding="utf-8", newline="\n")
    (LEAN_GENERATED / "Checks.lean").write_text("\n".join(chk), encoding="utf-8", newline="\n")
    (LEAN_GENERATED / "generated_at.txt").write_text(now_iso() + "\n", encoding="utf-8")
    print("wrote", LEAN_GENERATED / "Data.lean", len(data_src), "chars")
    print("wrote", LEAN_GENERATED / "Checks.lean", len("\n".join(chk)), "chars")
    print("stats:", json.dumps(stats))


if __name__ == "__main__":
    main()
