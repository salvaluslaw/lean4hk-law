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

- 為香港教學法律（phase 1：Cap. 279 家族＋Cap. 1＋Cap. 221＋Cap. 486 私隱條例）新增 Lean 規則／定理。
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
7. **對外文件：README 要簡潔、有法源、用白話文（老闆指定）**
   - GitHub 首頁 `README.md` 直接載有：專案簡介、現況表、法源 · Sources、快速開始、文件連結；三個 README 互相連結：
     `README.md` 雙語總覽（GitHub 首頁）、`README.zh-Hant.md` 繁體中文、`README.en.md` English。
     詳細報告分開兩頁：`report/FINDINGS.zh-Hant.md`、`report/FINDINGS.en.md`，另加 `report/FINDINGS.md` 語言索引。
   - **簡潔優先**：只寫訪客需要知道的（做甚麼、現況、法律條文覆核、法源、如何跑）。不要把 bot 設定、參考架構、
     完整目錄樹、工具細節、逐步 snapshot 流程、測試數目等內部資訊放入 README；詳細內容留 `docs/` 或報告頁。
     README 內不要出現「白話文」「口語」等元語言字眼。
   - **法源 · Sources**：所有 README 及報告頁都要有。README 放：Cap. 614 s.5 Verified Copy 為準聲明、現有 scope
     每個 Cap 的版本日期及官方中英文 e-Legislation 連結表、官方資料集端點、引用格式；完整 XML SHA-256 provenance
     連結去報告頁及 `docs/SOURCES.md`。每條報告候選要逐條附官方中文／英文連結。英文頁也要保留「法源 · Sources」字樣。
   - **白話文（書面語）**：所有公開中文文件不可用粵語口語（「唔／嘅／喺／咗／啲／冇／係／睇／佢／嗰／咁／咩」等）；
     官方原文引文除外，引文保留原文。寫完用 grep 掃一次口語字才交付。
   - 所有 scope 內 Cap 都要與 README 法源表及現況數字一致；加 Cap 或更新 corpus 後要同步更新。

## 標準程序

### A. 跑 pipeline（先做）
```bash
cd "C:/Users/Salvalus_Law/Desktop/hermes project/lean4HK_Law"
export PATH="$USERPROFILE/.elan/bin:$PATH"
python scripts/pipeline.py          # verify → extract → snapshot gate → citation_audit → gen_lean → gen_audit → lake build → audit.py → report
```
輸出會更新 `data/extracted/*`、`data/findings/*`、`Lean4HKLaw/Generated/*`、`Audit.lean`、`data/reports/summary.json` 及報告三頁（`report/FINDINGS.zh-Hant.md`、`report/FINDINGS.en.md`、`report/FINDINGS.md` 索引）。
`--skip-fetch` 仍然接受（兼容，等於 no-op）；fetch 係 opt-in（`--fetch` 只 stage 候選）。

**生成物必須可重現**：derived JSON／報告唔好用 `now_iso()` 寫 `generated_at`；用 `data/sources.json` 已 pinned 嘅
snapshot metadata，因為 wall clock 會令同一 corpus 每次產生 diff。CI 用
`git status --porcelain=v1 --untracked-files=all` 檢查 `data/extracted`、`data/citations`、`data/findings`、
`data/reports`、Lean generated、`Audit.lean` 同 `report/`，同時捕捉 tracked diff 同漏 commit 嘅 untracked 生成物；
`git diff --exit-code` 單獨使用睇唔到 untracked 檔。workflow triggers 亦要包括 `report/**`，唔好只驗 Lean 檔而漏咗
detector／報告漂移。

改動 generator／detector／report 後，除常規驗收外要連跑兩次 pipeline，第二次唔可以改任何生成物：
```bash
python scripts/pipeline.py
before=$(git diff | sha256sum | cut -d' ' -f1)
python scripts/pipeline.py
after=$(git diff | sha256sum | cut -d' ' -f1)
test "$before" = "$after"
```
測試亦要用兩個 mocked clock 值分別跑 detector／report 並比較全部輸出；單跑一次 PASS 證明唔到 determinism。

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
`Checks.lean` 嘅期望值來自 `data/snapshot_manifest.json`（唔係即場 extract）。若官方文本變更影響 manifest 固定嘅
section counts、doc dates、repealed 或 internal-ref counts，而 manifest 未 accept，snapshot gate 或 `lake build` 會 fail；
純正文變更未必觸發，仍須核對 `sources.json` 雜湊同審閱 staging diff。缺 index／缺 manifest entry／缺 extracted JSON 時
`gen_lean.py` 直接 fail，唔會靜默生成 `length = 0`。

fetch 寫 XML 前要比較實際內容（或直接覆寫），唔好只比較 byte size；同長度都可以係不同內容，否則舊 XML 會配新 SHA-256。
缺 requested cap/lang、`DataResourceUrl` 或 ZIP member 要 `SystemExit` fail-closed，唔好 warning 後繼續，否則會輸出
看似成功但其實不完整／新舊混合嘅 snapshot。每個邊界先用暫存目錄＋細 ZIP fixture 寫 failing test，再修 production。
`--offline` 必須完全無網絡：缺 index／ZIP、cache 無效或要求 `--force` 時直接 `SystemExit`，唔准呼叫 `download()`。

凡讀 HKeL `Chapter.Version`，用 `common.current_version(ch)`，唔好用 `(Version)[0]`；陣列第一項唔保證係現行版本。
加一個「舊版排第一、`isCurrentVersion` 排第二」fixture，覆蓋 `gen_lean.py` 同 `citation_audit.py` 呢類共用 metadata 路徑。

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
   - 每個規則群組都要有自己嘅 `RuleAnchor`（唔可以只放一個 anchor 但 README 聲稱「每條規則有 anchor」）；
     `RuleAnchor` 要寫成單行 literal `{ cap := "...", provision := "...", versionDate := "..." }`，
     `versionDate` 要等於 `data/sources.json` 該 Cap 嘅 `version_date`，由 `TestRuleAnchors` 自動核對。
   - 寫完／改完規則，逐條對照 `data/extracted/cap_<CAP>_{zh-Hant,en}.json` 原文核對所有數值，
     並將對照表寫入 `docs/RULE_VERIFICATION.md`；未能用單一常數表達嘅例外／許可／但書要喺 docstring
     明示「未建模（L5）」（例：s.40AL(4)、s.58A(2)、s.58B(2)(a)、s.88 但書）。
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
3. 將結果寫入 `data/findings/agent_triage.json` 的 `current_reviews`（保留 meta；`items` 只係舊版偵測器嘅歷史記錄，唔好再 append／改動，測試釘死 `historical_agent_triage_items == 41`）。每條要帶 `detector_version`（等於 `findings.json` 嘅 detector）：
   ```json
   {"detector_version": "0.4.0", "reviewed_at": "2026-12-21", "reviewer": "...",
    "epistemic_status": "...", "scope": "...", "method": "...",
    "items": [{"id": "HK-D4-486-s11-numeric_token_divergence", "class": "HK-D4", "cap": "486", "section": "s11",
               "subtype": "numeric_token_divergence", "decision": "dismissed",
               "reason": "translation/drafting style: zh 「1個委員會」 = en 'a committee'",
               "evidence_url": "https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK",
               "evidence_url_en": "https://www.elegislation.gov.hk/hk/cap486!en",
               "reviewed_at": "2026-12-21", "reviewer": "...", "detector_version": "0.4.0"}]}
   ```
   `current_reviews.items` 要覆蓋現行 detector 該 Cap 嘅全部候選（`test_current_reviews_cover_every_cap486_candidate` 核對 id 集合）；被 extractor／normaliser 修正而不再出現嘅條目都保留記錄，reason 要含「resolved」.
   `decision` 用：`confirmed_candidate` / `dismissed` / `escalate_lawyer` / `outside_scope`。
   `dismissed` 一定要寫 reason（例：`date_format_difference`、`xml_markup_difference`、`translation_style`）。
   每條 reviewed item 要有 reviewer、reviewed_at、官方 evidence URL（Verified Copy 為準）。
   每條覆核過的候選都要有記錄，即使已被 normaliser 解決而不再在 `findings.json`；不在現行 findings 的 id，
   其 reason 必須含「resolved」（測試會檢查）。每批 triage 完成後更新 `agent_triage.json` 的 `summary`
   （例如加 `cap486_review`）。normaliser 規則同陷阱見 `references/normalizer.md`。
4. 重跑 `python scripts/report.py`：同時生成 `report/FINDINGS.zh-Hant.md`（繁體中文）、
   `report/FINDINGS.en.md`（English）及 `report/FINDINGS.md`（語言索引）；兩頁均合併 agent_triage、
   逐條附「法源 · Sources」連結，並有完整「法源 · Sources」一節（官方資料集端點、每 Cap 版本與 e-Legislation
   連結、所有 scope XML 的 SHA-256、引用格式、L5 限制），同時更新 `data/reports/summary.json`。
   `agent_triage.items` 係舊版偵測器嘅歷史記錄：summary 同雙語報告必須明示唔代表現行候選已覆核、舊決定唔適用於
   現行候選；precision sample 加 `historical: true` 同 `applies_to_current_candidates: false`，即使 ID 仍存在都唔准
   將舊 `dismissed` 當成現行結論。報告第五節分 5.1（`current_reviews`，現行偵測器覆核記錄）及 5.2（`items`，歷史覆核記錄）；
   summary 有 `current_reviews`（items／in_current_findings／by_decision）同 `counts.current_triage_items`。
   交接文件逐項提到舊決定時都要喺同一句標明「歷史記錄」及需要重新覆核，唔好只靠段尾通用聲明，
   否則同一 ID 仍在現行 findings 時會誤導讀者。

### D. 新增 Cap 到範圍（先做選項 A：語料＋L1/L2 檢查）
1. 編輯 `data/scope_education.json`：`phase1` 加 Cap、`phase1_roles` 加描述、由 `next_phase` 及 `next_phase_roles` 移除。
2. `python scripts/fetch_legislation.py --scope`：按官方 index 的 `DataSet.url` 自動選 ZIP pack（cap 1–300 或 301–600；
   301–600 每語言約 0.5GB，cache 在 `%LOCALAPPDATA%\lean4HKLaw\cache\zips`，不入 repo）。只 stage 候選
   （`corpus/staging/`、`data/staging/sources_candidate.json`）；核對 staging 差異（舊 Cap 應只有 timestamp 變、XML
   hash 不變）後才 `--accept-snapshot`。
3. `python scripts/extract_sections.py --all`：新 Cap 每個語言輸出 sections／refs／defs／schedules；核對中英 section 數、
   repealed 及 schedules 是否合理。
4. `python scripts/snapshot_manifest.py` 應只顯示 `Cap X: added`（同時有其他 drift 先查原因），然後
   `python scripts/snapshot_manifest.py --accept --note "..."`。
5. `python scripts/pipeline.py`：count-only Cap（不在 `DETAIL_CAPS`）會自動加 3 條 theorem
   （`capX_status`、`capX_section_count_zh`、`capX_section_count_en`），`gen_audit.py` 自動更新 `Audit.lean`。
6. 檢查新 Cap 候選：預期有一批 numeric HK-D4（多為翻譯／數字寫法差異，需 triage，不可當法例問題數量）；
   逐條查 HK-D1／D2 是否真 dangling——新 Cap 常暴露 extractor 的跨章引用判定不足（見常見坑）。若改 extractor，
   要重跑 `extract_sections.py --all`，manifest 會再 drift（受影響 Cap 的 `internal_refs` 可能變），要再 `--accept --note`。
7. 更新文件：三份 README 現況數字及法源表加新 Cap 行；`docs/SOURCES.md` 的 phase-1／next_phase 列表；
   `docs/REPRODUCE.md` 預期輸出（XML 數、theorem 數、findings 數、tests 數）；bot README 交接狀態。
   `report/FINDINGS.*.md` 由 pipeline 自動包含新 Cap。
8. 選項 B（full Lean detail）：把該 Cap 加入 `scripts/snapshot_manifest.py` 的 `DETAIL_CAPS`，re-extract → manifest
   `--accept` → pipeline；會生成逐條 Data/Checks 及 kernel 引用圖，Data 及 theorem 數增加、build 時間變長。
   manifest drift 會顯示 `Cap X.detail: False -> True`。除了 snapshot_manifest.py，也要同步改
   `scripts/report.py` 的 `DETAIL_CAPS` 及覆蓋範圍字句（中英）、三份 README 的覆蓋範圍行。Detail Cap 在 count-only
   的 3 條 theorem 之外再加 5 條：`capX_zh_en_section_parity`、`capX_repealed_sections`、`capX_internal_ref_count`、
   `capX_no_dangling_internal_refs`、`capX_no_repealed_internal_targets`。
   選項 C（L3 規則）：按 B 新增 `Rules/<Topic>.lean`、`RuleAnchor`、`docs/RULE_VERIFICATION.md` 覆核表。

### E. 推送 GitHub（老闆要求才做）
1. 先跑完整驗收：`python scripts/pipeline.py` → `lake build` → `python scripts/audit.py` →
   `python -m unittest discover -s tests -v`，全部通過才 push。
2. 本地 commit，訊息用繁體中文（書面語）。
3. `GIT_TERMINAL_PROMPT=0 timeout 120 git push origin main`；push 後 `git ls-remote origin refs/heads/main`
   核對 remote hash 等於本地 HEAD。
4. 查 CI（`gh` 未必安裝）：`curl -s "https://api.github.com/repos/salvaluslaw/lean4hk-law/actions/runs?per_page=1"`，
   核對 `head_sha` 係新 commit、`status=completed`、`conclusion=success`。
5. 最後同步 Drive 並用 `diff -r`（排除 `.git`、`.lake`、`__pycache__`）驗證，更新 bot README 交接狀態。

## 常見坑

- 「每條 L3 規則有 RuleAnchor」呢類 README 聲明必須有測試執行：用 regex 抽 `Education.lean` 內所有
  `{ cap := "...", provision := "...", versionDate := "..." }`，逐個 cap 對 `sources.json` 比對
  `version_date`（`cap` 用 `/` 分隔時要 split）；否則只加了一個 anchor 都會繼續綠燈。
- 公開 README／報告頁不可用口語（「唔係」「冇」「嘅」等），寫完用 grep 掃一次。README 測試應 assert 三份
  README 含「法源 · Sources」、官方 cap 連結、`Cap. 614` 及互相連結；不要 assert `data/snapshot_manifest.json`
  等內部欄位出現在 README（README 要保持簡潔）。報告頁測試則 assert「法源 · Sources」、官方 cap 連結、
  XML provenance 及 `SHA-256`。
- 英文跨章引用：`of that Ordinance` 指向另一條例（不是本條例），必須判為 cross-context；同一條文中的 `<ref>`
  可能被 XML 拆成多段（例如 `section 44A,` 之後約 200 字才出現 `of that Ordinance`），所以 `cross_context()`
  除了檢查 `ref_text`，也要掃 `suffix[:200]` 找 `of that (Ordinance|Regulations|Rules|Order)`，否則會產生假 HK-D1。
  改動後要 `extract --all` 並重新 accept manifest（受影響 Cap 的 `internal_refs` 會變）。
- 中文並列引用（「第20及28(5)條」「第35C(2)(c) 或 35J(2)(c)條」）必須為兩個目標保留款號 subref（`ZH_RANGE_RE` capture groups）；丟失會令 zh target 變 section-level 而 en 保留 subref，產生假 HK-D5（修前 Cap. 486 4 條、Cap. 279 5 條）。先寫 RED test（`test_zh_list_preserves_subrefs`）再改 production；改完 `extract --all` 會令受影響 zh extracted 變動，`snapshot_manifest.py` 未必 drift（子引用唔影響 count），但要重跑 `citation_audit.py` 覆核 findings 數目同更新 README／報告數字。
- 新 Cap 的 HK-D1 要先看上下文：引用其他 Cap 條號（例如精神健康條例第 44A／59O／59Q 條）不屬本 Cap 的 dangling
  internal reference；確認是 extractor 判定問題就修 extractor 並加單元測試（`TestRefParsing`），不要用手動 dismiss 掩蓋。
- HK-D5 嘅 markup-only 自動剔除要同時防中英文外部法例誤判：英文 `... of the ... Order` 同中文《…》第N條都唔係
  足以證明本條例內部引用嘅依據；英文列表要支援 Oxford comma（例如 `section 5, 6, and 7 of ...`），保留
  `of this Ordinance` 內部對照。中文外部語境要覆蓋成個列表（例如《…》第4條及第5條），唔好只檢查每個「第」
  前一個字，否則第二項起會被誤當內部引用；遇到「本條例」等內部限定要停止沿用外部語境。每個邊界先用純記憶體
  fixture 做 RED，確認外部引用仍保留 candidate，再修 parser。
- MCP 嘅 JSON schema 唔係 runtime trust boundary：handler 要自行驗證 cap（只准數字＋可選大寫後綴）、lang
  （`zh-Hant`／`en` enum）及 limit（integer、明確上下限）；負 limit 會觸發錯誤 slicing，未驗證 path components
  亦會擴大檔案存取風險。每個 invalid-input test 都要經 JSON-RPC `tools/call` 斷言 `isError=true`，另做合法查詢 smoke test。
- `decide` 對長 list 會撞 `maxRecDepth`：`Generated/Checks.lean` 已 `set_option maxRecDepth 200000`；
  新 large-list theorem 要自己加 `set_option`。
- Lean `import` 必須喺檔案最頂（doc comment 唔可以放喺 import 前）。
- Windows git-bash：native 工具（lean/lake/python）要用 `C:/...` forward-slash 路徑。
- CSV 可重現輸出要明示 `csv.DictWriter(..., lineterminator="\n")`：`.gitattributes` 規定全文字 LF，Windows
  `core.autocrlf=true` 會掩蓋預設 CRLF，Linux CI 嘅 generated status gate 會見到兩份 CSV 被改。用 byte-level LF
  regression 先 RED 再修，唔好靠本機 `git status` 判斷跨平台一致。
- `write_file` 對 CJK＋`=>` 有機會整壞；新檔案避免 literal `=>`，或用 Python `open(..., encoding="utf-8")` 寫。
- 官方 XML 更新如影響 manifest 固定嘅欄位，`Checks.lean` 嘅 `decide` 會 fail——係設計；純正文變更未必觸發。
  唔好改 theorem 遷就；要走 `fetch（stage）→ --accept-snapshot → extract → snapshot_manifest --accept` 流程。
- `gen_lean.py` 缺 HKeL index／manifest entry／extracted JSON 會直接 fail（唔會再生成 `length = 0`）；
  index cache 喺 `%LOCALAPPDATA%\lean4HKLaw\cache\index`，CI 要 `fetch_legislation.py --index-only`。
- `extract_sections.py` 嘅 subsection label 用顯示 `<num>` 文字（唔用 `@name` 屬性）；兩者唔一致會記入
  `subsection_attr_mismatches`。`section_refs` 會合併相鄰 XML `<ref>` 片段（例如「第13及」+「15條」），
  但只限同一 parent、中間只有連接詞、而且合併後解析到內部引用。
- `normalize.py` 改動會影響 findings 數目；改完一定要跑 `python scripts/citation_audit.py` 同 fixtures test，
  並 bump `DETECTOR_VERSION` 同 normaliser label（例如 v2），（如候選數大變）更新 README 數據同 agent_triage 說明。
  常見新規則（月份只認大寫、third party 短語、ordinal 例外、zh「N或N以上」折疊）見 `references/normalizer.md`。
- `audit.py` 對 `lake env lean Audit.lean` 輸出用 DOTALL regex 處理多行 axiom list；`Audit.lean` 一定由
  `gen_audit.py` 生成，唔好手動加 `#print axioms` 後又唔同步（exact-set 會 fail）。
- skill 更新後要同步 repo `skills/hk-law-lean/` 同 `bot/lean4hk-law/skills/hk-law-lean/`（`cp -r` 後 `diff -r`），否則跨機重建會用舊版技能。
- 雙語報告由同一個 `render(lang)` 生成，所有 label（「覆核者」、「覆核日期」、引文標籤、來源連結文字）都要
  逐個按 `zh` 分支，否則英文頁會混入中文全形冒號／中文 label。測試要同時 assert 三份 README 同兩份報告頁
  含「法源 · Sources」、官方連結（README 加 `Cap. 614`，報告頁加 `XML provenance`／`SHA-256`），否則半中半英
  唔會發現；不要在 README 測試 assert `data/snapshot_manifest.json` 等內部欄位（README 要保持簡潔）。

## 參考

- `references/lean-conventions.md` — 寫 Lean 嘅具體規矩同例子
- `references/normalizer.md` — HK-D4 數字正規化規則、triage 判斷同陷阱
- `docs/DEFECT_TAXONOMY.md` — HK-D1…D9 分類同 triage 用語
- `docs/SOURCES.md` — 官方來源、provenance、引用格式
- `docs/RULE_VERIFICATION.md` — L3 規則逐條對照官方中英文文本嘅覆核表
- `docs/FORMALIZATION_LADDER.md` — L0–L5 階梯同禁止反模式
- `docs/AGENT_PIPELINE.md` — 多模型分工流程
