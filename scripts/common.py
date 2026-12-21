#!/usr/bin/env python3
"""Shared paths and helpers for the Lean4HK_Law deterministic pipeline.

Python 3.11+ stdlib only. No third-party dependencies.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CORPUS = ROOT / "corpus"
RAW = CORPUS / "raw"
RAW_XML = RAW / "xml"
EXTRACTED = DATA / "extracted"
FINDINGS = DATA / "findings"
CITATIONS = DATA / "citations"
REPORTS = DATA / "reports"
REPORT_DIR = ROOT / "report"
LEAN_GENERATED = ROOT / "Lean4HKLaw" / "Generated"

LIST_URLS = {
    "en": "https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_en.json",
    "zh-Hant": "https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_zh-Hant.json",
}
USER_AGENT = "Mozilla/5.0 (compatible; lean4HKLaw/0.1)"
LANG_CODES = ("zh-Hant", "en")

HKL_NS = "http://www.xml.gov.hk/schemas/hklm/1.0"
NS = {"h": HKL_NS}

SNAPSHOT_PLACEHOLDER = "unknown"


def cache_root() -> Path:
    """Machine-local cache for large official ZIP packs (not synced to Drive)."""
    env = os.environ.get("LEAN4HKLAW_CACHE")
    if env:
        return Path(env)
    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
        return Path(base) / "lean4HKLaw" / "cache"
    return Path.home() / ".cache" / "lean4hk-law"


CACHE = cache_root()
INDEX_DIR = CACHE / "index"
ZIP_DIR = CACHE / "zips"


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def read_json(path: Path | str, default=None):
    p = Path(path)
    if not p.exists():
        return default
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


@contextmanager
def atomic_open(path: Path | str, mode: str = "w", encoding: str = "utf-8", newline: str | None = None):
    """Write in the destination directory and atomically replace on success."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    kwargs = {} if "b" in mode else {"encoding": encoding, "newline": newline}
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(
                mode=mode, dir=p.parent, prefix=p.name + ".", suffix=".tmp", delete=False, **kwargs) as f:
            tmp = Path(f.name)
            yield f
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
    except BaseException:
        if tmp is not None:
            tmp.unlink(missing_ok=True)
        raise


def write_json(path: Path | str, obj) -> None:
    with atomic_open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path | str, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def load_scope() -> dict:
    return read_json(DATA / "scope_education.json", {}) or {}


def norm_space(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def load_index(lang: str):
    """Return the cached official HKeL chapter list JSON for a language."""
    fn = INDEX_DIR / ("hkel_list_c_all_en.json" if lang == "en" else "hkel_list_c_all_zh-Hant.json")
    return read_json(fn)


def index_chapters(lang: str) -> dict[str, dict]:
    """CapNo -> chapter record from the cached official list."""
    data = load_index(lang) or {}
    out: dict[str, dict] = {}
    for ch in data.get("Chapter", []):
        if ch and ch.get("CapNo"):
            out[str(ch["CapNo"])] = ch
    return out


def current_version(ch: dict) -> dict:
    versions = ch.get("Version") or []
    for v in versions:
        vd = v.get("VersionDate") or {}
        if vd.get("isCurrentVersion"):
            return v
    return versions[0] if versions else {}


def status_code_to_kind(status_category: str | None) -> str:
    m = {
        "InEffect": "inForce",
        "NoLongerInEffect": "repealed",
        "NotYetInEffect": "notYetInEffect",
        "Omitted": "omitted",
    }
    return m.get(status_category or "", "unknown")


def internal_ref_edges(section_data: dict) -> list[tuple[str, str]]:
    """Unique (source, target) internal reference edges for one language JSON."""
    edges: list[tuple[str, str]] = []
    for s in section_data.get("sections", []):
        for r in s.get("refs", []):
            if r.get("kind") != "internal" or r.get("in_source_note"):
                continue
            tg = r.get("targets") or ([{"section": r.get("target_section")}] if r.get("target_section") else [])
            for t in tg:
                sec = (t.get("section") or "")[1:]
                if sec:
                    edges.append((s["name"], sec))
    seen: set[tuple[str, str]] = set()
    out: list[tuple[str, str]] = []
    for e in edges:
        if e not in seen:
            seen.add(e)
            out.append(e)
    return out
