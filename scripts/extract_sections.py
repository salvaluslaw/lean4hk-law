#!/usr/bin/env python3
"""Parse official HKeL XML into structured section records.

Input : corpus/raw/xml/{lang}/cap_<CAP>_<version>_<lang>_c.xml
Output: data/extracted/cap_<CAP>_<lang>.json

For every instrument the extractor records:
  * metadata (title, version date, status, XML SHA-256)
  * parts (Part I, II, ... with headings and statuses)
  * sections (name, number, heading, reason/status/startPeriod, text, notes)
  * definitions declared inside the instrument (`<def>` elements)
  * cross-references (`<ref>`) classified as internal / cap_ref / ordinance_ref /
    schedule_ref / other_href, with target parsed where possible, plus a
    `cross_context` flag when the block text immediately before the reference
    names another instrument (e.g. "《公司條例》(第622章)第748條" — the "第748條"
    belongs to Cap. 622, not to the instrument being parsed)
  * schedules (full text + refs)

Usage:
    python scripts/extract_sections.py --all
    python scripts/extract_sections.py --cap 279
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    EXTRACTED, LANG_CODES, NS, RAW_XML, ROOT, load_scope, norm_space, now_iso, read_json, sha256_file, write_json,
)

ZH_REF_RE = re.compile(r"第\s*([0-9]+[A-Z]*[a-z]?)\s*((?:\([^)]{1,8}\))*)\s*條")
ZH_BARE_RE = re.compile(r"^\s*第\s*([0-9]+[A-Z]*[a-z]?)\s*$")
ZH_RANGE_RE = re.compile(
    r"第\s*([0-9]+[A-Z]*[a-z]?)\s*((?:\([^)]{1,8}\))*)\s*(?:及|至|或|和)\s*第?\s*"
    r"([0-9]+[A-Z]*[a-z]?)\s*((?:\([^)]{1,8}\))*)\s*條"
)
EN_REF_RE = re.compile(r"(?<![A-Za-z])(?:sections?|ss?\.?)\s*([0-9]+[A-Z]*[a-z]?)\s*((?:\([^)]{1,8}\))*)", re.I)
CAP_HREF_RE = re.compile(r"^/hk/cap([0-9A-Za-z]+)$")
ORD_HREF_RE = re.compile(r"^/hk/((?:19|20)\d\d)/(\d+)$")
SCHED_ZH_RE = re.compile(r"附表\s*([0-9]+[A-Z]?)")
SCHED_EN_RE = re.compile(r"Schedule\s*([0-9]+[A-Z]?)", re.I)
OTHER_INSTR_ZH_RE = re.compile(r"《[^》]{1,80}》\s*(?:\(?第\s*([0-9]+[A-Z]*)\s*章\)?)?")
OTHER_INSTR_EN_RE = re.compile(r"(?:Ordinance|Regulations|Rules|Order)\b[^.]{0,120}?\(Cap\.?\s*([0-9]+[A-Z]*)\)", re.I)


def tag(el: ET.Element) -> str:
    return el.tag.split("}")[-1]


def text_of(el: ET.Element | None, skip_notes: bool = False) -> str:
    if el is None:
        return ""
    parts: list[str] = []

    def walk(e: ET.Element) -> None:
        t = tag(e)
        if skip_notes and t in ("sourceNote", "editorialNote"):
            if e.tail:
                parts.append(e.tail)
            return
        if e.text:
            parts.append(e.text)
        for c in e:
            walk(c)
        if e.tail:
            parts.append(e.tail)

    walk(el)
    return norm_space("".join(parts))


def notes_of(sec: ET.Element) -> list[str]:
    out = []
    for el in sec.iter():
        if tag(el) in ("sourceNote", "editorialNote"):
            t = text_of(el)
            if t:
                out.append(t)
    return out


def parse_internal_targets(text: str, lang: str) -> list[tuple[str, str]]:
    """Parse href-less references into one or more (num, subref) targets.

    Handles lists and ranges: 「第13及15條」 / 「第23至26條」 / 「第40AD至40BI條」,
    "sections 13 and 15" / "sections 23 to 26" / "Sections 40AD to 40BI".
    """
    txt = (text or "").strip()
    out: list[tuple[str, str]] = []
    if lang == "en":
        m = EN_REF_RE.search(txt)
        if not m:
            return out
        out.append((m.group(1), m.group(2) or ""))
        # list / range continuation after the first number
        rest = txt[m.end():]
        m2 = re.match(r"\s*(?:,|and|to|or)\s*(?:sections?\s*)?([0-9]+[A-Z]*[a-z]?)\s*((?:\([^)]{1,8}\))*)", rest, re.I)
        if m2:
            out.append((m2.group(1), m2.group(2) or ""))
        return out
    mr = ZH_RANGE_RE.search(txt)
    if mr:
        out.append((mr.group(1), mr.group(2) or ""))
        out.append((mr.group(3), mr.group(4) or ""))
        return out
    m = ZH_REF_RE.search(txt)
    if m:
        out.append((m.group(1), m.group(2) or ""))
        return out
    m2 = ZH_BARE_RE.match(txt)
    if m2:
        out.append((m2.group(1), ""))
    return out


def parse_internal(text: str, lang: str) -> tuple[str, str] | None:
    targets = parse_internal_targets(text, lang)
    return targets[0] if targets else None


ZH_CROSS_SUFFIX_RE = re.compile(r"(?:該|上述|前述|有關)(?:條例|規例|規則|命令|法例)\s*$")
EN_INSTR_WORD = re.compile(r"\b(Ordinance|Regulations|Rules|Order)\b")
EN_TITLE_RULES = re.compile(r"^(?:Grant|Subsidized)\s+Schools\s+Provident\s+Fund\s+Rules\s+\d{4}$", re.I)


def cross_context(block: str, ref_text: str, lang: str, is_subsidiary: bool = False) -> bool:
    """True when the reference belongs to another instrument, judged from context.

    Chinese pattern: 「《公司條例》(第622章)第748條」 / 「根據該條例第5D條」,
    and 「本條例第40AX條」 inside subsidiary legislation (本條例 = the principal Ordinance).
    English pattern: 「section 2 of the Post Secondary Colleges Ordinance (Cap. 320)」;
    「of this Ordinance」 stays internal.
    """
    if not ref_text:
        return False
    if lang == "en":
        if re.search(r"\bof\s+that\s+(?:Ordinance|Regulations|Rules|Order)\b", ref_text, re.I):
            return True
        if re.search(r"\bof\s+(?:this|the\s+present)\s+(?:Ordinance|Regulations|Rules|Order)", ref_text, re.I):
            return False
        if re.search(r"\bof\s+Cap\.?\s*\d", ref_text, re.I):
            return True
        if "(Cap" in ref_text or "Cap." in ref_text and re.search(r"\d", ref_text):
            return True
        if re.search(r"\b(?:of|under)\s+(?:the\s+)?(?:[A-Za-z'(),\-]+\s+){0,10}(?:Ordinance|Regulations|Rules|Order)\b", ref_text):
            return True
    if lang != "en" and OTHER_INSTR_ZH_RE.search(ref_text):
        return True
    if lang == "en" and re.search(r"\bof\s+Cap\.?\s*\d", ref_text, re.I):
        return True
    if not block:
        return False
    idx = block.find(ref_text)
    if idx < 0:
        probe = ref_text.split()[0] if ref_text.split() else ref_text
        idx = block.find(probe)
        if idx < 0:
            return False
    prefix = block[:idx]
    suffix = block[idx + len(ref_text):]
    if lang == "en":
        if re.match(r"\s*of\s+(?:this|the\s+present)\s+(?:Ordinance|Regulations|Rules|Order)", suffix, re.I):
            return False
        if re.match(r"\s*of\s+that\s+(?:Ordinance|Regulations|Rules|Order)\b", suffix, re.I):
            return True
        if re.search(r"\bof\s+that\s+(?:Ordinance|Regulations|Rules|Order)\b", suffix[:200], re.I):
            return True
        if re.match(r"\s*(?:of|under|in|pursuant to)\s+(?:the\s+)?(?:[A-Z][A-Za-z'(),\-]+\s+){0,10}(?:Ordinance|Regulations|Rules|Order)\b", suffix):
            return True
        if re.search(r"\bof\s+the\s+Ordinance\b", suffix[:80]):
            return True
        if re.match(r"\s*Cap\.?\s*\d", suffix, re.I):
            return True
        window = suffix[:160]
        if EN_INSTR_WORD.search(window) and ("(Cap" in window or "Cap." in window):
            return True
        if re.search(r"\(Cap\.?\s*\d|Cap\.\s*\d", prefix[-240:]):
            return True
        return False
    if OTHER_INSTR_ZH_RE.search(prefix[-260:]):
        return True
    if ZH_CROSS_SUFFIX_RE.search(prefix[-12:]):
        return True
    if is_subsidiary and re.search(r"(?:本條例|該條例)\s*$", prefix[-8:]):
        return True
    return False


def classify_ref(ref: ET.Element, lang: str, block: str, is_subsidiary: bool = False,
                 text: str | None = None) -> dict:
    t = text_of(ref) if text is None else text
    href = ref.get("href")
    rec = {
        "text": t,
        "href": href,
        "kind": "other",
        "target_cap": None,
        "target_section": None,
        "target_subref": None,
        "targets": [],
        "target_schedule": None,
        "cross_context": False,
        "block_text": block[:600],
    }
    if href:
        m = CAP_HREF_RE.match(href)
        if m:
            rec["kind"] = "cap_ref"
            rec["target_cap"] = m.group(1)
            return rec
        m = ORD_HREF_RE.match(href)
        if m:
            rec["kind"] = "ordinance_ref"
            rec["target_cap"] = f"{m.group(1)}/{m.group(2)}"
            return rec
        rec["kind"] = "other_href"
        return rec
    # href-less reference
    if lang == "zh-Hant" and "附表" in t:
        m = SCHED_ZH_RE.search(t)
        rec["kind"] = "schedule_ref"
        if m:
            rec["target_schedule"] = m.group(1)
        return rec
    if lang == "en" and re.search(r"schedule", t, re.I):
        m = SCHED_EN_RE.search(t)
        rec["kind"] = "schedule_ref"
        if m:
            rec["target_schedule"] = m.group(1)
        return rec
    if lang == "en" and EN_TITLE_RULES.match(t.strip()):
        rec["kind"] = "internal_other"
        return rec
    if lang == "en" and not re.search(r"\d", t):
        rec["kind"] = "internal_other"
        return rec
    parsed_targets = parse_internal_targets(t, lang)
    parsed = parsed_targets[0] if parsed_targets else None
    if parsed:
        num, sub = parsed
        rec["kind"] = "internal"
        rec["target_section"] = "s" + num
        rec["target_subref"] = sub or None
        rec["targets"] = [{"section": "s" + n, "subref": (s or None)} for n, s in parsed_targets]
        rec["cross_context"] = cross_context(block, t, lang, is_subsidiary)
        if rec["cross_context"]:
            rec["kind"] = "internal_cross_context"
        return rec
    rec["kind"] = "internal_other"
    rec["cross_context"] = cross_context(block, t, lang, is_subsidiary)
    return rec


def enclosing_block_text(ref: ET.Element, parent_map: dict) -> tuple[str, str]:
    cur = ref
    while cur in parent_map:
        p = parent_map[cur]
        if tag(p) in ("content", "leadIn", "table", "td", "paragraph", "subsection", "section", "note", "text", "proviso"):
            if tag(p) in ("content", "leadIn", "td", "proviso"):
                return text_of(p, skip_notes=True), tag(p)
        cur = p
    if ref in parent_map:
        return text_of(parent_map[ref], skip_notes=True)[:600], tag(parent_map[ref])
    return "", ""


def section_refs(sec: ET.Element, lang: str, is_subsidiary: bool = False) -> list[dict]:
    parent_map = {c: p for p in sec.iter() for c in p}
    entries: list[tuple[ET.Element | None, dict, ET.Element]] = []
    for ref in sec.iter():
        if tag(ref) != "ref":
            continue
        in_note = False
        cur = ref
        while cur in parent_map:
            if tag(cur) in ("sourceNote", "editorialNote"):
                in_note = True
                break
            cur = parent_map[cur]
        block, block_kind = enclosing_block_text(ref, parent_map)
        rec = classify_ref(ref, lang, block, is_subsidiary)
        rec["in_source_note"] = in_note
        rec["block_kind"] = block_kind
        entries.append((parent_map.get(ref), rec, ref))

    # XML hyperlink fragments: the official XML sometimes splits one reference
    # across two adjacent <ref> elements ("第13及" + "15條", "sections 13 and" +
    # "15"). Merge immediately adjacent sibling fragments whose connecting text
    # is only a conjunction, when the combined text parses as an internal
    # reference and keeps every target parsed alone.
    sep = " " if lang == "en" else ""
    def own_text(el: ET.Element) -> str:
        return norm_space("".join(el.itertext()))
    children_cache: dict[int, list[ET.Element]] = {}
    def adjacent_fragment(a: ET.Element, b: ET.Element) -> bool:
        if a.get("href") is not None or b.get("href") is not None:
            return False
        p = parent_map.get(a)
        if p is None or parent_map.get(b) is not p:
            return False
        ch = children_cache.setdefault(id(p), list(p))
        try:
            ia, ib = ch.index(a), ch.index(b)
        except ValueError:
            return False
        if ib != ia + 1:
            return False
        tail = (a.tail or "").strip()
        if len(tail) > 15:
            return False
        if not tail:
            return True
        return re.fullmatch(r"(?:及|至|或|和|、|,|and|to|or|-)", tail, re.I) is not None
    out: list[dict] = []
    i = 0
    while i < len(entries):
        parent, rec, first_el = entries[i]
        run_recs = [rec]
        run_els = [first_el]
        j = i + 1
        while j < len(entries) and adjacent_fragment(run_els[-1], entries[j][2]):
            run_els.append(entries[j][2])
            run_recs.append(entries[j][1])
            j += 1
        merged_rec = None
        if len(run_els) > 1:
            # rebuild with the visible connecting tails: ref1 + tail1 + ref2 ...
            parts = [own_text(run_els[0])]
            for k, el in enumerate(run_els[1:], start=1):
                tail = (run_els[k - 1].tail or "").strip()
                parts.append(tail)
                parts.append(own_text(el))
            combined = norm_space(" ".join(p for p in parts if p))
            block, block_kind = enclosing_block_text(first_el, parent_map)
            cand = classify_ref(first_el, lang, block, is_subsidiary, text=combined)
            alone_targets = {t.get("section") for r in run_recs if r["kind"] == "internal"
                             for t in (r.get("targets") or [])}
            cand_targets = {t.get("section") for t in (cand.get("targets") or [])}
            if cand["kind"] == "internal" and cand_targets >= alone_targets and (
                    any(r["kind"] == "internal_other" for r in run_recs) or any(r["kind"] != "internal" for r in run_recs)):
                cand["in_source_note"] = all(r.get("in_source_note") for r in run_recs)
                cand["block_kind"] = block_kind
                cand["merged_fragments"] = [r["text"] for r in run_recs]
                merged_rec = cand
        if merged_rec is not None:
            out.append(merged_rec)
            i = j
        else:
            out.append(rec)
            i += 1
    return out


def collect_sections(main: ET.Element):
    """Yield (part_record_or_None, section_el) skipping schedules and annexes."""
    out: list[tuple[dict | None, ET.Element]] = []

    def walk(el: ET.Element, part: dict | None):
        for ch in el:
            t = tag(ch)
            if t == "schedule":
                continue
            if t == "part":
                pnum = ch.find("h:num", NS)
                ph = ch.find("h:heading", NS)
                rec = {
                    "name": ch.get("name"),
                    "num": pnum.get("value") if pnum is not None else None,
                    "heading": text_of(ph) if ph is not None else "",
                    "reason": ch.get("reason"),
                    "startPeriod": ch.get("startPeriod"),
                }
                walk(ch, rec)
            elif t == "section":
                out.append((part, ch))
            else:
                if len(ch):
                    walk(ch, part)

    walk(main, None)
    return out


def section_record(sec: ET.Element, part: dict | None, lang: str, is_subsidiary: bool = False) -> dict:
    parent_map = {c: p for p in sec.iter() for c in p}
    num_el = sec.find("h:num", NS)
    head_el = sec.find("h:heading", NS)
    if head_el is None:
        for el in sec.iter():
            if tag(el) == "heading":
                head_el = el
                break
    num = num_el.get("value") if num_el is not None else None
    if num is None and sec.get("name"):
        m = re.match(r"s(.+)$", sec.get("name"))
        num = m.group(1) if m else sec.get("name")
    subs = []
    sub_attr_mismatches = []
    for sub in sec.iter():
        if tag(sub) == "subsection":
            nm = sub.get("name") or ""
            num_el = sub.find("h:num", NS)
            display = norm_space(text_of(num_el)) if num_el is not None else ""
            label = display.strip("() ")
            if label and re.fullmatch(r"[0-9]+[A-Za-z]*", label):
                if nm and nm != label:
                    # The official XML sometimes carries a wrong @name/@value
                    # attribute while displaying the correct label in <num>.
                    sub_attr_mismatches.append({"attr_name": nm, "display_label": label})
                subs.append(label)
            elif nm:
                subs.append(nm)
    paras = [p.get("name") or "" for p in sec.iter() if tag(p) == "paragraph"]
    defs = []
    for d in sec.iter():
        if tag(d) != "def":
            continue
        terms = [text_of(x) for x in d.iter() if tag(x) == "term"]
        term_en = ""
        for x in d.iter():
            if tag(x) == "term" and x.get("{http://www.w3.org/XML/1998/namespace}lang") == "en":
                term_en = text_of(x)
                break
        defs.append({"term": terms[0] if terms else (d.get("name") or ""), "term_en": term_en,
                     "name": d.get("name"), "text": text_of(d)[:800]})
    refs = section_refs(sec, lang, is_subsidiary)
    sched_refs = []
    return {
        "name": sec.get("name"),
        "num": num,
        "heading": text_of(head_el) if head_el is not None else "",
        "reason": sec.get("reason") or "",
        "status": sec.get("status") or "",
        "startPeriod": sec.get("startPeriod") or "",
        "temporalId": sec.get("temporalId") or "",
        "part": part["name"] if part else None,
        "part_heading": part["heading"] if part else None,
        "subsections": subs,
        "subsection_attr_mismatches": sub_attr_mismatches,
        "paragraph_count": len(paras),
        "text": text_of(sec, skip_notes=True),
        "full_text": text_of(sec),
        "notes": notes_of(sec),
        "defs": defs,
        "refs": refs,
    }


def schedule_records(root: ET.Element, lang: str, is_subsidiary: bool = False) -> list[dict]:
    out = []
    for sch in root.iter():
        if tag(sch) != "schedule":
            continue
        num_el = sch.find("h:num", NS)
        head_el = sch.find("h:heading", NS)
        srefs = []
        for r in sch.iter():
            if tag(r) == "ref":
                srefs.append(classify_ref(r, lang, text_of(sch, skip_notes=True)[:600], is_subsidiary))
        out.append({
            "name": sch.get("name"),
            "num": text_of(num_el) if num_el is not None else "",
            "heading": text_of(head_el) if head_el is not None else "",
            "status": sch.get("reason") or "",
            "startPeriod": sch.get("startPeriod") or "",
            "text": text_of(sch, skip_notes=True),
            "refs": srefs,
        })
    return out


def extract_file(xml_path: Path, lang: str) -> dict:
    raw = xml_path.read_bytes()
    cap_m = re.match(r"cap_([0-9]+[A-Za-z]*)_", xml_path.name)
    cap_from_name = cap_m.group(1) if cap_m else ""
    is_subsidiary = bool(re.search(r"[A-Za-z]", cap_from_name))
    root = ET.fromstring(raw)
    meta = root.find("h:meta", NS)
    def meta_text(name: str) -> str:
        if meta is None:
            return ""
        for el in meta.iter():
            if tag(el) == name:
                return text_of(el)
        return ""
    main = root.find("h:main", NS)
    if main is None:
        raise ValueError(f"no <main> in {xml_path}")
    parts: dict[str, dict] = {}
    sections = []
    for part, sec in collect_sections(main):
        if part and part["name"] not in parts:
            parts[part["name"]] = part
        if sec.get("reason") is None:
            # trailer/blank section placeholders (e.g. after repeals) — keep only if it has content
            if not text_of(sec, skip_notes=True):
                continue
        sections.append(section_record(sec, part, lang, is_subsidiary))
    doc_number = meta_text("docNumber") or xml_path.name.split("_")[1]
    # Deterministic provenance stamp: reuse the fetch timestamp recorded in
    # data/sources.json so that re-running extraction is byte-reproducible for CI.
    src = read_json(ROOT / "data" / "sources.json", {}) or {}
    fetch_meta = ((src.get("caps") or {}).get(cap_from_name) or {}).get(lang, {}) or {}
    return {
        "cap": doc_number,
        "is_subsidiary": is_subsidiary,
        "lang": lang,
        "title": meta_text("docName"),
        "doc_status": meta_text("docStatus"),
        "doc_date": meta_text("date"),
        "doc_type": meta_text("docType"),
        "xml_file": str(xml_path.relative_to(xml_path.parents[4])).replace("\\", "/") if len(xml_path.parents) >= 5 else xml_path.name,
        "xml_sha256": hashlib.sha256(raw).hexdigest(),
        "xml_bytes": len(raw),
        "extracted_at": fetch_meta.get("extracted_at") or "",
        "extractor": "lean4HKLaw/0.1 extract_sections.py",
        "parts": list(parts.values()),
        "sections": sections,
        "schedules": schedule_records(root, lang, is_subsidiary),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--cap", help="Cap number, e.g. 279 or 279A")
    args = ap.parse_args()
    files: list[tuple[Path, str]] = []
    scope_caps = load_scope().get("phase1") or []
    if not scope_caps:
        raise SystemExit("empty phase-1 scope")
    if args.cap and args.cap not in scope_caps:
        raise SystemExit(f"Cap {args.cap} is outside data/scope_education.json")
    caps = [args.cap] if args.cap else scope_caps
    sources = read_json(ROOT / "data" / "sources.json", {}) or {}
    for cap in caps:
        for lang in LANG_CODES:
            meta = (((sources.get("caps") or {}).get(cap) or {}).get(lang))
            if not meta or not meta.get("xml_file"):
                raise SystemExit(f"Cap {cap} [{lang}] missing from data/sources.json")
            rel = meta["xml_file"]
            candidate = ROOT / rel
            try:
                p = candidate.resolve(strict=True)
                expected_dir = (RAW_XML / lang).resolve(strict=True)
            except (OSError, RuntimeError) as exc:
                raise SystemExit(f"cannot resolve Cap {cap} [{lang}] XML {rel}: {exc}") from exc
            if p.parent != expected_dir or not p.name.startswith(f"cap_{cap}_") or p.suffix.lower() != ".xml":
                raise SystemExit(f"Cap {cap} [{lang}] XML is outside its expected directory: {rel}")
            if not meta.get("xml_sha256") or sha256_file(p) != meta["xml_sha256"]:
                raise SystemExit(f"Cap {cap} [{lang}] XML SHA-256 differs from data/sources.json: {rel}")
            files.append((p, lang))
    if not files:
        raise SystemExit("no XML files found; run scripts/fetch_legislation.py first")
    for p, lang in files:
        m = re.match(r"cap_([0-9]+[A-Za-z]*)_", p.name)
        cap = m.group(1)
        rec = extract_file(p, lang)
        out = EXTRACTED / f"cap_{cap}_{lang}.json"
        write_json(out, rec)
        nrefs = sum(len(s["refs"]) for s in rec["sections"])
        ndefs = sum(len(s["defs"]) for s in rec["sections"])
        nrep = sum(1 for s in rec["sections"] if s["reason"] == "repealed")
        print(f"extracted Cap {cap} [{lang}] -> {out.name}: {len(rec['sections'])} sections "
              f"({nrep} repealed), {nrefs} refs, {ndefs} defs, {len(rec['schedules'])} schedules")


if __name__ == "__main__":
    main()
