# Lean4HK_Law — 香港法例 Lean 4 形式化：教學與私隱（繁體中文）

[English](README.en.md) · [雙語總覽](README.md) · [詳細報告：繁體中文](report/FINDINGS.zh-Hant.md) / [English](report/FINDINGS.en.md)

https://github.com/salvaluslaw/lean4hk-law · CI: passing · Licence: MIT

由官方 Hong Kong e-Legislation（HKeL）open data XML 抽取香港教學及私隱相關法例條文及引用圖，以 Lean 4 kernel 驗證已固定版本的文本及編碼規則，並以機械式檢查報告中英文本差異的覆核候選。

**本專案不提供法律意見，亦非官方文本；候選並非裁決。法律準確版本以 e-Legislation 的 Verified Copy PDF 為準（《法例發布條例》Cap. 614 s.5）。**

## 一、現況

| 項目 | 內容 |
|---|---|
| 範圍 | 10 個 Cap：279、279A、279B、279C、279D、279E、279F、1、221、486 |
| 語料 | 官方 ZIP（英文及繁體中文），已核對官方 `sha256` 及 `fileSize` |
| Lean | 4.36.0，零外部依賴；88 條 theorem；`lake build` 及 zero-trust audit 通過（無 `sorry`、`native_decide` 或自訂 axiom） |
| 法律條文覆核 | 全部 L3 數值規則已對照官方中英文 XML，數值一致（見 [docs/RULE_VERIFICATION.md](docs/RULE_VERIFICATION.md)） |
| 覆核候選 | 282 條（HK-D4 279、HK-D5 3；Cap. 486 佔 51 條，已逐條覆核，全部屬翻譯風格，沒有數值差異）；另 102 條經自動分類剔除 |
| 覆蓋範圍 | Lean 內完整條文內容、引用圖及 kernel 檢查涵蓋 **Cap. 279、279A、486**；其餘 Cap 只有條文數量／狀態檢查 |
| 報告 | 中英雙語頁，均含「法源 · Sources」 |

⚠️ 候選數字會隨官方 XML 或偵測規則更新而變，並不代表法律錯誤數量。若官方文本變更影響 manifest 記錄的欄位而經審核期望值未更新，snapshot 閘門或 `lake build` 會失敗；其他正文變更仍須核對 `sources.json` 雜湊及審閱 staging 差異。

### 值得留意的候選（未經律師覆核）

- **279A s.101**：原中英差異候選查明為官方中文 XML 屬性誤標，抽取器已修正，候選不再出現。
- **279 s.14／221 s.9B**：paragraph 元素數目不同，純屬 XML 標記差異，內容及編號一致。
- **279A s.88(c)**：「設有法團校董會學校除外」以獨立類別表示（與「沒有上限」及「未建模」分開），需法律覆核。
- **Cap. 486（完整 detail：逐條條文、引用圖及 kernel 檢查）**：124 條（1 條已廢除）、6 個附表；偵測器 v0.4 的 51 條現行候選已逐條覆核，全部屬翻譯風格（中文「一」對英文冠詞等），沒有數值差異；另 4 條引用集候選經抽取器修正後不再出現。舊 26 條覆核記錄只屬歷史，不沿用。
- 其餘候選必須按報告逐條閱讀上下文；偵測器不自動判定法律意義。

## 二、法源 · Sources

依《法例發布條例》（第 614 章）第 5 條，**e-Legislation 上的 Verified Copy PDF 為準**；HKeL open data XML 僅作資訊及機器比對用途。任何對外引用或 finding 必須同時附官方 e-Legislation 連結。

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
| 486 | 《個人資料(私隱)條例》 | 2022-10-01 | https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK | https://www.elegislation.gov.hk/hk/cap486!en |

**官方資料集**（data.gov.hk，律政司 DOJ）：
[法例清單（繁中）](https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_zh-Hant.json) · [法例清單（英）](https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_en.json) · [XML ZIP（英）](https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_en.zip) · [XML ZIP（繁中）](https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_zh-Hant.zip)

**引用格式**：《教育條例》（第279章）第40AL(3)條；Cap. 279 s.40AL(3)。完整版本、SHA-256 及 ZIP 驗證見報告頁及 [docs/SOURCES.md](docs/SOURCES.md)。

**限制**：本專案不涵蓋事實認定、裁量、判例、法律權威解釋、送達日及期間計算（例如《釋義及通則條例》第 71 條）。`version_date` 為文本生效日期，不一定等於某一事件適用的歷史版本。

## 三、快速開始

```bash
python scripts/pipeline.py                     # verify → extract → snapshot gate → citation → Lean → report
lake build && python scripts/audit.py          # 只跑 Lean 與 zero-trust audit
python -m unittest discover -s tests -v        # 測試
python scripts/mcp_server.py                   # 只讀 MCP server
```

更新官方文本：`python scripts/fetch_legislation.py --scope`（只暫存）→ 檢視後 `--accept-snapshot` → `python scripts/extract_sections.py --all` → `python scripts/snapshot_manifest.py --accept --note "..."` → `python scripts/pipeline.py`。詳見 [docs/REPRODUCE.md](docs/REPRODUCE.md)。

## 四、更多文件

- [docs/FORMALIZATION_LADDER.md](docs/FORMALIZATION_LADDER.md)：五層形式化階梯（L0–L5）
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)：架構
- [docs/DEFECT_TAXONOMY.md](docs/DEFECT_TAXONOMY.md)：缺陷分類
- [docs/RULE_VERIFICATION.md](docs/RULE_VERIFICATION.md)：法律條文覆核
- [docs/SOURCES.md](docs/SOURCES.md)：來源與證據紀律
- [docs/REPRODUCE.md](docs/REPRODUCE.md)：重現步驟

## 五、授權與免責

- 本專案代碼及文件：MIT License（見 `LICENSE`）。
- 香港法例文本：© 香港特別行政區政府（HKeL / data.gov.hk 開放數據條款），本 repo 不主張版權。
- 本專案僅供研究；**不是法律意見**。
