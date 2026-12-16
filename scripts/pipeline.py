#!/usr/bin/env python3
"""End-to-end deterministic pipeline for Lean4HK_Law.

Stages:
  1. fetch      official HKeL index + ZIP verification + XML extraction
  2. extract    XML -> structured JSON (data/extracted)
  3. audit      deterministic detectors -> data/findings (review candidates)
  4. gen_lean   JSON -> Lean4HKLaw/Generated/{Data,Checks}.lean
  5. build      lake build (kernel checks)
  6. audit.py   zero-trust lexical scan + axiom audit + corpus parity
  7. report     report/FINDINGS.md + data/reports/summary.json

Usage:
  python scripts/pipeline.py                 # full run
  python scripts/pipeline.py --skip-fetch    # reuse cached corpus (normal dev loop)
  python scripts/pipeline.py --skip-build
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
    ap.add_argument("--skip-fetch", action="store_true")
    ap.add_argument("--skip-build", action="store_true")
    ap.add_argument("--force-fetch", action="store_true")
    args = ap.parse_args()
    py = sys.executable
    if not args.skip_fetch:
        cmd = [py, str(SCRIPTS / "fetch_legislation.py"), "--scope"]
        if args.force_fetch:
            cmd.append("--force")
        run(cmd)
    run([py, str(SCRIPTS / "extract_sections.py"), "--all"])
    run([py, str(SCRIPTS / "citation_audit.py")])
    run([py, str(SCRIPTS / "gen_lean.py")])
    if not args.skip_build:
        run(["lake", "build"], env=lean_env())
        run([py, str(SCRIPTS / "audit.py")])
    run([py, str(SCRIPTS / "report.py")])
    print("\nPIPELINE OK")


if __name__ == "__main__":
    main()
