# Lean4HK_Law — 香港教學法律 Lean 4 形式化（agent 流水線 + Lean 驗證）

**GitHub**：https://github.com/salvaluslaw/lean4hk-law · CI：Lean build + zero-trust audit（passing）· Licence：MIT（code/docs）

> **範圍（phase 1）**：香港教學法律（Hong Kong education / teaching law），以官方
> Hong Kong e-Legislation（HKeL）open data XML 為唯一語料來源。
> 其他法律範疇留待後續 phase（見 `data/scope_education.json` 的 `next_phase`）。
>
> **Epistemic 邊界（最重要）**：Lean kernel 只證明「pinned 文本／編碼模型」的性質。
> Detector 報的是 **覆核候選（review candidates），不是裁決（verdicts）**。
> 本專案 **不提供法律意見**，亦唔係官方法例文本；法律準確版本以 e-Legislation 的
> Verified Copy PDF 為準（《法例發布條例》Cap. 614 s.5）。

本專案由 bot profile **Lean4HK Law**（`lean4hk-law`，model `deepseek-flash`）操作。
bot 設定真源：`hermes project\bot\lean4hk-law\README.md`（Google Drive 同步）。

---

## 一、參考架構（三個法律 Lean 專案）

| 參考 | 借鏡嘅設計 |
|---|---|
| `polish-law-lean` (mateuszkardas) | **零依賴 Lean**、~3 秒 build；Lean 只檢日期／狀態事實（「某引用目標在某日是否已廢除」），唔假裝完整規則形式化；theorem 用 `decide` over 官方資料 |
| `lawlean` (Isaac-Kwon) | statute → **引用圖 (citation graph)** → rule-based analyses → LLM IR → Lean；「reports review candidates, not verdicts」；方法文件 + QA 流程 + SPDX |
| `lean-mexican-law` (CoyStan) | **五層形式化階梯**（明確區分 Lean 證明到咩、證明唔到咩，法律裁量留在 kernel 外）；`SKILL.md` + **只讀 MCP server**；zero-trust audit（禁用 sorry/native_decide/custom axiom，逐個 theorem `#print axioms`） |
| 附加：`lean-macau-law` (Witmanyin) | **雙語核驗**（中／葡文本結構、引用對照）——直接借用為 HK 中英對照差異檢測（HK-D4 / HK-D5）；CHARTER 式 scope 與 evidence 紀律 |

---

## 二、目前成果（2026-12-16 v0.1）

| 項目 | 值 |
|---|---|
| Phase-1 文書 | 9 個 Cap：279、279A、279B、279C、279D、279E、279F、1、221 |
| 語料來源 | DOJ open data ZIP（en + zh-Hant，cap 1–300 current version），**已對官方 `sha256` + `fileSize` 驗證** |
| XML 抽取 | 279：165 條（13 已廢除）／279A：115 條（9 已廢除）／221：266 條／1：121 條 … 中英對齊 |
| Lean | Lean 4.36.0，零外部依賴（無 Mathlib），`lake build` **成功**（~17 秒，14 jobs） |
| Kernel theorems | 49 條，`scripts/audit.py` **PASS**：零 `sorry`／零 `native_decide`／零自訂 axiom，只用 Lean 標準三公理或無公理 |
| 覆核候選 | 181 條（HK-D4 中英結構/數字差異 104、HK-D5 中英引用集差異 77），另有 2 條自動 triage 剔除（附原因）；HK-D1/D2/D3 現時 0 |
| 報告 | `report/FINDINGS.md`（逐條列證據與中英引文） |

⚠️ 候選數字會隨官方 XML 更新而變；每次重跑 `pipeline.py` 會重新 pin snapshot。

### 值得留意嘅候選（未經律師覆核）

- **279A s.101**：中文 XML subsection 清單係 `5B, 5B`（英文係 `5A, 5B`）——結構不對稱候選。
- **279 s.14** / **221 s.9B**：中英 paragraph 數目不同（14 vs 15；8 vs 5）——排版定實質差異，要對照 verified copy。
- **279A s.88(c)**：條文字面「設有法團校董會學校除外」——已 formality encode 成 `classSizeCap ...WithIMC = none`（L3 觀察，需法律覆核）。
- 大量 HK-D4「數字差異」其實係日期格式（`8月15日` vs `15 August`）或修訂條例年份寫法——所以必須經上下文 triage，唔可以機器直接當裁決。

---

## 三、專案結構

```
lean4HK_Law/
├─ Lean4HKLaw/
│  ├─ Core.lean              # Cap / Section / RefEdge / danglingTargets / repealedTargets
│  ├─ Ladder.lean            # 五層階梯 L0–L4（kernel 內）+ L5（明示 kernel 外）
│  ├─ Rules/Education.lean   # L3 硬規則：罰款級數、期限、IMC 60%、班額、年齡限制…
│  ├─ Generated/Data.lean    # 由 corpus JSON 生成（唔好手改）
│  └─ Generated/Checks.lean  # 生成嘅 kernel `decide` 定理
├─ Audit.lean                # #print axioms 全部 public theorems
├─ scripts/
│  ├─ fetch_legislation.py   # 下載＋SHA-256 驗證官方 ZIP、抽 XML（大 cache 放 %LOCALAPPDATA%）
│  ├─ extract_sections.py    # XML → data/extracted/cap_<CAP>_<lang>.json（sections/defs/refs/schedules）
│  ├─ citation_audit.py      # HK-D1…D7 detectors → data/findings（候選 + triage log）
│  ├─ gen_lean.py            # JSON → Lean Generated/{Data,Checks}.lean
│  ├─ audit.py               # zero-trust 詞法掃描 + axiom audit + 語料對齊
│  ├─ report.py              # report/FINDINGS.md + data/reports/summary.json
│  ├─ pipeline.py            # 一鍵：fetch → extract → audit → gen → build → audit.py → report
│  └─ mcp_server.py          # 只讀 stdio MCP server（5 個 tools）
├─ data/
│  ├─ scope_education.json   # phase-1 / next_phase 範圍（唯一權威）
│  ├─ sources.json           # provenance：URL / sha256 / 版本日期 / web link
│  ├─ extracted/             # cap_<CAP>_{zh-Hant,en}.json
│  ├─ citations/             # citation_edges.json
│  ├─ findings/              # findings.json/.csv、triage_log.json/.csv
│  └─ reports/summary.json
├─ corpus/raw/xml/           # 已抽取官方 XML（en / zh-Hant，phase-1 scope）
├─ report/FINDINGS.md        # 候選報告（生成）
├─ docs/                     # 架構／階梯／缺陷分類／來源／重現／agent pipeline
├─ skills/hk-law-lean/       # bot 專屬 skill（同步去 profile + bot\lean4hk-law\skills）
├─ tests/test_scripts.py     # 單元測試
└─ .github/workflows/lean.yml
```

---

## 四、快速開始

```bash
# Lean 工具鏈（首次）：https://leanprover.github.io/lean4/doc/setup.html 裝 elan
export PATH="$USERPROFILE/.elan/bin:$PATH"

# 1) 下載／驗證官方語料（首次；之後可用 cache）
python scripts/fetch_legislation.py --scope
# 2) 抽取 → 偵測 → 生成 Lean → build → audit → 報告
python scripts/pipeline.py --skip-fetch
# 3) 只跑 Lean
lake build && python scripts/audit.py
# 4) 單元測試
python -m unittest discover -s tests -v
```

大型官方 ZIP（約 220–240 MB，cap 1–300；301–600 更大）唔入 repo、唔入 Drive：
cache 在 `%LOCALAPPDATA%\lean4HKLaw\cache`（Linux/macOS：`~/.cache/lean4hk-law`），可用環境變數
`LEAN4HKLAW_CACHE` 覆寫。

### MCP（只讀）

```bash
python scripts/mcp_server.py
```

Tools：`search_sections`、`get_section`、`list_findings`、`statute_status`、`list_scope`。
純 stdlib、無寫入權限。

---

## 五、五層形式化階梯（詳見 `docs/FORMALIZATION_LADDER.md`）

| Level | 內容 | Lean kernel |
|---|---|---|
| L0 | 語料：官方 XML/JSON，SHA-256 pin（`data/sources.json`） | ❌ |
| L1 | 結構普查：文書／條文／版本日期／生效狀態 | ✅ `decide` |
| L2 | 引用圖：內部引用存在、指向已廢除條文／章 | ✅ `decide` |
| L3 | 可執行規則：罰款級數、期限、人數上限、quorum、年齡門檻 | ✅ `decide` / `omega` |
| L4 | 明示假設的推理模型（多讀法、defeasible）——未來工作 | ✅（有限） |
| L5 | 爭議事實、裁量、判例解釋、法律權威、open texture | ❌ **明示 kernel 外** |

---

## 六、零信任規則（鐵律）

1. 不得出現 `sorry`、`admit`、`native_decide`、自訂 `axiom`、`@[extern]`、`implemented_by`、`unsafe`、`partial`。
2. `Audit.lean` 每個 theorem 的 `#print axioms` 只准 Lean 三個標準公理（`propext`、`Classical.choice`、`Quot.sound`）或無公理。
3. 任何公開 finding 必須：(a) 附 pinned 官方原文引文＋出處；(b) 經上下文閱讀 triage；(c) 律師人手覆核；(d) 保留「候選、非裁決」字眼。
4. 唔准改 `data/scope_education.json` 以外嘅範圍定義；加新 Cap 要同時更新 scope、重跑 pipeline、更新本 README 數據。
5. 官方 XML 版本／hash 變咗，`Checks.lean` 嘅 `decide` 定理會 fail —— 呢個係設計，唔好繞過。

## 七、授權與免責

- 本專案代碼／文件：MIT License（見 `LICENSE`；只適用於本專案代碼／文件）。
- 香港法例文本：© 香港特別行政區政府（HKeL / data.gov.hk 開放數據條款），本 repo 唔主張版權。
- 本專案僅供研究；**唔係法律意見**。
