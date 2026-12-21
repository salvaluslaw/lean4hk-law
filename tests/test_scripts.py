#!/usr/bin/env python3
"""Unit tests for the deterministic pipeline (stdlib unittest).

Run:  python -m unittest discover -s tests -v
"""
from __future__ import annotations

import hashlib
import io
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import extract_sections as ex  # noqa: E402
import audit as audit_mod  # noqa: E402
import citation_audit as citation  # noqa: E402
import fetch_legislation as fetch  # noqa: E402
import gen_audit  # noqa: E402
import gen_lean  # noqa: E402
import verify_corpus as verify  # noqa: E402
import mcp_server as mcp  # noqa: E402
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

    def test_zh_list_preserves_subrefs(self):
        self.assertEqual(ex.parse_internal_targets("第20 及 28(5)條", "zh-Hant"),
                         [("20", ""), ("28", "(5)")])
        self.assertEqual(ex.parse_internal_targets("第35C(2)(c) 或 35J(2)(c)條", "zh-Hant"),
                         [("35C", "(2)(c)"), ("35J", "(2)(c)")])
        self.assertEqual(ex.parse_internal_targets("第36 及 38(b)條", "zh-Hant"),
                         [("36", ""), ("38", "(b)")])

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


class TestCitationDetectors(unittest.TestCase):
    @staticmethod
    def section(text, refs):
        return {
            "name": "s5", "num": "5", "heading": "", "reason": "inEffect",
            "subsections": [], "paragraph_count": 0, "text": text, "refs": refs,
        }

    @staticmethod
    def internal_ref(subref=None, section="s5"):
        return {
            "kind": "internal", "in_source_note": False, "text": "ref", "block_text": "ref",
            "targets": [{"section": section, "subref": subref}],
        }

    def audit_pair(self, zh_text, zh_refs, en_text, en_refs):
        data = {
            "zh-Hant": {"sections": [self.section(zh_text, zh_refs)]},
            "en": {"sections": [self.section(en_text, en_refs)]},
        }
        findings = citation.Findings()
        citation.audit_instrument("TEST", data, {}, findings, [])
        return findings

    def test_internal_subreference_difference_is_candidate(self):
        findings = self.audit_pair(
            "第5(1)條", [self.internal_ref("(1)")],
            "section 5(2)", [self.internal_ref("(2)")],
        )
        self.assertTrue(any(f["class"] == "HK-D5" for f in findings.items))

    def test_unrelated_number_does_not_dismiss_missing_reference(self):
        findings = self.audit_pair("第5條", [self.internal_ref()], "fine $5", [])
        self.assertTrue(any(f["class"] == "HK-D5" for f in findings.items))
        self.assertFalse(any(t["class"] == "HK-D5" for t in findings.triage))

    def test_token_one_imprisonment_difference_is_candidate(self):
        findings = self.audit_pair("可處監禁一年", [], "liable to imprisonment", [])
        self.assertTrue(any(f["class"] == "HK-D4" for f in findings.items))

    def test_token_one_parent_translation_style_is_dismissed(self):
        findings = self.audit_pair("向該兒童的1名家長發出通知", [], "give notice to a parent of the child", [])
        self.assertFalse(any(f["class"] == "HK-D4" for f in findings.items))
        self.assertTrue(any(t["class"] == "HK-D4" for t in findings.triage))

    def test_regulation_synonym_is_markup_dismissed(self):
        for term in ("regulation", "rule", "by-law"):
            with self.subTest(term=term):
                findings = self.audit_pair(
                    "違反第61條", [self.internal_ref(section="s61")],
                    f"contravenes {term} 61", [],
                )
                self.assertFalse(any(f["class"] == "HK-D5" for f in findings.items))
                self.assertTrue(any(f["class"] == "HK-D5" for f in findings.triage))

    def test_same_reference_later_in_regulation_list_is_markup_dismissed(self):
        findings = self.audit_pair(
            "違反第61條", [self.internal_ref(section="s61")],
            "contravenes regulation 18, 31 or 61", [],
        )
        self.assertFalse(any(f["class"] == "HK-D5" for f in findings.items))
        self.assertTrue(any(f["class"] == "HK-D5" for f in findings.triage))


class TestCitationValidation(unittest.TestCase):
    def test_unknown_cap_fails_without_writing_outputs(self):
        with (
            patch.object(citation, "write_json") as write_json,
            patch.object(citation, "write_csv") as write_csv,
            patch.object(sys, "argv", ["citation_audit.py", "--cap", "NO_SUCH_CAP"]),
        ):
            with self.assertRaises(SystemExit):
                citation.main()
        write_json.assert_not_called()
        write_csv.assert_not_called()

    def test_missing_language_fails_without_writing_outputs(self):
        incomplete = {"zh-Hant": {"sections": [{"name": "s1", "num": "1", "reason": "inEffect", "refs": []}]}}
        with (
            patch.object(citation, "load_pair", return_value=incomplete),
            patch.object(citation, "index_status", return_value={}),
            patch.object(citation, "write_json") as write_json,
            patch.object(citation, "write_csv") as write_csv,
            patch.object(sys, "argv", ["citation_audit.py", "--cap", "279"]),
        ):
            with self.assertRaises(SystemExit):
                citation.main()
        write_json.assert_not_called()
        write_csv.assert_not_called()


class TestLeanAudit(unittest.TestCase):
    def test_strip_lean_removes_comments_and_strings(self):
        src = '/-! contains sorry -/ def x := "sorry" -- sorry\n'
        stripped = audit_mod.strip_lean(src)
        self.assertNotIn("sorry", stripped)

    def test_forbidden_detected(self):
        src = "theorem t : True := by sorry\n"
        stripped = audit_mod.strip_lean(src)
        self.assertIn("sorry", stripped)


class TestMCPValidation(unittest.TestCase):
    def call_tool(self, name, arguments):
        return mcp.handle({
            "jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        })

    def test_negative_limit_is_an_mcp_error(self):
        for name, args in (("search_sections", {"query": "school", "limit": -1}),
                           ("list_findings", {"limit": -1})):
            with self.subTest(tool=name):
                response = self.call_tool(name, args)
                self.assertTrue(response["result"]["isError"])

    def test_invalid_cap_and_lang_are_mcp_errors(self):
        cases = (
            ("get_section", {"cap": "../279", "section": "s1"}),
            ("search_sections", {"query": "school", "lang": "../en"}),
            ("statute_status", {"cap": "..\\279"}),
            ("list_findings", {"cap": "279/../../secret"}),
        )
        for name, args in cases:
            with self.subTest(tool=name):
                response = self.call_tool(name, args)
                self.assertTrue(response["result"]["isError"])
    def test_malformed_json_rpc_requests_return_protocol_errors(self):
        cases = (
            ([], -32600),
            (None, -32600),
            ({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": [1]}, -32602),
            ({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
              "params": {"name": "list_scope", "arguments": [1]}}, -32602),
        )
        for message, code in cases:
            with self.subTest(message=message):
                response = mcp.handle(message)
                self.assertEqual(response["error"]["code"], code)

    def test_stdio_loop_survives_malformed_request(self):
        stdin = io.StringIO('[]\n{"jsonrpc":"2.0","id":2,"method":"ping"}\n')
        stdout = io.StringIO()
        with patch.object(sys, "stdin", stdin), patch.object(sys, "stdout", stdout):
            mcp.main()
        responses = [json.loads(line) for line in stdout.getvalue().splitlines()]
        self.assertEqual(responses[0]["error"]["code"], -32600)
        self.assertEqual(responses[1]["result"], {})

    def test_missing_cap_or_section_is_an_mcp_error(self):
        cases = (
            ("search_sections", {"query": "school", "cap": "999"}),
            ("get_section", {"cap": "999", "section": "s1"}),
            ("get_section", {"cap": "279", "section": "sNO_SUCH_SECTION"}),
            ("statute_status", {"cap": "999"}),
        )
        for name, args in cases:
            with self.subTest(tool=name):
                response = self.call_tool(name, args)
                self.assertTrue(response["result"]["isError"])

    def test_statute_status_uses_current_version(self):
        old = {"VersionDate": {"value": "2020-01-01", "statusCategory": "NoLongerInEffect"}}
        current = {"VersionDate": {
            "value": "2026-12-20", "statusCategory": "InEffect", "isCurrentVersion": True,
        }}
        chapter = {"CapNo": "279", "ChapterTitleEnglish": "Education Ordinance",
                   "ChapterTitleTraditionalChinese": "教育條例", "Version": [old, current]}
        with tempfile.TemporaryDirectory() as td:
            index_dir = Path(td)
            (index_dir / "hkel_list_c_all_en.json").write_text(
                json.dumps({"Chapter": [chapter]}), encoding="utf-8")
            (index_dir / "hkel_list_c_all_zh-Hant.json").write_text(
                json.dumps({"Chapter": [chapter]}), encoding="utf-8")
            with patch.object(mcp, "INDEX_DIR", index_dir):
                result = json.loads(mcp.tool_statute_status({"cap": "279"}))
        self.assertEqual(result["en"]["status"], "InEffect")
        self.assertEqual(result["en"]["version_date"], "2026-12-20")
class TestCorpusValidation(unittest.TestCase):
    def test_empty_or_duplicate_scope_fails(self):
        for caps in ([], ["279", "279"]):
            with self.subTest(caps=caps), patch.object(verify, "load_scope", return_value={"phase1": caps}):
                self.assertEqual(verify.main(), 1)

    def test_xml_path_must_stay_in_expected_cap_and_language_directory(self):
        for mode in ("absolute", "parent_traversal", "cross_cap"):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as td:
                root = Path(td)
                sources = {"caps": {"279": {}}}
                payloads = {}
                for lang in ("zh-Hant", "en"):
                    path = root / "corpus" / "raw" / "xml" / lang / f"cap_279_v_{lang}.xml"
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(b"<xml/>")
                    rel = path.relative_to(root).as_posix()
                    payloads[lang] = (path, rel)
                if mode == "absolute":
                    bad_path = root / "outside.xml"
                    bad_rel = str(bad_path)
                elif mode == "parent_traversal":
                    bad_path = root / "corpus" / "raw" / "outside.xml"
                    bad_rel = "corpus/raw/xml/zh-Hant/../../outside.xml"
                else:
                    bad_path = root / "corpus" / "raw" / "xml" / "zh-Hant" / "cap_279A_v_zh-Hant.xml"
                    bad_rel = bad_path.relative_to(root).as_posix()
                bad_path.parent.mkdir(parents=True, exist_ok=True)
                bad_path.write_bytes(b"<other/>")
                payloads["zh-Hant"] = (bad_path, bad_rel)
                for lang, (path, rel) in payloads.items():
                    raw = path.read_bytes()
                    sources["caps"]["279"][lang] = {
                        "xml_file": rel, "xml_sha256": hashlib.sha256(raw).hexdigest(), "xml_bytes": len(raw),
                    }
                data_dir = root / "data"
                data_dir.mkdir()
                (data_dir / "sources.json").write_text(json.dumps(sources), encoding="utf-8")
                with (
                    patch.multiple(verify, ROOT=root, DATA=data_dir, EXTRACTED=root / "extracted"),
                    patch.object(verify, "load_scope", return_value={"phase1": ["279"]}),
                ):
                    self.assertEqual(verify.main(), 1)
class TestAtomicWrites(unittest.TestCase):
    def test_json_failure_preserves_previous_file(self):
        import common
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "data.json"
            path.write_bytes(b'{"old": true}\n')
            def broken_dump(obj, stream, **kwargs):
                stream.write('{"partial"')
                raise RuntimeError("simulated serialization failure")
            with patch.object(common.json, "dump", side_effect=broken_dump):
                with self.assertRaises(RuntimeError):
                    common.write_json(path, {"new": True})
            self.assertEqual(path.read_bytes(), b'{"old": true}\n')
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_csv_failure_preserves_previous_file(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "edges.csv"
            path.write_bytes(b"old,csv\n")
            with patch.object(citation.json, "dumps", side_effect=RuntimeError("simulated serialization failure")):
                with self.assertRaises(RuntimeError):
                    citation.write_csv(path, [{"value": {"nested": True}}], ["value"])
            self.assertEqual(path.read_bytes(), b"old,csv\n")
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_csv_uses_lf_line_endings(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "edges.csv"
            citation.write_csv(path, [{"value": "x"}], ["value"])
            self.assertEqual(path.read_bytes(), b"\xef\xbb\xbfvalue\nx\n")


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
    def test_extracts_provenance_version_not_lexically_last_file(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            raw = root / "corpus" / "raw" / "xml"
            extracted = root / "data" / "extracted"
            sources = {"caps": {"279": {}}}
            for lang in ("zh-Hant", "en"):
                folder = raw / lang
                folder.mkdir(parents=True)
                for version, section in (("2020", "sOLD"), ("2026", "sNEW")):
                    path = folder / f"cap_279_{version}_{lang}_c.xml"
                    path.write_text(
                        f'<cap {NSDECL}><h:meta><h:docNumber>279</h:docNumber></h:meta><h:main>'
                        f'<section name="{section}" reason="inEffect"><h:num value="{section[1:]}">{section[1:]}.</h:num>'
                        '<h:content>x</h:content></section></h:main></cap>', encoding="utf-8")
                    if version == "2020":
                        sources["caps"]["279"][lang] = {
                            "xml_file": path.relative_to(root).as_posix(), "extracted_at": "2026-12-20T00:00:00+08:00",
                            "xml_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "xml_bytes": path.stat().st_size,
                        }
            data_dir = root / "data"
            data_dir.mkdir(exist_ok=True)
            (data_dir / "sources.json").write_text(json.dumps(sources), encoding="utf-8")
            with (
                patch.multiple(ex, ROOT=root, RAW_XML=raw, EXTRACTED=extracted),
                patch.object(ex, "load_scope", return_value={"phase1": ["279"]}, create=True),
                patch.object(sys, "argv", ["extract_sections.py", "--all"]),
            ):
                ex.main()
            for lang in ("zh-Hant", "en"):
                result = json.loads((extracted / f"cap_279_{lang}.json").read_text(encoding="utf-8"))
                self.assertEqual([s["name"] for s in result["sections"]], ["sOLD"])


class TestFetchSnapshot(unittest.TestCase):
    def test_accept_replaces_same_size_changed_xml(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            raw = root / "raw"
            staging = root / "staging"
            outdir = raw / "zh-Hant"
            stagedir = staging / "zh-Hant"
            outdir.mkdir(parents=True)
            stagedir.mkdir(parents=True)
            dest = outdir / "cap_279_test.xml"
            candidate_xml = stagedir / "cap_279_test.xml"
            dest.write_bytes(b"OLD")
            candidate_xml.write_bytes(b"NEW")
            sources_file = root / "sources.json"
            staging_sources = root / "sources_candidate.json"
            old_meta = {"xml_file": "corpus/raw/xml/zh-Hant/cap_279_test.xml", "xml_sha256": "old", "xml_bytes": 3}
            new_meta = {"xml_file": "corpus/raw/xml/zh-Hant/cap_279_test.xml",
                        "xml_sha256": hashlib.sha256(b"NEW").hexdigest(), "xml_bytes": 3}
            sources_file.write_text(json.dumps({"caps": {"279": {"zh-Hant": old_meta}}}), encoding="utf-8")
            staging_sources.write_text(json.dumps({"caps": {"279": {"zh-Hant": new_meta}}}), encoding="utf-8")
            with (
                patch.multiple(fetch, LANG_CODES=("zh-Hant",), RAW_XML=raw, STAGING_XML=staging,
                               SOURCES_FILE=sources_file, STAGING_SOURCES=staging_sources),
                patch.object(fetch, "fetch_index", return_value={"Chapter": []}) as fetch_index,
            ):
                fetch.extract_caps(["279"], accept=True)
            fetch_index.assert_not_called()
            self.assertEqual(dest.read_bytes(), b"NEW")
            self.assertEqual(json.loads(sources_file.read_text(encoding="utf-8"))["caps"]["279"]["zh-Hant"], new_meta)

    def test_missing_requested_cap_fails(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            with (
                patch.multiple(fetch, LANG_CODES=("zh-Hant",),
                               STAGING_XML=root / "staging",
                               STAGING_SOURCES=root / "sources_candidate.json"),
                patch.object(fetch, "fetch_index", return_value={"Chapter": []}),
                patch.object(fetch, "index_chapters", return_value={}),
                patch.object(fetch, "sha256_file", return_value="index-sha"),
            ):
                with self.assertRaises(SystemExit):
                    fetch.extract_caps(["279"], accept=False)
    def test_incomplete_staging_accept_preserves_committed_files(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            raw = root / "raw"
            staging = root / "staging"
            for lang in ("zh-Hant", "en"):
                (raw / lang).mkdir(parents=True)
                (raw / lang / "cap_279_test.xml").write_bytes(("OLD-" + lang).encode())
            (staging / "zh-Hant").mkdir(parents=True)
            (staging / "zh-Hant" / "cap_279_test.xml").write_bytes(b"NEW")
            sources_file = root / "sources.json"
            sources_file.write_bytes(b'{"caps":{"279":{}}}\n')
            staging_sources = root / "sources_candidate.json"
            staging_sources.write_text(json.dumps({"caps": {"279": {"zh-Hant": {
                "xml_file": "corpus/raw/xml/zh-Hant/cap_279_test.xml",
                "xml_sha256": hashlib.sha256(b"NEW").hexdigest(), "xml_bytes": 3,
            }}}}), encoding="utf-8")
            with (
                patch.multiple(fetch, RAW_XML=raw, STAGING_XML=staging,
                               SOURCES_FILE=sources_file, STAGING_SOURCES=staging_sources),
                patch.object(fetch, "fetch_index", side_effect=AssertionError("network must not be used")),
            ):
                with self.assertRaises(SystemExit):
                    fetch.extract_caps(["279"], accept=True)
            self.assertEqual((raw / "zh-Hant" / "cap_279_test.xml").read_bytes(), b"OLD-zh-Hant")
            self.assertEqual((raw / "en" / "cap_279_test.xml").read_bytes(), b"OLD-en")
            self.assertEqual(sources_file.read_bytes(), b'{"caps":{"279":{}}}\n')

    def test_invalid_zip_input_fails_closed(self):
        for mode in ("missing_url", "missing_member", "oversized_member"):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as td:
                root = Path(td)
                filename = "cap_279_test.xml"
                url = "" if mode == "missing_url" else "https://official.invalid/pack.zip"
                chapter = {"ChapterTitleTraditionalChinese": "測試條例", "Version": [{
                    "FileName": filename, "DataResourceUrl": url,
                    "VersionDate": {"isCurrentVersion": True, "value": "2026-12-20", "statusCategory": "InEffect"},
                }]}
                zpath = root / "pack.zip"
                with zipfile.ZipFile(zpath, "w") as zf:
                    if mode != "missing_member":
                        zf.writestr(filename, b"NEW")
                with (
                    patch.multiple(fetch, LANG_CODES=("zh-Hant",), STAGING_XML=root / "staging",
                                   STAGING_SOURCES=root / "candidate.json", MAX_MEMBER_BYTES=2, create=True),
                    patch.object(fetch, "fetch_index", return_value={"Chapter": []}),
                    patch.object(fetch, "index_chapters", return_value={"279": chapter}),
                    patch.object(fetch, "zip_meta_by_name", return_value={"pack.zip": {"sha256": "unused"}}),
                    patch.object(fetch, "ensure_zip", return_value=(zpath, {})),
                    patch.object(fetch, "sha256_file", return_value="index-sha"),
                ):
                    with self.assertRaises(SystemExit):
                        fetch.extract_caps(["279"], accept=False)

    def test_index_refresh_default_and_explicit_offline(self):
        for extra, expected in (([], True), (["--offline"], False)):
            with self.subTest(extra=extra):
                with (
                    patch.object(fetch, "fetch_index", return_value={"Chapter": []}) as fetch_index,
                    patch.object(sys, "argv", ["fetch_legislation.py", "--index-only", *extra]),
                ):
                    fetch.main()
                self.assertEqual([call.kwargs["force"] for call in fetch_index.call_args_list],
                                 [expected] * len(fetch.LANG_CODES))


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

    def test_index_uses_current_version_not_first_version(self):
        import common
        old_version = {"VersionDate": {"value": "2020-01-01", "statusCategory": "NoLongerInEffect"}}
        current_version = {"VersionDate": {
            "value": "2026-12-20", "statusCategory": "InEffect", "isCurrentVersion": True,
        }}
        en = {"Chapter": [{
            "CapNo": "279", "ChapterTitleEnglish": "Education Ordinance",
            "Version": [old_version, current_version],
        }]}
        zh = {"Chapter": [{"CapNo": "279", "ChapterTitleTraditionalChinese": "教育條例"}]}
        with tempfile.TemporaryDirectory() as td:
            index_dir = Path(td)
            (index_dir / "hkel_list_c_all_en.json").write_text(json.dumps(en), encoding="utf-8")
            (index_dir / "hkel_list_c_all_zh-Hant.json").write_text(json.dumps(zh), encoding="utf-8")
            with patch.object(common, "INDEX_DIR", index_dir):
                index = gen_lean.load_index()
        self.assertEqual(index["279"]["status"], "InEffect")
        self.assertEqual(index["279"]["versionDate"], "2026-12-20")

    def test_citation_index_uses_current_version_not_first_version(self):
        old_version = {"VersionDate": {"value": "2020-01-01", "statusCategory": "NoLongerInEffect"}}
        current_version = {"VersionDate": {
            "value": "2026-12-20", "statusCategory": "InEffect", "isCurrentVersion": True,
        }}
        en = {"Chapter": [{
            "CapNo": "279", "ChapterTitleEnglish": "Education Ordinance",
            "Version": [old_version, current_version],
        }]}
        zh = {"Chapter": [{"CapNo": "279", "ChapterTitleTraditionalChinese": "教育條例"}]}
        with tempfile.TemporaryDirectory() as td:
            index_dir = Path(td)
            (index_dir / "hkel_list_c_all_en.json").write_text(json.dumps(en), encoding="utf-8")
            (index_dir / "hkel_list_c_all_zh-Hant.json").write_text(json.dumps(zh), encoding="utf-8")
            with patch.object(citation, "INDEX_DIR", index_dir):
                index = citation.index_status()
        self.assertEqual(index["279"]["status"], "InEffect")
        self.assertEqual(index["279"]["date"], "2026-12-20")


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

    def test_current_reviews_cover_every_cap486_candidate(self):
        tri = read_json(FINDINGS / "agent_triage.json")
        cur = tri.get("current_reviews") or {}
        items = cur.get("items") or []
        self.assertTrue(items)
        fdata = read_json(FINDINGS / "findings.json")
        fids = {f["id"] for f in fdata["findings"]}
        rev_ids = {i["id"] for i in items}
        self.assertEqual(len(rev_ids), len(items))
        self.assertEqual({f["id"] for f in fdata["findings"] if f["cap"] == "486"}, rev_ids & fids)
        self.assertEqual(cur.get("detector_version"), fdata.get("detector_version"))
        allowed = {"confirmed_candidate", "dismissed", "escalate_lawyer", "outside_scope"}
        for it in items:
            for key in ("id", "class", "cap", "section", "decision", "reason", "reviewer",
                        "reviewed_at", "evidence_url", "evidence_url_en"):
                self.assertIn(key, it)
            self.assertIn(it["decision"], allowed)
            self.assertEqual(it.get("detector_version"), fdata.get("detector_version"))
            self.assertTrue(it["evidence_url"].startswith("https://www.elegislation.gov.hk/hk/cap486"))
            if it["id"] not in fids:
                self.assertIn("resolved", it["reason"].lower())


class TestDeterministicArtifacts(unittest.TestCase):
    def test_citation_output_ignores_wall_clock(self):
        def run_at(timestamp):
            writes = {}
            with (
                patch.object(citation, "now_iso", return_value=timestamp, create=True),
                patch.object(citation, "write_json",
                             side_effect=lambda path, obj: writes.__setitem__(str(path), obj)),
                patch.object(citation, "write_csv", return_value=None),
                patch.object(sys, "argv", ["citation_audit.py"]),
            ):
                citation.main()
            return writes

        first = run_at("2000-01-01T00:00:00+08:00")
        second = run_at("2099-01-01T00:00:00+08:00")
        self.assertTrue(first == second, "citation outputs changed with wall-clock time")

    def test_report_output_ignores_wall_clock(self):
        import report as report_mod

        def run_at(timestamp):
            summaries = {}
            with tempfile.TemporaryDirectory() as td:
                report_dir = Path(td)
                with (
                    patch.object(report_mod, "now_iso", return_value=timestamp, create=True),
                    patch.object(report_mod, "REPORT_DIR", report_dir),
                    patch.object(report_mod, "write_json",
                                 side_effect=lambda path, obj: summaries.__setitem__(str(path), obj)),
                ):
                    report_mod.main()
                pages = {p.name: p.read_text(encoding="utf-8") for p in report_dir.iterdir()}
            return summaries, pages

        first = run_at("2000-01-01T00:00:00+08:00")
        second = run_at("2099-01-01T00:00:00+08:00")
        self.assertTrue(first == second, "report outputs changed with wall-clock time")


class TestCIReproducibility(unittest.TestCase):
    def test_ci_reproduces_findings_and_reports(self):
        workflow = (ROOT / ".github" / "workflows" / "lean.yml").read_text(encoding="utf-8")
        self.assertIn("scripts/citation_audit.py", workflow)
        self.assertIn("scripts/report.py", workflow)
        for path in ("data/citations", "data/findings", "data/reports", "report"):
            self.assertIn(path, workflow)
        for trigger in (".github/workflows/**", "lean-toolchain", "lakefile.toml", "lake-manifest.json"):
            self.assertIn(trigger, workflow)

    def test_ci_triggers_on_report_only_changes(self):
        workflow = (ROOT / ".github" / "workflows" / "lean.yml").read_text(encoding="utf-8")
        push_block = workflow.split("  pull_request:", 1)[0]
        self.assertIn('- "report/**"', push_block)

    def test_ci_generated_gates_reject_untracked_files(self):
        workflow = (ROOT / ".github" / "workflows" / "lean.yml").read_text(encoding="utf-8")
        for step in ("Generated artifacts must match committed files", "Reports must match committed files"):
            with self.subTest(step=step):
                block = workflow.split(f"- name: {step}", 1)[1].split("- name:", 1)[0]
                self.assertIn("git status --porcelain=v1", block)
                self.assertIn("exit 1", block)

    def test_pipeline_checks_snapshot_drift_before_citation_audit(self):
        pipeline = (ROOT / "scripts" / "pipeline.py").read_text(encoding="utf-8")
        self.assertIn("snapshot_manifest.py", pipeline)
        run_lines = [line for line in pipeline.splitlines() if "run([py" in line]
        extract_pos = next(i for i, line in enumerate(run_lines) if "extract_sections.py" in line)
        manifest_pos = next(i for i, line in enumerate(run_lines) if "snapshot_manifest.py" in line)
        citation_pos = next(i for i, line in enumerate(run_lines) if "citation_audit.py" in line)
        self.assertLess(extract_pos, manifest_pos)
        self.assertLess(manifest_pos, citation_pos)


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
            for line in text.splitlines():
                self.assertEqual(line, line.rstrip(), f"trailing whitespace: {line!r}")
        self.assertIn("覆核候選報告（繁體中文）", zh)
        self.assertIn("Findings Report (English)", en)
        self.assertNotIn("# Lean4HK_Law — Findings (English)", zh)
        self.assertIn("FINDINGS.zh-Hant.md", idx)
        self.assertIn("FINDINGS.en.md", idx)
        self.assertIn("法源 · Sources", idx)

    def test_report_reproduction_includes_snapshot_gate_before_citation(self):
        import report as report_mod
        report_mod.main()
        for name in ("FINDINGS.zh-Hant.md", "FINDINGS.en.md"):
            text = (report_mod.REPORT_DIR / name).read_text(encoding="utf-8")
            self.assertIn("extract -> snapshot_manifest -> citation_audit", text, name)

    def test_token_one_triage_reason_has_specific_code(self):
        import report as report_mod
        reason = "Chinese numeral-one versus an explicit English indefinite article (translation style)"
        self.assertEqual(report_mod.reason_code(reason), "token_one_translation_style")

    def test_summary_preserves_full_auto_triage_reasons(self):
        import report as report_mod
        findings = read_json(FINDINGS / "findings.json")
        long_reason = next(t["reason"] for t in findings["triage_log"] if len(t["reason"]) > 60)
        summaries = {}
        with tempfile.TemporaryDirectory() as td:
            with (
                patch.object(report_mod, "REPORT_DIR", Path(td)),
                patch.object(report_mod, "write_json",
                             side_effect=lambda path, obj: summaries.__setitem__(str(path), obj)),
            ):
                report_mod.main()
        summary = next(iter(summaries.values()))
        self.assertIn(long_reason, summary["auto_triage_reasons"])

    def test_agent_triage_is_explicitly_historical_and_not_current_review(self):
        import report as report_mod
        summaries = {}
        with tempfile.TemporaryDirectory() as td:
            report_dir = Path(td)
            with (
                patch.object(report_mod, "REPORT_DIR", report_dir),
                patch.object(report_mod, "write_json",
                             side_effect=lambda path, obj: summaries.__setitem__(str(path), obj)),
            ):
                report_mod.main()
            pages = {p.name: p.read_text(encoding="utf-8") for p in report_dir.iterdir()}
        summary = next(iter(summaries.values()))
        self.assertNotIn("agent_triage_items", summary["counts"])
        self.assertEqual(summary["counts"]["historical_agent_triage_items"], 41)
        sample = summary["historical_agent_triage_precision_sample"]
        self.assertIs(sample["historical"], True)
        self.assertIs(sample["applies_to_current_candidates"], False)
        self.assertIn("歷史覆核記錄", pages["FINDINGS.md"])
        self.assertIn("Historical review records", pages["FINDINGS.md"])
        self.assertIn("舊決定不適用於現行候選", pages["FINDINGS.zh-Hant.md"])
        self.assertIn("old decisions do not apply to current candidates", pages["FINDINGS.en.md"])

    def test_report_renders_current_candidate_reviews(self):
        import report as report_mod
        summaries = {}
        with tempfile.TemporaryDirectory() as td:
            report_dir = Path(td)
            with (
                patch.object(report_mod, "REPORT_DIR", report_dir),
                patch.object(report_mod, "write_json",
                             side_effect=lambda path, obj: summaries.__setitem__(str(path), obj)),
            ):
                report_mod.main()
            pages = {p.name: p.read_text(encoding="utf-8") for p in report_dir.iterdir()}
        summary = next(iter(summaries.values()))
        self.assertEqual(summary["current_reviews"]["detector_version"], "0.4.0")
        self.assertEqual(summary["current_reviews"]["items"], 55)
        self.assertEqual(summary["current_reviews"]["in_current_findings"], 51)
        self.assertEqual(summary["current_reviews"]["by_decision"], {"dismissed": 55})
        self.assertIn("現行候選覆核記錄", pages["FINDINGS.zh-Hant.md"])
        self.assertIn("Current candidate reviews", pages["FINDINGS.en.md"])
        self.assertIn("resolved by extractor fix", pages["FINDINGS.en.md"])
        self.assertIn("resolved by extractor fix", pages["FINDINGS.zh-Hant.md"])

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
