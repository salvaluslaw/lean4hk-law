# 五層形式化階梯（FORMALIZATION_LADDER）

參考 `lean-mexican-law` 嘅階梯，明確區分 **Lean 證明到咩**、**證明唔到咩**。
`Lean4HKLaw/Ladder.lean` 以 inductive `Level` 同 `inKernel : Level → Bool` 編碼咗呢條界線。

| Level | 名稱 | 內容（HK） | 例子 | In kernel |
|---|---|---|---|---|
| **L0** | Corpus | 官方 HKeL XML／index，SHA-256 pinned，provenance 記錄 | `corpus/raw/xml/zh-Hant/cap_279_20260801...xml` + `data/sources.json` | ❌（hash 驗證，唔係 Lean） |
| **L1** | Structural census | 文書清單、每條 section 存在、版本日期、`reason="repealed"` 狀態、中英 section 對齊 | `cap279_section_count_zh : 165`；`cap279_repealed_sections`；`cap279_zh_en_section_parity` | ✅ `decide` |
| **L2** | Citation integrity | href-less 內部引用解析到存在條文；引用目標唔係 repealed；跨章引用目標 Cap 狀態 | `cap279_no_dangling_internal_refs`；`cap279_no_repealed_internal_targets`；HK-D1/D2/D3 | ✅ `decide` |
| **L3** | Executable rules | 官方條文寫死嘅數值／期限／門檻／quorum／罰則，編碼成 function 並證明後果 | Cap.221 Sch.8 罰款級數；s.61 21 日上訴；s.40AL 60% 上限；279A s.88 班額；s.87 刑罰階梯 | ✅ `decide`／`omega` |
| **L4** | Reasoning models | 有明示假設嘅推理模型（多讀法、defeasible、例外、deeming）——未來工作 | 例如「以字面讀法，IMC 學校喺 279A s.88(c) 冇 45 人上限」 | ✅（有限，假設明示） |
| **L5** | Outside kernel | 爭議事實、行政／司法裁量、判例解釋、法律權威、open texture（「合理」「適合」） | 「申請人是否適合及適當人選」；「常任秘書長覺得」 | ❌ **明示 kernel 外** |

## 每層嘅證明責任

- **L1/L2 定理**證明嘅係「pinned corpus 嘅結構性質」。若 corpus 抽取錯（例如 XML parser bug），
  Lean 證明唔會知道——所以 L0 嘅 hash + 定期對官方 verified copy 係必要嘅 meta-check。
- **L3 定理**證明「照條文字面編碼嘅規則，喺所有輸入下（或指定值下）有某後果」。唔證明
  「法院會咁判」。所有編碼要喺 code comment 引原文條號同版本日期。
- **L4** 必須將競爭讀法分開命名（例如 `ReadingA` / `ReadingB`），唔可以合併成單一「法律」function。
- **L5** 只可以出現喺報告嘅「風險／不確定」欄；唔可以寫入 Lean theorem 當結論。

## 反模式（禁止）

1. 用 Lean theorem 講「某人犯法」或「學校必須停辦」——L5，唔准。
2. 為咗令 build 過而加 `axiom`、`native_decide`、`sorry`、`@[implemented_by]`——破壞 zero-trust。
3. 將「解釋」寫成 `def` 但唔標明係編碼假設（必須在 docstring 寫「encoded model」＋條號）。
4. 把 detector 候選直接當 finding 發佈——跳過 triage／律師覆核。
