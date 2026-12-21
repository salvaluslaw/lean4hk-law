#!/usr/bin/env python3
"""Generate Lean data + kernel-checkable theorems from the pinned corpus JSON.

Reads:
  data/scope_education.json
  data/snapshot_manifest.json   <- reviewed expectations (independent of extraction)
  data/sources.json
  data/extracted/cap_<CAP>_<lang>.json
  cached official HKeL index     (only for titles / statuses in Data.lean)

Writes:
  Lean4HKLaw/Generated/Data.lean
  Lean4HKLaw/Generated/Checks.lean
  Lean4HKLaw/Generated/generated_at.txt   (manifest accepted_at, deterministic)

FAIL-FAST: a missing official index, a scope Cap missing from the index, a
missing extracted JSON, or a missing manifest entry is an error — the
generator never silently emits `length = 0`.

DRIFT DETECTION: `Checks.lean` theorems take their expected values from
`data/snapshot_manifest.json`, not from the freshly extracted JSON. If the
official text changes, `Data.lean` changes while `Checks.lean` keeps the
accepted expectations, so `lake build` fails until a reviewer accepts the new
snapshot (`python scripts/snapshot_manifest.py --accept`).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    DATA, EXTRACTED, LEAN_GENERATED, LANG_CODES, internal_ref_edges, load_scope,
    read_json,
)

STATUS_MAP = {
    "InEffect": ".inForce",
    "NoLongerInEffect": ".repealed",
    "NotYetInEffect": ".notYetInEffect",
    "Omitted": ".omitted",
}
MANIFEST = DATA / "snapshot_manifest.json"


def fail(msg: str) -> None:
    raise SystemExit(f"gen_lean.py: {msg}")


def lean_str(s: str) -> str:
    s = s or ""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").replace("\t", " ") + '"'


def ident(cap: str) -> str:
    return cap.replace("-", "_")


def load_index() -> dict:
    """Cap -> metadata from the cached official index. Fails if the index is absent."""
    from common import INDEX_DIR, current_version
    paths = {
        "en": INDEX_DIR / "hkel_list_c_all_en.json",
        "zh-Hant": INDEX_DIR / "hkel_list_c_all_zh-Hant.json",
    }
    for lang, p in paths.items():
        if not p.exists():
            fail(f"official HKeL index missing for {lang}: {p}\n"
                 f"  run: python scripts/fetch_legislation.py --index-only")
    en = read_json(paths["en"], {}) or {}
    zh = read_json(paths["zh-Hant"], {}) or {}
    if not en.get("Chapter") or not zh.get("Chapter"):
        fail("official HKeL index is present but has no Chapter records")
    zt = {c.get("CapNo"): c.get("ChapterTitleTraditionalChinese") for c in zh.get("Chapter", []) if c}
    out = {}
    for ch in en.get("Chapter", []):
        if not ch:
            continue
        v = current_version(ch)
        vd = v.get("VersionDate") or {}
        cap = str(ch.get("CapNo"))
        out[cap] = {
            "titleEn": ch.get("ChapterTitleEnglish") or "",
            "titleZh": zt.get(cap) or "",
            "status": vd.get("statusCategory") or "Unknown",
            "versionDate": (vd.get("value") or "")[:10],
        }
    return out


def load_manifest(caps: list[str]) -> dict:
    if not MANIFEST.exists():
        fail("missing reviewed snapshot manifest data/snapshot_manifest.json\n"
             "  create it with: python scripts/snapshot_manifest.py --accept --note \"...\"")
    m = read_json(MANIFEST, {}) or {}
    mc = m.get("caps") or {}
    for cap in caps:
        if cap not in mc:
            fail(f"snapshot manifest has no entry for scope Cap {cap}")
        for lang in LANG_CODES:
            if not isinstance((mc[cap].get(lang) or {}).get("sections"), int):
                fail(f"snapshot manifest Cap {cap} [{lang}] has no integer section count")
    extra = sorted(set(mc) - set(caps))
    if extra:
        fail(f"snapshot manifest contains caps outside scope: {extra}")
    return m


def gen_data() -> tuple[str, list[str], dict]:
    scope = load_scope()
    caps = scope.get("phase1") or []
    if not caps:
        fail("data/scope_education.json phase1 is empty")
    idx = load_index()
    manifest = load_manifest(caps)
    mcaps = manifest["caps"]

    lines = ["import Lean4HKLaw.Core", "",
             "/-! # Generated data (do not edit by hand — run scripts/gen_lean.py) -/", "",
             "namespace Lean4HKLaw.Generated", "", "open Lean4HKLaw", ""]
    lines.append("/-- Phase-1 scope instruments with official status. -/")
    lines.append("def scopeCaps : List Cap := [")
    for cap in caps:
        m = idx.get(cap)
        if not m:
            fail(f"scope Cap {cap} is missing from the official HKeL index")
        st = STATUS_MAP.get(m["status"], ".unknown")
        if st != STATUS_MAP.get(mcaps[cap].get("status"), ".unknown"):
            print(f"WARNING: Cap {cap} index status {m['status']} != manifest {mcaps[cap].get('status')}",
                  file=sys.stderr)
        lines.append(f"  {{ id := {lean_str(cap)}, titleEn := {lean_str(m['titleEn'])}, titleZh := {lean_str(m['titleZh'])}, "
                     f"status := {st}, versionDate := {lean_str(m['versionDate'])} }},")
    lines.append("]")
    lines.append("")

    checks: list[str] = []
    stats: dict = {}
    pairs: dict[str, dict] = {}
    for cap in caps:
        pair: dict[str, dict] = {}
        for lang in LANG_CODES:
            p = EXTRACTED / f"cap_{cap}_{lang}.json"
            if not p.exists():
                fail(f"missing extracted corpus for scope Cap {cap} [{lang}]: {p}\n"
                     f"  run: python scripts/extract_sections.py --all")
            pair[lang] = read_json(p)
        pairs[cap] = pair
        cid = ident(cap)
        for lang, key in (("zh-Hant", "Zh"), ("en", "En")):
            d = pair[lang]
            nums = [s["num"] for s in d["sections"]]
            lines.append(f"/-- Cap {cap} [{lang}] section numbers ({len(nums)} sections). -/")
            lines.append(f"def cap{cid}Sections{key} : List String := [")
            lines.append("  " + ", ".join(lean_str(n) for n in nums))
            lines.append("]")
            lines.append("")
        if mcaps[cap].get("detail") and "zh-Hant" in pair:
            d = pair["zh-Hant"]
            lines.append(f"/-- Cap {cap} [zh-Hant] sections with headings and statuses. -/")
            lines.append(f"def cap{cid}SectionsDetail : List Section := [")
            for s in d["sections"]:
                lines.append(f"  {{ cap := {lean_str(cap)}, num := {lean_str(s['num'])}, heading := {lean_str(s['heading'])}, "
                             f"reason := {lean_str(s['reason'])}, startPeriod := {lean_str(s['startPeriod'])} }},")
            lines.append("]")
            lines.append("")
            uedges = internal_ref_edges(d)
            lines.append(f"/-- Cap {cap} [zh-Hant] internal references (non-note, single-instrument context). -/")
            lines.append(f"def cap{cid}InternalRefs : List RefEdge := [")
            for src, tgt in uedges:
                lines.append(f"  {{ sourceSec := {lean_str(src)}, target := {lean_str(tgt)} }},")
            lines.append("]")
            lines.append("")
            stats[cap] = {"sections_zh": len(d["sections"]), "internal_edges": len(uedges)}
    lines.append("end Lean4HKLaw.Generated")
    lines.append("")

    # ---------- Checks.lean (expectations come from the reviewed manifest) ----------
    chk = ["import Lean4HKLaw.Core", "import Lean4HKLaw.Generated.Data", "",
           "/-! # Generated kernel checks (do not edit — run scripts/gen_lean.py)",
           "",
           "Expected values in this file come from `data/snapshot_manifest.json`, the",
           "reviewed snapshot manifest — *not* from the freshly extracted corpus. If",\
           "the official text drifts, these `decide` theorems fail the build.", "-/", "",
           "namespace Lean4HKLaw.Generated.Checks", "open Lean4HKLaw", "",
           "set_option maxRecDepth 200000", "set_option maxHeartbeats 800000", ""]
    chk.append(f"/-- {len(caps)} phase-1 instruments in the reviewed manifest. -/")
    chk.append(f"theorem scopeCaps_count : Lean4HKLaw.Generated.scopeCaps.length = {len(caps)} := by decide")
    for cap in caps:
        st = STATUS_MAP.get(mcaps[cap].get("status"), ".unknown")
        nm = "cap" + ident(cap) + "_status"
        chk.append(f"theorem {nm} : capStatus? Lean4HKLaw.Generated.scopeCaps {lean_str(cap)} = some {st} := by decide")
    chk.append("")
    for cap in caps:
        pair = pairs[cap]
        cid = ident(cap)
        exp = mcaps[cap]
        for lang, key in (("zh-Hant", "Zh"), ("en", "En")):
            n = exp[lang]["sections"]
            chk.append(f"theorem cap{cid}_section_count_{key.lower()} : Lean4HKLaw.Generated.cap{cid}Sections{key}.length = {n} := by decide")
        if exp.get("detail") and "zh-Hant" in pair and "en" in pair:
            rep = exp["zh-Hant"].get("repealed") or []
            chk.append(f"theorem cap{cid}_zh_en_section_parity : "
                       f"Lean4HKLaw.Generated.cap{cid}SectionsZh = Lean4HKLaw.Generated.cap{cid}SectionsEn := by decide")
            chk.append(f"/-- Repealed sections of Cap {cap} accepted in the snapshot manifest. -/")
            chk.append(f"theorem cap{cid}_repealed_sections : "
                       f"(Lean4HKLaw.Generated.cap{cid}SectionsDetail.filter Section.isRepealed).map Section.num = "
                       f"[{', '.join(lean_str(x) for x in rep)}] := by decide")
            chk.append(f"theorem cap{cid}_internal_ref_count : "
                       f"Lean4HKLaw.Generated.cap{cid}InternalRefs.length = {exp['zh-Hant'].get('internal_refs', 0)} := by decide")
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
    chk_text = "\n".join(chk)
    (LEAN_GENERATED / "Checks.lean").write_text(chk_text, encoding="utf-8", newline="\n")
    manifest = read_json(MANIFEST, {}) or {}
    (LEAN_GENERATED / "generated_at.txt").write_text(
        (manifest.get("accepted_at") or "unknown") + "\n", encoding="utf-8")
    print("wrote", LEAN_GENERATED / "Data.lean", len(data_src), "chars")
    print("wrote", LEAN_GENERATED / "Checks.lean", len(chk_text), "chars")
    print("stats:", json.dumps(stats))


if __name__ == "__main__":
    main()
