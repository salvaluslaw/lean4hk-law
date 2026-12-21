# Lean4HK_Law — Hong Kong Legislation in Lean 4: Education and Privacy

[繁體中文](README.zh-Hant.md) · [Bilingual overview](README.md) · [Detailed report: English](report/FINDINGS.en.md) / [繁體中文](report/FINDINGS.zh-Hant.md)

https://github.com/salvaluslaw/lean4hk-law · CI: passing · Licence: MIT

Extracts Hong Kong education and privacy-related legislation from the official Hong Kong e-Legislation (HKeL) open data XML, builds the section and citation graphs, verifies the pinned text and encoded rules in the Lean 4 kernel, and reports review candidates for Chinese–English textual differences.

**This project does not provide legal advice and is not an official text; candidates are not verdicts. The Verified Copy PDF on e-Legislation is authoritative (Legislation Publication Ordinance, Cap. 614, s.5).**

## 1. Status

| Item | Value |
|---|---|
| Scope | 10 Caps: 279, 279A, 279B, 279C, 279D, 279E, 279F, 1, 221, 486 |
| Corpus | Official ZIPs (English and Traditional Chinese), verified against the official `sha256` and `fileSize` |
| Lean | 4.36.0, zero external dependencies; 88 theorems; `lake build` and zero-trust audit pass (no `sorry`, `native_decide` or custom axioms) |
| Provision check | All L3 numeric rules checked against the official Chinese and English XML; values match (see [docs/RULE_VERIFICATION.md](docs/RULE_VERIFICATION.md)) |
| Review candidates | 282 (HK-D4: 279; HK-D5: 3; Cap. 486 accounts for 51, each reviewed — translation style only, no numeric difference); 102 more auto-classified and dismissed |
| Coverage | Full Lean section detail, citation graph and kernel checks cover **Cap. 279, 279A and 486**; other Caps have section-count/status checks only |
| Reports | Bilingual pages, each with a 法源 · Sources section |

⚠️ Candidate counts change when the official XML or detector rules change; they are not counts of legal defects. If an official-text change affects fields recorded in the manifest without updating the reviewed expected values, the snapshot gate or `lake build` fails. Other body-text changes still require checking the `sources.json` hashes and reviewing the staging diff.

### Notable candidates (not lawyer-reviewed)

- **279A s.101**: an official Chinese XML attribute error; the extractor was fixed and the candidate no longer reproduces.
- **279 s.14 / 221 s.9B**: paragraph element counts differ; XML markup difference only — wording and numbering match.
- **279A s.88(c)**: "except schools with an incorporated management committee" is a distinct case (separate from "no cap" and "not modelled"); needs legal review.
- **Cap. 486 (full detail: per-section data, reference graph and kernel checks)**: 124 sections (1 repealed), 6 schedules; the 51 current detector v0.4 candidates were reviewed item by item and are all translation style (Chinese 「一」 for English articles etc.) with no numeric difference; 4 reference-set candidates disappeared after the extractor fix. The earlier 26 review records are historical only and are not carried forward.
- Every other candidate must be read in context from the report; the detector does not determine legal significance automatically.

## 2. 法源 · Sources

Under the Legislation Publication Ordinance (Cap. 614), s.5, the **Verified Copy PDF** on e-Legislation is authoritative; the HKeL open data XML used here is for information and machine comparison only. Every external citation or finding must carry the official e-Legislation link.

| Cap | Ordinance | Version date | Chinese official text | English official text |
|---|---|---|---|---|
| 279 | Education Ordinance | 2026-08-01 | https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279!en |
| 279A | Education Regulations | 2026-08-01 | https://www.elegislation.gov.hk/hk/cap279A!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279A!en |
| 279B | Education (Exemption) Order | 2018-04-26 | https://www.elegislation.gov.hk/hk/cap279B!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279B!en |
| 279C | Grant Schools Provident Fund Rules | 2025-05-01 | https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279C!en |
| 279D | Subsidized Schools Provident Fund Rules | 2025-05-01 | https://www.elegislation.gov.hk/hk/cap279D!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279D!en |
| 279E | Education (Overseas Tertiary Institutions) (Exemption) Order (repealed) | 1997-12-01 | https://www.elegislation.gov.hk/hk/cap279E!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279E!en |
| 279F | Education (Exemption) (Private Schools Offering Non-Formal Curriculum) Order | 2026-08-01 | https://www.elegislation.gov.hk/hk/cap279F!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279F!en |
| 1 | Interpretation and General Clauses Ordinance | 2026-07-31 | https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap1!en |
| 221 | Criminal Procedure Ordinance | 2026-05-14 | https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap221!en |
| 486 | Personal Data (Privacy) Ordinance | 2022-10-01 | https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap486!en |

**Official dataset** (data.gov.hk, Department of Justice): [list (zh-Hant)](https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_zh-Hant.json) · [list (en)](https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_en.json) · [XML ZIP (en)](https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_en.zip) · [XML ZIP (zh-Hant)](https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_zh-Hant.zip)

**Citation**: Education Ordinance (Cap. 279), s.40AL(3). Full versions, SHA-256 hashes and ZIP verification are in the report pages and [docs/SOURCES.md](docs/SOURCES.md).

**Limitations**: facts, discretion, case law, authoritative legal interpretation, and day-of-service / period computation (e.g. Interpretation and General Clauses Ordinance, s.71) are not covered. `version_date` is the commencement/version date of the text, not necessarily the version applicable to a particular event.

## 3. Quick start

```bash
python scripts/pipeline.py                     # verify → extract → snapshot gate → citation → Lean → report
lake build && python scripts/audit.py          # Lean + zero-trust audit only
python -m unittest discover -s tests -v        # tests
python scripts/mcp_server.py                   # read-only MCP server
```

Updating the official text: `python scripts/fetch_legislation.py --scope` (stage only) → `--accept-snapshot` → `python scripts/extract_sections.py --all` → `python scripts/snapshot_manifest.py --accept --note "..."` → `python scripts/pipeline.py`. See [docs/REPRODUCE.md](docs/REPRODUCE.md).

## 4. Further documentation

- [docs/FORMALIZATION_LADDER.md](docs/FORMALIZATION_LADDER.md): five-level formalisation ladder (L0–L5)
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): architecture
- [docs/DEFECT_TAXONOMY.md](docs/DEFECT_TAXONOMY.md): defect taxonomy
- [docs/RULE_VERIFICATION.md](docs/RULE_VERIFICATION.md): provision verification
- [docs/SOURCES.md](docs/SOURCES.md): sources and evidence discipline
- [docs/REPRODUCE.md](docs/REPRODUCE.md): reproduction steps

## 5. Licence and disclaimer

- Project code and documents: MIT License (see `LICENSE`).
- Hong Kong legislation text: © HKSAR Government (HKeL / data.gov.hk open data terms); not claimed by this repo.
- For research only; **not legal advice**.
