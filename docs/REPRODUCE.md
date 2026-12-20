# 重現（REPRODUCE）

環境：Python 3.11+（stdlib only）、git-bash、Lean 4.36.0（elan）。

```bash
export PATH="$USERPROFILE/.elan/bin:$PATH"   # Windows git-bash（Linux/macOS 通常已喺 PATH）

# 0) 首次：安裝 Lean（如未有）
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o elan-init.sh
sh elan-init.sh -y --default-toolchain leanprover/lean4:v4.36.0

# 1) 首次／更新官方語料（index + ZIP 驗證；ZIP 大，cache 喺 %LOCALAPPDATA%\lean4HKLaw\cache）
python scripts/fetch_legislation.py --index-only
python scripts/fetch_legislation.py --scope                 # 只 stage 候選 snapshot，唔 commit
#    睇完 diff 才：python scripts/fetch_legislation.py --scope --accept-snapshot

# 2) 全流水線（verify → extract → citation_audit → gen_lean → gen_audit → lake build → audit.py → report）
python scripts/pipeline.py

# 3) 分步（debug）
python scripts/verify_corpus.py
python scripts/extract_sections.py --all
python scripts/citation_audit.py
python scripts/gen_lean.py
python scripts/gen_audit.py
lake build
python scripts/audit.py
python scripts/report.py

# 4) 測試
python -m unittest discover -s tests -v
```

## 預期輸出

- `scripts/verify_corpus.py`：`CORPUS VERIFIED: 20 XML files match data/sources.json (sha256 + size)`。
- `lake build`：`Build completed successfully`（14 jobs；`Checks.lean` 嘅 kernel decide 佔大部分）。
- `scripts/audit.py`：`AUDIT PASSED`（88 theorems，exact audit set + axiom audit + corpus parity）。
- `scripts/citation_audit.py`（snapshot 2026-12-20，Cap. 486 detail；normaliser v2）：`findings: 43`（全部 HK-D4：numeric 41、paragraph 2；Cap. 486 佔 6），另有 332 條自動 triage 剔除（附原因）。
- `scripts/report.py`：`report/FINDINGS.zh-Hant.md`、`report/FINDINGS.en.md`、`report/FINDINGS.md`（語言索引）及 `data/reports/summary.json`；兩頁均含「法源 · Sources」。
- `tests`：32 tests OK。

## 版本與 hash

- ZIP 驗證對照官方 list JSON 內 `DataSet[].DataResource.sha256` / `fileSize`。
- 每個 Cap XML 嘅 sha256 喺 `data/sources.json`；`verify_corpus.py` 會核對 committed XML。
- `data/snapshot_manifest.json` 記錄經審核嘅期望值（section counts／doc dates／repealed／internal-ref count），
  `Checks.lean` 由 manifest 生成 —— **官方文本變但 manifest 未 accept，`lake build` 會 fail**（已實測）。
- Drift 流程：
  `python scripts/fetch_legislation.py --scope`（stage）→ `--accept-snapshot`（commit corpus）→
  `python scripts/extract_sections.py --all` → `python scripts/snapshot_manifest.py`（睇 drift）→
  `python scripts/snapshot_manifest.py --accept --note "..."` → `python scripts/pipeline.py`。
  **唔好**改 theorem 去迎合舊預期。
- 唔好手改 `Audit.lean`／`Generated/*.lean`：前者由 `scripts/gen_audit.py` 重新生成，
  後者由 `scripts/gen_lean.py` 生成；CI 會重跑並用 `git diff --exit-code` 檢查。
