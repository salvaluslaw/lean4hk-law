#!/usr/bin/env python3
"""Independent regression tests for citation/fetch review boundary cases."""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import citation_audit as citation  # noqa: E402
import common  # noqa: E402
import fetch_legislation as fetch  # noqa: E402
import mcp_server as mcp  # noqa: E402


class TestReviewRegressions(unittest.TestCase):
    @staticmethod
    def section(text, refs):
        return {
            "name": "s5", "num": "5", "heading": "", "reason": "inEffect",
            "subsections": [], "paragraph_count": 0, "text": text, "refs": refs,
        }

    @staticmethod
    def internal_ref(section="s5", subref=None):
        return {
            "kind": "internal", "in_source_note": False, "text": "ref", "block_text": "ref",
            "targets": [{"section": section, "subref": subref}],
        }

    def audit_pair(self, zh_text, en_text, zh_refs=None, en_refs=None):
        data = {
            "zh-Hant": {"sections": [self.section(zh_text, zh_refs or [])]},
            "en": {"sections": [self.section(en_text, en_refs or [])]},
        }
        findings = citation.Findings()
        citation.audit_instrument("TEST", data, {}, findings, [])
        return findings

    def test_unrelated_indefinite_article_does_not_dismiss_token_one(self):
        findings = self.audit_pair("罰款1元；向家長發出通知", "a fine notice")
        self.assertTrue(any(f["class"] == "HK-D4" for f in findings.items))
        self.assertFalse(any(t["class"] == "HK-D4" for t in findings.triage))

    def test_parent_article_does_not_hide_an_additional_numeric_difference(self):
        findings = self.audit_pair(
            "罰款1元；向該兒童的1名家長發出通知",
            "give a fine notice to a parent of the child",
        )
        self.assertTrue(any(f["class"] == "HK-D4" for f in findings.items))
        self.assertFalse(any(t["class"] == "HK-D4" for t in findings.triage))

    def test_external_order_reference_does_not_dismiss_internal_ref_divergence(self):
        findings = self.audit_pair(
            "第1條", "regulation 1 of the Education (Exemption) Order",
            zh_refs=[self.internal_ref(section="s1")],
        )
        self.assertTrue(any(f["class"] == "HK-D5" for f in findings.items))
        self.assertFalse(any(t["class"] == "HK-D5" for t in findings.triage))

    def test_chinese_external_order_reference_does_not_dismiss_internal_ref_divergence(self):
        findings = self.audit_pair(
            "《教育（豁免）令》第5條", "regulation 5",
            en_refs=[self.internal_ref()],
        )
        self.assertTrue(any(f["class"] == "HK-D5" for f in findings.items))
        self.assertFalse(any(t["class"] == "HK-D5" for t in findings.triage))

    def test_chinese_external_order_list_keeps_later_internal_ref_divergence(self):
        findings = self.audit_pair(
            "《教育（豁免）令》第4條及第5條", "regulation 4 and regulation 5",
            zh_refs=[], en_refs=[self.internal_ref()],
        )
        self.assertTrue(any(f["class"] == "HK-D5" for f in findings.items))
        self.assertFalse(any(t["class"] == "HK-D5" for t in findings.triage))

    def test_chinese_external_list_does_not_hide_explicit_internal_reference(self):
        findings = self.audit_pair(
            "《外部》第4條及本條例第5條", "regulation 4 and regulation 5",
            zh_refs=[], en_refs=[self.internal_ref()],
        )
        self.assertFalse(any(f["class"] == "HK-D5" for f in findings.items))
        self.assertTrue(any(t["class"] == "HK-D5" for t in findings.triage))

    def test_oxford_comma_list_keeps_external_order_context(self):
        findings = self.audit_pair(
            "第5、6及7條", "section 5, 6, and 7 of the Education (Exemption) Order",
            zh_refs=[self.internal_ref()],
        )
        self.assertTrue(any(f["class"] == "HK-D5" for f in findings.items))
        self.assertFalse(any(t["class"] == "HK-D5" for t in findings.triage))

        internal = self.audit_pair(
            "第5、6及7條", "section 5, 6, and 7 of this Ordinance",
            zh_refs=[self.internal_ref()],
        )
        self.assertFalse(any(f["class"] == "HK-D5" for f in internal.items))
        self.assertTrue(any(t["class"] == "HK-D5" for t in internal.triage))

    def test_subsection_only_list_item_matches_same_section_reference(self):
        findings = self.audit_pair(
            "第12(3)條", "section 12(2), (3)",
            zh_refs=[self.internal_ref(section="s12", subref="(3)")],
        )
        self.assertFalse(any(f["class"] == "HK-D5" for f in findings.items))
        self.assertTrue(any(t["class"] == "HK-D5" for t in findings.triage))

    def test_tools_call_validates_name_type_before_handler_lookup(self):
        cases = (
            (["list_scope"], -32602),
            ({"name": "list_scope"}, -32602),
            ("unknown_tool", -32601),
        )
        for name, code in cases:
            with self.subTest(name=name, code=code):
                response = mcp.handle({
                    "jsonrpc": "2.0", "id": 7, "method": "tools/call",
                    "params": {"name": name, "arguments": {}},
                })
                self.assertEqual(response["error"]["code"], code)

    def test_offline_cli_missing_index_fails_without_download(self):
        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as td:
            index_dir = Path(td) / "empty-index"
            index_dir.mkdir()
            with (
                patch.multiple(fetch, INDEX_DIR=index_dir),
                patch.object(sys, "argv", ["fetch_legislation.py", "--index-only", "--offline"]),
                patch.object(fetch, "download", side_effect=SystemExit("unexpected download")) as download,
            ):
                with self.assertRaises(SystemExit):
                    fetch.main()
                download.assert_not_called()

    def test_offline_cli_forced_index_fails_without_download(self):
        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as td:
            index_dir = Path(td) / "complete-index"
            index_dir.mkdir()
            for lang in fetch.LANG_CODES:
                (index_dir / fetch.INDEX_FILENAMES[lang]).write_text(
                    json.dumps({"Chapter": []}), encoding="utf-8")
            with (
                patch.multiple(fetch, INDEX_DIR=index_dir),
                patch.object(sys, "argv", [
                    "fetch_legislation.py", "--index-only", "--offline", "--force",
                ]),
                patch.object(fetch, "download", side_effect=SystemExit("unexpected download")) as download,
            ):
                with self.assertRaises(SystemExit):
                    fetch.main()
                download.assert_not_called()

    def test_offline_cli_missing_or_forced_zip_fails_without_download(self):
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as zf:
            zf.writestr("cap_279_test.xml", b"<xml/>")
        zip_bytes = buffer.getvalue()
        for force in (False, True):
            with self.subTest(force=force), tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as td:
                root = Path(td)
                index_dir = root / "index"
                zip_dir = root / "zips"
                index_dir.mkdir()
                zip_dir.mkdir()
                url = "https://official.invalid/pack.zip"
                resource = {
                    "url": url, "fileSize": len(zip_bytes),
                    "sha256": hashlib.sha256(zip_bytes).hexdigest(),
                }
                for lang in fetch.LANG_CODES:
                    chapter = {
                        "CapNo": "279",
                        "ChapterTitleEnglish": "Test Ordinance",
                        "ChapterTitleTraditionalChinese": "測試條例",
                        "Version": [{
                            "FileName": f"cap_279_test_{lang}.xml",
                            "DataResourceUrl": url,
                            "VersionDate": {
                                "isCurrentVersion": True, "value": "2026-12-20",
                                "statusCategory": "InEffect",
                            },
                        }],
                    }
                    payload = {
                        "UpdatedDateTime": "2026-12-20T00:00:00+08:00",
                        "Chapter": [chapter],
                        "DataSet": [{"DataResource": resource}],
                    }
                    (index_dir / fetch.INDEX_FILENAMES[lang]).write_text(
                        json.dumps(payload), encoding="utf-8")
                if force:
                    (zip_dir / "pack.zip").write_bytes(zip_bytes)
                argv = ["fetch_legislation.py", "--caps", "279", "--offline"]
                if force:
                    argv.append("--force")
                with (
                    patch.multiple(
                        fetch, INDEX_DIR=index_dir, ZIP_DIR=zip_dir,
                        STAGING_XML=root / "staging-xml",
                        STAGING_SOURCES=root / "staging-sources.json",
                    ),
                    patch.object(common, "INDEX_DIR", index_dir),
                    patch.object(sys, "argv", argv),
                    patch.object(fetch, "download", side_effect=SystemExit("unexpected download")) as download,
                ):
                    with self.assertRaises(SystemExit):
                        fetch.main()
                    download.assert_not_called()


if __name__ == "__main__":
    unittest.main()
