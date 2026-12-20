# 架構（ARCHITECTURE）

Lean4HK_Law 分開三層：**語料層（L0）**、**確定性 Python 流水線**、**Lean kernel 驗證層（L1–L4）**，
再加一層**明示 kernel 之外（L5）**嘅法律判斷。

```
官方 DOJ open data (data.gov.hk)
   │  hkel_list_c_all_{en,zh-Hant}.json + hkel_c_leg_cap_*.zip
   ▼
scripts/fetch_legislation.py      ← 驗證 ZIP size + SHA-256（官方 index 公佈值）
   │  corpus/raw/xml/{zh-Hant,en}/cap_<CAP>_<version>_<lang>_c.xml
   ▼
scripts/extract_sections.py       ← XML → data/extracted/cap_<CAP>_<lang>.json
   │   sections / parts / defs / refs / schedules / status(reason) / startPeriod
   ▼
scripts/citation_audit.py         ← 確定性 detectors（HK-D1…D7）→ 覆核候選 + triage log
   │
   ├──▶ scripts/gen_lean.py       ← JSON → Lean4HKLaw/Generated/{Data,Checks}.lean
   │                                  （kernel `decide` 定理：census、repealed、dangling、parity）
   ├──▶ lake build + scripts/audit.py  ← zero-trust 詞法掃描 + #print axioms
   └──▶ scripts/report.py         ← report/FINDINGS.zh-Hant.md, FINDINGS.en.md, FINDINGS.md（索引）
```

## 為何咁分層

1. **確定性部分唔交俾 LLM**：下載、hash 驗證、XML 解析、引用圖、計數、狀態分類全部係
   Python 確定性代碼，可重現（`docs/REPRODUCE.md`）。LLM 只做「讀上下文、判斷候選真假、
   撰寫新 L3 規則、起草 Lean」——即係 `lawlean` 講嘅 IR／triage 角色。
2. **Lean 只證明資料事實＋硬規則**：`polish-law-lean` 嘅教訓——Lean 唔係法律解釋器；
   佢檢查「喺某日期，引用目標是否已廢除」、「罰款上限係咪 level 6」、「60% 上限係咪 exactly floor」。
   呢啲全部係 kernel `decide`／`omega` 可完全決定嘅命題。
3. **L5 明示 outside kernel**：裁量、判例、open texture、事實爭議——Lean 永遠唔會「證明」佢哋；
   `Lean4HKLaw/Ladder.lean` 用 `inKernel` 把界線寫成代碼。

## 資料不變量

- `data/scope_education.json` = phase-1／next_phase 唯一權威。
- `data/sources.json` 記錄每個 Cap 嘅官方 web link、version date、ZIP sha256、XML sha256。
- `Lean4HKLaw/Generated/Data.lean` 係 corpus JSON 嘅投影；`Checks.lean` 嘅定理會喺官方 XML
  一變就 fail（`decide` 計算唔同咗）。呢個係刻意嘅「防篡改／防 drift」機制。

## 模組表

| 檔案 | 職責 |
|---|---|
| `Lean4HKLaw/Core.lean` | 型別同 pure functions：`danglingTargets`、`repealedTargets`、`capStatus?` |
| `Lean4HKLaw/Ladder.lean` | L0–L5 階梯定義同 kernel 界線定理 |
| `Lean4HKLaw/Rules/Education.lean` | L3 硬規則（罰款級數、期限、IMC 上限、班額、年齡、刑罰階梯） |
| `Lean4HKLaw/Generated/Data.lean` | 生成：scope caps、section 清單、內部引用邊 |
| `Lean4HKLaw/Generated/Checks.lean` | 生成：kernel `decide` 定理 |
| `Audit.lean` | `#print axioms` 每個 public theorem |
| `scripts/*` | 見 README 第三節 |
| `skills/hk-law-lean/` | bot 工作流程 skill（孭住「點樣做研究」嘅程序知識） |
