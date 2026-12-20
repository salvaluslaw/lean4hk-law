# Agent 流水線（AGENT_PIPELINE）

三個法律 Lean 專案嘅分工都係「**確定性工具做 bulk work → LLM triage／撰寫 → Lean kernel 驗證 → 人律師覆核**」。
Lean4HK Law 照呢個模式：

```
[1] 確定性 detectors（Python）           citation_audit.py → 候選 + triage log
        ↓
[2] LLM 長上下文通讀（bot 做）          讀整份文書（不只用 snippet）搵 D6 類「全篇才見到」缺陷
        ↓
[3] Triage 決策模型 / 第二判官          對每個候選：confirmed_candidate / dismissed / escalate_lawyer
        ↓
[4] LLM 起草 Lean（bot 做）              L2 引用定理、L3 規則 model
        ↓
[5] Lean kernel 驗證                    lake build + scripts/audit.py（zero-trust + axioms）
        ↓
[6] 人手律師覆核                        公開 finding 前必要；記錄 reviewer/date/source
```

## Bot 每次開工嘅標準程序

1. **讀狀態**：`git status`（如有 git）／`data/sources.json` 版本、`data/reports/summary.json`、
   `bot\lean4hk-law\README.md` 交接狀態。
2. **重跑確定性 pipeline**（fast path）：
   `python scripts/pipeline.py`
   （verify → extract → citation_audit → gen_lean → gen_audit → lake build → audit.py → report）。
3. **揀工作項**：
   - 新 Cap：更新 `data/scope_education.json` → `python scripts/fetch_legislation.py --scope`（只 stage；確認後 `--accept-snapshot`）→
     `extract_sections.py --all` → `snapshot_manifest.py --accept --note "..."` → pipeline。
   - 新 L3 規則：讀 `data/extracted/cap_279_zh-Hant.json`（＋en）確認條文最新版本；喺
     `Lean4HKLaw/Rules/Education.lean`（或新 module）寫 `def` + theorem + `RuleAnchor`；
     跑 `python scripts/gen_audit.py` 自動更新 `Audit.lean`（唔好手改）。
   - 候選 triage：逐條用 `data/extracted/...` 讀上下文＋`statute_status` 查狀態；
     結果寫 `data/findings/agent_triage.json`（唔好改 `findings.json`），每條附 reviewer／reason／官方 link／reviewed_at。
4. **Lean 撰寫規矩**（詳見 skill `skills/hk-law-lean/references/lean-conventions.md`）：
   - 零依賴、零 sorry/native_decide/自訂 axiom；證明用 `decide` / `omega` / `rfl` / 結構歸納。
   - theorem 名要有意義（`cap279_no_dangling_internal_refs`），docstring 講明「encoded model」＋條號＋版本日期。
   - 每個 theorem 自動入 `Audit.lean`（gen_audit.py）；`audit.py` 做 exact-set 檢查，漏一個即 fail。
   - 常數定理只係 regression guard，唔係法律正確性證明；要用 `RuleAnchor` 對照官方原文。
   - `set_option maxRecDepth` 已喺 Generated/Checks.lean 設定；新 large-list 定理要自己加。
5. **必跑驗收**：`lake build` → `python scripts/audit.py` → `python -m unittest discover -s tests -v`。
6. **更新** `report/FINDINGS.zh-Hant.md`、`report/FINDINGS.en.md`、`report/FINDINGS.md`（索引，全部自動生成，兩頁均含「法源 · Sources」）、README 數據表（如變）、`bot\lean4hk-law\README.md` 交接狀態。
7. **同步 Drive**（見 bot README 鐵律）：本機做完 → `cp -r` 上 `G:\My Drive\hermes project\lean4HK_Law\` → `cmp` 驗證。

## 平行參考（lawlean 嘅 prompt 分工，HK 版）

| 角色 | 做咩 | 喺 HK 對應 |
|---|---|---|
| Long-context reader | 通讀整份 statute，列出 D6「全篇才見到」疑點，附 exact quote | bot 主模型（deepseek-flash，長上下文）讀 `cap_279_*.json` 全文 |
| Decision model / second judge | 對候選排序＋真假判斷（用 whole statute 做 state） | bot 第二輪（或本地 Ollama 模型）獨立判斷；保留分歧 |
| Deterministic detectors | 引用圖、status、雙語差異、編號重複 | `citation_audit.py` |
| IR writer | 將規則寫成結構化 IR（本專案直接寫 Lean `def` + theorem） | `gen_lean.py`（結構部分）／bot 手寫 L3 module |
| Kernel | 100% 確定性驗證 | `lake build` + `audit.py` |

## 唔好做嘅嘢

- 唔好淨係餵 snippet 俾 LLM 就叫佢判斷（polish 經驗：定義條文喺別處，snippet 會令佢睇唔到矛盾）。
- 唔好俾 LLM 直接寫 `Generated/*.lean`（要經 Python 生成，否則 corpus drift 會無聲）。
- 唔好跳過 `audit.py`；唔好為咗過 build 而弱化 theorem。
