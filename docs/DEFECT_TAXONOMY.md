# 缺陷分類（DEFECT_TAXONOMY）

Detector 分類改編自 `polish-law-lean`（D 類）、`lawlean`（review candidates）、
`lean-macau-law`（雙語對照）同 `lean-mexican-law`（faults CSV + legal_status triage）。

> 所有 detector 輸出都係 **覆核候選（candidate）**，唔係裁決。
> 每條候選最終要由 agent 讀上下文，再按 `triage` 欄位記低：
> `candidate` →（agent 審閱）→ `confirmed_candidate` / `dismissed`（附原因）。
> 公開為 finding 之前必須經人手律師覆核。

## 類別表

| 類別 | 名稱 | 檢測邏輯 | 例子 / 注意 |
|---|---|---|---|
| **HK-D1** | dangling internal reference | href-less `<ref>` 解析到嘅 section 唔存在於該文書 | 「第5D條」可能其實係另一條例（context 過濾：`internal_cross_context` 已排除） |
| **HK-D2** | reference to repealed section | 內部引用目標 `reason="repealed"`（排除 sourceNote；context 有 repeal/廢除 字樣 → triage dismissed「historical/savings reference」） | 例：Cap. 279 s.100「Notwithstanding the repeal of sections 23 to 26…」（保留條文，已自動剔除） |
| **HK-D3** | reference to repealed / unknown Cap | `<ref href="/hk/capNNN">` 目標 Cap 喺官方 index 唔係 `InEffect` 或唔存在 | 例：引用已廢除嘅 279E、422、1111 等 |
| **HK-D4** | bilingual divergence（結構／數字） | 中英 section 集、subsection 清單、paragraph 數、正文 numeric token multiset 比較（`scripts/normalize.py` 先正規化日期、中文數字、條例年份、英文數詞、格式） | numeric 噪音已大幅收窄；剩餘差異主要係中文數字「1」對應英文冠詞、重複引述條號；真正差異例子：279A s.101 zh XML `@name` 誤標 5B（已修 extractor） |
| **HK-D5** | bilingual reference-set divergence | 同一 section 中英內部引用目標集／cap 引用集比較 | 若差異目標號碼其實兩邊文本都有（只係 XML `<ref>` markup 不對稱），會自動 triage dismissed；剩餘才係候選 |
| **HK-D6** | duplicate section number | 同一文書 section `num` 重複 | 正常係 0 |
| **HK-D7** | heading presence divergence | 中英一邊有 heading 一邊冇 | 例：Cap. 279 s.58C 中文 heading 藏喺 subsection 內 |
| **HK-D8（規劃）** | internal inconsistency across whole text | 定義術語用法不一致、兩條規則同一情形唔同結果、對廢除條文嘅間接依賴（似 polish D6） | 需要 LLM 長上下文通讀＋agent triage |
| **HK-D9（規劃）** | delegation / 空白授權（似 polish D5/D1） | 「由規例訂明」「常任秘書長可指明」但冇對應規例／附件 | 例如 279A s.87(1) 容許常任秘書長指明課室人數上限（政策文件，不是法例） |

## Triage 用語（agent 必須逐條填）

- `candidate`：detector 啱啱標記，未讀。
- `confirmed_candidate`：agent 讀過中英原文＋上下文，差異確實存在；附官方 e-Legislation 連結＋quote；**仍然唔係法律結論**。
- `dismissed`：誤報或可以合理解釋；必須寫 reason（例：`date_format_difference`、`historical_savings_reference`、`cross_instrument_context`、`translation_ellipsis`）。
- `escalate_lawyer`：需要律師判斷係實質法律差異（例如影響權利義務）。
- `outside_scope`：屬別條例嘅引用／別嘅 phase。

Triage log 存 `data/findings/triage_log.json`（自動剔除）同 agent 手動 triage 記錄
（放 `data/findings/agent_triage.json`，唔好覆寫 detector 原檔）。

## 唔應該做嘅嘢

- 唔好把「數字唔同」自動當「立法錯誤」——大部分係格式。
- 唔好把「引用已廢除條文」自動當「無效」——可能係保留／過渡條文、或者「Notwithstanding the repeal」歷史引用。
- 唔好把雙語差異當「中文錯」——要對官方 verified copy 同立法歷史。
