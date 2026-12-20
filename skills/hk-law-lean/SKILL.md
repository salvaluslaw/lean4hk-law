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
   `unsafe`、`partial`。新 theorem 唔好手改 `Audit.lean`：跑 `python scripts/gen_audit.py` 自動生成 `#print axioms`，
   `scripts/audit.py` 會做 exact-set 檢查（漏一個即 fail）；要 PASS。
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
python scripts/pipeline.py          # verify → extract → citation_audit → gen_lean → gen_audit → lake build → audit.py → report
```
輸出會更新 `data/extracted/*`、`data/findings/*`、`Lean4HKLaw/Generated/*`、`Audit.lean`、`report/FINDINGS.md`。
`--skip-fetch` 仍然接受（兼容，等於 no-op）；fetch 係 opt-in（`--fetch` 只 stage 候選）。

### A2. 官方 snapshot 更新（兩步，唔會自動 commit）
```bash
python scripts/fetch_legislation.py --scope                 # 下載+驗證 ZIP，只寫 corpus/staging + data/staging
# 審閱 staging 差異後：
python scripts/fetch_legislation.py --scope --accept-snapshot   # 寫入 corpus/raw/xml + data/sources.json
python scripts/extract_sections.py --all
python scripts/snapshot_manifest.py                          # 顯示 drift（exit 1 如有差異）
python scripts/snapshot_manifest.py --accept --note "why"    # 明確接受新期望值
python scripts/pipeline.py
```
`Checks.lean` 嘅期望值來自 `data/snapshot_manifest.json`（唔係即場 extract），所以官方文本一變但 manifest 未 accept，
`lake build` 一定 fail；缺 index／缺 manifest entry／缺 extracted JSON 時 `gen_lean.py` 直接 fail，唔會靜默生成 `length = 0`。

### B. 新增 L3 規則（例：另一條有數字門檻嘅條文）
1. 讀 `data/extracted/cap_279_zh-Hant.json`（同 `_en.json`）搵該 section；確認 `reason` 係 `inEffect`、
   `startPeriod`、原文 quote。可用 `scripts/mcp_server.py` 嘅 `get_section` 或直接讀 JSON。
2. 喺 `Lean4HKLaw/Rules/Education.lean`（或 `Rules/<Topic>.lean` + 加 import 到 `Lean4HKLaw.lean`）
   寫 `def` + theorem + `RuleAnchor`（cap/provision/versionDate）。規則編碼要：
   - 用 `Nat`/`Int`，唔用浮點；單位寫喺 docstring。
   - docstring 寫明「encoded model」＋條號＋版本日期。
   - 界限／期限同時寫上下限（例如 `noticeDay ≤ appealDay && appealDay ≤ noticeDay + 21`）＋邊界測試
     （通知前、當日、最後一日、超期一日）。
   - 「唔適用／有上限／需許可／未建模」用明確 sum type（例：`ClassSizeRule`），唔好共用 `Option.none`／`Bool`。
   - 常數定理只係 regression guard，唔係法律正確性證明；法律正確性要靠 anchor＋人手覆核（L5）。
   - 證明用 `decide` / `omega` / `rfl` / 結構歸納。
3. 跑 `python scripts/gen_audit.py` 自動更新 `Audit.lean`（唔好手改）。
4. `lake build` → `python scripts/audit.py`。注意：新 module 記得檔案頂 `import Lean4HKLaw.Core`（如有需要用 Core 類型）。

### C. Triage 候選
1. 讀 `data/findings/findings.json`。ID 係穩定 slug（`HK-D4-279-s14-paragraph_count_divergence`），重跑唔會變。
   `data/findings/findings.json` 已經只保留未 dismissed 候選；自動剔除在 `triage_log`（附原因，包括
   token-1 翻譯風格、XML `<ref>` markup 不對稱、XML subsection `@name` 屬性瑕疵、歷史保留引用）。
2. 每條候選：讀 `data/extracted/cap_<CAP>_zh-Hant.json` 同 `_en.json` 嘅完整 section（唔好只用 snippet），
   睇 `block_text` 同原始 XML（必要時）。數字差異先睇 `scripts/normalize.py` 已經處理咗咩；新增格式規則
   要同時加 fixture 去 `tests/fixtures/triage_cases.json`（標明 true/false positive）。
3. 將結果寫入 `data/findings/agent_triage.json`（呢個檔已存在；保留 meta，append/update `items`）：
   ```json
   {"id": "HK-D4-279-s14-paragraph_count_divergence", "class": "HK-D4", "cap": "279", "section": "s14",
    "subtype": "paragraph_count_divergence", "decision": "dismissed",
    "reason": "XML markup difference only ...", "evidence_url": "https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK",
    "evidence_url_en": "https://www.elegislation.gov.hk/hk/cap279!en",
    "reviewed_at": "2026-12-16", "reviewer": "lean4hk-law (agent review)"}
   ```
   `decision` 用：`confirmed_candidate` / `dismissed` / `escalate_lawyer` / `outside_scope`。
   `dismissed` 一定要寫 reason（例：`date_format_difference`、`xml_markup_difference`、`translation_style`）。
   每條 reviewed item 要有 reviewer、reviewed_at、官方 evidence URL（Verified Copy 為準）。
4. 重跑 `python scripts/report.py`：同時生成 `report/FINDINGS.zh-Hant.md`（繁體中文）、
   `report/FINDINGS.en.md`（English）及 `report/FINDINGS.md`（語言索引）；兩頁均合併 agent_triage、
   逐條附「法源 · Sources」連結，並有完整「法源 · Sources」一節（官方資料集端點、每 Cap 版本與 e-Legislation
   連結、18 個 XML 的 SHA-256、引用格式、L5 限制），同時更新 `data/reports/summary.json`。

### D. 新增 Cap 到範圍
1. 編輯 `data/scope_education.json`（`phase1` 加 Cap；`phase1_roles` 加描述；`next_phase` 移除）。
2. `python scripts/fetch_legislation.py --scope`（大 ZIP 會落 machine cache；留意 301+ 係另一 pack，550MB+；
   只 stage）→ 確認後 `--accept-snapshot`。
3. `python scripts/extract_sections.py --all` → `python scripts/snapshot_manifest.py --accept --note "..."`（新 cap 要入 manifest）
   → `python scripts/pipeline.py` → 更新 README 數據表。
4. 注意：`DETAIL_CAPS`（279/279A）以外嘅 Cap 只生成 section count 定理；要 full detail 就改
   `scripts/snapshot_manifest.py` 嘅 `DETAIL_CAPS`（Data/Checks 由 manifest `detail` flag 決定）。

## 常見坑

- `decide` 對長 list 會撞 `maxRecDepth`：`Generated/Checks.lean` 已 `set_option maxRecDepth 200000`；
  新 large-list theorem 要自己加 `set_option`。
- Lean `import` 必須喺檔案最頂（doc comment 唔可以放喺 import 前）。
- Windows git-bash：native 工具（lean/lake/python）要用 `C:/...` forward-slash 路徑。
- `write_file` 對 CJK＋`=>` 有機會整壞；新檔案避免 literal `=>`，或用 Python `open(..., encoding="utf-8")` 寫。
- 官方 XML 一更新，`Checks.lean` 嘅 `decide` 會 fail（期望值嚟自 `data/snapshot_manifest.json`）——係設計，
  唔好改 theorem 遷就；要走 `fetch（stage）→ --accept-snapshot → extract → snapshot_manifest --accept` 流程。
- `gen_lean.py` 缺 HKeL index／manifest entry／extracted JSON 會直接 fail（唔會再生成 `length = 0`）；
  index cache 喺 `%LOCALAPPDATA%\lean4HKLaw\cache\index`，CI 要 `fetch_legislation.py --index-only`。
- `extract_sections.py` 嘅 subsection label 用顯示 `<num>` 文字（唔用 `@name` 屬性）；兩者唔一致會記入
  `subsection_attr_mismatches`。`section_refs` 會合併相鄰 XML `<ref>` 片段（例如「第13及」+「15條」），
  但只限同一 parent、中間只有連接詞、而且合併後解析到內部引用。
- `normalize.py` 改動會影響 findings 數目；改完一定要跑 `python scripts/citation_audit.py` 同 fixtures test，
  並（如候選數大變）更新 README 數據同 agent_triage 說明。
- `audit.py` 對 `lake env lean Audit.lean` 輸出用 DOTALL regex 處理多行 axiom list；`Audit.lean` 一定由
  `gen_audit.py` 生成，唔好手動加 `#print axioms` 後又唔同步（exact-set 會 fail）。

## 參考

- `references/lean-conventions.md` — 寫 Lean 嘅具體規矩同例子
- `docs/DEFECT_TAXONOMY.md` — HK-D1…D9 分類同 triage 用語
- `docs/SOURCES.md` — 官方來源、provenance、引用格式
- `docs/FORMALIZATION_LADDER.md` — L0–L5 階梯同禁止反模式
- `docs/AGENT_PIPELINE.md` — 多模型分工流程
