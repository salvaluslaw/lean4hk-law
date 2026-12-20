# Lean4HK_Law — 香港教學法律 Lean 4 形式化（繁體中文）

[English README](README.en.md) · [雙語總覽 Bilingual overview](README.md) · [詳細報告：繁體中文](report/FINDINGS.zh-Hant.md) / [English](report/FINDINGS.en.md)

**GitHub**：https://github.com/salvaluslaw/lean4hk-law · **CI**：Lean build + zero-trust audit（passing）· **Licence**：MIT（code/docs）

> **範圍（phase 1）**：香港教學法律（Hong Kong education / teaching law），以官方 Hong Kong e-Legislation（HKeL）
> open data XML 為唯一語料來源：Cap. 279《教育條例》、279A–279F、Cap. 1《釋義及通則條例》、
> Cap. 221《刑事訴訟程序條例》。其他法律範疇留待後續 phase（見 `data/scope_education.json` 的 `next_phase`）。
>
> **認識論邊界（最重要）**：Lean kernel 只證明「已固定版本文本／編碼模型」的性質。
> Detector 輸出為 **覆核候選（review candidates），並非裁決（verdicts）**。
> 本專案 **不提供法律意見**，亦非官方法例文本；法律準確版本以 e-Legislation 的 Verified Copy PDF 為準
> （《法例發布條例》Cap. 614 s.5）。

本專案由 bot profile **Lean4HK Law**（`lean4hk-law`，model `deepseek-flash`）操作。
bot 設定真源：`hermes project\bot\lean4hk-law\README.md`（Google Drive 同步）。

---

## 一、參考架構（三個法律 Lean 專案）

| 參考 | 借鏡的設計 |
|---|---|
| `polish-law-lean` (mateuszkardas) | **零依賴 Lean**、約 3 秒 build；Lean 只檢查日期／狀態事實，不假裝完整規則形式化；theorem 以 `decide` 作用於官方資料 |
| `lawlean` (Isaac-Kwon) | statute → **引用圖（citation graph）** → rule-based analyses → LLM IR → Lean；「reports review candidates, not verdicts」；方法文件、QA 流程、SPDX |
| `lean-mexican-law` (CoyStan) | **五層形式化階梯**（明確區分 Lean 證明到甚麼、證明不到甚麼，法律裁量留在 kernel 外）；`SKILL.md` + **只讀 MCP server**；zero-trust audit（禁用 sorry／native_decide／自訂 axiom，逐個 theorem `#print axioms`） |
| 附加：`lean-macau-law` (Witmanyin) | **雙語核驗**（中／葡文本結構、引用對照）——借用為香港中英對照差異檢測（HK-D4／HK-D5）；CHARTER 式 scope 與 evidence 紀律 |

---

## 二、目前成果（2026-12-16 v0.1；法律條文覆核 2026-12-20）

| 項目 | 值 |
|---|---|
| Phase-1 文書 | 9 個 Cap：279、279A、279B、279C、279D、279E、279F、1、221 |
| 語料來源 | DOJ open data ZIP（en + zh-Hant，cap 1–300 current version），**已對官方 `sha256` + `fileSize` 驗證** |
| XML 抽取 | 279：165 條／279A：115 條／221：266 條／1：121 條……中英對齊 |
| Lean | Lean 4.36.0，零外部依賴（無 Mathlib），`lake build` **成功**（14 jobs） |
| Kernel theorems | 80 條；`Audit.lean` 由 `scripts/gen_audit.py` 自動生成，`scripts/audit.py` 執行 exact-set 檢查；**PASS**：零 `sorry`／零 `native_decide`／零自訂 axiom |
| 法律條文覆核 | 已逐條對照官方中英文 XML 覆核全部 L3 數值規則，結果一致；每條規則設 `RuleAnchor`（cap／provision／versionDate）。詳見 [docs/RULE_VERIFICATION.md](docs/RULE_VERIFICATION.md) |
| 覆核候選 | 38 條（全部 HK-D4：numeric 36、paragraph 2），另 279 條自動 triage 剔除（附原因：token-1 翻譯風格 199、XML `<ref>` markup 不對稱 67、XML subsection `@name` 屬性瑕疵 11、歷史保留引用 2）；HK-D1／D2／D3 現時為 0 |
| 人手抽樣覆核 | `data/findings/agent_triage.json`：15 條（3 條核心結構／paragraph 覆核 + 12 條 numeric precision sample；4 confirmed／11 dismissed，其中 3 條已不在現行候選清單） |
| 測試 | 31 tests OK |
| 報告 | `report/FINDINGS.zh-Hant.md`（繁體中文）、`report/FINDINGS.en.md`（English）、`report/FINDINGS.md`（語言索引）；兩頁均含「法源 · Sources」 |

⚠️ 候選數字會隨官方 XML 更新而變。**「官方文本一變，theorem 就 fail」機制**：
`data/snapshot_manifest.json` 是獨立、經審核的 snapshot manifest（section counts、doc dates、repealed lists、internal-ref 數目），
`Checks.lean` 的期望值由 manifest 生成（並非由即場 extract 生成），所以 corpus 一變而 manifest 未經 `--accept`，`lake build` 會 fail。
**覆蓋範圍**：Lean 內完整 section detail、內部引用圖及 kernel 引用檢查只涵蓋 **Cap. 279、279A**；其餘 phase-1 Cap 只有條文數量／狀態檢查。

### 值得留意的候選（未經律師覆核）

- **279A s.101**：原本 HK-D4 subsection 候選（zh `5B, 5B` vs en `5A, 5B`）查明為官方 zh XML 的 `@name`／`@value` 屬性將顯示為 `(5A)` 的款誤標為 `5B`；extractor 已改用顯示 `<num>` label 並記錄 `subsection_attr_mismatches`，候選已解決（可上報 HKeL 資料瑕疵）。
- **279 s.14**／**221 s.9B**：中英 paragraph 元素數目不同（14 vs 15；8 vs 5）——已覆核，純屬 XML paragraph markup 差異（內容、編號一致），triage `dismissed`。
- **279A s.88(c)**：條文字面「設有法團校董會學校除外」——已編碼為明確 sum type `ClassSizeRule.notApplicable`（不與「沒有上限／未建模」共用 `none`）；L3 觀察，需法律覆核。
- **常數定理**（例如 `aidedTeacherAgeLimit = 60`）只是防止意外改動的 regression guard，不證明「60」是正確法律編碼；每條 L3 規則均有 `RuleAnchor`（cap／provision／versionDate）以便對照官方原文。
- 剩餘 36 條 numeric 候選全部是 **normaliser 之後仍然存在的文字數字差異**（主要為中文用數字「1」對應英文冠詞、重複引述條號等），並非「36 個法例錯誤」；抽樣 precision 約 1/3，法律意義普遍偏低。

---

## 三、法源 · Sources

**法律準確版本**：依《法例發布條例》（第 614 章）第 5 條，**e-Legislation 上的 Verified Copy PDF 為準**；
本計劃使用的 HKeL open data XML 僅作資訊及機器比對用途。任何對外引用或 finding 必須同時附官方 e-Legislation 連結。

| Cap | 法例 | 版本日期 | 中文官方文本 | English official text |
|---|---|---|---|---|
| 279 | 《教育條例》 | 2026-08-01 | https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279!en |
| 279A | 《教育規例》 | 2026-08-01 | https://www.elegislation.gov.hk/hk/cap279A!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279A!en |
| 279B | 《敎育(豁免)令》 | 2018-04-26 | https://www.elegislation.gov.hk/hk/cap279B!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279B!en |
| 279C | 《補助學校公積金規則》 | 2025-05-01 | https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279C!en |
| 279D | 《津貼學校公積金規則》 | 2025-05-01 | https://www.elegislation.gov.hk/hk/cap279D!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279D!en |
| 279E | 《敎育(海外大專院校)(豁免)令》（已廢除） | 1997-12-01 | https://www.elegislation.gov.hk/hk/cap279E!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279E!en |
| 279F | 《教育(豁免)(提供非正規課程的私立學校)令》 | 2026-08-01 | https://www.elegislation.gov.hk/hk/cap279F!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap279F!en |
| 1 | 《釋義及通則條例》 | 2026-07-31 | https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap1!en |
| 221 | 《刑事訴訟程序條例》 | 2026-05-14 | https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap221!en |

**官方資料集**（data.gov.hk「Hong Kong e-Legislation — Hong Kong Legislation (Current Version)」，律政司 DOJ）：

- 法例清單（繁中）：https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_zh-Hant.json
- 法例清單（英）：https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_en.json
- XML ZIP（cap 1–300，英）：https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_en.zip
- XML ZIP（cap 1–300，繁中）：https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_zh-Hant.zip

**引用格式**：《教育條例》（第279章）第40AL(3)條；Cap. 279 s.40AL(3)。每次引用附官方 e-Legislation 連結。
**完整 provenance**（每 Cap 版本、18 個 XML 的 SHA-256、ZIP 驗證）：見 [report/FINDINGS.zh-Hant.md](report/FINDINGS.zh-Hant.md)「法源 · Sources」章及 [docs/SOURCES.md](docs/SOURCES.md)。

**限制**：本專案不涵蓋事實認定、裁量、判例、法律權威解釋、送達日及期間計算（例如《釋義及通則條例》第 71 條）——此等屬 L5，明示留在 kernel 之外。
`version_date` 為文本生效日期，不一定等於某一事件適用的歷史版本。

---

## 四、專案結構

```
lean4HK_Law/
├─ README.md                 # 雙語總覽（GitHub 首頁）
├─ README.zh-Hant.md         # 本頁（繁體中文完整版）
├─ README.en.md              # English full version
├─ Lean4HKLaw/
│  ├─ Core.lean              # Cap / Section / RefEdge / RuleAnchor / danglingTargets / repealedTargets
│  ├─ Ladder.lean            # 五層階梯 L0–L4（kernel 內）+ L5（明示 kernel 外）
│  ├─ Rules/Education.lean   # L3 硬規則：罰款級數、期限（上下限＋邊界）、IMC 60%、班額 sum type、年齡限制……
│  ├─ Generated/Data.lean    # 由 corpus JSON 生成（請勿手改）
│  └─ Generated/Checks.lean  # 由 snapshot manifest 生成的 kernel `decide` 定理
├─ Audit.lean                # 全部 theorem 的 #print axioms（由 gen_audit.py 生成，請勿手改）
├─ scripts/
│  ├─ fetch_legislation.py   # 下載＋SHA-256 驗證官方 ZIP；預設只 stage，--accept-snapshot 才 commit
│  ├─ verify_corpus.py       # 核對已提交 XML sha256/size 與 data/sources.json 一致
│  ├─ extract_sections.py    # XML → data/extracted/cap_<CAP>_<lang>.json
│  ├─ normalize.py           # HK-D4 數字比較前的正規化
│  ├─ citation_audit.py      # HK-D1…D7 detectors → data/findings
│  ├─ snapshot_manifest.py   # 產出／核對 data/snapshot_manifest.json（--accept 才更新）
│  ├─ gen_lean.py            # manifest + JSON → Generated/{Data,Checks}.lean（缺 index/manifest 即 fail）
│  ├─ gen_audit.py           # 枚舉 Lean theorem 宣告 → Audit.lean
│  ├─ audit.py               # zero-trust 詞法掃描 + exact audit set + axiom audit + 語料對齊
│  ├─ report.py              # FINDINGS.zh-Hant.md + FINDINGS.en.md + FINDINGS.md（索引）+ summary.json
│  ├─ pipeline.py            # 一鍵流水線
│  └─ mcp_server.py          # 只讀 stdio MCP server（5 個 tools）
├─ data/
│  ├─ scope_education.json   # phase-1 / next_phase 範圍（唯一權威）
│  ├─ sources.json           # provenance：URL / sha256 / 版本日期 / web link
│  ├─ snapshot_manifest.json # 經審核 snapshot 期望值（Checks.lean 真源）
│  ├─ extracted/ citations/ findings/ reports/
├─ corpus/raw/xml/           # 已抽取官方 XML（en / zh-Hant）
├─ corpus/staging/           # fetch 候選 snapshot（未 commit）
├─ report/
│  ├─ FINDINGS.zh-Hant.md    # 繁體中文報告（含「法源 · Sources」）
│  ├─ FINDINGS.en.md         # English report (with 法源 · Sources)
│  └─ FINDINGS.md            # 語言索引
├─ docs/                     # 架構／階梯／缺陷分類／來源／重現／agent pipeline／法律條文覆核
├─ skills/hk-law-lean/       # bot 專屬 skill
├─ tests/test_scripts.py     # 31 tests（含雙語報告及 RuleAnchor 測試）
└─ .github/workflows/lean.yml
```

---

## 五、快速開始

```bash
# Lean 工具鏈（首次）：https://leanprover.github.io/lean4/doc/setup.html 安裝 elan
export PATH="$USERPROFILE/.elan/bin:$PATH"

# 1) 全流水線（verify → extract → citation_audit → gen_lean → gen_audit → lake build → audit.py → report）
python scripts/pipeline.py
# 2) 只跑 Lean
lake build && python scripts/audit.py
# 3) 單元測試
python -m unittest discover -s tests -v
```

### 更新官方 snapshot（兩步，不會自動 commit）

```bash
# 第一步：下載＋驗證官方 ZIP，只 stage 候選（corpus/staging/、data/staging/）
python scripts/fetch_legislation.py --scope
# 查看 diff 後，第二步：明確接受候選 snapshot 為 committed corpus
python scripts/fetch_legislation.py --scope --accept-snapshot
# 然後重新 extract，並由人手／agent 明確 accept 新 manifest（查看 drift 報告）
python scripts/extract_sections.py --all
python scripts/snapshot_manifest.py                 # 顯示 drift
python scripts/snapshot_manifest.py --accept --note "reason..."
python scripts/pipeline.py
```

大型官方 ZIP（約 220–240 MB，cap 1–300；301–600 更大）不放入 repo、不上傳 Drive：
cache 在 `%LOCALAPPDATA%\lean4HKLaw\cache`（Linux/macOS：`~/.cache/lean4hk-law`），可用環境變數 `LEAN4HKLAW_CACHE` 覆寫。

### MCP（只讀）

```bash
python scripts/mcp_server.py
```

Tools：`search_sections`、`get_section`、`list_findings`、`statute_status`、`list_scope`。純 stdlib、無寫入權限。

---

## 六、五層形式化階梯（詳見 `docs/FORMALIZATION_LADDER.md`）

| Level | 內容 | Lean kernel |
|---|---|---|
| L0 | 語料：官方 XML/JSON，SHA-256 pin（`data/sources.json`） | ❌ |
| L1 | 結構普查：文書／條文／版本日期／生效狀態 | ✅ `decide` |
| L2 | 引用圖：內部引用存在、指向已廢除條文／章 | ✅ `decide` |
| L3 | 可執行規則：罰款級數、期限、人數上限、quorum、年齡門檻 | ✅ `decide` / `omega` |
| L4 | 明示假設的推理模型（多讀法、defeasible）——未來工作 | ✅（有限） |
| L5 | 爭議事實、裁量、判例解釋、法律權威、open texture、送達日／期間計算 | ❌ **明示 kernel 外** |

---

## 七、零信任規則（鐵律）

1. 不得出現 `sorry`、`admit`、`native_decide`、自訂 `axiom`、`@[extern]`、`implemented_by`、`unsafe`、`partial`。
2. `Audit.lean` 每個 theorem 的 `#print axioms` 只准 Lean 三個標準公理（`propext`、`Classical.choice`、`Quot.sound`）或無公理。
3. 任何公開 finding 必須：(a) 附已固定版本的官方原文引文＋出處；(b) 經上下文閱讀 triage；(c) 律師人手覆核；(d) 保留「候選、非裁決」字眼。
4. 不得修改 `data/scope_education.json` 以外的範圍定義；新增 Cap 要同時更新 scope、重跑 pipeline、更新 README 數據。
5. 官方 XML 版本／hash 一變，`Checks.lean` 的 `decide` 定理會 fail —— 此為設計，不應繞過。
   官方更新流程：`fetch_legislation.py --scope`（只 stage）→ `--accept-snapshot` → `snapshot_manifest.py` 顯示 drift →
   `--accept` → 重新 gen/build/audit。CI 會重跑 extract／gen_lean／gen_audit 再 `git diff --exit-code`。
6. L3 常數定理只是 regression guard，不是法律正確性證明；每條規則要有 `RuleAnchor`（cap／provision／versionDate）。
   L5（事實、裁量、判例、法律權威、送達日／期間計算如 Cap. 1 s.71）永遠留在 kernel 外。

## 八、授權與免責

- 本專案代碼／文件：MIT License（見 `LICENSE`；只適用於本專案代碼／文件）。
- 香港法例文本：© 香港特別行政區政府（HKeL / data.gov.hk 開放數據條款），本 repo 不主張版權。
- 本專案僅供研究；**不是法律意見**。
