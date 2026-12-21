# HK-D4 數字正規化（normalize.py）同 triage 陷阱

`scripts/normalize.py` 嘅 `normalize_text(text, lang)` 係 `numeric_tokens` 前處理；
`citation_audit.py` 只會在唯一 numeric diff key 係 `1`、中文只多一個 `1`，而且可精確認出
「一／1名家長」對英文 `a/an parent` 時自動 dismiss；無關冠詞或額外數字差異唔得掩蓋候選。
其餘差異保留為 HK-D4 `numeric_token_divergence`。改任何規則會改變全部 Cap 的 findings 數目，
改完要重跑 `python scripts/citation_audit.py`、`python -m unittest discover -s tests -v`，
更新 `DETECTOR_VERSION` 及 detail 內 normaliser label（例如 v2），並更新 fixtures。

## 已落地規則（次序：strip_editorial_notes → instrument_refs → 各語言 → strip_enumeration_labels）

中文（zh-Hant）：
- `strip_zh_ascii_gloss`：移走中文條文內的英文對照括號。
- `normalize_zh_numerals`：中文數字＋量詞 → 阿拉伯數字（`九十日`→`90日`）。
- `normalize_zh_rewrites`：百分比、`ZH_OR_MORE_RE`（`N或多於N`／`N或超過N`）、
  `ZH_OR_MORE_UP_RE`（`10個或10個以上的…` → 只留一個 `10`，對應 en `10 or more`）。
- `第三者`／`第三方`／`第三人` → digit-free token `thirdparty`，否則中文「三」冇被轉數字、
  英文 `third party` 被 ordinal 轉成 `3`，造成假 numeric 差異。

英文（en）：
- `normalize_dates`、`normalize_en_number_words`、`normalize_en_units`。
- `normalize_month_words` **只認大寫月份名**（`May`、`August`），不可用 `re.I`／小寫月份 alt：
  否則 `Schedule 6 may be`、`section 66 may make` 會被當成「6月」→ 多出 token `5`（月份數字）。
- `normalize_en_ordinals` 先處理非數字 ordinal 短語（全部轉成無數字 token 或在兩語言對齊）：
  - `Court of First Instance`（中文「原訟法庭」）→ 不產生 1
  - `third party` / `third parties` / `third person` → `thirdparty`
  - `first-mentioned` / `second-mentioned` → `former` / `latter`（中文「前者／後者」）
  - `first conviction` / `second or subsequent conviction` → 不產生 1／2
  之後才 `first→1`、`twenty-first→21`。
- `strip_enumeration_labels` 會把所有 `(3)`、`(a)`、`(i)` 等括號 label 兩邊一齊刪（包括 `第(3)款`／
  `subsection (3)`）；呢個係對稱處理，唔係 bug，但會令條號比較忽略款號。

## Triage 判斷（觀察過的模式）

- 中文「1名／1份／1項／1個」對英文 `a/an` 通常係 token-1 翻譯風格，但**唔可以一概自動 dismiss**：
  只有已確認嘅「一／1名家長」對 `a/an parent`、而且冇其他數字差異時先剔除；其他情況保留候選。
- 中文重複引述數字／條號、英文用 `those provisions`／`those sections`／`both` 代替：
  - 例：zh「第47及48條」在標題及正文重複 3 次，en 第二次寫 `those sections`；
  - 例：zh 在 (i)(ii) 各重複「第6保障資料原則及第18(1)(b)條」，en 引導句寫一次；
  - 例：zh「該2人」對 en `both`，zh「另一人／同1人」對 en `the individual`／`the same person`。
  呢啲全部係 drafting／translation style，`dismissed`，唔算實質中英差異。
- 真正值得上報的是數值門檻／期限／罰款／人數差異（例：zh `2.3米` vs en `2.5 m`、21 日 vs 20 日）；
  放入 `agent_triage.json` 時 `decision = confirmed_candidate`，並保留「候選、非裁決」字眼。

## Fixtures

改 normaliser 時同步在 `tests/fixtures/triage_cases.json` 加 case（name/zh/en/expect_equal/label）；
`TestNormalizerFixtures` 會逐條比對 `numeric_tokens` 是否相等。新常見 case 類型：zh「N或N以上」重複、
third party／third person、first/second-mentioned、Court of First Instance、數字後的 modal `may`、首次定罪。
