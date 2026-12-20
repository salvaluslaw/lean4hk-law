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
import gen_audit  # noqa: E402
import gen_lean  # noqa: E402
import normalize as nz  # noqa: E402
import snapshot_manifest  # noqa: E402
from common import EXTRACTED, FINDINGS, load_scope, read_json  # noqa: E402

NSDECL = 'xmlns:h="http://www.xml.gov.hk/schemas/hklm/1.0"'
FIXTURES = ROOT / "tests" / "fixtures" / "triage_cases.json"


class TestRefParsing(unittest.TestCase):
    def test_en_that_ordinance_cross_context(self):
        block = "a person appointed under section 44A, 59O or 59Q of that Ordinance to be the guardian of that individual; or"
        self.assertTrue(ex.cross_context(block, "section 44A , 59O or 59Q", "en"))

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


class TestNormalizerFixtures(unittest.TestCase):
    def test_labelled_cases(self):
        data = read_json(FIXTURES)
        self.assertIsNotNone(data)
        for c in data["cases"]:
            z = nz.numeric_tokens(c["zh"], "zh-Hant")
            e = nz.numeric_tokens(c["en"], "en")
            self.assertEqual(z == e, c["expect_equal"],
                             f"{c['name']}: zh={dict(z)} en={dict(e)}")

    def test_only_token_one_cases_flagged(self):
        data = read_json(FIXTURES)
        one_only = [c for c in data["cases"] if c.get("dismissal_rule") == "token_one_only"]
        self.assertTrue(one_only)
        for c in one_only:
            z = nz.numeric_tokens(c["zh"], "zh-Hant")
            e = nz.numeric_tokens(c["en"], "en")
            self.assertFalse(z == e, c["name"])
            self.assertLessEqual(set(z - e) | set(e - z), {"1"}, c["name"])


class TestExtractionFixes(unittest.TestCase):
    def test_subsection_uses_display_label_and_records_mismatch(self):
        xml = (f'<section name="s101" reason="inEffect" {NSDECL}>'
               '<subsection name="5B"><h:num value="5B">(5A)</h:num><content>x</content></subsection>'
               '<subsection name="5B"><h:num value="5B">(5B)</h:num><content>y</content></subsection>'
               '</section>')
        rec = ex.section_record(ex.ET.fromstring(xml), None, "zh-Hant")
        self.assertEqual(rec["subsections"], ["5A", "5B"])
        self.assertEqual(rec["subsection_attr_mismatches"],
                         [{"attr_name": "5B", "display_label": "5A"}])

    def test_zh_ref_fragments_merged(self):
        xml = (f'<section name="s17" reason="inEffect" {NSDECL}>'
               '<subsection name="1"><content><leadIn>即使有<ref>第13</ref>及<ref>15條</ref>的規定'
               '</leadIn></content></subsection></section>')
        rec = ex.section_record(ex.ET.fromstring(xml), None, "zh-Hant")
        refs = [r for r in rec["refs"] if r["kind"] == "internal"]
        self.assertEqual(len(refs), 1)
        self.assertEqual([t["section"] for t in refs[0]["targets"]], ["s13", "s15"])
        self.assertEqual(len(refs[0]["merged_fragments"]), 2)

    def test_en_ref_fragments_merged(self):
        xml = (f'<section name="s17" reason="inEffect" {NSDECL}>'
               '<subsection name="1"><content><leadIn>Despite <ref>sections 13 and</ref> <ref>15</ref>, '
               'the Permanent Secretary</leadIn></content></subsection></section>')
        rec = ex.section_record(ex.ET.fromstring(xml), None, "en")
        refs = [r for r in rec["refs"] if r["kind"] == "internal"]
        self.assertEqual(len(refs), 1)
        self.assertEqual([t["section"] for t in refs[0]["targets"]], ["s13", "s15"])


class TestSnapshotManifest(unittest.TestCase):
    def test_committed_manifest_matches_current_snapshot(self):
        built = snapshot_manifest.build_manifest()
        saved = read_json(snapshot_manifest.MANIFEST)
        self.assertIsNotNone(saved)
        self.assertEqual(built["caps"], saved["caps"])

    def test_compare_detects_section_count_drift(self):
        built = snapshot_manifest.build_manifest()
        mutated = json.loads(json.dumps(built))
        mutated["caps"]["279"]["zh-Hant"]["sections"] += 1
        diffs = snapshot_manifest.compare(built, mutated)
        self.assertTrue(any("sections" in d for d in diffs))

    def test_missing_manifest_cap_fails(self):
        with self.assertRaises(SystemExit):
            gen_lean.load_manifest(["NO_SUCH_CAP"])

    def test_missing_index_fails(self):
        import common
        old = common.INDEX_DIR
        try:
            common.INDEX_DIR = ROOT / "tests" / "_no_such_index_dir"
            with self.assertRaises(SystemExit):
                gen_lean.load_index()
        finally:
            common.INDEX_DIR = old


class TestAuditAutoList(unittest.TestCase):
    def test_audit_list_is_exact_set(self):
        self.assertEqual(audit_mod.audit_list_check(), [])
        self.assertEqual(gen_audit.expected_audited_set(), gen_audit.audited_set_from_file())
        self.assertGreaterEqual(len(gen_audit.expected_audited_set()), 80)


class TestTriageArtifacts(unittest.TestCase):
    def test_finding_ids_unique_and_stable_shape(self):
        d = read_json(FINDINGS / "findings.json")
        ids = [f["id"] for f in d["findings"]]
        self.assertEqual(len(ids), len(set(ids)))
        for i in ids:
            self.assertRegex(i, r"^HK-D\d-")

    def test_agent_triage_records_complete(self):
        tri = read_json(FINDINGS / "agent_triage.json")
        self.assertIsNotNone(tri)
        self.assertTrue(tri["items"])
        allowed = {"confirmed_candidate", "dismissed", "escalate_lawyer", "outside_scope"}
        fids = {f["id"] for f in read_json(FINDINGS / "findings.json")["findings"]}
        for it in tri["items"]:
            for key in ("id", "class", "cap", "decision", "reason", "reviewer", "reviewed_at", "evidence_url"):
                self.assertIn(key, it)
            self.assertIn(it["decision"], allowed)
            self.assertTrue(it["evidence_url"].startswith("https://www.elegislation.gov.hk/"))
            if it["id"] not in fids:
                # only the structurally resolved s.101 item may be absent from live findings
                self.assertIn("resolved", it["reason"].lower() + it["id"].lower())

    def test_auto_triage_log_has_reasons(self):
        d = read_json(FINDINGS / "findings.json")
        log = d.get("triage_log") or []
        self.assertTrue(log)
        for t in log:
            self.assertEqual(t["decision"], "dismissed")
            self.assertTrue(t["reason"])


class TestBilingualReport(unittest.TestCase):
    def test_report_generates_zh_hant_and_en_pages_with_sources(self):
        import report as report_mod
        report_mod.main()
        zh = (report_mod.REPORT_DIR / "FINDINGS.zh-Hant.md").read_text(encoding="utf-8")
        en = (report_mod.REPORT_DIR / "FINDINGS.en.md").read_text(encoding="utf-8")
        idx = (report_mod.REPORT_DIR / "FINDINGS.md").read_text(encoding="utf-8")
        for text in (zh, en):
            self.assertIn("法源 · Sources", text)
            self.assertIn("https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK", text)
            self.assertIn("https://www.elegislation.gov.hk/hk/cap279!en", text)
            self.assertIn("XML provenance", text)
            self.assertIn("SHA-256", text)
        self.assertIn("覆核候選報告（繁體中文）", zh)
        self.assertIn("Findings Report (English)", en)
        self.assertNotIn("# Lean4HK_Law — Findings (English)", zh)
        self.assertIn("FINDINGS.zh-Hant.md", idx)
        self.assertIn("FINDINGS.en.md", idx)
        self.assertIn("法源 · Sources", idx)

    def test_readmes_are_bilingual_and_include_sources(self):
        root = ROOT
        for name in ("README.md", "README.zh-Hant.md", "README.en.md"):
            text = (root / name).read_text(encoding="utf-8")
            self.assertIn("法源 · Sources", text, name)
            self.assertIn("https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK", text, name)
            self.assertIn("https://www.elegislation.gov.hk/hk/cap279!en", text, name)
            self.assertIn("Cap. 614", text, name)
        landing = (root / "README.md").read_text(encoding="utf-8")
        self.assertIn("README.zh-Hant.md", landing)
        self.assertIn("README.en.md", landing)


class TestRuleAnchors(unittest.TestCase):
    def test_all_rule_anchors_match_sources_versions(self):
        import re
        lean = (ROOT / "Lean4HKLaw" / "Rules" / "Education.lean").read_text(encoding="utf-8")
        sources = read_json(ROOT / "data" / "sources.json")
        anchors = re.findall(
            r'\{\s*cap\s*:=\s*"([^"]+)",\s*provision\s*:=\s*"([^"]+)",\s*versionDate\s*:=\s*"([^"]+)"\s*\}',
            lean,
        )
        self.assertGreaterEqual(len(anchors), 12)
        for caps, provision, version in anchors:
            self.assertTrue(provision)
            for cap in [c.strip() for c in caps.split("/")]:
                meta = (sources["caps"].get(cap) or {}).get("zh-Hant")
                self.assertIsNotNone(meta, f"unknown cap {cap}")
                self.assertEqual(version, meta["version_date"], f"{cap} {provision} version mismatch")


if __name__ == "__main__":
    unittest.main()
