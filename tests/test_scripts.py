#!/usr/bin/env python3
"""Unit tests for the deterministic pipeline (stdlib unittest).

Run:  python -m unittest discover -s tests -v
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import extract_sections as ex  # noqa: E402
import audit as audit_mod  # noqa: E402
from common import EXTRACTED, FINDINGS, load_scope, read_json  # noqa: E402


class TestRefParsing(unittest.TestCase):
    def test_zh_single(self):
        self.assertEqual(ex.parse_internal_targets("第62(1)(aa)條", "zh-Hant"), [("62", "(1)(aa)")])

    def test_zh_range(self):
        self.assertEqual(ex.parse_internal_targets("第23至26條", "zh-Hant"), [("23", ""), ("26", "")])

    def test_zh_list(self):
        self.assertEqual(ex.parse_internal_targets("第13及15條", "zh-Hant"), [("13", ""), ("15", "")])

    def test_zh_suffix_letter(self):
        self.assertEqual(ex.parse_internal_targets("第5D條", "zh-Hant"), [("5D", "")])

    def test_en_single(self):
        self.assertEqual(ex.parse_internal_targets("section 62(1)(aa);", "en"), [("62", "(1)(aa)")])

    def test_en_range(self):
        self.assertEqual(ex.parse_internal_targets("Sections 40AD to 40BI apply", "en"), [("40AD", ""), ("40BI", "")])

    def test_en_titles_not_parsed(self):
        self.assertEqual(ex.parse_internal_targets("Rules 2000", "en"), [])

    def test_cross_context_zh(self):
        block = "《公司條例》(第622章)第748條所指"
        self.assertTrue(ex.cross_context(block, "第748條", "zh-Hant"))

    def test_cross_context_en(self):
        block = "section 11(b)(ii) of the Education Ordinance (Cap. 279) and"
        self.assertTrue(ex.cross_context(block, "section 11(b)(ii)", "en"))

    def test_cross_context_en_this_ordinance(self):
        block = "sections 23 to 26 of this Ordinance by the Education (Amendment) Ordinance 1993"
        self.assertFalse(ex.cross_context(block, "sections 23 to 26", "en"))


class TestLeanAudit(unittest.TestCase):
    def test_strip_lean_removes_comments_and_strings(self):
        src = '/-! contains sorry -/ def x := "sorry" -- sorry\n'
        stripped = audit_mod.strip_lean(src)
        self.assertNotIn("sorry", stripped)

    def test_forbidden_detected(self):
        src = "theorem t : True := by sorry\n"
        stripped = audit_mod.strip_lean(src)
        self.assertIn("sorry", stripped)


class TestCorpus(unittest.TestCase):
    def test_scope_caps_extracted(self):
        scope = load_scope()
        for cap in scope["phase1"]:
            for lang in ("zh-Hant", "en"):
                p = EXTRACTED / f"cap_{cap}_{lang}.json"
                self.assertTrue(p.exists(), f"missing {p}")
                d = read_json(p)
                self.assertGreater(len(d["sections"]), 0)

    def test_findings_shape(self):
        d = read_json(FINDINGS / "findings.json")
        self.assertIsNotNone(d)
        self.assertIn("findings", d)
        for f in d["findings"][:50]:
            for key in ("id", "class", "cap", "subtype", "triage"):
                self.assertIn(key, f)

    def test_cap279_census_matches_lean_expectation(self):
        d = read_json(EXTRACTED / "cap_279_zh-Hant.json")
        self.assertEqual(len(d["sections"]), 165)
        repealed = [s["num"] for s in d["sections"] if s["reason"] == "repealed"]
        self.assertEqual(repealed, ["4", "7", "7A", "23", "24", "25", "26", "68", "69", "70", "75", "76", "77"])


if __name__ == "__main__":
    unittest.main()
