# 香港同類 Lean 法例項目對照（2026-12-16 快照）

> 技術研究比較，唔構成法律意見。資料來源：GitHub API / repo clone / lean-law-map / 各項目網站。

## 一、香港相關項目清單

| 項目 | 連結 | 性質／規模 |
|---|---|---|
| **reowszer/hong-kong-law-lean** | https://github.com/reowszer/hong-kong-law-lean | 2026-12-12 建、23★；Lean 4.36.0 零依賴；89 `.lean`／~180,682 行／1,778 theorem；0 sorry／0 native_decide／0 axiom；全 6,348 份 XML round-trip＋SHA-256 核對；1,134,167 結構項目；1,078 條互動讀法＋《基本法》512＋133 條；離線網站 site/{index,rules,contribute}.html；CLI `hkrules`；58 份中英 docs；**無 LICENSE**；`verify.yml` 只手動 dispatch |
| **reaganm99/Hong-Kong-Law-in-Lean** | https://github.com/reaganm99/Hong-Kong-Law-in-Lean | 2★；Lean 4.24.0（`import Std`）；4 `.lean`／358 行／15 theorem／8 個 native_decide；全目錄 3,174 對雙語 metadata 核對；430 項失效附屬法例仍指生效主體；2 章規則模型（Cap 542、Cap 622 s.107）；離線 HTML 索引；無 LICENSE、無 CI |
| **Yu Xi Chau — The Basic Law in Lean 4** | https://yuxichau.com/projects/basic-law-lean4 | 網站＋blog（非 GitHub repo）；兩 agent 分別讀英／中文本 encode 選定《基本法》條文，示範雙語分歧（Art 52(3) original bill vs 原案；Art 19(3) certificate vs 證明文件；Art 79(6) 一個月以上 vs exactly one month） |
| **laubeing-droid/legal-math-modeling** (LEGAL·MATH / JurisLean) | https://github.com/laubeing-droid/legal-math-modeling | 6★；4,452 檔案／宣稱 663 Lean 檔 7,300+ theorem 聲明；deontic/evidence/argumentation 統一體系；有 `data/hk_legal/`（hk_privilege_lattice、hk_obstruction_legal_basis）；Lean Law Map 標示 CI failing |
| `rocky-terracotta/hk-legislation-lean` | https://github.com/rocky-terracotta/hk-legislation-lean | **空 repo**（0 檔案） |
| 周邊（非 Lean） | — | `stupidzhg/hkel-errata-2026-11`（16 項 HKeL 勘誤）、`lexifina/hong-kong-law`（英文歷史庫 2,912 章 14,318 版本）、`lexifina/lean-tax-models`（香港薪俸稅 Lean module）、`keatko/HKLaw-mcp`、`hkopenai/hk-law-mcp-server`、`66666-design/hk-legislation-query`、`Xiang-CH/hk-legislation-parsing`、`pipeworx-io/mcp-hk-elegislation` |
| 區域姊妹 | — | `Witmanyin/lean-macau-law`（中葡雙語）、`lean-cn-law`、`taiwan-law-lean` |

Lean Law Map（https://lszoszk.github.io/lean-law-map/）有收錄 reowszer 項目（waiting room：需要 open licence ＋ CI build log）、reaganm99 相關的 China-Local-Law-in-Lean、legal-math-modeling 等。

## 二、對照表（重點）

| 維度 | reowszer | reaganm99 | Lean4HK_Law（本專案） |
|---|---|---|---|
| 範圍 | 全港法例 6,348 XML＋Basic Law＋專題 | 全目錄雙語 metadata＋2 章規則 | **phase-1 教育法**：Cap 279 家族＋Cap 1＋Cap 221（9 Cap） |
| Lean | 4.36.0 零依賴；89 檔；1,778 theorem | 4.24.0＋Std；4 檔；15 theorem | 4.36.0 零依賴；7 檔；80 theorem 宣告（80 全部入自動生成 axiom audit，exact-set 檢查） |
| Kernel 信任 | 0 sorry/native_decide/axiom | 8 native_decide | 0 sorry/native_decide/axiom；`Audit.lean` 由 `gen_audit.py` 生成＋`scripts/audit.py` 詞法掃描＋exact-set 檢查 |
| 語料驗證 | 6,348 XML round-trip SHA-256 | 6,348 XML size+SHA-256 | 官方 ZIP sha256/size 驗證；9 Cap×2 XML；`data/sources.json` 逐檔 sha256＋`verify_corpus.py`；`data/snapshot_manifest.json` 經審核期望值；snapshot 2026-12-16 |
| 規則 | 1,078 讀法＋Basic Law 645；CLI `hkrules` | 2 章 | Cap 221 Sch.8 罰款級數、279 s.61/65 期限（上下限邊界）、s.62 上訴委員會、s.40AL 60% `omega` 定理、s.58A 60 歲、s.30(1A)、279A s.88 班額（`ClassSizeRule.notApplicable` 明確 sum type）、s.19/s.28/s.79/s.89A、s.87/279A s.102 刑罰階梯 |
| Findings | Cap 290 s.28(1)(b) 中英引唔同條；5 XML link 錯；3 數字提述；36 scope 用語；2 repealed target；225 定義組 | 430 失效附屬指生效主體；threshold 2,075 對 1 差異 | 38 候選（全部 HK-D4：numeric 36、paragraph 2）＋279 auto-dismiss（附原因）；D1/D2/D3=0；`agent_triage.json` 15 條抽樣覆核（precision sample 4/12 confirmed，其餘 normaliser 修正／翻譯風格）；高信號 confirmed finding 未有 |
| 介面 | 離線網站＋CLI | 離線 HTML 索引＋Python | 只讀 MCP server（5 tools）＋report＋CLI scripts；無 browser UI |
| Agent 化 | JOIN/contribute/AGENTS.md/skill | RESEARCH 文獻 | bot `lean4hk-law`＋skill `hk-law-lean`＋`pipeline.py`＋snapshot manifest drift 檢測＋CI reproduce diff |
| 授權／CI | 無 LICENSE；手動 workflow | 無 LICENSE；無 CI | MIT LICENSE；GitHub Actions workflow（verify → reproducible diff → audit → 28 unittest；未 push） |

## 三、我們嘅差異化／要追嘅位

**差異化**：垂直教育法深度（IMC 60%、教師 60 歲、上訴期限、班額「IMC 除外」缺口、罰款級數）；五層階梯寫成 Lean（`Ladder.lean` `inKernel`）；一鍵 zero-trust audit；detector taxonomy＋triage log；agent/bot 流水線；只讀 MCP。

**要追**：覆蓋率（Lean 完整 detail 只 279/279A）、findings 質量（核心 3 條已覆核：279A s.101 屬 XML `@name` 屬性瑕疵已修 extractor；279 s.14／221 s.9B 屬 paragraph markup 差異已 dismissed；剩餘 numeric 候選法律意義低）、規則 IR（anchor＋中英對照）未做；《基本法》未做；未 push GitHub／CI 未跑；無公眾介面。

**建議**：唔好重造 6,348 XML round-trip 層（可引用 reowszer 的 `HKLaw/Provisions.lean` 及 data）；專注教育法 L3＋triage＋audit 作為 vertical 貢獻；補 LICENSE、push GitHub 跑 CI。
