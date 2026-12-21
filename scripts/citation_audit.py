#!/usr/bin/env python3
"""Deterministic detectors over the extracted HKeL corpus (review candidates only).

Detectors
---------
HK-D1  dangling internal reference   — href-less <ref> target section missing
HK-D2  reference to repealed section — internal ref to a section marked repealed
HK-D3  reference to repealed / unknown Cap — href cap_ref target status != InEffect
HK-D4  bilingual divergence (structural / numeric) — zh-Hant vs English
HK-D5  bilingual reference divergence — internal / cap reference sets differ
HK-D6  duplicate section number in one instrument
HK-D7  heading parity between languages

Epistemic discipline (from lawlean / lean-mexican-law):
  These detectors report **review candidates, not verdicts**. Legal
  interpretation and drafting context may make a flag valid or false.
  Every candidate must be read in context by the agent (and, for anything
  published as a finding, by a human lawyer) before it is reported.

Outputs:
  data/citations/citation_edges.json
  data/findings/findings.json
  data/findings/findings.csv
  data/findings/triage_log.json / .csv
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    CITATIONS, DATA, EXTRACTED, FINDINGS, INDEX_DIR, LANG_CODES, atomic_open, current_version, load_scope,
    read_json, write_json,
)
from normalize import numeric_tokens as _normalised_numeric_tokens  # noqa: E402

DETECTOR_VERSION = "0.4.0"
NUM_RE = re.compile(r"\$[\d,]+|\d+(?:\.\d+)?")
HISTORICAL_RE_ZH = re.compile(r"(?:廢除|撤銷|刪除)[^。；]{0,40}$")
HISTORICAL_RE_EN = re.compile(r"repeal(?:ed|s|ing)?[^.;]{0,60}$", re.I)


def snapshot_timestamp() -> str:
    """Return the latest committed XML extraction time, never the wall clock."""
    sources = read_json(DATA / "sources.json", {}) or {}
    timestamps = []
    for cap in (sources.get("caps") or {}).values():
        for lang in LANG_CODES:
            meta = cap.get(lang) or {}
            if meta.get("extracted_at"):
                timestamps.append(meta["extracted_at"])
    if not timestamps:
        raise SystemExit("data/sources.json has no committed XML extraction timestamps")
    return max(timestamps)


def index_status() -> dict[str, dict]:
    """CapNo -> {status, title_en, title_zh} from both cached official lists."""
    out: dict[str, dict] = {}
    en = read_json(INDEX_DIR / "hkel_list_c_all_en.json", {}) or {}
    zh = read_json(INDEX_DIR / "hkel_list_c_all_zh-Hant.json", {}) or {}
    zh_titles = {c.get("CapNo"): c.get("ChapterTitleTraditionalChinese") for c in zh.get("Chapter", []) if c}
    for ch in en.get("Chapter", []):
        if not ch:
            continue
        cap = str(ch.get("CapNo"))
        v = current_version(ch)
        vd = v.get("VersionDate") or {}
        out[cap] = {
            "status": vd.get("statusCategory") or "Unknown",
            "date": (vd.get("value") or "")[:10],
            "title_en": ch.get("ChapterTitleEnglish") or "",
            "title_zh": zh_titles.get(cap) or "",
            "type": ch.get("LegislationType") or "",
        }
    return out


def numeric_tokens(text: str, lang: str = "en") -> Counter:
    """Normalised numeric token multiset (see scripts/normalize.py)."""
    return _normalised_numeric_tokens(text or "", lang)


def load_scope_caps(scope: dict) -> list[str]:
    return list(scope.get("phase1", []))


def load_pair(cap: str) -> dict[str, dict]:
    out = {}
    for lang in LANG_CODES:
        p = EXTRACTED / f"cap_{cap}_{lang}.json"
        if p.exists():
            out[lang] = read_json(p)
    return out


class Findings:
    def __init__(self):
        self.items: list[dict] = []
        self.triage: list[dict] = []
        self._counters: Counter = Counter()
        self._used_ids: set[str] = set()

    def _make_id(self, cls: str, cap: str, section: str | None, subtype: str) -> str:
        slug = f"{cls}-{cap}-{section or 'all'}-{subtype}"
        fid = slug
        n = 1
        while fid in self._used_ids:
            n += 1
            fid = f"{slug}-{n}"
        self._used_ids.add(fid)
        return fid

    def add(self, cls: str, cap: str, section: str | None, subtype: str, detail: dict,
            quote_zh: str = "", quote_en: str = "", triage: str = "candidate",
            triage_note: str = "") -> None:
        self._counters[cls] += 1
        fid = self._make_id(cls, cap, section, subtype)
        self.items.append({
            "id": fid,
            "class": cls,
            "subtype": subtype,
            "cap": cap,
            "section": section,
            "triage": triage,
            "triage_note": triage_note or "detector candidate — needs context review; not a legal conclusion",
            "quote_zh": (quote_zh or "")[:600],
            "quote_en": (quote_en or "")[:600],
            "detail": detail,
        })

    def dismiss(self, cls: str, cap: str, section: str | None, reason: str, detail: dict | None = None) -> None:
        self.triage.append({"class": cls, "cap": cap, "section": section, "decision": "dismissed", "reason": reason, "detail": detail or {}})


def audit_instrument(cap: str, data: dict[str, dict], idx: dict[str, dict], F: Findings, edges_acc: list[dict]) -> None:
    for lang in LANG_CODES:
        d = data.get(lang)
        if not d:
            continue
        sections = d["sections"]
        nums = {s["num"] for s in sections}
        repealed = {s["num"] for s in sections if s["reason"] == "repealed"}
        for s in sections:
            for r in s["refs"]:
                if r["kind"] == "cap_ref":
                    tc = r.get("target_cap") or ""
                    st = idx.get(tc)
                    edges_acc.append({"cap": cap, "lang": lang, "kind": "cap_ref", "source": s["name"], "target_cap": tc,
                                      "target_status": (st or {}).get("status", "Unknown"), "in_source_note": r["in_source_note"]})
                    if not r["in_source_note"]:
                        if st is None:
                            F.add("HK-D3", cap, s["name"], "unknown_cap", {"target_cap": tc, "lang": lang},
                                  quote_zh=r.get("block_text", "")[:300] if lang == "zh-Hant" else "",
                                  quote_en=r.get("block_text", "")[:300] if lang == "en" else "")
                        elif st["status"] != "InEffect":
                            F.add("HK-D3", cap, s["name"], f"target_status_{st['status']}", {
                                      "target_cap": tc, "lang": lang, "target_title_en": st.get("title_en"),
                                      "target_title_zh": st.get("title_zh"), "target_status": st["status"],
                                      "target_date": st.get("date")},
                                  quote_zh=r.get("block_text", "")[:300] if lang == "zh-Hant" else "",
                                  quote_en=r.get("block_text", "")[:300] if lang == "en" else "")
                elif r["kind"] == "internal":
                    tgts = [t.get("section", "")[1:] for t in (r.get("targets") or [])] or [(r.get("target_section") or "")[1:]]
                    ctx = r.get("block_text") or ""
                    for tgt in tgts:
                        exists = tgt in nums
                        edges_acc.append({"cap": cap, "lang": lang, "kind": "internal", "source": s["name"], "target": tgt,
                                          "exists": exists, "target_repealed": tgt in repealed, "in_source_note": r["in_source_note"]})
                        if r["in_source_note"]:
                            continue
                        if not exists:
                            F.add("HK-D1", cap, s["name"], "target_missing",
                                  {"target": "s" + tgt, "lang": lang, "ref_text": r["text"]},
                                  quote_zh=ctx[:300] if lang == "zh-Hant" else "",
                                  quote_en=ctx[:300] if lang == "en" else "")
                        elif tgt in repealed:
                            hist = (HISTORICAL_RE_ZH if lang == "zh-Hant" else HISTORICAL_RE_EN)
                            pos = ctx.find(r["text"])
                            probe = ctx[:pos] if pos > 0 else ""
                            if hist.search(probe):
                                F.dismiss("HK-D2", cap, s["name"], "historical reference in savings/repeal context", {"target": tgt, "lang": lang, "ref_text": r["text"]})
                            else:
                                F.add("HK-D2", cap, s["name"], "target_repealed",
                                      {"target": "s" + tgt, "lang": lang, "ref_text": r["text"]},
                                      quote_zh=ctx[:300] if lang == "zh-Hant" else "",
                                      quote_en=ctx[:300] if lang == "en" else "")
        # HK-D6 duplicate section numbers
        dup = [n for n, c in Counter(s["num"] for s in sections).items() if c > 1]
        if dup:
            F.add("HK-D6", cap, None, "duplicate_section_number", {"nums": dup, "lang": lang})

    zh, en = data.get("zh-Hant"), data.get("en")
    if not (zh and en):
        return
    zsecs = {s["name"]: s for s in zh["sections"]}
    esecs = {s["name"]: s for s in en["sections"]}
    # HK-D4 structural: section-set parity
    only_zh = sorted(set(zsecs) - set(esecs))
    only_en = sorted(set(esecs) - set(zsecs))
    if only_zh or only_en:
        F.add("HK-D4", cap, None, "section_set_divergence", {"only_zh": only_zh, "only_en": only_en})
    for name in sorted(set(zsecs) & set(esecs)):
        z, e = zsecs[name], esecs[name]
        # structural: subsection / paragraph counts
        zsub, esub = z.get("subsections") or [], e.get("subsections") or []
        if zsub != esub:
            F.add("HK-D4", cap, name, "subsection_structure_divergence",
                  {"zh_subsections": zsub, "en_subsections": esub},
                  quote_zh=z["text"][:240], quote_en=e["text"][:240])
        elif z.get("paragraph_count") != e.get("paragraph_count"):
            F.add("HK-D4", cap, name, "paragraph_count_divergence",
                  {"zh_paragraph_count": z.get("paragraph_count"), "en_paragraph_count": e.get("paragraph_count")},
                  quote_zh=z["text"][:240], quote_en=e["text"][:240])
        # heading parity
        if bool(z.get("heading", "").strip()) != bool(e.get("heading", "").strip()):
            F.add("HK-D7", cap, name, "heading_presence_divergence",
                  {"zh_heading": z.get("heading"), "en_heading": e.get("heading")})
        # numeric token divergence (body text only, notes excluded)
        nz = numeric_tokens(z.get("text", ""), "zh-Hant")
        ne = numeric_tokens(e.get("text", ""), "en")
        if nz != ne:
            diff_keys = set(nz - ne) | set(ne - nz)
            # Fail closed unless the numeral and article belong to a known,
            # corresponding noun phrase; an unrelated article is insufficient.
            token_one_style = (
                diff_keys == {"1"}
                and (nz - ne).get("1", 0) == 1
                and not (ne - nz)
                and re.search(r"[一1]名\s*家長", z.get("text", "")) is not None
                and re.search(r"\b(?:a|an)\s+parent\b", e.get("text", ""), re.I) is not None
            )
            if token_one_style:
                F.dismiss("HK-D4", cap, name,
                          "Chinese numeral-one versus an explicit English indefinite article (translation style)",
                          {"only_zh": dict(nz - ne), "only_en": dict(ne - nz)})
            else:
                F.add("HK-D4", cap, name, "numeric_token_divergence",
                      {"only_zh": dict(nz - ne), "only_en": dict(ne - nz),
                       "normaliser": "date/instrument-ref/zh-numeral/en-number/enum-label/ordinal-phrases/or-more v2"},
                      quote_zh=z["text"][:240], quote_en=e["text"][:240])
        # Official XML metadata defect: @name/@value disagrees with displayed <num>.
        for mm in (z.get("subsection_attr_mismatches") or []):
            F.dismiss("HK-D4", cap, name, "official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label",
                      {"lang": "zh-Hant", **mm})
        # HK-D5 reference-set divergence
        def refset(s, kinds):
            vals = set()
            for r in s["refs"]:
                if r["kind"] not in kinds or r["in_source_note"]:
                    continue
                if r["kind"] == "internal":
                    for t in (r.get("targets") or []):
                        vals.add((t.get("section") or "") + (t.get("subref") or ""))
                    if not r.get("targets"):
                        vals.add((r.get("target_section") or "") + (r.get("target_subref") or ""))
                else:
                    vals.add(r.get("target_cap") or "")
            vals.discard("")
            return sorted(vals)

        def ref_target_in_text(target: str, text: str, lang: str) -> bool:
            """Find the same target in a real reference expression, including lists."""
            m = re.fullmatch(r"s([0-9]+[A-Za-z]*)(.*)", target)
            if not m:
                return False
            wanted = (m.group(1), m.group(2))
            item_re = re.compile(r"([0-9]+[A-Za-z]*)((?:\([^)]{1,8}\))*)")
            prefix_re = (re.compile(r"第\s*") if lang == "zh-Hant" else
                         re.compile(r"(?i)\b(?:sections?|ss?\.?|regulations?|rules?|by-?laws?)\s+"))
            connector_re = (re.compile(r"\s*(?:、|，|,|及|和|或|至)\s*第?\s*") if lang == "zh-Hant" else
                            re.compile(r"(?i)\s*(?:,\s*(?:and|or)\b|,|and|or|to)\s*(?:(?:sections?|regulations?|rules?|by-?laws?)\s*)?"))
            for prefix in prefix_re.finditer(text or ""):
                if lang == "zh-Hant" and re.search(
                        r"《[^》]{1,80}》\s*(?:[（(]\s*第\s*[0-9]+[A-Za-z]*\s*章\s*[）)])?\s*"
                        r"(?:第\s*[0-9]+[A-Za-z]*(?:\([^)]{1,8}\))*\s*條\s*"
                        r"(?:(?:、|，|,|及|和|或|至)\s*)?)*$",
                        text[:prefix.start()]):
                    continue
                rest = text[prefix.end():prefix.end() + 240]
                pos = 0
                first = item_re.match(rest, pos)
                if not first:
                    continue
                items = [(first.group(1), first.group(2))]
                pos = first.end()
                while True:
                    connector = connector_re.match(rest, pos)
                    if not connector:
                        break
                    pos = connector.end()
                    # A list may continue with subsection labels belonging to
                    # the preceding section: section 12(2), (3), (4) and (5).
                    sub_only = re.match(r"(?:\([^)]{1,8}\))+", rest[pos:])
                    if sub_only:
                        items.append((items[-1][0], sub_only.group(0)))
                        pos += sub_only.end()
                        continue
                    item = item_re.match(rest, pos)
                    if not item:
                        break
                    items.append((item.group(1), item.group(2)))
                    pos = item.end()
                if lang == "zh-Hant" and not re.match(r"\s*條", rest[pos:]):
                    continue
                if lang == "en":
                    suffix = rest[pos:]
                    internal_context = re.match(
                        r"\s*of\s+(?:this|the\s+present)\s+"
                        r"(?:Ordinance|Orders?|Regulations?|Rules?|By-?laws?)\b", suffix, re.I)
                    external_context = re.match(
                        r"\s*(?:of|under|in|pursuant\s+to)\s+(?:the\s+)?"
                        r"(?:[A-Za-z'(),&-]+\s+){0,12}"
                        r"(?:Ordinance|Orders?|Regulations?|Rules?|By-?laws?)\b", suffix, re.I)
                    if external_context and not internal_context:
                        continue
                if wanted in items:
                    return True
            return False

        zi, ei = refset(z, {"internal"}), refset(e, {"internal"})
        if zi != ei:
            only_zh, only_en = sorted(set(zi) - set(ei)), sorted(set(ei) - set(zi))
            markup_only = all(ref_target_in_text(t, e.get("text", ""), "en") for t in only_zh) and \
                          all(ref_target_in_text(t, z.get("text", ""), "zh-Hant") for t in only_en)
            if markup_only:
                F.dismiss("HK-D5", cap, name,
                          "XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag",
                          {"only_zh": only_zh, "only_en": only_en})
            else:
                F.add("HK-D5", cap, name, "internal_ref_set_divergence",
                      {"only_zh": only_zh, "only_en": only_en},
                      quote_zh=z["text"][:240], quote_en=e["text"][:240])
        zc, ec = refset(z, {"cap_ref"}), refset(e, {"cap_ref"})
        if zc != ec:
            F.add("HK-D5", cap, name, "cap_ref_set_divergence",
                  {"only_zh": sorted(set(zc) - set(ec)), "only_en": sorted(set(ec) - set(zc))},
                  quote_zh=z["text"][:240], quote_en=e["text"][:240])


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with atomic_open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            flat = {k: (json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v) for k, v in r.items()}
            w.writerow(flat)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cap", help="restrict to one Cap")
    args = ap.parse_args()
    scope = load_scope()
    scope_caps = load_scope_caps(scope)
    if not scope_caps:
        raise SystemExit("empty phase-1 scope; refusing to overwrite citation outputs")
    caps = scope_caps
    if args.cap:
        if args.cap not in scope_caps:
            raise SystemExit(f"Cap {args.cap} is outside data/scope_education.json")
        caps = [args.cap]
    pairs = {}
    for cap in caps:
        data = load_pair(cap)
        invalid = [lang for lang in LANG_CODES
                   if not isinstance((data.get(lang) or {}).get("sections"), list)
                   or not data[lang]["sections"]]
        if invalid:
            raise SystemExit(f"Cap {cap} has missing/empty extracted sections for {invalid}; run extract_sections.py --all")
        pairs[cap] = data
    idx = index_status()
    F = Findings()
    edges: list[dict] = []
    audited = []
    for cap in caps:
        data = pairs[cap]
        audit_instrument(cap, data, idx, F, edges)
        audited.append(cap)
        n_by_lang = {lang: len(d["sections"]) for lang, d in data.items()}
        print(f"audited Cap {cap}: sections {n_by_lang}")

    generated = snapshot_timestamp()
    write_json(CITATIONS / "citation_edges.json", {
        "generated_at": generated, "detector_version": DETECTOR_VERSION,
        "scope_caps": audited, "edge_count": len(edges), "edges": edges,
    })
    by_class = Counter(f["class"] for f in F.items)
    out = {
        "generated_at": generated,
        "detector_version": DETECTOR_VERSION,
        "snapshot": {c: {lang: pairs[c][lang].get("doc_date") for lang in LANG_CODES} for c in audited},
        "scope_caps": audited,
        "epistemic_status": "review candidates only — not verdicts, not legal advice; requires context review and, before publication, human legal review",
        "counts": {"findings": len(F.items), "by_class": dict(sorted(by_class.items())), "triage_dismissed": len(F.triage)},
        "findings": F.items,
        "triage_log": F.triage,
    }
    write_json(FINDINGS / "findings.json", out)
    write_json(FINDINGS / "triage_log.json", {"generated_at": out["generated_at"], "items": F.triage})
    write_csv(FINDINGS / "findings.csv", F.items,
              ["id", "class", "subtype", "cap", "section", "triage", "triage_note", "quote_zh", "quote_en", "detail"])
    write_csv(FINDINGS / "triage_log.csv", F.triage, ["class", "cap", "section", "decision", "reason", "detail"])
    print(f"findings: {len(F.items)}  by class: {dict(sorted(by_class.items()))}  dismissed in triage: {len(F.triage)}")
    print("wrote", FINDINGS / "findings.json")


if __name__ == "__main__":
    main()
