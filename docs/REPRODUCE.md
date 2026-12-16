# 重現（REPRODUCE）

環境：Python 3.11+（stdlib only）、git-bash、Lean 4.36.0（elan）。

```bash
export PATH="$USERPROFILE/.elan/bin:$PATH"   # Windows git-bash（Linux/macOS 通常已喺 PATH）

# 0) 首次：安裝 Lean（如未有）
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o elan-init.sh
sh elan-init.sh -y --default-toolchain leanprover/lean4:v4.36.0

# 1) 官方語料（index + ZIP 驗證 + 抽 XML；ZIP 大，cache 喺 %LOCALAPPDATA%\lean4HKLaw\cache）
python scripts/fetch_legislation.py --scope

# 2) 全流水線（extract → citation_audit → gen_lean → lake build → audit.py → report）
python scripts/pipeline.py --skip-fetch

# 3) 分步（debug）
python scripts/extract_sections.py --all
python scripts/citation_audit.py
python scripts/gen_lean.py
lake build
python scripts/audit.py
python scripts/report.py

# 4) 測試
python -m unittest discover -s tests -v
```

## 預期輸出

- `lake build`：`Build completed successfully`（約 17 秒，14 jobs；`Checks.lean` 嘅 kernel decide 佔大部分）。
- `scripts/audit.py`：`AUDIT PASSED`（49 theorems，零問題）。
- `scripts/citation_audit.py`（snapshot 2026-12-14 ZIP）：`findings: 181 … HK-D4 104, HK-D5 77`（數字隨官方 XML 更新會變）。
- `tests`：15 tests OK。

## 版本與 hash

- ZIP 驗證對照官方 list JSON 內 `DataSet[].DataResource.sha256` / `fileSize`（2026-12-14）。
- 每個 Cap XML 嘅 sha256 喺 `data/sources.json`。
- 若 `lake build` 有 `decide` 定理 fail：官方文本變咗。流程係
  `python scripts/fetch_legislation.py --scope --force` → `pipeline.py --skip-fetch` → 處理新差異
  （**唔好**改 theorem 去迎合舊預期；要重新審視）。
