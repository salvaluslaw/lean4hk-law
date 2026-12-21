#!/usr/bin/env python3
"""Fetch official Hong Kong e-Legislation (HKeL) open data.

Downloads:
  * the official chapter index JSON (en and zh-Hant)
  * the official ZIP pack(s) that contain the requested Cap numbers
  * extracts the current-version XML of each requested Cap

Every ZIP is verified against the size and SHA-256 published in the official
index before any XML is extracted.

Usage:
    python scripts/fetch_legislation.py --scope          # phase-1 education scope
    python scripts/fetch_legislation.py --caps 279,279A
    python scripts/fetch_legislation.py --index-only
    python scripts/fetch_legislation.py --status         # print cached index summary
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    CACHE, INDEX_DIR, LANG_CODES, LIST_URLS, RAW_XML, USER_AGENT, ZIP_DIR,
    atomic_open, current_version, index_chapters, load_scope, now_iso, read_json,
    sha256_file, write_json,
)

INDEX_FILENAMES = {
    "en": "hkel_list_c_all_en.json",
    "zh-Hant": "hkel_list_c_all_zh-Hant.json",
}
SOURCES_FILE = Path(__file__).resolve().parent.parent / "data" / "sources.json"
ROOT = SOURCES_FILE.parent.parent
STAGING_XML = ROOT / "corpus" / "staging" / "xml"
STAGING_SOURCES = ROOT / "data" / "staging" / "sources_candidate.json"
MAX_MEMBER_BYTES = 64 * 1024 * 1024
MAX_TOTAL_XML_BYTES = 256 * 1024 * 1024
MAX_ZIP_MEMBERS = 200_000


def download(url: str, dest: Path, timeout: int = 300) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    n = 0
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as r, open(part, "wb") as f:
        while True:
            block = r.read(1 << 20)
            if not block:
                break
            f.write(block)
            n += len(block)
    os.replace(part, dest)
    print(f"  downloaded {dest.name}: {n} bytes in {time.time() - t0:.1f}s", file=sys.stderr)
    return n


def fetch_index(lang: str, force: bool = False, offline: bool = False) -> dict:
    dest = INDEX_DIR / INDEX_FILENAMES[lang]
    if force or not dest.exists():
        if offline:
            raise SystemExit(f"offline mode: cached index {dest.name} is missing or refresh was requested; refusing to download")
        download(LIST_URLS[lang], dest, timeout=120)
    data = read_json(dest)
    if not data or "Chapter" not in data:
        raise SystemExit(f"index {dest} is not a valid HKeL list JSON")
    return data


def zip_meta_by_name(lang: str) -> dict[str, dict]:
    """ZIP filename -> official DataResource metadata (url, sha256, fileSize)."""
    data = read_json(INDEX_DIR / INDEX_FILENAMES[lang]) or {}
    out: dict[str, dict] = {}
    for ds in data.get("DataSet", []):
        dr = ds.get("DataResource") or {}
        url = dr.get("url", "")
        if url.endswith(".zip"):
            out[os.path.basename(url)] = dr
    return out


def ensure_zip(url: str, meta: dict, force: bool = False, offline: bool = False) -> tuple[Path, dict]:
    """Download (if needed) and verify a ZIP against official size + SHA-256."""
    name = os.path.basename(url)
    dest = ZIP_DIR / name
    ok = False
    if dest.exists() and not force:
        if dest.stat().st_size == meta.get("fileSize"):
            actual = sha256_file(dest).upper()
            ok = actual == (meta.get("sha256") or "").upper()
    if not ok:
        if offline:
            raise SystemExit(
                f"offline mode: cached ZIP {name} is missing, invalid, or --force was requested; refusing to download"
            )
        print(f"  cached {name} unavailable or failed verification; downloading", file=sys.stderr)
        download(url, dest, timeout=600)
    actual = sha256_file(dest).upper()
    size = dest.stat().st_size
    expected_sha = (meta.get("sha256") or "").upper()
    if size != meta.get("fileSize") or actual != expected_sha:
        raise SystemExit(
            f"ZIP verification failed for {name}: size {size} vs {meta.get('fileSize')}, sha {actual} vs {expected_sha}"
        )
    return dest, {"url": url, "sha256_official": expected_sha, "sha256_actual": actual,
                  "bytes": size, "fileDate": meta.get("fileDate"), "verified": True}


def find_member(zf: zipfile.ZipFile, cap: str, lang: str, filename: str) -> str | None:
    candidates = [m for m in zf.namelist() if m.endswith("/" + filename) or m == filename]
    if candidates:
        return sorted(candidates)[-1]
    pat = re.compile(rf"(?:^|/)cap_{re.escape(cap)}_{re.escape(lang)}_c/cap_{re.escape(cap)}_\d+_{re.escape(lang)}_c\.xml$")
    for m in zf.namelist():
        if pat.search(m):
            return m
    return None


def accept_staged(caps: list[str]) -> dict:
    """Promote exactly the reviewed staging bytes after a complete preflight."""
    candidate = read_json(STAGING_SOURCES)
    if not isinstance(candidate, dict):
        raise SystemExit("no reviewed staging sources; run fetch_legislation.py --scope first")
    committed = read_json(SOURCES_FILE, {}) or {}
    promoted = json.loads(json.dumps(committed))
    promoted.setdefault("caps", {})
    plan: list[tuple[Path, Path, bytes]] = []
    for cap in caps:
        for lang in LANG_CODES:
            meta = (((candidate.get("caps") or {}).get(cap) or {}).get(lang))
            if not isinstance(meta, dict):
                raise SystemExit(f"staging metadata missing for Cap {cap} [{lang}]; nothing committed")
            rel = meta.get("xml_file") or ""
            name = Path(rel).name
            expected = f"corpus/raw/xml/{lang}/{name}"
            if (rel != expected or not name.startswith(f"cap_{cap}_") or not name.endswith(".xml")):
                raise SystemExit(f"unsafe staging XML path for Cap {cap} [{lang}]: {rel}")
            src = STAGING_XML / lang / name
            if not src.is_file():
                raise SystemExit(f"staged XML missing for Cap {cap} [{lang}]: {src}; nothing committed")
            data = src.read_bytes()
            if (len(data) != meta.get("xml_bytes")
                    or hashlib.sha256(data).hexdigest() != meta.get("xml_sha256")):
                raise SystemExit(f"staged XML hash/size mismatch for Cap {cap} [{lang}]; nothing committed")
            dest = RAW_XML / lang / name
            plan.append((src, dest, data))
            promoted["caps"].setdefault(cap, {})[lang] = meta
    for key in ("pipeline", "index", "zips"):
        if key in candidate:
            promoted[key] = candidate[key]

    backups = {dest: (dest.read_bytes() if dest.exists() else None) for _, dest, _ in plan}
    sources_backup = SOURCES_FILE.read_bytes() if SOURCES_FILE.exists() else None
    try:
        for _, dest, data in plan:
            with atomic_open(dest, "wb") as f:
                f.write(data)
        write_json(SOURCES_FILE, promoted)
    except BaseException:
        for dest, old in backups.items():
            if old is None:
                dest.unlink(missing_ok=True)
            else:
                with atomic_open(dest, "wb") as f:
                    f.write(old)
        if sources_backup is None:
            SOURCES_FILE.unlink(missing_ok=True)
        else:
            with atomic_open(SOURCES_FILE, "wb") as f:
                f.write(sources_backup)
        raise
    return promoted


def extract_caps(caps: list[str], force: bool = False, accept: bool = False, offline: bool = False) -> dict:
    """Fetch ZIPs and extract XML.

    Default (accept=False): download and verify, then write candidate XML to
    `corpus/staging/xml/` and metadata to `data/staging/sources_candidate.json`.
    The committed corpus and `data/sources.json` are NOT touched — accepting an
    updated official snapshot is a separate, explicit step
    (`--accept-snapshot`), followed by `python scripts/snapshot_manifest.py --accept`.
    """
    if accept:
        return accept_staged(caps)
    sources = read_json(STAGING_SOURCES, {}) or {}
    sources.setdefault("caps", {})
    sources.setdefault("index", {})
    sources.setdefault("zips", {})
    sources["pipeline"] = "lean4HKLaw/0.1 fetch_legislation.py"

    for lang in LANG_CODES:
        idx = fetch_index(lang, force=force or not offline, offline=offline)
        sources["index"][lang] = {
            "url": LIST_URLS[lang],
            "local_file": INDEX_FILENAMES[lang],
            "sha256": sha256_file(INDEX_DIR / INDEX_FILENAMES[lang]),
            "updatedDateTime": idx.get("UpdatedDateTime"),
            "pointOfTime": idx.get("pointOfTime"),
            "chapters": len(idx.get("Chapter", [])),
            "fetched_at": now_iso(),
        }

    for lang in LANG_CODES:
        chapters = index_chapters(lang)
        zm = zip_meta_by_name(lang)
        outdir = STAGING_XML / lang
        outdir.mkdir(parents=True, exist_ok=True)
        # group by zip url
        by_zip: dict[str, list[tuple[str, dict]]] = {}
        for cap in caps:
            ch = chapters.get(cap)
            if not ch:
                raise SystemExit(f"Cap {cap} not in {lang} index; refusing to produce an incomplete snapshot")
            ver = current_version(ch)
            vd = ver.get("VersionDate") or {}
            if not vd.get("isCurrentVersion"):
                print(f"  WARNING: Cap {cap} ({lang}) has no current version; using {ver.get('FileName')}", file=sys.stderr)
            url = ver.get("DataResourceUrl")
            if not url:
                raise SystemExit(f"Cap {cap} ({lang}) has no DataResourceUrl; refusing an incomplete snapshot")
            by_zip.setdefault(url, []).append((cap, {"chapter": ch, "version": ver}))
        total_xml_bytes = 0
        for url, items in by_zip.items():
            meta = zm.get(os.path.basename(url)) or {}
            if not meta:
                raise SystemExit(f"ZIP {url} not described in official index")
            zpath, zinfo = ensure_zip(url, meta, force=force, offline=offline)
            zinfo.update({"extracted_at": now_iso()})
            sources["zips"][os.path.basename(url)] = zinfo
            with zipfile.ZipFile(zpath) as zf:
                if len(zf.infolist()) > MAX_ZIP_MEMBERS:
                    raise SystemExit(f"ZIP {zpath.name} has too many members")
                for cap, it in items:
                    ch = it["chapter"]; ver = it["version"]; vd = ver.get("VersionDate") or {}
                    fname = ver.get("FileName") or ""
                    member = find_member(zf, cap, lang, fname)
                    if not member:
                        raise SystemExit(f"member not found for Cap {cap} ({lang}) in {zpath.name}")
                    info = zf.getinfo(member)
                    if info.file_size > MAX_MEMBER_BYTES:
                        raise SystemExit(f"ZIP member too large for Cap {cap} ({lang}): {info.file_size} bytes")
                    total_xml_bytes += info.file_size
                    if total_xml_bytes > MAX_TOTAL_XML_BYTES:
                        raise SystemExit(f"selected XML exceeds {MAX_TOTAL_XML_BYTES} bytes for {lang}")
                    data = zf.read(member)
                    if len(data) != info.file_size or len(data) > MAX_MEMBER_BYTES:
                        raise SystemExit(f"ZIP member size changed while reading Cap {cap} ({lang})")
                    dest = outdir / os.path.basename(member)
                    if force or not dest.exists() or dest.read_bytes() != data:
                        with atomic_open(dest, "wb") as f:
                            f.write(data)
                    title = (ch.get("ChapterTitleTraditionalChinese") if lang == "zh-Hant" else ch.get("ChapterTitleEnglish")) or ""
                    sources["caps"].setdefault(cap, {})[lang] = {
                        "title": title,
                        "legislation_type": ch.get("LegislationType"),
                        "principal_ordinance": ch.get("PrincipalOrdinance"),
                        "version_status": vd.get("statusCategory"),
                        "version_date": (vd.get("value") or "")[:10],
                        "web": ver.get("Web"),
                        "zip": zpath.name,
                        "member": member,
                        "xml_file": f"corpus/raw/xml/{lang}/{dest.name}",
                        "xml_sha256": hashlib.sha256(data).hexdigest(),
                        "xml_bytes": len(data),
                        "extracted_at": now_iso(),
                    }
                    print(f"  ok Cap {cap} [{lang}] {dest.name} ({len(data)} bytes) -> staging")
    write_json(STAGING_SOURCES, sources)
    return sources


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scope", action="store_true", help="fetch phase-1 scope caps from data/scope_education.json")
    ap.add_argument("--caps", help="comma-separated Cap numbers, e.g. 279,279A")
    ap.add_argument("--index-only", action="store_true", help="download/verify index JSON only")
    ap.add_argument("--force", action="store_true", help="re-download ZIPs and re-extract XML")
    ap.add_argument("--offline", action="store_true", help="reuse cached official index and ZIPs")
    ap.add_argument("--accept-snapshot", action="store_true",
                    help="explicitly accept the fetched XML as the committed corpus and update data/sources.json")
    ap.add_argument("--status", action="store_true", help="print cached index summary")
    args = ap.parse_args()

    if args.status:
        for lang in LANG_CODES:
            ch = index_chapters(lang)
            print(f"{lang}: {len(ch)} chapters cached")
        src = read_json(SOURCES_FILE, {}) or {}
        for z, info in (src.get("zips") or {}).items():
            print(f"  zip {z}: {info.get('bytes')} bytes verified={info.get('verified')}")
        return

    if args.index_only:
        for lang in LANG_CODES:
            fetch_index(lang, force=args.force or not args.offline, offline=args.offline)
        print("index ok:", ", ".join(str(INDEX_DIR / INDEX_FILENAMES[l]) for l in LANG_CODES))
        return
    caps: list[str] = []
    if args.scope:
        caps = list(load_scope().get("phase1", []))
    if args.caps:
        caps = [c.strip() for c in args.caps.split(",") if c.strip()]
    if not caps:
        raise SystemExit("nothing to fetch: pass --scope, --caps, or --index-only")
    extract_caps(sorted(set(caps)), force=args.force, accept=args.accept_snapshot, offline=args.offline)
    if args.accept_snapshot:
        print("committed corpus + data/sources.json updated ->", SOURCES_FILE)
        print("next: review the diff, then run `python scripts/snapshot_manifest.py --accept --note \"...\"`")
    else:
        print("candidate snapshot staged ->", STAGING_SOURCES)
        print("nothing committed; review corpus/staging/xml, then re-run with --accept-snapshot to commit")


if __name__ == "__main__":
    main()
