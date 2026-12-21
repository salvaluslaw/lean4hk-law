# Lean4HK_Law — 香港法例 Lean 4 形式化：教學與私隱 / Hong Kong Legislation in Lean 4: Education and Privacy

[繁體中文](README.zh-Hant.md) · [English](README.en.md) · [報告 Reports: 中文](report/FINDINGS.zh-Hant.md) / [English](report/FINDINGS.en.md)

https://github.com/salvaluslaw/lean4hk-law · CI: passing · Licence: MIT

由官方 Hong Kong e-Legislation（HKeL）open data XML 抽取香港教學及私隱相關法例條文及引用圖，以 Lean 4 kernel 驗證已固定版本的文本及編碼規則，並以機械式檢查報告中英文本差異的覆核候選。

**本專案不提供法律意見，亦非官方文本；候選並非裁決。法律準確版本以 e-Legislation 的 Verified Copy PDF 為準（《法例發布條例》Cap. 614 s.5）。**

## 現況 / Status

| | |
|---|---|
| 範圍 Scope | 10 個 Cap：279、279A、279B、279C、279D、279E、279F、1、221、486 |
| Lean | 4.36.0，零外部依賴；88 條 theorem；`lake build` 及 zero-trust audit 通過 |
| 法律條文覆核 | 全部 L3 數值規則已對照官方中英文 XML，數值一致（見 [docs/RULE_VERIFICATION.md](docs/RULE_VERIFICATION.md)） |
| 覆核候選 | 282 條（HK-D4 279、HK-D5 3；Cap. 486 佔 51 條，已逐條覆核，全部屬翻譯風格，沒有數值差異）；另 102 條經自動分類剔除 |
| 覆蓋範圍 | Lean 內完整條文內容、引用圖及 kernel 檢查涵蓋 **Cap. 279、279A、486**；其餘 Cap 只有條文數量／狀態檢查 |
| 報告 | 中英雙語頁，均含「法源 · Sources」 |

⚠️ 候選數字會隨官方 XML 或偵測規則更新而變，並不代表法律錯誤數量。若官方文本變更影響 manifest 記錄的欄位而經審核期望值未更新，snapshot 閘門或 `lake build` 會失敗；其他正文變更仍須核對 `sources.json` 雜湊及審閱 staging 差異。

## 法源 · Sources

依《法例發布條例》（第 614 章）第 5 條，**e-Legislation 上的 Verified Copy PDF 為準**；HKeL open data XML 僅作資訊及機器比對用途。

| Cap | 法例 / Ordinance | 版本 | 中文 | English |
|---|---|---|---|---|
| 279 | 《教育條例》 / Education Ordinance | 2026-08-01 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279!en) |
| 279A | 《教育規例》 / Education Regulations | 2026-08-01 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279A!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279A!en) |
| 279B | 《敎育(豁免)令》 / Education (Exemption) Order | 2018-04-26 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279B!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279B!en) |
| 279C | 《補助學校公積金規則》 / Grant Schools Provident Fund Rules | 2025-05-01 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279C!en) |
| 279D | 《津貼學校公積金規則》 / Subsidized Schools Provident Fund Rules | 2025-05-01 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279D!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279D!en) |
| 279E | 《敎育(海外大專院校)(豁免)令》 / Education (Overseas Tertiary Institutions) (Exemption) Order（已廢除） | 1997-12-01 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279E!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279E!en) |
| 279F | 《教育(豁免)(提供非正規課程的私立學校)令》 / Education (Exemption) (Private Schools Offering Non-Formal Curriculum) Order | 2026-08-01 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279F!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279F!en) |
| 1 | 《釋義及通則條例》 / Interpretation and General Clauses Ordinance | 2026-07-31 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap1!en) |
| 221 | 《刑事訴訟程序條例》 / Criminal Procedure Ordinance | 2026-05-14 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap221!en) |
| 486 | 《個人資料(私隱)條例》 / Personal Data (Privacy) Ordinance | 2022-10-01 | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap486!en) |

官方資料集（data.gov.hk，律政司 DOJ）：[法例清單（繁中）](https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_zh-Hant.json) · [法例清單（英）](https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_en.json) · [XML ZIP（英）](https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_en.zip) · [XML ZIP（繁中）](https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_zh-Hant.zip)

引用格式：《教育條例》（第279章）第40AL(3)條；Cap. 279 s.40AL(3)。每次引用附官方連結。完整版本、SHA-256 及 ZIP 驗證見報告頁及 [docs/SOURCES.md](docs/SOURCES.md)。

## 快速開始

```bash
python scripts/pipeline.py                     # verify → extract → snapshot gate → citation → Lean → report
lake build && python scripts/audit.py          # 只跑 Lean 與 zero-trust audit
python -m unittest discover -s tests -v        # 測試
python scripts/mcp_server.py                   # 只讀 MCP server
```

## 更多

[README.zh-Hant.md](README.zh-Hant.md)（繁體中文完整說明） · [README.en.md](README.en.md)（English） · [docs/](docs/)：架構、形式化階梯、缺陷分類、來源、法律條文覆核、重現步驟。

## 授權與免責

代碼及文件：MIT License（見 `LICENSE`）。香港法例文本：© 香港特別行政區政府（HKeL / data.gov.hk 開放數據條款）。本專案僅供研究，**不是法律意見**。
