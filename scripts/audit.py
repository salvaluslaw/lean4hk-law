#!/usr/bin/env python3
"""Zero-trust audit for Lean4HK_Law.

1. Lexically scans every tracked `.lean` file (comments and string literals
   stripped) and rejects: sorry, admit, native_decide, custom axiom,
   @[extern, implemented_by, unsafe, partial.
2. Runs `lake env lean Audit.lean` and checks that every reported theorem
   depends only on Lean's three standard axioms (propext, Classical.choice,
   Quot.sound) or on no axioms.
3. Checks that `data/scope_education.json` caps all have extracted JSON and
   that generated Lean files are present.

Exit code 0 = pass; non-zero = fail.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN = ("sorry", "admit", "native_decide", "implemented_by", "unsafe", "partial")
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
LEAN_DIRS = [ROOT / "Lean4HKLaw", ROOT / "Lean4HKLaw.lean", ROOT / "Audit.lean"]


def strip_lean(src: str) -> str:
    """Strip nested block comments, line comments, strings and char literals."""
    out: list[str] = []
    i, n = 0, len(src)
    depth = 0
    in_line = False
    in_str = False
    while i < n:
        ch = src[i]
        nxt = src[i + 1] if i + 1 < n else ""
        if in_line:
            if ch == "\n":
                in_line = False
                out.append("\n")
            i += 1
        elif depth > 0:
            if ch == "/" and nxt == "-":
                depth += 1
                i += 2
            elif ch == "-" and nxt == "/":
                depth -= 1
                i += 2
                if depth == 0:
                    out.append(" ")
            else:
                if ch == "\n":
                    out.append("\n")
                i += 1
        elif in_str:
            if ch == "\\" and i + 1 < n:
                i += 2
            elif ch == '"':
                in_str = False
                out.append('""')
                i += 1
            else:
                if ch == "\n":
                    out.append("\n")
                i += 1
        else:
            if ch == "/" and nxt == "-":
                depth = 1
                i += 2
            elif ch == "-" and nxt == "-":
                in_line = True
                i += 2
            elif ch == '"':
                in_str = True
                i += 1
            elif ch == "'" and i + 2 < n and src[i + 1] != "\\" and src[i + 2] == "'":
                out.append("''")
                i += 3
            else:
                out.append(ch)
                i += 1
    return "".join(out)


def lean_files() -> list[Path]:
    files: list[Path] = []
    for p in LEAN_DIRS:
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            files.extend(sorted(p.rglob("*.lean")))
    return files


def lexical_audit() -> list[str]:
    errors: list[str] = []
    for f in lean_files():
        text = strip_lean(f.read_text(encoding="utf-8"))
        for token in FORBIDDEN:
            if token == "partial":
                pat = re.compile(r"\bpartial\b")
            else:
                pat = re.compile(r"(?<![\w.])" + re.escape(token) + r"\b")
            for m in pat.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                errors.append(f"{f.relative_to(ROOT)}:{line}: forbidden token '{token}'")
        # custom axiom declaration: line starting with / containing 'axiom name :'
        for m in re.finditer(r"(?m)^\s*(?:private\s+|protected\s+)?axiom\b", text):
            line = text.count("\n", 0, m.start()) + 1
            errors.append(f"{f.relative_to(ROOT)}:{line}: custom axiom declaration")
        if "@[extern" in text or "extern " in text and "@[" in text:
            errors.append(f"{f.relative_to(ROOT)}: extern attribute found")
    return errors


def run_axiom_audit() -> list[str]:
    env = os.environ.copy()
    elan_bin = Path.home() / ".elan" / "bin"
    if elan_bin.exists():
        env["PATH"] = str(elan_bin) + os.pathsep + env.get("PATH", "")
    proc = subprocess.run(
        ["lake", "env", "lean", "Audit.lean"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=600,
    )
    out = (proc.stdout or "") + (proc.stderr or "")
    errors: list[str] = []
    if proc.returncode != 0:
        errors.append(f"lake env lean Audit.lean failed (exit {proc.returncode}):\n{out[-2000:]}")
    checked: set[str] = set()
    for m in re.finditer(r"'([^']+)' depends on axioms: \[(.*?)\]", out, re.S):
        name = m.group(1)
        checked.add(name)
        axioms = {a.strip() for a in m.group(2).replace("\n", " ").split(",") if a.strip()}
        bad = axioms - ALLOWED_AXIOMS
        if bad:
            errors.append(f"{name} depends on non-standard axioms: {sorted(bad)}")
    for m in re.finditer(r"'([^']+)' does not depend on any axioms", out):
        checked.add(m.group(1))
    if not checked:
        errors.append("axiom audit produced no #print axioms results")
    else:
        import gen_audit  # local import: scripts/ is on sys.path
        expected = gen_audit.expected_audited_set()
        missing = sorted(expected - checked)
        unexpected = sorted(checked - expected)
        if missing:
            errors.append(f"theorems declared but not axiom-checked: {missing}")
        if unexpected:
            errors.append(f"axiom-checked names that are not declared theorems: {unexpected}")
    print(f"axiom audit: {len(checked)} theorems checked, {len(errors)} problem(s)")
    return errors


def audit_list_check() -> list[str]:
    """Audit.lean must list exactly the theorems declared in the Lean sources."""
    import gen_audit
    expected = gen_audit.expected_audited_set()
    actual = gen_audit.audited_set_from_file()
    errors: list[str] = []
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing:
        errors.append(f"Audit.lean missing #print axioms for: {missing}")
    if extra:
        errors.append(f"Audit.lean lists unknown #print axioms: {extra}")
    if not missing and not extra:
        print(f"audit list: exact set match on {len(actual)} theorems")
    return errors


def parity_check() -> list[str]:
    errors: list[str] = []
    scope = json.loads((ROOT / "data" / "scope_education.json").read_text(encoding="utf-8"))
    for cap in scope.get("phase1", []):
        for lang in ("zh-Hant", "en"):
            p = ROOT / "data" / "extracted" / f"cap_{cap}_{lang}.json"
            if not p.exists():
                errors.append(f"missing extracted corpus: {p.relative_to(ROOT)}")
    manifest_path = ROOT / "data" / "snapshot_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else None
    if not manifest:
        errors.append("missing reviewed snapshot manifest: data/snapshot_manifest.json")
    else:
        for cap in scope.get("phase1", []):
            entry = (manifest.get("caps") or {}).get(cap)
            if not entry:
                errors.append(f"snapshot manifest has no entry for Cap {cap}")
                continue
            for lang in ("zh-Hant", "en"):
                if not (entry.get(lang) or {}).get("sections"):
                    errors.append(f"snapshot manifest Cap {cap} [{lang}] missing section count")
    for rel in ("Lean4HKLaw/Generated/Data.lean", "Lean4HKLaw/Generated/Checks.lean", "Audit.lean"):
        if not (ROOT / rel).exists():
            errors.append(f"missing generated/lean file: {rel}")
    return errors


def main() -> int:
    errors: list[str] = []
    errors += lexical_audit()
    errors += audit_list_check()
    errors += parity_check()
    errors += run_axiom_audit()
    if errors:
        print("AUDIT FAILED:")
        for e in errors:
            print(" -", e)
        return 1
    print("AUDIT PASSED: zero-trust lexical scan + exact audit list + axiom audit + corpus parity")
    return 0


if __name__ == "__main__":
    sys.exit(main())
