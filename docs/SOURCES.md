# 來源與證據紀律（SOURCES）

## 官方來源（唯一語料來源）

| 用途 | URL / 方法 |
|---|---|
| 法例清單（英） | `https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_en.json` |
| 法例清單（繁中） | `https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_zh-Hant.json` |
| 法例 XML ZIP（cap 1–300，英） | `https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_en.zip` |
| 法例 XML ZIP（cap 1–300，繁中） | `https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_zh-Hant.zip` |
| 其他範圍 ZIP | 由 list JSON 的 `DataSet[].DataResource.url` 決定（301–600、601+） |
| 官方電子版／verified copy | `https://www.elegislation.gov.hk/hk/cap<CAP>!zh-Hant-HK` / `...!en`（每個 Cap 嘅 `Web` 欄） |

- 資料集：data.gov.hk「Hong Kong e-Legislation — Hong Kong Legislation (Current Version)」（DOJ）。
- 下載 policy：只連 `resource.data.one.gov.hk` 同 `elegislation.gov.hk` / `www.elegislation.gov.hk`。
- **法律準確版本**以 e-Legislation 的 Verified Copy PDF 為準（《法例發布條例》Cap. 614 s.5）；
  open data 文本係資訊用途。任何對外 finding 必須同時附官方 web link。

## Provenance（`data/sources.json`）

每個 Cap × 語言記錄：
- `title`、`legislation_type`、`version_status`（`InEffect` / `NoLongerInEffect` / `NotYetInEffect`）、`version_date`
- `web`（官方 e-Legislation URL）
- `zip` 檔名、`member`（ZIP 內路徑）
- `xml_file`（本機相對路徑）、`xml_sha256`、`xml_bytes`
- `extracted_at`

ZIP 層記錄官方 `sha256_official`、`sha256_actual`、`bytes`、`fileDate`、`verified`。
若 cached ZIP 同官方 index 公佈的 sha256/size 唔符，`fetch_legislation.py` 會重新下載；
仍然唔符就 hard fail。

## Phase-1 範圍（`data/scope_education.json`）

- **279** Education Ordinance 《教育條例》
- **279A** Education Regulations 《教育規例》
- **279B** Education (Exemption) Order ／ **279C** Grant Schools Provident Fund Rules ／
  **279D** Subsidized Schools Provident Fund Rules ／ **279E**（已廢除，狀態測試用）／
  **279F** Education (Exemption) (Private Schools Offering Non-Formal Curriculum) Order
- **1** Interpretation and General Clauses Ordinance 《釋義及通則條例》
- **221** Criminal Procedure Ordinance 《刑事訴訟程序條例》（Schedule 8 罰款級數）
- **486** Personal Data (Privacy) Ordinance 《個人資料(私隱)條例》（2026-12-20 加入，支援法例；完整 section detail＋引用圖＋kernel 檢查）

Next phase（見 scope JSON）：320、444、480、487、493、527、592、602、608、213、650、
1117、1130 及各大學條例。

## 時間點（snapshot）

- 官方 index 有 `UpdatedDateTime`、`pointOfTime`；每個 Cap 有 `version_date`。
- `report/FINDINGS.zh-Hant.md`（繁體中文）、`report/FINDINGS.en.md`（English）及 `report/FINDINGS.md`（語言索引）開頭會列 snapshot；
  兩頁均附「法源 · Sources」一節（官方 e-Legislation 連結、HKeL 資料集端點、XML SHA-256、引用格式及 L5 限制）。
  `data/snapshot_manifest.json` 係經審核嘅期望值真源。
- 下載同接受係兩步：`fetch_legislation.py --scope` 只寫 `corpus/staging/` 同 `data/staging/sources_candidate.json`；
  `--accept-snapshot` 才寫入 `corpus/raw/xml/` 同 `data/sources.json`；之後要再 `snapshot_manifest.py --accept`。
- ⚠️ MT5 時間戳嗰類陷阱唔適用於此；但 e-Legislation 的「version date」係生效日期，
  唔一定等於「對你就某事件適用嘅版本」——涉及歷史適用問題屬 L5，要人手處理。

## 引用格式（報告用）

- 法例：《教育條例》（第279章）第40AL(3)條；Cap. 279 s.40AL(3).
- 附屬法例：《教育規例》（第279A章）第88(c)條；Cap. 279A s.88(c).
- 每次引用附 `https://www.elegislation.gov.hk/hk/cap<CAP>!zh-Hant-HK`。
