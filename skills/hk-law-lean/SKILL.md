---
name: hk-law-lean
description: Use when formalising HK teaching law in Lean 4 or triaging audit candidates.
version: 0.1.0
author: Lean4HK Law bot
license: MIT
metadata:
  hermes:
    tags: [lean4, hong-kong-law, education-law, formalisation, verification]
---

# HK Law → Lean 4（Lean4HK Law）

## 何時用

- 為香港教學法律（phase 1：Cap. 279 家族＋Cap. 1＋Cap. 221）新增 Lean 規則／定理。
- 跑／重跑 corpus pipeline，或 triage `data/findings/findings.json` 嘅覆核候選。
- 新增 phase-2 Cap 到範圍（`data/scope_education.json` → fetch → extract → audit）。
- 任何要答「呢條法例喺 Lean 入面證明到咩」嘅問題。

## 專案位置（NR200）

- `C:\Users\Salvalus_Law\Desktop\hermes project\lean4HK_Law\`（工作區）
- `G:\My Drive\hermes project\lean4HK_Law\`（Drive 備份；只喺本機做嘢，做完 sync 上去）
- 大 ZIP cache：`%LOCALAPPDATA%\lean4HKLaw\cache\zips\`（唔 sync）
- Lean：`~/.elan/bin`，toolchain `leanprover/lean4:v4.36.0`

## 鐵律（每次開工先讀）

1. **Epistemic**：Lean 只證明 pinned corpus／編碼模型嘅性質；detector 報「覆核候選」唔係裁決；唔提供法律意見。
   L5（事實、裁量、判例、法律權威）永遠留喺 kernel 外。
2. **Zero-trust Lean**：禁止 `sorry`、`admit`、`native_decide`、自訂 `axiom`、`@[extern]`、`implemented_by`、
   `unsafe`、`partial`。新 theorem 要加 `#print axioms` 去 `Audit.lean`；`scripts/audit.py` 要 PASS。
3. **不要手改 Generated**：`Lean4HKLaw/Generated/*.lean` 由 `scripts/gen_lean.py` 生成；改就改 Python 再 regenerate。
4. **答案要有依據**：引用條文用「《教育條例》（第279章）第X條」格式＋官方 e-Legislation link；
   唔確定就寫「未能核實」，唔准估。
5. **改完必跑**：`lake build` → `python scripts/audit.py` → `python -m unittest discover -s tests -v`。
6. **同步**：本機改完 + 驗證 → 更新交接狀態 → `cp -r` 上 Drive → `cmp` 驗證。

## 標準程序

### A. 跑 pipeline（先做）
```bash
cd "C:/Users/Salvalus_Law/Desktop/hermes project/lean4HK_Law"
export PATH="$USERPROFILE/.elan/bin:$PATH"
python scripts/pipeline.py --skip-fetch
```
輸出會更新 `data/extracted/*`、`data/findings/*`、`Lean4HKLaw/Generated/*`、`report/FINDINGS.md`。

### B. 新增 L3 規則（例：另一條有數字門檻嘅條文）
1. 讀 `data/extracted/cap_279_zh-Hant.json`（同 `_en.json`）搵該 section；確認 `reason` 係 `inEffect`、
   `startPeriod`、原文 quote。可用 `scripts/mcp_server.py` 嘅 `get_section` 或直接讀 JSON。
2. 喺 `Lean4HKLaw/Rules/Education.lean`（或 `Rules/<Topic>.lean` + 加 import 到 `Lean4HKLaw.lean`）
   寫 `def` + theorem。規則編碼要：
   - 用 `Nat`/`Int`，唔用浮點；單位寫喺 docstring。
   - docstring 寫明「encoded model」＋條號＋版本日期。
   - 證明用 `decide` / `omega` / `rfl` / 結構歸納。
3. 加 `#print axioms Lean4HKLaw.Rules.Education.<theorem>` 到 `Audit.lean`。
4. `lake build` → `python scripts/audit.py`。

### C. Triage 候選
1. 讀 `data/findings/findings.json` 揀類別（由 HK-D4/D5 開始；D1/D2/D3 應該係 0）。
2. 每條候選：讀 `data/extracted/cap_<CAP>_zh-Hant.json` 同 `_en.json` 嘅完整 section（唔好只用 snippet），
   睇 `block_text`。必要時開官方 e-Legislation web link（`data/sources.json` 有）。
3. 將結果寫入 `data/findings/agent_triage.json`（新檔，唔好改 `findings.json`）：
   ```json
   {"items": [{"id": "HK-D4-0006", "decision": "confirmed_candidate", "reason": "zh missing 5A subsection ...",
               "evidence_url": "https://www.elegislation.gov.hk/hk/cap279A!zh-Hant-HK", "reviewed_at": "2026-12-16"}]}
   ```
   `decision` 用：`confirmed_candidate` / `dismissed` / `escalate_lawyer` / `outside_scope`。
   `dismissed` 一定要寫 reason（例：`date_format_difference`、`translation_ellipsis`、`historical_savings_reference`）。
4. 更新 `report/FINDINGS.md`（重跑 `python scripts/report.py` 唔會郁 agent_triage；如需合併可另外輸出）。

### D. 新增 Cap 到範圍
1. 編輯 `data/scope_education.json`（`phase1` 加 Cap；`phase1_roles` 加描述；`next_phase` 移除）。
2. `python scripts/fetch_legislation.py --scope`（大 ZIP 會落 machine cache；留意 301+ 係另一 pack，550MB+）。
3. `python scripts/pipeline.py --skip-fetch` → build → audit → 處理新出現嘅候選／更新 README 數據表。

## 常見坑

- `decide` 對長 list 會撞 `maxRecDepth`：`Generated/Checks.lean` 已 `set_option maxRecDepth 200000`；
  新 large-list theorem 要自己加 `set_option`。
- Lean `import` 必須喺檔案最頂（doc comment 唔可以放喺 import 前）。
- Windows git-bash：native 工具（lean/lake/python）要用 `C:/...` forward-slash 路徑。
- `write_file` 對 CJK＋`=>` 有機會整壞；新檔案避免 literal `=>`，或用 Python `open(..., encoding="utf-8")` 寫。
- 官方 XML 一更新，`Checks.lean` 嘅 `decide` 會 fail——係設計，唔好改 theorem 遷就。

## 參考

- `references/lean-conventions.md` — 寫 Lean 嘅具體規矩同例子
- `docs/DEFECT_TAXONOMY.md` — HK-D1…D9 分類同 triage 用語
- `docs/SOURCES.md` — 官方來源、provenance、引用格式
- `docs/FORMALIZATION_LADDER.md` — L0–L5 階梯同禁止反模式
- `docs/AGENT_PIPELINE.md` — 多模型分工流程
