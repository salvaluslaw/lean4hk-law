#!/usr/bin/env python3
"""End-to-end deterministic pipeline for Lean4HK_Law.

Stages:
  0. verify     committed corpus XML hashes match data/sources.json
  1. extract    XML -> structured JSON (data/extracted)
  2. audit      deterministic detectors -> data/findings (review candidates)
  3. gen_lean   JSON + reviewed snapshot manifest -> Generated/{Data,Checks}.lean
  4. gen_audit  enumerate theorems -> Audit.lean (#print axioms list)
  5. build      lake build (kernel checks)
  6. audit.py   zero-trust lexical scan + exact audit list + axiom audit + parity
  7. report     report/FINDINGS.zh-Hant.md + FINDINGS.en.md + FINDINGS.md（索引）+ summary.json

Downloading an updated official snapshot is deliberately NOT part of the
normal loop: `python scripts/fetch_legislation.py --scope` only stages a
candidate under corpus/staging/; accepting it requires
`--accept-snapshot`, then `python scripts/snapshot_manifest.py --accept`.

Usage:
  python scripts/pipeline.py                 # verify -> extract -> ... -> report
  python scripts/pipeline.py --skip-build
  python scripts/pipeline.py --fetch         # also stage a candidate snapshot (does not commit)
  python scripts/pipeline.py --skip-fetch    # accepted for backwards compatibility (no-op)
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def run(cmd: list[str], env: dict | None = None, timeout: int = 900) -> None:
    print("\n$", " ".join(cmd), flush=True)
    proc = subprocess.run(cmd, cwd=str(ROOT), env=env, timeout=timeout)
    if proc.returncode != 0:
        raise SystemExit(f"stage failed (exit {proc.returncode}): {' '.join(cmd)}")


def lean_env() -> dict:
    env = os.environ.copy()
    elan = Path.home() / ".elan" / "bin"
    if elan.exists():
        env["PATH"] = str(elan) + os.pathsep + env.get("PATH", "")
    return env


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skip-fetch", action="store_true", help="deprecated no-op (fetch is opt-in)")
    ap.add_argument("--fetch", action="store_true", help="stage a candidate snapshot (does not commit)")
    ap.add_argument("--skip-build", action="store_true")
    ap.add_argument("--force-fetch", action="store_true", help="with --fetch: re-download ZIPs")
    args = ap.parse_args()
    py = sys.executable
    run([py, str(SCRIPTS / "verify_corpus.py")])
    if args.fetch:
        cmd = [py, str(SCRIPTS / "fetch_legislation.py"), "--scope"]
        if args.force_fetch:
            cmd.append("--force")
        run(cmd)
    run([py, str(SCRIPTS / "extract_sections.py"), "--all"])
    run([py, str(SCRIPTS / "snapshot_manifest.py")])
    run([py, str(SCRIPTS / "citation_audit.py")])
    run([py, str(SCRIPTS / "gen_lean.py")])
    run([py, str(SCRIPTS / "gen_audit.py")])
    if not args.skip_build:
        run(["lake", "build"], env=lean_env())
        run([py, str(SCRIPTS / "audit.py")])
    run([py, str(SCRIPTS / "report.py")])
    print("\nPIPELINE OK")


if __name__ == "__main__":
    main()
