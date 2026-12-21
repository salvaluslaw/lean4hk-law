# 重現（REPRODUCE）

環境：Python 3.11+（stdlib only）、git-bash、Lean 4.36.0（elan）。

```bash
export PATH="$USERPROFILE/.elan/bin:$PATH"   # Windows git-bash；Linux/macOS 通常已在 PATH

# 0) 首次：安裝 Lean（如尚未安裝）
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o elan-init.sh
sh elan-init.sh -y --default-toolchain leanprover/lean4:v4.36.0

# 1) 首次／更新官方語料（ZIP cache 在 %LOCALAPPDATA%\lean4HKLaw\cache）
python scripts/fetch_legislation.py --index-only              # 預設重新下載官方 index
python scripts/fetch_legislation.py --scope                   # 只寫 staging，不更新正式語料
#    審閱 staging 差異後，才接受完全相同的已審閱位元組（不重新連網）：
python scripts/fetch_legislation.py --scope --accept-snapshot
#    明確離線重現時重用舊 index／ZIP；缺漏、無效或 --force 會 fail-closed，不下載：
python scripts/fetch_legislation.py --index-only --offline

# 2) 全流水線（verify → extract → snapshot gate → citation_audit → gen_lean → gen_audit → lake build → audit.py → report）
python scripts/pipeline.py

# 3) 分步除錯
python scripts/verify_corpus.py
python scripts/extract_sections.py --all
python scripts/snapshot_manifest.py
python scripts/citation_audit.py
python scripts/gen_lean.py
python scripts/gen_audit.py
lake build
python scripts/audit.py
python scripts/report.py

# 4) 測試
python -m unittest discover -s tests -v
```

## 預期輸出（2026-12-21 本機實跑）

- `scripts/verify_corpus.py`：`CORPUS VERIFIED: 20 XML files match data/sources.json (sha256 + size)`。
- `scripts/snapshot_manifest.py`：`snapshot matches data/snapshot_manifest.json`；有未接受的 drift 時，pipeline 在產生 Lean／報告前停止。
- `lake build`：`Build completed successfully`（14 jobs）。
- `scripts/audit.py`：`AUDIT PASSED`（88 theorems，exact audit set + axiom audit + corpus parity）。
- `scripts/citation_audit.py`（detector v0.4.0、normaliser v2）：282 條覆核候選（HK-D4 279、HK-D5 3；Cap. 486 佔 51），另有 102 條自動 triage 剔除。數字是 detector 輸出，不是法律錯誤或法律意見；收緊 token-one 自動剔除後，未能確認對應關係的差異會保留為候選。中文並列引用（如「第20及28(5)條」）現已保留款號子引用，中英引用集不對稱的假 HK-D5 候選不再出現。
- `scripts/report.py`：`report/FINDINGS.zh-Hant.md`、`report/FINDINGS.en.md`、`report/FINDINGS.md`（語言索引）及 `data/reports/summary.json`；兩頁均含「法源 · Sources」。第五節分為 5.1 現行候選覆核記錄（detector v0.4.0；Cap. 486 55 條）及 5.2 歷史覆核記錄（舊版偵測器）。
- `tests`：84 tests OK。

## 版本、雜湊與限制

- ZIP 驗證對照官方 list JSON 內 `DataSet[].DataResource.sha256` / `fileSize`；ZIP member 另有數量及解壓大小上限。
- 每個 Cap XML 的 SHA-256 記錄在 `data/sources.json`；`verify_corpus.py` 核對正式 XML 的雜湊、大小、Cap／語言及路徑 containment。
- 抽取器只讀 `sources.json` 指定的精確 `xml_file`，不會因同 Cap 存在另一個版本而由檔名排序決定輸出。
- `data/snapshot_manifest.json` 固定經審核的 section counts、doc dates、repealed 及 internal-ref counts；`Checks.lean` 由 manifest 生成。manifest 本身未另存正文 SHA-256；正文位元組的完整性閘門是 `sources.json` 加 `verify_corpus.py`，若兩者同時被更新，仍須審閱 staging diff，不能依賴 manifest 發現所有正文變更。
- Drift 流程：`fetch --scope`（stage）→ 審閱 → `--accept-snapshot`（promote staging）→ `extract --all` → `snapshot_manifest.py`（檢視 drift）→ `snapshot_manifest.py --accept --note "..."` → `pipeline.py`。不得修改 theorem 以迎合未接受的舊預期。
- 不得手改 `Audit.lean`／`Generated/*.lean`：前者由 `scripts/gen_audit.py` 生成，後者由 `scripts/gen_lean.py` 生成。CI 會重跑並以 `git status --porcelain=v1 --untracked-files=all` 檢查 extracted、citations、findings、reports、Lean generated、`Audit.lean` 及雙語報告；tracked 差異或未追蹤生成物均會令閘門失敗。
