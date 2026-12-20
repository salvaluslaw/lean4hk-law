# Lean4HK_Law — Findings Report (English)

[繁體中文版](FINDINGS.zh-Hant.md) · [Language index](FINDINGS.md)

Generated: 2026-12-20T20:39:56+08:00 · detector v0.2.0

> **Epistemic status.** Every item in this report is a **review candidate, not a verdict and not legal advice**.
> The detector only extracts mechanical differences from pinned official text (HKeL open data XML); each candidate
> must be read in context by an agent against the official e-Legislation Verified Copy, and reviewed by a human
> lawyer before publication. Candidate counts are detector output — they are not a count of legal defects.

## 1. Scope (phase 1: Hong Kong education law)

> **Coverage.** Full Lean section detail, the internal reference graph and kernel reference checks
> cover **Cap. 279 and 279A only**; the other phase-1 Caps have section-count/status checks only.

| Cap | Title | Version date | Sections (zh / en) | Candidates | Lean coverage |
|---|---|---|---|---|---|
| 279 | Education Ordinance | 2026-08-01 | 165 / 165 | 11 | section detail + refs + checks |
| 279A | Education Regulations | 2026-08-01 | 115 / 115 | 0 | section detail + refs + checks |
| 279B | Education (Exemption) Order | 2018-04-26 | 2 / 2 | 0 | section count + status only |
| 279C | Grant Schools Provident Fund Rules | 2025-05-01 | 23 / 23 | 3 | section count + status only |
| 279D | Subsidized Schools Provident Fund Rules | 2025-05-01 | 22 / 22 | 4 | section count + status only |
| 279E | Education (Overseas Tertiary Institutions) (Exemption) Order (Repealed) | 1997-12-01 | 3 / 3 | 0 | section count + status only |
| 279F | Education (Exemption) (Private Schools Offering Non-Formal Curriculum) Order | 2026-08-01 | 7 / 7 | 0 | section count + status only |
| 1 | Interpretation and General Clauses Ordinance | 2026-07-31 | 121 / 121 | 4 | section count + status only |
| 221 | Criminal Procedure Ordinance | 2026-05-14 | 266 / 266 | 16 | section count + status only |
| 486 | Personal Data (Privacy) Ordinance | 2022-10-01 | 124 / 124 | 26 | section count + status only |

## 2. Candidate statistics

| Class | Count |
|---|---|
| HK-D4 bilingual structural / numeric divergence | 64 |
| Auto-dismissed (triage log, with reason) | 326 |

Auto-dismiss reason categories: numeric difference limited to token “1” (Chinese numeral one vs English article/same; translation style) × 230; XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a <ref> tag × 83; official XML subsection @name attribute disagrees with the displayed <num> label; the extractor uses the displayed label × 11; historical reference in savings/repeal context × 2

> Each candidate `id` is a stable slug (class-cap-section-subtype); re-running the pipeline does not renumber it.
> `data/findings/agent_triage.json` records the manual sample review (reviewer, reason, official evidence URL, decision).

## 3. Candidate details

### HK-D4 bilingual structural / numeric divergence

- **HK-D4-279-s14-paragraph_count_divergence** — Cap. 279 s.14 · `paragraph_count_divergence` · {"zh_paragraph_count": 14, "en_paragraph_count": 15}
  - Chinese text: 14.拒絕為學校註冊的理由(1)如常任秘書長覺得有以下情況，可拒絕為有關學校註冊 —— (a)(b)建議的校舍由於任何理由不適合或相當可能不適合作學校用途；(c)就該學校而言，有人正在違反或將違反本條例任何條文；(d)在考慮維持及用以營辦該學校的成本及將提供的教育水平後，所建議的費用總額過高；(e)-(f) (g)該學校會使用的器材將不容許該學校在授教的學科中提供令人滿意的講授； (h)(i)建議的校董會或法團校董會(視何者屬適當而定)
  - English text: 14.Grounds for refusal to register school(1)The Permanent Secretary may refuse to register a school if it appears to him— (a)(b)that the proposed school premises are or are likely to be for any reason unsuitable for use 
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.14 (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s3-numeric_token_divergence** — Cap. 279 s.3 · `numeric_token_divergence` · only_zh={'2': 6} only_en={}
  - Chinese text: 3.釋義(1)在本條例中，除文意另有所指外 —— 上訴委員會 (Appeal Board)指根據第62(1)(aa)條委任的上訴委員會； 上訴委員團 (Appeal Boards Panel)指根據第59(1)(a)條委任的上訴委員團； 小學 (primary school)指提供小學教育的學校； 小學教育 (primary education)指通常於兒童年滿6歲時開始的6年制教育課程； 小學資助則例 (code of aid for
  - English text: 3.Interpretation(1)In this Ordinance, unless the context otherwise requires— aided school (資助學校) means any school that receives subsidies from the Government in accordance with the code of aid for primary schools, the co
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.3 (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s40BT-numeric_token_divergence** — Cap. 279 s.40BT · `numeric_token_divergence` · only_zh={} only_en={'5': 1}
  - Chinese text: 40BT.就籌辦中的直資學校設立法團校董會如任何直資學校的預計開課日期是在2005年1月1日當日或之後，其辦學團體可將它就該校設立法團校董會的意向，以書面通知常任秘書長。
  - English text: 40BT.Establishment of incorporated management committee in respect of planned DSS schoolThe sponsoring body of a DSS school the scheduled opening date of which falls on or after 1 January 2005 may notify the Permanent Se
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.40BT (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s57A-numeric_token_divergence** — Cap. 279 s.57A · `numeric_token_divergence` · only_zh={'1': 2, '4': 1} only_en={}
  - Chinese text: 57A.設有法團校董會學校校長的遴選(1)本條適用於設有法團校董會學校。(2)在根據第57條推薦任何人之前，法團校董會須委出一個校長遴選委員會。(3)校長遴選委員會須 ——(a)向法團校董會負責；及(b)由以下人士組成 ——(i)有關學校的辦學團體的代表；(ii)作為法團校董會的代表的該校校董；及(iii)(如適用的話)法團校董會的章程所規定的其他人。(4)校長遴選委員會須從獲該校的辦學團體、法團校董會或該兩者(視法團校董會的章程的規定
  - English text: 57A.Selection of principal of IMC school(1)This section applies to an IMC school.(2)Before recommending any person under section 57, the incorporated management committee shall appoint a principal selection committee.(3)
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.57A (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s58C-numeric_token_divergence** — Cap. 279 s.58C · `numeric_token_divergence` · only_zh={'9': 1, '8': 1, '31': 1} only_en={}
  - Chinese text: 58C.學年的涵義就第58A及58B條而言，學年 (school year)指每段自本條生效一周年後的每年9月1日起至下一年8月31日止的期間。
  - English text: 58C.Meaning of school yearFor the purposes of sections 58A and 58B, school year (學年) means any period after the first anniversary of the commencement of this section that begins on the first day of September in a year an
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.58C (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s61-numeric_token_divergence** — Cap. 279 s.61 · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - Chinese text: 61.向上訴委員會提出上訴的權利(1)任何人獲根據第60(1)條送達的通知書，可於該通知書送達後21天內，按照第(2)款將一式兩份的上訴通知書遞交上訴委員團秘書，向上訴委員會提出上訴，反對常任秘書長在該通知書中所提述的決定。 (2)每份上訴通知書須以書面提交，並須指明 ——(a)該上訴所反對的由常任秘書長作出的決定；及(b)提出上訴的理由。
  - English text: 61.Right of appeal to Appeal Board(1)A person on whom a notice is served under section 60(1) may, within 21 days after the service of the notice, appeal to an Appeal Board against the decision of the Permanent Secretary 
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.61 (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s74-numeric_token_divergence** — Cap. 279 s.74 · `numeric_token_divergence` · only_zh={'1': 2, '3': 1} only_en={}
  - Chinese text: 74.常任秘書長命令於小學或中學就學的權力(1)如常任秘書長覺得有任何兒童不在小學或中學就學而無合理辯解，可在進行他認為需要的探究後，採用指明格式向該名兒童的一名家長發出入學令，規定其安排該兒童定時就學於該命令所指名的小學或中學。 (2)常任秘書長可於任何時間向入學令所關乎的兒童的家長送達書面通知而 —— (a)更改該項命令，以另一間小學或中學取代入學令內所指名的學校； (b)在其他方面更改或撤回該項命令，而入學令的任何更改在書面通知送
  - English text: 74.Power of Permanent Secretary to order attendance at primary school or secondary school(1)Where it appears to the Permanent Secretary that a child is not attending primary school or secondary school without any reasona
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.74 (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s87-numeric_token_divergence** — Cap. 279 s.87 · `numeric_token_divergence` · only_zh={'1': 2, '2': 1} only_en={}
  - Chinese text: 87.罪行及刑罰(1A)在不損害對任何其他人提出檢控的原則下，法團校董會無須對本條例所訂的罪行負上法律責任。 (1)任何人如 ——(a)屬非註冊學校或非臨時註冊學校的擁有人或教員； (aa)管理或參與管理一間未經註冊或臨時註冊的學校； (b)屬違反第19(1)條而營辦的不設法團校董會學校的擁有人或校董； (c)違反第27條； (d)妨礙 ——(i)常任秘書長或督學視察或企圖視察學校； (ii)根據第41(1)條委任的校董執行其作為校董的
  - English text: 87.Offences and penalties(1A)Without prejudice to the prosecution of any other person, an incorporated management committee is not to be held liable for any offence under this Ordinance. (1)Any person who—(a)is an owner 
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.87 (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s88-numeric_token_divergence** — Cap. 279 s.88 · `numeric_token_divergence` · only_zh={'21': 1} only_en={'1': 1}
  - Chinese text: 88.證據在檢控違反本條例的罪行中 ——(a)如證明在任何地方發現屬教育性質或適合學校用途的任何設備、物料或文件，則須推定該地方曾作營辦學校之用，直至相反證明成立；(b)如證明任何人曾作出與組織或用以營辦學校有關的任何作為，則須推定該人曾參與該學校的管理，直至相反證明成立；及(c)如證明任何人曾在任何校舍內主管任何21歲以下的人，或發出指示給任何21歲以下的人，則須推定該名首述的人曾在該學校教學，直至相反證明成立。
  - English text: 88.EvidenceIn any prosecution for an offence against this Ordinance—(a)if it is proved that any equipment, materials or documents of an educational nature or suitable for the purposes of a school were found at any place,
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.88 (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s9-numeric_token_divergence** — Cap. 279 s.9 · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - Chinese text: 9.豁免學校受本條例管限(1A) 在本條中，利害關係人 (interested persons)就學校而言指 —— (a)該校的擁有人；(b)該校的校董；(c)該校的教員；(d)並非該校的擁有人、校董或教員但管理或參與管理該校的人；或(e)該校的學生。 (1)以下學校及其利害關係人均豁免受本條例管限 —— (a)完全由政府營辦及管制的學校；(aa)純粹提供《非本地高等及專業教育(規管)條例》(第493章)所指的受規管課程的學校； (b)
  - English text: 9.Exemption of schools from Ordinance(1A)In this section, interested persons (利害關係人) means, in relation to a school— (a)the owners of the school;(b)the managers of the school;(c)the teachers of the school;(d)persons who 
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.9 (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279-s99-numeric_token_divergence** — Cap. 279 s.99 · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - Chinese text: 99.保留條文即使《1952年教育條例》(Education Ordinance 1952)(第279章，1964年版)已廢除，但根據兩條已廢除條例之一作出的委任而又在緊接本部生效日期前生效者，須繼續有效，猶如該項委任在作出之日，是根據本條例作出一樣。
  - English text: 99.SavingNotwithstanding the repeal of the Education Ordinance 1952 (Cap. 279, 1964 Ed.), any appointment which has been made under either of the repealed Ordinances and which was in effect immediately prior to the comme
  - **法源 · Sources**: Education Ordinance (Cap. 279), s.99 (version 2026-08-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en) · XML SHA-256 `6a20a8defcf2` (zh) / `37ff4f3b6ec9` (en)
- **HK-D4-279C-s13A-numeric_token_divergence** — Cap. 279C s.13A · `numeric_token_divergence` · only_zh={'3': 1, '2': 2} only_en={}
  - Chinese text: 13A.繼續保留已去世供款人的帳目(1)即使第13條的條文已有規定，已去世的供款人的帳目須予繼續保留，而按照第12條宣布的任何款額的股息須記入死亡者帳目的貸方，為期最長3年，至供款人的第三個忌辰止，或由供款人死亡之日起至遺囑認證書或遺產管理書(視屬何情況而定)的日期止，兩個日期中以較早者為準。 (2)第(1)款所適用的帳目 ——(a)在供款人的第三個忌辰的日期終結；或(b)在關乎死者的遺囑認證書或遺產管理書的日期終結，兩個日期中以較早者
  - English text: 13A.Account of deceased contributor kept open(1)Notwithstanding the provisions of rule 13, the account of a deceased contributor shall be kept open and the amount of any dividends, declared in accordance with the provisi
  - **法源 · Sources**: Grant Schools Provident Fund Rules (Cap. 279C), s.13A (version 2025-05-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279C!en) · XML SHA-256 `43c22441eee8` (zh) / `ad741146b3aa` (en)
- **HK-D4-279C-s14-numeric_token_divergence** — Cap. 279C s.14 · `numeric_token_divergence` · only_zh={'9': 2, '2': 3} only_en={}
  - Chinese text: 14.付款和按比例計算股息(1)按照本規則須付給供款人的付款，須由秘書及司庫核證，而就此筆付款以及就由基金中墊付的任何其他款項而發出的支票，須由委員會主席與司庫簽署，如主席不在香港或因任何其他理由而不能簽署，則由副主席與司庫簽署支票。 (2)任何供款人的帳目如根據第13或13A條終結，而在憲報刊登公告後，從帳目終結日期起計3年內並無合法申索提出，則該帳目貸方餘額的款項須轉撥入儲備金的貸方帳目內。 (2A)在計算第(2)款所指的3年期間時
  - English text: 14.Payments out and pro rata of dividends(1)Payments due to contributors under these rules shall be certified by the secretary and treasurer, and cheques in respect thereof and in respect of all disbursements by the fund
  - **法源 · Sources**: Grant Schools Provident Fund Rules (Cap. 279C), s.14 (version 2025-05-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279C!en) · XML SHA-256 `43c22441eee8` (zh) / `ad741146b3aa` (en)
- **HK-D4-279C-s9-numeric_token_divergence** — Cap. 279C s.9 · `numeric_token_divergence` · only_zh={'1982': 1} only_en={'1': 1}
  - Chinese text: 9.政府贈款(1)政府須就每名受僱於補助學校的供款人的每筆供款，相應將一筆在本規則內稱為政府贈款的款項付入基金。 (2)政府贈款須於每月在受僱於補助學校的供款人到期供款時付入基金，如屬根據第8(2A)條須繳付的供款，則在從供款人薪金中扣除供款時付入基金，政府贈款的款額須相等於供款人底薪(包括經常任秘書長批准作為底薪的任何津貼)的下述百分率 —— (a)如其供款無間年資少於10年，為百分之五；(b)如其供款無間年資足10年但未足15年，則
  - English text: 9.Government donation(1)For each contribution by a contributor employed in a grant school, Government shall pay to the fund a sum referred to in these rules as a Government donation. (2)A Government donation shall be pai
  - **法源 · Sources**: Grant Schools Provident Fund Rules (Cap. 279C), s.9 (version 2025-05-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279C!en) · XML SHA-256 `43c22441eee8` (zh) / `ad741146b3aa` (en)
- **HK-D4-279D-s13A-numeric_token_divergence** — Cap. 279D s.13A · `numeric_token_divergence` · only_zh={'3': 1, '2': 2} only_en={}
  - Chinese text: 13A.繼續保留已去世供款人的帳目(1)即使第13條的條文已有規定，已去世的供款人的帳目須予繼續保留，而按照第12條宣布的任何款額的股息須記入死者帳目的貸方，為期最長3年，至供款人的第三個忌辰止，或由供款人死亡之日起至遺囑認證書或遺產管理書(視屬何情況而定)的日期止，兩個日期中以較早者為準。 (2)第(1)款所適用的帳目 ——(a)在供款人的第三個忌辰的日期終結；或(b)在關乎死者的遺囑認證書或遺產管理書的日期終結，兩個日期中以較早者為
  - English text: 13A.Account of deceased contributor kept open(1)Notwithstanding the provisions of rule 13, the account of a deceased contributor shall be kept open and the amount of any dividends, declared in accordance with the provisi
  - **法源 · Sources**: Subsidized Schools Provident Fund Rules (Cap. 279D), s.13A (version 2025-05-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279D!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279D!en) · XML SHA-256 `d39318dfbaf7` (zh) / `8fe08c4b6eac` (en)
- **HK-D4-279D-s14-numeric_token_divergence** — Cap. 279D s.14 · `numeric_token_divergence` · only_zh={'9': 2, '2': 3} only_en={}
  - Chinese text: 14.付款和按比例計算股息(1)按照本規則須付給供款人的付款，須由秘書及司庫核證，而就此筆付款以及就由基金中墊付的任何其他款項而發出的支票，須由委員會主席與司庫簽署，如主席不在香港或因任何其他理由而不能簽署，則由副主席與司庫簽署支票。 (2)任何供款人的帳目如按照第13或13A條終結，而在憲報刊登公告後，從帳目終結日期起計3年內並無合法申索提出，則該帳目貸方餘額的款項須轉撥入儲備金的貸方帳目內。 (2A)在計算第(2)款所指的3年期間時
  - English text: 14.Payments out and pro rata of dividends(1)Payments due to contributors in accordance with these rules shall be certified by the secretary and by the treasurer; and cheques drawn in respect thereof, and in respect of an
  - **法源 · Sources**: Subsidized Schools Provident Fund Rules (Cap. 279D), s.14 (version 2025-05-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279D!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279D!en) · XML SHA-256 `d39318dfbaf7` (zh) / `8fe08c4b6eac` (en)
- **HK-D4-279D-s5-numeric_token_divergence** — Cap. 279D s.5 · `numeric_token_divergence` · only_zh={} only_en={'1': 1, '9': 1}
  - Chinese text: 5.基金的管理(1)除本規則條文另有規定外，基金須由管理委員會管理，委員會則由以下各成員組成 —— (a) 主席一名，由(e)段所提述的18名成員互選出任： 但如主席一職由根據(e)(i)至(iii)段委任的9名成員獲選出任，則副主席一職須由根據(e)(iv)至(vi)段選出的成員獲選出任； (b) 副主席一名，由(e)段所提述的18名成員互選出任： 但如副主席一職由根據(e)(i)至(iii)段委任的9名成員獲選出任，則主席一職須由根
  - English text: 5.Control of the Fund(1)The Fund shall be controlled, subject to the provisions of these rules, by a board of control consisting of the following members— (a) a Chairman, who shall be elected from among the 18 members re
  - **法源 · Sources**: Subsidized Schools Provident Fund Rules (Cap. 279D), s.5 (version 2025-05-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279D!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279D!en) · XML SHA-256 `d39318dfbaf7` (zh) / `8fe08c4b6eac` (en)
- **HK-D4-279D-s9-numeric_token_divergence** — Cap. 279D s.9 · `numeric_token_divergence` · only_zh={'1982': 1, 'INSTR:1982/240': 1} only_en={'1': 1}
  - Chinese text: 9.政府贈款(1)政府須就每名受僱於津貼學校的供款人的每筆供款，相應將一筆在本規則內稱為政府贈款的款項付入基金。 (2)政府贈款須於每月在受僱於津貼學校的供款人到期供款時付入基金，如屬根據第8(2A)條須繳付的供款，則在從供款人薪金中扣除供款時付入基金，政府贈款的款額須相等於供款人底薪(包括經常任秘書長批准作為底薪的任何津貼)的下述百分率 —— (a)如其供款無間年資少於10年，為百分之五；(b)如其供款無間年資足10年但未足15年，則
  - English text: 9.Government donation(1)For each contribution by a contributor employed in a subsidized school, Government shall pay to the Fund a sum referred to in these rules as a Government donation. (2)A Government donation shall b
  - **法源 · Sources**: Subsidized Schools Provident Fund Rules (Cap. 279D), s.9 (version 2025-05-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap279D!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279D!en) · XML SHA-256 `d39318dfbaf7` (zh) / `8fe08c4b6eac` (en)
- **HK-D4-1-s3-numeric_token_divergence** — Cap. 1 s.3 · `numeric_token_divergence` · only_zh={'2': 2} only_en={'1': 6}
  - Chinese text: 3.詞語和詞句的釋義九龍(Kowloon)指附表4指明的範圍；人、人士、個人、人物、人選(person)包括法團或並非法團組織的任何公共機構和團體，即使這些詞語出現於訂出罪行或與罪行有關的條文內，或出現於追收罰款或追收補償的條文內，本定義亦適用； 上訴法庭(Court of Appeal)指高等法院上訴法庭； 土地審裁處(Lands Tribunal)指根據《土地審裁處條例》(第17章)第3條設立的土地審裁處； 大律師(counsel)
  - English text: 3.Interpretation of words and expressionsact (作為), when used with reference to an offence or civil wrong, includes a series of acts, an illegal omission and a series of illegal omissions;Administrative Appeals Board (行政上
  - **法源 · Sources**: Interpretation and General Clauses Ordinance (Cap. 1), s.3 (version 2026-07-31) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap1!en) · XML SHA-256 `ae411d7571f9` (zh) / `86616e6ddf26` (en)
- **HK-D4-1-s3AA-numeric_token_divergence** — Cap. 1 s.3AA · `numeric_token_divergence` · only_zh={} only_en={'2': 1}
  - Chinese text: 3AA.對擁護《基本法》、效忠特區的提述(1)就施行條例而言，任何人如 ——(a)擁護《中華人民共和國憲法》及《基本法》確立的香港特別行政區的憲制秩序；(b)擁護中華人民共和國國家主權、統一、領土完整和國家安全；(c)擁護 ——(i)香港特別行政區是中華人民共和國不可分離的部分；(ii)中華人民共和國對香港特別行政區行使主權；及(iii)中央根據《基本法》對香港特別行政區行使管治權力；(d)擁護“一國兩制”原則的落實，維護香港特別行政區
  - English text: 3AA.References to upholding Basic Law and bearing allegiance to HKSAR(1)For the purposes of an Ordinance, a person upholds the Basic Law and bears allegiance to the Hong Kong Special Administrative Region of the People’s
  - **法源 · Sources**: Interpretation and General Clauses Ordinance (Cap. 1), s.3AA (version 2026-07-31) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap1!en) · XML SHA-256 `ae411d7571f9` (zh) / `86616e6ddf26` (en)
- **HK-D4-1-s52-numeric_token_divergence** — Cap. 1 s.52 · `numeric_token_divergence` · only_zh={'3': 1} only_en={}
  - Chinese text: 52.多數的權力及權力的行使(1)凡條例向不少於3人組成的團體，或不少於3人的一組人授予權力或委以職責，該權力或職責可由該團體或該組人中的多數成員，以該團體或該組人的名義行使或執行。(2)每當該團體或該組人集會時，對所有以表決方式決定的事項，不論以何種名目進行表決，該集會的主席或主持集會的成員除有權投普通票外，並有權投決定票。(3)賦給該團體或該組人的權力，可由行使或授予權限行使該權力的會議或議事會的主席或主持人明示行使，亦可由該團體或
  - English text: 52.Power of majority and exercise of powers(1)Where any Ordinance confers a power or imposes a duty upon a body or number of persons consisting of or being not less than 3, such power may be exercised or duty performed i
  - **法源 · Sources**: Interpretation and General Clauses Ordinance (Cap. 1), s.52 (version 2026-07-31) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap1!en) · XML SHA-256 `ae411d7571f9` (zh) / `86616e6ddf26` (en)
- **HK-D4-1-s86-numeric_token_divergence** — Cap. 1 s.86 · `numeric_token_divergence` · only_zh={'85': 1, '1': 1} only_en={}
  - Chinese text: 86.為第85條所訂手令而訂定的進一步條文(1)除第85(7)條適用的手令外，根據第85條發出的手令須 ——(a)指明申請人的姓名及發出手令的法院；(b)載有一項陳述，列明 ——(i)憑藉該條第(6)款而適用的手令條款；(ii)根據第87條而賦予於指明期間內申請立即交還根據手令檢取的新聞材料的權利，以及該條所規定沒有如此申請的後果。(2)執行或尋求執行該手令的人須遵從下述規定 ——(a)如所進入的處所的佔用人在場，則將該手令的副本交給該
  - English text: 86.Further provision for warrants under section 85(1)A warrant issued under section 85, other than a warrant to which subsection (7) of that section applies, shall—(a)specify the name of the applicant and the court issui
  - **法源 · Sources**: Interpretation and General Clauses Ordinance (Cap. 1), s.86 (version 2026-07-31) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap1!en) · XML SHA-256 `ae411d7571f9` (zh) / `86616e6ddf26` (en)
- **HK-D4-221-s101D-numeric_token_divergence** — Cap. 221 s.101D · `numeric_token_divergence` · only_zh={'2': 1, '1': 1} only_en={}
  - Chinese text: 101D.構成兩項或多項罪行的作為凡構成兩項或多項罪行的作為，不論是否屬同一條例內的罪項，罪犯可因其中涉及的任何或全部罪行而被檢控及受懲罰，但不得因同一罪行而受兩次懲罰。
  - English text: 101D.Acts constituting 2 or more offencesWhere any act constitutes 2 or more offences, whether under the same Ordinance or otherwise, the offender shall be liable to be prosecuted and punished for any or all such offence
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.101D (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s109A-numeric_token_divergence** — Cap. 221 s.109A · `numeric_token_divergence` · only_zh={'16': 1} only_en={}
  - Chinese text: 109A.對監禁年齡在16至21歲之間的人的限制(1)對任何年屆16歲或超過16歲而未屆21歲的人，法庭除非認為沒有其他適當的方法可處置該人，否則不得判處監禁；就決定任何其他處置該人的方法是否適當而言，法庭須取得和考慮有關情況的資料，並須顧及在法庭席前的任何關於該人的品格與其健康及精神狀況的資料。(1A)本條不適用於就附表3宣布為例外罪行的罪行而被定罪的人。 (2)在本條中，法庭 (court)包括區域法院及裁判官。 [比照 1948 
  - English text: 109A.Restriction on imprisonment of persons between 16 and 21 years of age(1)No court shall sentence a person of or over 16 and under 21 years of age to imprisonment unless the court is of opinion that no other method of
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.109A (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s109AA-numeric_token_divergence** — Cap. 221 s.109AA · `numeric_token_divergence` · only_zh={'1': 2, '3': 2} only_en={}
  - Chinese text: 109AA.監管令(1)任何人如在年屆25歲前獲釋出獄，或如此獲釋後服滿一段根據《囚犯(監管下釋放)條例》(第325章)第7(2)條命令作出的監管期，則除本條第(1A)和(2)款的條文另有規定外，如該人已服滿的或根據該條例第7(2)條作出的命令所關乎的監禁刑罰的刑期是 ——(a)3個月或多於3個月；(b)非因欠繳某筆款項而判處；並且(c)於以下時間由該人開始服刑 ——(i)該人年屆21歲之前；及(ii)在1980年5月1日之後， 則懲教
  - English text: 109AA.Supervision orders(1)In the case of a person who, before attaining the age of 25 years, is released from imprisonment or completes after such release a period of supervision ordered under section 7(2) of the Prison
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.109AA (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s10B-numeric_token_divergence** — Cap. 221 s.10B · `numeric_token_divergence` · only_zh={'10': 1} only_en={}
  - Chinese text: 10B.被控人的釋放(1)凡律政司司長沒有在第10A(1)條指明的期間內遵從該條的規定，或(凡已根據第10A(2)條獲批給延展)沒有在獲批給的延展期間內遵從第10A(1)條的規定 —— (a)則法庭須在所指定的展開審訊日期(或如該日期已押後，則在該較後的日期)主動指示；或(b)如在所指定的展開審訊之日前(或如該日期已押後，則在該較後的日期前)，被控人以該等規定不獲遵從為理由向法官申請釋放，則法官須指示， 就移交的法律程序所關乎的控罪而言
  - English text: 10B.Discharge of the accused(1)Where the Secretary for Justice fails to comply with the requirements of section 10A(1) within the period specified in that section or where an extension has been granted under section 10A(
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.10B (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s45-numeric_token_divergence** — Cap. 221 s.45 · `numeric_token_divergence` · only_zh={'3': 1} only_en={}
  - Chinese text: 45.被控人不出現時的法律程序(1)凡就執達主任作出的回報所見，公訴書的文本及審訊通知已妥為送達，而在所指定審訊當天，被控人在經過三次傳召後仍沒有出現，如被控人已獲准保釋，則可代表控方動議就被控人的擔保人(如有的話)所作擔保而傳召被控人的擔保人，如後者不出現，則該擔保可予以沒收。 (2)在有任何該等申請提出時，法庭須作出其認為公正的命令。
  - English text: 45.Proceedings on non-appearance of accused person(1)Where it appears by the return made by the bailiff that the copy of the indictment and notice of trial has been duly served, and the accused person, on being thrice ca
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.45 (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s58-numeric_token_divergence** — Cap. 221 s.58 · `numeric_token_divergence` · only_zh={'54': 1, '57': 1} only_en={}
  - Chinese text: 58.適用範圍儘管在制定第54至57A條時有任何其他有效的條文，第54至57A條仍適用於所有刑事法律程序，而在第54至57A條中，法庭 (court)包括區域法院及裁判官。[比照 1898 c. 36 s. 6 U.K.]
  - English text: 58.ApplicationSections 54 to 57A shall apply to all criminal proceedings, notwithstanding any other provision in force at the time of their enactment, and in sections 54 to 57A, court (法庭) includes the District Court and
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.58 (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s65H-numeric_token_divergence** — Cap. 221 s.65H · `numeric_token_divergence` · only_zh={'65': 1} only_en={}
  - Chinese text: 65H.在多名被告人或多項控罪的情況下可提出申請(1)要求根據第65F(4)條作出命令的申請，可在任何法律程序中就一名或多於一名被控人提出，或就公訴書內一項或多於一項的罪名提出。(2)在第10A、14(1)(aa)、16(1)、24A(1)、65F(第65F條的第(9)款除外)及65G條中對法律程序的任何提述，須解釋為對就第(1)款所提述命令所關乎的被控人而進行的法律程序的提述，或(在適當情況下)對就第(1)款所提述命令所關乎的罪名而進
  - English text: 65H.Application may be made in a multi-defendant or multi-count situation(1)An application for an order under section 65F(4) may be made in relation to one or more accused persons in any proceedings or one or more counts
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.65H (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s67F-numeric_token_divergence** — Cap. 221 s.67F · `numeric_token_divergence` · only_zh={'67': 1, '15': 1} only_en={}
  - Chinese text: 67F.第67C條的裁定對根據《長期監禁刑罰覆核條例》第15(1)(b)條作出的原先命令的影響(1)凡在根據第67C(3)條(不論是否亦因第67C(4)(a)條的適用而根據第67C(3)條)就某訂明囚犯作出任何裁定之前，已根據《長期監禁刑罰覆核條例》(第524章)第15(1)(b)條就該囚犯作出任何命令(不論該命令是否已根據該條例第15(4)條續期) ——(a)該裁定不影響該命令或不時根據該條例第15(4)條續期的該命令的有效性或效力；
  - English text: 67F.Effect of section 67C determinations on previous orders under section 15(1)(b) of Long-term Prison Sentences Review Ordinance(1)Where, before any determination is made under section 67C(3) (whether or not also by app
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.67F (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s76A-numeric_token_divergence** — Cap. 221 s.76A · `numeric_token_divergence` · only_zh={'2': 1, '1': 1} only_en={}
  - Chinese text: 76A.控方提出精神錯亂或減責神志失常的證據凡在謀殺的審訊中，被控人辯稱 ——(a)在犯指稱的罪行時，他是精神錯亂以至按照法律他無須為自己的行為負責；或(b)在犯上述罪行時，他正是如《殺人罪行條例》(第339章)第3(1)條所指明般神志失常(減責神志失常)，則法庭須容許控方援引或引出傾向於證明該兩項辯稱中的另一項辯稱的證據，並可就控方在法律程序中可援引該證據的階段作出指示。[比照1964 c. 84 s. 6 U.K.]
  - English text: 76A.Evidence by prosecution of insanity or diminished responsibilityWhere on a trial for murder the accused person contends—(a)that at the time of the alleged offence he was insane so as not to be responsible according t
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.76A (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s79A-numeric_token_divergence** — Cap. 221 s.79A · `numeric_token_divergence` · only_zh={'17': 1, '14': 1} only_en={}
  - Chinese text: 79A.釋義在本部中，除文意另有所指外 ——兒童 (child)指以下的人 ——(a)在性虐待罪行的個案中 ——(i)指不足17歲的人；或(ii)就第79C條而言，則指不足18歲的人(如接受第79C條適用的錄影紀錄的人當其時不足17歲)；或(b)在本部適用的罪行的個案中(性虐待罪行除外) ——(i)指不足14歲的人；或(ii)就第79C條而言，則指不足15歲的人(如接受第79C條適用的錄影紀錄的人當其時不足14歲)；性虐待罪行 (off
  - English text: 79A.InterpretationIn this Part, unless the context otherwise requires— child (兒童) means a person who— (a)in the case of an offence of sexual abuse—(i)is under 17 years of age; or(ii)for the purposes of section 79C, if th
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.79A (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s81A-numeric_token_divergence** — Cap. 221 s.81A · `numeric_token_divergence` · only_zh={'21': 1, '1': 2, '7': 1} only_en={}
  - Chinese text: 81A.由律政司司長申請覆核刑罰(1)律政司司長經上訴法庭許可，可就上訴法庭以外任何法庭所判處的刑罰(法律所固定的刑罰除外)，基於該刑罰並非經法律認可、原則上錯誤、或明顯過重或明顯不足的理由，向上訴法庭申請覆核。 (2)根據第(1)款提出的申請 ——(a)須以書面提出並由律政司司長簽署； (b)須附有第(2A)款所指明的文件或文件的副本；(c)須於判處刑罰之日後21天內或上訴法庭所容許的更長時間內，或根據《裁判官條例》(第227章)第1
  - English text: 81A.Application by Secretary for Justice for review of sentence(1)The Secretary for Justice may, with the leave of the Court of Appeal, apply to the Court of Appeal for the review of any sentence (other than a sentence w
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.81A (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s83H-numeric_token_divergence** — Cap. 221 s.83H · `numeric_token_divergence` · only_zh={'6': 1} only_en={'1': 3}
  - Chinese text: 83H.針對在原訟法庭處理的其他案件中判處的刑罰而提出的上訴(1)如任何人就他並非循公訴程序被定罪的罪行而由原訟法庭處置(來自裁判官的上訴除外)，則本條就提供針對刑罰而提出上訴的權利方面具有效力。 (2)根據本條有權針對刑罰而提出的上訴所來自的法律程序為 ——(a)罪犯經裁判官根據《裁判官條例》(第227章)第81B(3)條交付審判的法律程序；或(b)罪犯是感化令或有條件釋放令的標的或已被判緩刑，並就其罪行出現或被帶到法庭席前作進一步處
  - English text: 83H.Appeal against sentence in other cases dealt with at the Court of First Instance(1)This section has effect for providing rights of appeal against sentence when a person is dealt with by the Court of First Instance (o
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.83H (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s83I-numeric_token_divergence** — Cap. 221 s.83I · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - Chinese text: 83I.關於針對刑罰的上訴的補充條文(1)針對刑罰的上訴，不論是根據第83G或83H條提出，均須經上訴法庭許可始有權提出。 (2)凡法庭在處置循公訴程序被定罪的罪犯時或在第83H(2)條適用的法律程序中，於同一法律程序中(該詞在本款中具有的涵義與為施行第83H條而具有者相同)對該罪犯判處2項或多於2項的刑罰，而該等刑罰根據第83G或83H條是可被針對而提出上訴的，則針對任何一項該等刑罰而提出的上訴或上訴許可申請，須視作針對該2項刑罰或所
  - English text: 83I.Supplementary provisions as to appeal against sentence(1)An appeal against sentence, whether under section 83G or 83H, lies only with the leave of the Court of Appeal.(2)Where the court, in dealing with an offender o
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.83I (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s83Q-numeric_token_divergence** — Cap. 221 s.83Q · `numeric_token_divergence` · only_zh={'28': 2} only_en={}
  - Chinese text: 83Q.提出上訴的程序(1)擬根據本部向上訴法庭提出上訴或向上訴法庭取得上訴許可的人，須以根據第9條訂立的規則及作出的命令所規定的方式，發出上訴通知或申請上訴許可的通知(視屬何情況而定)。 (2) 上訴通知或申請上訴許可的通知，須自上訴所針對的定罪、裁決或裁斷之日起計28天內提出，或如屬針對刑罰而提出的上訴，則自判處刑罰之日起計28天內提出，或如屬定罪時作出或視為定罪時作出的命令，則自該命令作出之日起計28天內提出： 但如刑罰是在定罪、
  - English text: 83Q.Initiating procedure(1)A person who wishes to appeal under this Part to the Court of Appeal, or to obtain the leave of that Court to appeal, shall give notice of appeal or, as the case may be, notice of application f
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.83Q (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s83T-numeric_token_divergence** — Cap. 221 s.83T · `numeric_token_divergence` · only_zh={'83': 1} only_en={'5': 1}
  - Chinese text: 83T.案件聆訊的準備(1)司法常務官須 ——(a)採取所有必需步驟為任何已向他發出通知的上訴或申請取得聆訊(如該上訴並非根據第83S條轉交和並未根據第83S條循簡易程序遭駁回)；及(b)取得看來是對該上訴或申請作正確裁定所需的文件、證物及其他物件，並以妥當方式提交上訴法庭。(2)根據第9條訂立的規則及作出的命令，可使上訴人能向司法常務官取得其上訴所需的任何文件或物件，包括文件文本或複製本。[比照1968 c. 19 s. 21 U.K
  - English text: 83T.Preparation of case for hearing(1)The Registrar shall—(a)take all necessary steps for obtaining a hearing of any appeal or application of which notice is given to him and which is not referred and dismissed summarily
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.83T (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-221-s9B-paragraph_count_divergence** — Cap. 221 s.9B · `paragraph_count_divergence` · {"zh_paragraph_count": 8, "en_paragraph_count": 5}
  - Chinese text: 9B.向證人支付津貼的規則(1)規則委員會經立法會批准，可訂立規則規定向在任何法庭席前進行的刑事法律程序中的證人支付津貼，該等規則特別可規定 —— (a)證人的分類；(b)向不同類別的證人支付不同款額的津貼；及(c)可支付予某一類別證人的津貼款額。(2)根據上述規則支付的津貼所需開支，由立法會的撥款支付。(3)在本條中 ——(a)法庭 (court)包括區域法院及裁判官； (b) 證人 (witness)指任何正式出庭以提供證據的人，不
  - English text: 9B.Rules for payment of allowance to witnesses(1)The Rules Committee may, with the approval of the Legislative Council, make rules providing for the payment of an allowance to witnesses in criminal proceedings before any
  - **法源 · Sources**: Criminal Procedure Ordinance (Cap. 221), s.9B (version 2026-05-14) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en) · XML SHA-256 `72cb6fc4f15c` (zh) / `34570367b37d` (en)
- **HK-D4-486-s11-numeric_token_divergence** — Cap. 486 s.11 · `numeric_token_divergence` · only_zh={'1': 1, '5': 1} only_en={}
  - Chinese text: 11.個人資料(私隱)諮詢委員會的設立(1)現設立一個委員會，名為“個人資料(私隱)諮詢委員會”，諮詢委員會的設立目的為就任何與在個人資料方面的私隱有關的事宜，或在其他方面與本條例的施行有關的事宜，向專員提供意見。(2)諮詢委員會由以下人士組成 ——(a)專員，他須擔任主席；及(b)由政制及內地事務局局長委任的4名至8名其他人士，其中 ——(i)最少須有1名具備5年或5年以上處理資料的經驗；及(ii)公職人員不得多於1名。(3)根據第(
  - English text: 11.Establishment of Personal Data (Privacy) Advisory Committee(1)There is hereby established a committee by the name of the Personal Data (Privacy) Advisory Committee for the purpose of advising the Commissioner upon any
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.11 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s14-numeric_token_divergence** — Cap. 486 s.14 · `numeric_token_divergence` · only_zh={'1': 4, '2': 2} only_en={}
  - Chinese text: 14.資料使用者申報表(1)在符合第(2)款的規定下，專員可藉憲報公告指明本條所適用的某類別的資料使用者。(2)專員在根據第(1)款以公告指明某類別的資料使用者之前，須 ——(a)諮詢他認為合適的並代表屬於該類別的資料使用者的團體；及(b)諮詢他認為合適的其他有利害關係的人。(3)除非資料使用者屬正在生效的在第(1)款下的公告中指明某類別的資料使用者，否則本條不適用於該資料使用者。(4)資料使用者須向專員呈交一份申報表，該份申報表 ——
  - English text: 14.Data user returns(1)Subject to subsection (2), the Commissioner may, by notice in the Gazette, specify a class of data users to which this section shall apply.(2)The Commissioner shall, before specifying a class of da
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.14 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s15-numeric_token_divergence** — Cap. 486 s.15 · `numeric_token_divergence` · only_zh={'1': 2} only_en={'2': 1}
  - Chinese text: 15.資料使用者登記冊(1)專員須使用資料使用者申報表及變更通知的資訊，以備存及維持一份已呈交該等申報表的資料使用者的登記冊。 (2)登記冊須 ——(a)採用數據庫的形式；及(b)就每一名已呈交資料使用者申報表的資料使用者，載有在該申報表及任何變更通知中提供並且是專員認為合適的資訊的詳情。 (3)凡專員為在登記冊與某資料使用者有關的範圍內備存及維持登記冊而合理地需要關於該資料使用者的訂明資訊，專員可藉送達予該資料使用者的書面通知，要求該
  - English text: 15.Register of data users(1)The Commissioner must keep and maintain a register of data users who have submitted data user returns, using information in those returns and in any change notices. (2)The register shall—(a)be
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.15 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s2-numeric_token_divergence** — Cap. 486 s.2 · `numeric_token_divergence` · only_zh={'1': 10, '10': 1} only_en={'3': 1}
  - Chinese text: 2.釋義(1)在本條例中，除文意另有所指外 ——不利行動 (adverse action)，就個人而言，指可對該人的權利、利益、特權、責任或權益(包括合法期望)有不利影響的任何行動；不準確 (inaccurate)，就個人資料而言，指資料是不正確的、有誤導性的、不完全的或過時的；切實可行 (practicable)指合理地切實可行； 文件 (document)除包括書面文件外，包括 —— (a)包含視覺影像以外的資料的紀錄碟、紀錄帶或其
  - English text: 2.Interpretation(1)In this Ordinance, unless the context otherwise requires—act (作為) includes a deliberate omission;adverse action (不利行動), in relation to an individual, means any action that may adversely affect the indi
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.2 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s20-numeric_token_divergence** — Cap. 486 s.20 · `numeric_token_divergence` · only_zh={'1': 7, '2': 1} only_en={}
  - Chinese text: 20.資料使用者須在或可在何種情況下拒絕依從查閱資料要求(1)在以下情況，資料使用者須拒絕依從查閱資料要求 ——(a)該資料使用者不獲提供他合理地要求 ——(i)以令他信納提出要求者的身分的資訊；(ii)(如提出要求者看來是就另一名個人而屬有關人士)以令他 ——(A)信納該另一名個人的身分；及(B)信納提出要求者確是就該另一名個人而屬有關人士，的資訊；(b)(在符合第(2)款的規定下)該資料使用者不能在不披露另一名個人屬其資料當事人的個
  - English text: 20.Circumstances in which data user shall or may refuse to comply with data access request(1)A data user shall refuse to comply with a data access request—(a)if the data user is not supplied with such information as the 
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.20 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s22-numeric_token_divergence** — Cap. 486 s.22 · `numeric_token_divergence` · only_zh={'1': 1} only_en={'3': 2}
  - Chinese text: 22.改正資料要求(1)在不抵觸第(1A)及(2)款的條文下，如 —— (a)資料使用者已依從查閱資料要求而提供個人資料的複本；及(b)屬有關的資料當事人的個人或代表該名個人的有關人士認為該資料不準確， 則該名個人或有關人士(視屬何情況而定)可提出要該資料使用者對該資料作出所需的改正的要求。 (1A)如某名個人以書面授權某人代表該名個人作出查閱資料要求，而該人僅因為該項授權而屬該名個人的有關人士，該人無權提出改正資料要求。 (2)就個人
  - English text: 22.Data correction request(1)Subject to subsections (1A) and (2), where— (a)a copy of personal data has been supplied by a data user in compliance with a data access request; and(b)the individual, or a relevant person on
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.22 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s23-numeric_token_divergence** — Cap. 486 s.23 · `numeric_token_divergence` · only_zh={'1': 3} only_en={'3': 7}
  - Chinese text: 23.依從改正資料要求(1)除第(2)款及第24條另有規定外，如資料使用者信納改正資料要求所關乎的個人資料屬不準確，在收到該項要求後的40日內 ——(a)他須對該資料作出所需的改正；(b)他須向提出要求者提供經如此改正的該資料的複本一份；及(c)除第(3)款另有規定外，如 ——(i)在緊接作出有關改正之前的12個月內該資料曾披露予第三者；及(ii)該資料是為某目的(包括任何直接有關的目的)披露予該第三者，而該資料使用者沒有理由相信該第三
  - English text: 23.Compliance with data correction request(1)Subject to subsection (2) and section 24, a data user who is satisfied that personal data to which a data correction request relates is inaccurate shall, not later than 40 day
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.23 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s24-numeric_token_divergence** — Cap. 486 s.24 · `numeric_token_divergence` · only_zh={'1': 3, '2': 1} only_en={}
  - Chinese text: 24.資料使用者須在或可在何種情況下拒絕依從改正資料要求(1)除第(2)款另有規定外，如資料使用者不獲提供他合理地要求 ——(a)以令他信納提出有關的改正資料要求的人的身分的資訊；(b)(如提出要求者看來是就另一人而屬有關人士)以令他 ——(i)信納該另一人的身分；及(ii)信納提出要求者確是就該另一人而屬有關人士， 的資訊， 他須拒絕就該項要求遵守第23(1)條。(2)如改正資料要求是因為查閱資料要求而產生，而兩項要求是由同一人提出的
  - English text: 24.Circumstances in which data user shall or may refuse to comply with data correction request(1)Subject to subsection (2), a data user shall refuse to comply with section 23(1) in relation to a data correction request i
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.24 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s25-numeric_token_divergence** — Cap. 486 s.25 · `numeric_token_divergence` · only_zh={'1': 4} only_en={'3': 1}
  - Chinese text: 25.拒絕依從改正資料要求等的通知(1)依據第24條拒絕就某項改正資料要求遵守第23(1)條的資料使用者，須在收到該項要求後的40日內，於切實可行範圍內盡快以書面通知告知提出要求者 ——(a)拒絕該項要求一事及拒絕的理由；及(b)(如第24(3)(e)條適用)有關的另一資料使用者的地址及姓名或名稱。(2)在不損害第(1)款的概括性原則下，凡 ——(a)改正資料要求所關乎的個人資料是一項意見表達；而(b)有關的資料使用者不信納該項意見屬不
  - English text: 25.Notification of refusal to comply with data correction request, etc.(1)A data user who pursuant to section 24 refuses to comply with section 23(1) in relation to a data correction request shall, as soon as practicable
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.25 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s26-numeric_token_divergence** — Cap. 486 s.26 · `numeric_token_divergence` · only_zh={} only_en={'1': 1, '2': 1}
  - Chinese text: 26.刪除不再需要的個人資料(1)凡資料使用者持有的個人資料是用於某目的(包括與該目的有直接關係的目的)，但已不再為該等目的而屬有需要的，則除在以下情況外，該資料使用者須採取所有切實可行步驟刪除該資料 —— (a)該等刪除根據任何法律是被禁止的；或(b)不刪除該資料是符合公眾利益(包括歷史方面的利益)的。 (2)為免生疑問，現聲明 ——(a)即使任何其他資料使用者(前者)控制(不論是完全控制或部分控制)該資料的處理，持有有關資料的資料使
  - English text: 26.Erasure of personal data no longer required(1)A data user must take all practicable steps to erase personal data held by the data user where the data is no longer required for the purpose (including any directly relat
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.26 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s31-numeric_token_divergence** — Cap. 486 s.31 · `numeric_token_divergence` · only_zh={'2': 2, '1': 2} only_en={}
  - Chinese text: 31.核對程序要求(1)擬進行(不論是完全進行或部分進行)核對程序的資料使用者可作出符合以下說明的要求 ——(a)符合訂明格式的；(b)向專員作出的；及(c)尋求專員就該核對程序的進行根據第32條給予同意的。(2)如2名或2名以上的資料使用者可就同一核對程序各自提出一項核對程序要求，則任何該等資料使用者可代表所有該等資料使用者提出該項要求，而本條例的條文(包括第(1)款)須據此解釋。(3)在不損害第(2)款的概括性原則下，現聲明︰一項核
  - English text: 31.Matching procedure request(1)A data user proposing to carry out, whether in whole or in part, a matching procedure may make a request—(a)in the specified form;(b)to the Commissioner; and(c)seeking the Commissioner’s c
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.31 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s35D-numeric_token_divergence** — Cap. 486 s.35D · `numeric_token_divergence` · only_zh={'1': 1} only_en={'3': 2}
  - Chinese text: 35D.在何種情況下第35C條不適用(1)如在本部生效日期之前 ——(a)某資料當事人已獲某資料使用者以易於理解和(如以書面方式告知)閱讀的方式明確告知，其個人資料擬在或在直接促銷中，就某類別的促銷標的而被使用；(b)該資料使用者已如此使用該當事人的任何資料；(c)該當事人沒有要求該資料使用者停止如此使用該當事人的任何資料；及(d)該資料使用者沒有就該項使用而違反於該項使用時有效的本條例的任何條文， 而該資料使用者在本部生效日期*當日或
  - English text: 35D.Circumstances under which section 35C does not apply(1)If, before the commencement date—(a)a data subject had been explicitly informed by a data user in an easily understandable and, if informed in writing, easily re
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.35D (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s35G-numeric_token_divergence** — Cap. 486 s.35G · `numeric_token_divergence` · only_zh={} only_en={'3': 1}
  - Chinese text: 35G.資料當事人可要求資料使用者停止將個人資料用於直接促銷(1)資料當事人可隨時要求資料使用者停止在直接促銷中使用該當事人的個人資料。(2)不論有關資料當事人 ——(a)是否已自有關資料使用者，收到第35C(2)條規定須就使用有關個人資料提供的資訊；或(b)有否在較早前，向該資料使用者或第三者給予對該項使用的同意， 第(1)款均適用。(3)資料使用者如收到資料當事人根據第(1)款作出的要求，須在不向該當事人收費的情況下，依從該項要求。
  - English text: 35G.Data subject may require data user to cease to use personal data in direct marketing(1)A data subject may, at any time, require a data user to cease to use the data subject’s personal data in direct marketing.(2)Subs
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.35G (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s37-numeric_token_divergence** — Cap. 486 s.37 · `numeric_token_divergence` · only_zh={'2': 1, '1': 1} only_en={}
  - Chinese text: 37.投訴(1)任何個人或代表個人的任何有關人士可就符合以下說明的作為或行為向專員作出投訴 ——(a)在該項投訴中指明的；及(b)是 ——(i)已經或正在(視屬何情況而定)由在該項投訴中指明的資料使用者作出或從事的；(ii)關乎該名個人的個人資料的，而該人是或(如在有關個案中該資料使用者倚賴在第8部下的豁免)可能是有關的資料當事人；及(iii)可能屬違反本條例(包括第28(4)條)下的規定的。(2)凡2名或2名以上的個人可就同一作為或行
  - English text: 37.Complaints(1)An individual, or a relevant person on behalf of an individual, may make a complaint to the Commissioner about an act or practice—(a)specified in the complaint; and(b)that—(i)has been done or engaged in, 
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.37 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s44-numeric_token_divergence** — Cap. 486 s.44 · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - Chinese text: 44.證據(1)在不抵觸第(2)款及第45條的條文下，專員可為調查的目的 ——(a)傳召他認為能夠提供任何關於該等目的的資訊的人到他席前；(b)在該項調查是由投訴引發的情況下，傳召有關的投訴人或(如投訴人是就某名個人而屬有關人士的有關人士)有關的個人或該兩人到其席前， 並可訊問該人及規定他向專員提交任何資訊，或向專員出示專員認為是與該等目的有關並由該人所管有或控制的文件或物品。(2)凡 ——(a)有任何調查已由投訴引發；(b)該項投訴的
  - English text: 44.Evidence(1)Subject to subsection (2) and section 45, the Commissioner may, for the purposes of any investigation, summon before him any person who—(a)in the opinion of the Commissioner, is able to give any information
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.44 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s49-numeric_token_divergence** — Cap. 486 s.49 · `numeric_token_divergence` · only_zh={'47': 1, '48': 1, '1': 1} only_en={}
  - Chinese text: 49.第47及48條不適用的情況凡 ——(a)專員已完成一項調查(不論是否由投訴引發的調查)；(b)調查的結果是︰屬調查對象的作為或行為因為第8部下的豁免，而不屬違反本條例下的規定；及(c)第47及48條如就該項調查而適用，便相當可能會損害受該項豁免所保障的利益， 則 ——(i)為47及48條不得就該項調查而適用；而(ii)專員須以他認為合適的方式及在他認為合適的時間 ——(A)將該項調查的結果及該項調查引致的、他認為合適的其他評論，告
  - English text: 49.Cases in which sections 47 and 48 shall not applyWhere—(a)the Commissioner has completed an investigation (and whether or not the investigation was initiated by a complaint);(b)the result of the investigation is that 
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.49 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s50A-numeric_token_divergence** — Cap. 486 s.50A · `numeric_token_divergence` · only_zh={} only_en={'1': 1, '2': 1}
  - Chinese text: 50A.關乎執行通知的罪行(1)資料使用者違反執行通知，即屬犯罪 ——(a)一經首次定罪 ——(i)可處第5級罰款及監禁2年；及(ii)如罪行在定罪後持續，可處每日罰款$1,000；及(b)一經再次定罪 ——(i)可處第6級罰款及監禁2年；及(ii)如罪行在定罪後持續，可處每日罰款$2,000。(2)在為第(1)款所訂罪行而提起的法律程序中，被控告的資料使用者如證明自己已作出一切應作出的努力，以遵從有關執行通知，即可以此作為免責辯護。(
  - English text: 50A.Offences relating to enforcement notices(1)A data user who contravenes an enforcement notice commits an offence and is liable—(a)on a first conviction—(i)to a fine at level 5 and to imprisonment for 2 years; and(ii)i
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.50A (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s56-numeric_token_divergence** — Cap. 486 s.56 · `numeric_token_divergence` · only_zh={'1': 1, '6': 1, '18': 1} only_en={}
  - Chinese text: 56.個人評介由資料使用者持有並包含符合以下說明的個人評介的個人資料 ——(a)由一名個人在其職業的正常過程以外作出的；及(b)與就現正出缺或可能會出缺的僱傭職位或其他職位的填補而言另一名個人的合適程度或其他條件有關的，獲豁免，而 ——(i)在任何情況下，不受第6保障資料原則及第18(1)(b)條的條文所管限，但如(a)段所提述的個人已以書面告知該資料使用者他不反對該評介被(b)段所提述的個人閱覽(或用相似意思的字句)，則屬例外；或(i
  - English text: 56.Personal referencesPersonal data held by a data user which consists of a personal reference— (a)given by an individual other than in the ordinary course of his occupation; and(b)relevant to another individual’s suitab
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.56 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s57-numeric_token_divergence** — Cap. 486 s.57 · `numeric_token_divergence` · only_zh={'3': 1, '1': 2} only_en={}
  - Chinese text: 57.關於香港的保安等(1)凡個人資料是為保障關於香港的保安、防衞或國際關係的目的而由政府或代政府持有，則如第6保障資料原則及第18(1)(b)條的條文適用於該資料，便相當可能會損害本款所述的任何事宜的話，該資料獲豁免而不受該等條文所管限。 (2)凡 ——(a)個人資料是為第(1)款所提述的目的而使用(不論該資料是否為該等目的而持有)；及(b)第3保障資料原則的條文就該等使用而適用便相當可能會損害該款所提述的任何事宜， 該資料獲豁免而不
  - English text: 57.Security, etc. in respect of Hong Kong(1)Personal data held by or on behalf of the Government for the purposes of safeguarding security, defence or international relations in respect of Hong Kong is exempt from the pr
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.57 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s58-numeric_token_divergence** — Cap. 486 s.58 · `numeric_token_divergence` · only_zh={'3': 1} only_en={}
  - Chinese text: 58.罪行等(1)為 ——(a)罪行的防止或偵測；(b)犯罪者的拘捕、檢控或拘留；(c)任何稅項的評定或收取；(d)任何人所作的不合法或嚴重不當的行為、或不誠實的行為或舞弊行為的防止、排除或糾正(包括懲處)；(e)防止或排除因 ——(i)任何人輕率的業務經營手法或活動；或(ii)任何人所作的不合法或嚴重不當的行為、或不誠實的行為或舞弊行為， 而引致的重大經濟損失；(f)確定有關的資料當事人的品格或活動是否相當可能對以下事情有重大不利影響
  - English text: 58.Crime, etc.(1)Personal data held for the purposes of—(a)the prevention or detection of crime;(b)the apprehension, prosecution or detention of offenders;(c)the assessment or collection of any tax or duty;(d)the prevent
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.58 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s66-numeric_token_divergence** — Cap. 486 s.66 · `numeric_token_divergence` · only_zh={} only_en={'3': 1, '1': 1}
  - Chinese text: 66.補償(1)除第(4)款另有規定外，任何個人如因符合以下說明的違反事項而蒙受損害，則該名個人有權就該損害向有關的資料使用者申索補償 ——(a)遭違反的是本條例下的規定；(b)違反規定者是資料使用者；及(c)該違反規定事項全部或部分關乎個人資料而該名個人是資料當事人。(2)為免生疑問，現聲明︰第(1)款所提述的損害可以是或可包括對感情的傷害。(3)在憑藉本條針對任何人提出的法律程序中，如證明以下事項，即為免責辯護 ——(a)該人已採取
  - English text: 66.Compensation(1)Subject to subsection (4), an individual who suffers damage by reason of a contravention—(a)of a requirement under this Ordinance;(b)by a data user; and(c)which relates, whether in whole or in part, to 
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.66 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s66B-numeric_token_divergence** — Cap. 486 s.66B · `numeric_token_divergence` · only_zh={'1': 1} only_en={'5': 1}
  - Chinese text: 66B.專員可就法律程序給予協助(1)根據第66條可提起法律程序以尋求補償的人可向專員提出申請，要求就該程序給予協助。(2)專員可考慮第(1)款所指的申請，如專員認為合適，可批准申請，在以下情況下，專員尤其可批准申請 ——(a)有關個案帶出一個原則性問題；或(b)在顧及有關個案的複雜性、申請人相對於答辯人或受牽涉的另一人的位置或任何其他事宜下，期望申請人在沒有協助下處理有關個案，是不合理的。(3)專員根據本條給予的協助可包括 ——(a)
  - English text: 66B.Commissioner may grant assistance in respect of proceedings(1)A person who may institute proceedings to seek compensation under section 66 may make an application to the Commissioner for assistance in respect of thos
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.66B (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s66L-numeric_token_divergence** — Cap. 486 s.66L · `numeric_token_divergence` · only_zh={'1': 1} only_en={'3': 1}
  - Chinese text: 66L.停止披露行動的涵義(1)就本分部而言，停止披露行動就標的訊息而言，指停止或限制藉該訊息而作出的標的披露的任何行動，包括移除該訊息。(2)就第(1)款而言，停止披露行動就屬電子訊息的標的訊息而言，包括作出以下作為的行動 ——(a)從該訊息發布所在的電子平台(相關平台)上，將該訊息移除；(b)停止或限制任何人 ——(i)透過相關平台，接達該訊息；(ii)接達相關平台上該訊息發布所在的部分；或(iii)接達整個相關平台；或(c)終止 
  - English text: 66L.Meaning of cessation action(1)For the purposes of this Division, a cessation action, in relation to a subject message, is any action to cease or restrict the subject disclosure made by means of the message, including
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.66L (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s66O-numeric_token_divergence** — Cap. 486 s.66O · `numeric_token_divergence` · only_zh={'1': 1} only_en={'3': 1}
  - Chinese text: 66O.關於停止披露通知的罪行(1)獲送達停止披露通知的人違反該通知，即屬犯罪 ——(a)首次定罪——可處第5級罰款及監禁2年；如屬持續罪行，則可就該罪行持續期間的每一日，另處罰款$1,000；及(b)其後每次定罪——可處第6級罰款及監禁2年；如屬持續罪行，則可就該罪行持續期間的每一日，另處罰款$2,000。(2)就某停止披露通知而被控犯第(1)款所訂罪行的人，如確立 ——(a)該人對違反該停止披露通知有合理辯解；或(b)(在不局限(a
  - English text: 66O.Offence relating to cessation notice(1)If a person on whom a cessation notice is served contravenes the notice, the person commits an offence and is liable—(a)on a first conviction—to a fine at level 5 and to impriso
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.66O (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s67-numeric_token_divergence** — Cap. 486 s.67 · `numeric_token_divergence` · only_zh={'1': 2, '2': 1} only_en={}
  - Chinese text: 67.專員指明格式的權力(1)在符合第(2)款的規定下，專員可就本條例規定須符合指明格式的任何文件，及就為本條例的施行而須有的其他文件，訂明他認為合適的格式。(2)第(1)款賦予專員的權力，須受本條例下任何指明格式或其他格式的內容須予遵從的任何明文規定所規限，但專員如認為他就有關格式行使該權力並不違反該明文規定，則該規定不得限制他就有關格式行使該權力。(3)專員可行使第(1)款賦予他的權力，以 ——(a)在第(1)款所提述的任何文件的指
  - English text: 67.Power of Commissioner to specify forms(1)Subject to subsection (2), the Commissioner may specify the form of any document required under this Ordinance to be in the specified form and the form of such other documents 
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.67 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)
- **HK-D4-486-s74-numeric_token_divergence** — Cap. 486 s.74 · `numeric_token_divergence` · only_zh={} only_en={'5': 1}
  - Chinese text: 74.使用附表6所列格式須符合附表6所列的格式的手令，可採用作出有關情況所需的變通或更改並具有相類效果的格式。
  - English text: 74.Use of forms in Schedule 6A warrant required to be in a form set out in Schedule 6 may be in a form to the like effect with such modifications or variations as the circumstances may require.
  - **法源 · Sources**: Personal Data (Privacy) Ordinance (Cap. 486), s.74 (version 2022-10-01) — [Chinese official text](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap486!en) · XML SHA-256 `42aaccf483c2` (zh) / `57189e97b8cb` (en)

## 4. Auto-dismissed items (triage log, with reasons)

The items below were auto-dismissed by deterministic rules; the full log is kept in `data/findings/triage_log.json`.

| Reason | Count |
|---|---|
| numeric difference limited to token “1” (Chinese numeral one vs English article/same; translation style) | 230 |
| XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a <ref> tag | 83 |
| official XML subsection @name attribute disagrees with the displayed <num> label; the extractor uses the displayed label | 11 |
| historical reference in savings/repeal context | 2 |

### numeric difference limited to token “1” (Chinese numeral one vs English article/same; translation style) (230)

- HK-D4 Cap. 279 s.10 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.101 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.15 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279 s.18 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.20A — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279 s.22 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.31 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.34 — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 279 s.40AB — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.40AG — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 279 s.40AJ — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279 s.40AL — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.40AM — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.40AR — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 279 s.40AS — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.40AY — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.40AZ — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.40BB — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.40BD — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.40BF — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.40BH — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.40BK — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.40BN — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279 s.40BQ — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279 s.40BX — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279 s.40CB — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.45 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.50 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.53 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279 s.58B — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279 s.59 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279 s.60 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.62 — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 279 s.66 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.72A — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.8 — {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 279 s.81 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.81A — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s.82 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.86A — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s.89 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279A s.15 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279A s.2 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279A s.22A — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s.28 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s.29 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279A s.32 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s.38 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279A s.46A — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279A s.54 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s.55 — {"only_zh": {}, "only_en": {"1": 5}}
- HK-D4 Cap. 279A s.56 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s.57 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s.62 — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 279A s.75 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s.88 — {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 279A s.89A — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s.99A — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279C s.11 — {"only_zh": {"1": 7}, "only_en": {}}
- HK-D4 Cap. 279C s.12 — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 279C s.15 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279C s.16 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279C s.18 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279C s.2 — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 279C s.4 — {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 279C s.5 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279C s.7 — {"only_zh": {}, "only_en": {"1": 5}}
- HK-D4 Cap. 279C s.7A — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279C s.7B — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 279C s.8 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279D s.11 — {"only_zh": {"1": 8}, "only_en": {}}
- HK-D4 Cap. 279D s.12 — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 279D s.15 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279D s.16 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279D s.17 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279D s.2 — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 279D s.3 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279D s.7 — {"only_zh": {}, "only_en": {"1": 4}}
- HK-D4 Cap. 1 s.10E — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s.11 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.15 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s.16 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s.17 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 1 s.2 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s.20 — {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 1 s.23 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.24 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.25 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.28 — {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 1 s.29A — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s.31 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s.37 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s.42 — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 1 s.43 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.44 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.46 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.50 — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 1 s.56 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.57 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s.59 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.67 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 1 s.69 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 1 s.71 — {"only_zh": {"1": 9}, "only_en": {}}
- HK-D4 Cap. 1 s.72 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s.80A — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s.82 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s.84 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s.85 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.101 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.101E — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.101G — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.101I — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.101J — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.106A — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.108 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.109AB — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.109AC — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.109B — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.109C — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.109E — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 221 s.10A — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s.11 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.110 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s.111 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.112 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.113 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.113A — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.113B — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.113C — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.114 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.116 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.12 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.14 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.14B — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.16 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.2 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.22 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.23 — {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 221 s.24A — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s.28 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.32 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.34 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.35 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.37 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.38 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.41 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.46 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.49 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.5 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.51 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s.53 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.54 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.63 — {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 221 s.64 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.65C — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.65DA — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.65F — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.65G — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.67C — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.68 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.73 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.75 — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.76 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.79 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s.79B — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s.79C — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s.79F — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.81AAC — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.81AAD — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.81AAI — {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 221 s.81D — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.82 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.83D — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 221 s.83E — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 221 s.83F — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.83J — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.83K — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.83M — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.83N — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 221 s.83S — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.83V — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s.83W — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.83Y — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s.84 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.84A — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s.84B — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.85 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s.86 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.89 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.9 — {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 221 s.91 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.95 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.9C — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 221 s.9G — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s.9K — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s.9N — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.9O — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s.9P — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s.9Q — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.12 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 486 s.18 — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 486 s.28 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 486 s.35 — {"only_zh": {}, "only_en": {"1": 4}}
- HK-D4 Cap. 486 s.35C — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 486 s.35F — {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 486 s.35I — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.35J — {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 486 s.35K — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.35M — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.36 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 486 s.38 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.39 — {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 486 s.45 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.46 — {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 486 s.47 — {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 486 s.48 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 486 s.5 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 486 s.50 — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 486 s.54 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.63B — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 486 s.63C — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.64 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.65 — {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 486 s.66A — {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 486 s.66D — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.66P — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.66Q — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 486 s.66R — {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 486 s.68 — {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 486 s.7 — {"only_zh": {"1": 1}, "only_en": {}}

### XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a <ref> tag (83)

- HK-D5 Cap. 279 s.100 — {"only_zh": [], "only_en": ["s23", "s26"]}
- HK-D5 Cap. 279 s.22 — {"only_zh": [], "only_en": ["s14"]}
- HK-D5 Cap. 279 s.31 — {"only_zh": [], "only_en": ["s30"]}
- HK-D5 Cap. 279 s.40 — {"only_zh": ["s38"], "only_en": []}
- HK-D5 Cap. 279 s.40AR — {"only_zh": [], "only_en": ["s22", "s31"]}
- HK-D5 Cap. 279 s.40AV — {"only_zh": [], "only_en": ["s40AQ"]}
- HK-D5 Cap. 279 s.40BO — {"only_zh": ["s40BN"], "only_en": []}
- HK-D5 Cap. 279 s.40BY — {"only_zh": ["s40BX"], "only_en": []}
- HK-D5 Cap. 279 s.51 — {"only_zh": [], "only_en": ["s46"]}
- HK-D5 Cap. 279 s.52 — {"only_zh": [], "only_en": ["s47", "s51"]}
- HK-D5 Cap. 279 s.58AA — {"only_zh": [], "only_en": ["s40AL", "s55"]}
- HK-D5 Cap. 279 s.60 — {"only_zh": [], "only_en": ["s9"]}
- HK-D5 Cap. 279 s.72A — {"only_zh": [], "only_en": ["s30", "s31"]}
- HK-D5 Cap. 279 s.81B — {"only_zh": [], "only_en": ["s81", "s81A"]}
- HK-D5 Cap. 279 s.87 — {"only_zh": [], "only_en": ["s18", "s72"]}
- HK-D5 Cap. 279A s.101 — {"only_zh": ["s61", "s92"], "only_en": []}
- HK-D5 Cap. 279A s.102 — {"only_zh": ["s87"], "only_en": []}
- HK-D5 Cap. 279A s.22B — {"only_zh": ["s21", "s22A"], "only_en": []}
- HK-D5 Cap. 279A s.32 — {"only_zh": ["s31"], "only_en": []}
- HK-D5 Cap. 279A s.33 — {"only_zh": ["s32"], "only_en": []}
- HK-D5 Cap. 279A s.60A — {"only_zh": ["s65"], "only_en": []}
- HK-D5 Cap. 279A s.61 — {"only_zh": ["s60A", "s67", "s99A"], "only_en": []}
- HK-D5 Cap. 279A s.67 — {"only_zh": ["s60A"], "only_en": []}
- HK-D5 Cap. 279A s.80 — {"only_zh": ["s79"], "only_en": []}
- HK-D5 Cap. 279A s.83 — {"only_zh": ["s79", "s81"], "only_en": []}
- HK-D5 Cap. 279A s.97 — {"only_zh": ["s96"], "only_en": []}
- HK-D5 Cap. 279C s.11 — {"only_zh": ["s12", "s13"], "only_en": []}
- HK-D5 Cap. 279C s.12 — {"only_zh": ["s11"], "only_en": []}
- HK-D5 Cap. 279C s.13 — {"only_zh": ["s14", "s18", "s7B", "s8"], "only_en": []}
- HK-D5 Cap. 279C s.13A — {"only_zh": ["s12", "s13"], "only_en": []}
- HK-D5 Cap. 279C s.13B — {"only_zh": ["s14", "s7"], "only_en": []}
- HK-D5 Cap. 279C s.14 — {"only_zh": ["s12", "s13", "s13A"], "only_en": []}
- HK-D5 Cap. 279C s.16 — {"only_zh": ["s15"], "only_en": []}
- HK-D5 Cap. 279C s.18 — {"only_zh": ["s13", "s14"], "only_en": []}
- HK-D5 Cap. 279C s.2 — {"only_zh": ["s5", "s6", "s8"], "only_en": []}
- HK-D5 Cap. 279C s.6 — {"only_zh": ["s4"], "only_en": []}
- HK-D5 Cap. 279C s.7 — {"only_zh": ["s7A", "s8"], "only_en": []}
- HK-D5 Cap. 279C s.7A — {"only_zh": ["s13", "s14"], "only_en": []}
- HK-D5 Cap. 279C s.7B — {"only_zh": ["s13", "s14", "s7A"], "only_en": []}
- HK-D5 Cap. 279C s.8 — {"only_zh": ["s9", "s9A"], "only_en": []}
- HK-D5 Cap. 279C s.9 — {"only_zh": ["s13", "s14", "s8"], "only_en": []}
- HK-D5 Cap. 279D s.11 — {"only_zh": ["s12", "s13"], "only_en": []}
- HK-D5 Cap. 279D s.12 — {"only_zh": ["s11"], "only_en": []}
- HK-D5 Cap. 279D s.13 — {"only_zh": ["s14", "s15", "s8"], "only_en": []}
- HK-D5 Cap. 279D s.13A — {"only_zh": ["s12", "s13"], "only_en": []}
- HK-D5 Cap. 279D s.13B — {"only_zh": ["s14", "s7"], "only_en": []}
- HK-D5 Cap. 279D s.14 — {"only_zh": ["s12", "s13", "s13A"], "only_en": []}
- HK-D5 Cap. 279D s.15 — {"only_zh": ["s13", "s14"], "only_en": []}
- HK-D5 Cap. 279D s.17 — {"only_zh": ["s16"], "only_en": []}
- HK-D5 Cap. 279D s.2 — {"only_zh": ["s3", "s5", "s8", "s9"], "only_en": []}
- HK-D5 Cap. 279D s.3 — {"only_zh": ["s8", "s9", "s9A"], "only_en": []}
- HK-D5 Cap. 279D s.7 — {"only_zh": ["s7A", "s8"], "only_en": []}
- HK-D5 Cap. 279D s.7A — {"only_zh": ["s13", "s14"], "only_en": []}
- HK-D5 Cap. 279D s.8 — {"only_zh": ["s9", "s9A"], "only_en": []}
- HK-D5 Cap. 279D s.9 — {"only_zh": ["s13", "s14", "s8"], "only_en": []}
- HK-D5 Cap. 1 s.66 — {"only_zh": [], "only_en": ["s2A", "s66"]}
- HK-D5 Cap. 221 s.109G — {"only_zh": [], "only_en": ["s109C"]}
- HK-D5 Cap. 221 s.16 — {"only_zh": [], "only_en": ["s14"]}
- HK-D5 Cap. 221 s.65H — {"only_zh": [], "only_en": ["s10A", "s14"]}
- HK-D5 Cap. 221 s.67G — {"only_zh": [], "only_en": ["s67B"]}
- HK-D5 Cap. 221 s.79F — {"only_zh": [], "only_en": ["s24A"]}
- HK-D5 Cap. 221 s.81AAI — {"only_zh": [], "only_en": ["s81AAD"]}
- HK-D5 Cap. 221 s.81E — {"only_zh": ["s16", "s79G"], "only_en": []}
- HK-D5 Cap. 221 s.83 — {"only_zh": ["s82"], "only_en": []}
- HK-D5 Cap. 221 s.83O — {"only_zh": [], "only_en": ["s83", "s83K"]}
- HK-D5 Cap. 221 s.83W — {"only_zh": [], "only_en": ["s83A", "s83B"]}
- HK-D5 Cap. 486 s.11A — {"only_zh": ["s5"], "only_en": []}
- HK-D5 Cap. 486 s.28 — {"only_zh": [], "only_en": ["s19"]}
- HK-D5 Cap. 486 s.35H — {"only_zh": [], "only_en": ["s35C", "s35E"]}
- HK-D5 Cap. 486 s.35M — {"only_zh": [], "only_en": ["s35J", "s35K"]}
- HK-D5 Cap. 486 s.38 — {"only_zh": ["s39"], "only_en": []}
- HK-D5 Cap. 486 s.39 — {"only_zh": [], "only_en": ["s64"]}
- HK-D5 Cap. 486 s.52 — {"only_zh": [], "only_en": ["s36", "s38"]}
- HK-D5 Cap. 486 s.60A — {"only_zh": ["s18"], "only_en": []}
- HK-D5 Cap. 486 s.64A — {"only_zh": [], "only_en": ["s14", "s14A"]}
- HK-D5 Cap. 486 s.64C — {"only_zh": [], "only_en": ["s64"]}
- HK-D5 Cap. 486 s.66C — {"only_zh": [], "only_en": ["s64"]}
- HK-D5 Cap. 486 s.66G — {"only_zh": [], "only_en": ["s64"]}
- HK-D5 Cap. 486 s.66H — {"only_zh": [], "only_en": ["s64"]}
- HK-D5 Cap. 486 s.66J — {"only_zh": [], "only_en": ["s66M"]}
- HK-D5 Cap. 486 s.66Q — {"only_zh": [], "only_en": ["s64"]}
- HK-D5 Cap. 486 s.66R — {"only_zh": [], "only_en": ["s46"]}
- HK-D5 Cap. 486 s.70 — {"only_zh": [], "only_en": ["s27"]}

### official XML subsection @name attribute disagrees with the displayed <num> label; the extractor uses the displayed label (11)

- HK-D4 Cap. 279A s.101 — {"lang": "zh-Hant", "attr_name": "5B", "display_label": "5A"}
- HK-D4 Cap. 279C s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "8"}
- HK-D4 Cap. 279C s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "9"}
- HK-D4 Cap. 279C s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "10"}
- HK-D4 Cap. 279C s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "11"}
- HK-D4 Cap. 279C s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "12"}
- HK-D4 Cap. 279D s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "8"}
- HK-D4 Cap. 279D s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "9"}
- HK-D4 Cap. 279D s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "10"}
- HK-D4 Cap. 279D s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "11"}
- HK-D4 Cap. 279D s.13 — {"lang": "zh-Hant", "attr_name": "1", "display_label": "12"}

### historical reference in savings/repeal context (2)

- HK-D2 Cap. 279 s.100 — {"target": "23", "lang": "en", "ref_text": "sections 23 to 26 of this Ordinance by the Education (Amendment) Ordinance 1993 ("}
- HK-D2 Cap. 279 s.100 — {"target": "26", "lang": "en", "ref_text": "sections 23 to 26 of this Ordinance by the Education (Amendment) Ordinance 1993 ("}

## 5. Manual sample review (agent_triage.json)

Precision sample: detector HK-D4 numeric_token_divergence (population 36) sampled 12; confirmed 4, dismissed 8 (of which 2 disappeared after the normaliser fix) — estimated precision about 0.33 (small n, indicative only).

deterministic hand review sample of 12 after normaliser v1.1; small n, indicative only. Reviewed items: 2 became resolved by the L.N. normaliser fix, 6 are translation/numeral style, 4 are genuine text differences (cross-reference counts / repeated numbers), all low legal significance.

Reviewer: lean4hk-law (agent review; model deepseek-flash) — automated candidate triage, NOT legal advice; publishes need human lawyer review · Reviewed: 2026-12-16

- **HK-D4-279A-s101-subsection_structure_divergence** → `dismissed` — resolved by extractor fix: official XML attribute defect, not a bilingual text divergence: in the zh-Hant XML the subsection displayed as <num>(5A)</num> carries name="5B"/value="5B"; displayed text of both languages is symmetric (5A, 5B). Extractor now uses the displayed <num> label and records subsection_attr_mismatches; candidate no longer reproduces.
  - Note: no longer present in the current candidate list (see reason above).
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap279A!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279A!en)
- **HK-D4-279-s14-paragraph_count_divergence** → `dismissed` — XML markup difference only: en wraps the repealed range as a separate <paragraph name="e...f"> element (15 paragraph elements); zh leaves '(e)-(f)' as unlabelled inline text (14 paragraph elements). Lettered grounds (a)-(p) and content match in both languages.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en)
- **HK-D4-221-s9B-paragraph_count_divergence** → `dismissed` — XML markup difference only: zh wraps the (A)/(B)/(C) exclusions in <paragraph> elements (8 paragraph elements); en places the same (A)/(B)/(C) text inline inside paragraph (b) (5 paragraph elements). Wording and numbering match.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en)
- **HK-D4-1-s2A-numeric_token_divergence** → `dismissed` — resolved by normaliser fix: en '(L.N. 386 of 1997)' is now canonicalised to INSTR:1997/386, matching zh 《1997年全國性法律公布(第2號)》; official texts align — format difference only.
  - Note: no longer present in the current candidate list (see reason above).
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap1!en)
- **HK-D4-1-s3-numeric_token_divergence** → `confirmed candidate (still needs lawyer review)` — zh includes 1997年第379號 (L.N. 379) for the Promulgation of National Laws; en omits the L.N. number. Genuine numeric cross-reference difference; low legal significance.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap1!en)
- **HK-D4-1-s52-numeric_token_divergence** → `dismissed` — zh repeats the number in '不少於3人組成的團體，或不少於3人的一組人' where en states 'not less than 3' once. Translation style (duplicated numeric phrase); dismissed.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap1!en)
- **HK-D4-279-s61-numeric_token_divergence** → `dismissed` — zh '一式2份的上訴通知書' has no numeric counterpart in en ('notice of appeal ... in the specified form'): translation style, no threshold difference.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en)
- **HK-D4-221-s65H-numeric_token_divergence** → `confirmed candidate (still needs lawyer review)` — zh repeats the cross-reference 65F ('第65F條(第65F條的第...款除外)') where en says '65F (other than in subsection ...)' once, and zh uses digit-one twice extra. Genuine wording/reference-count difference; low significance.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en)
- **HK-D4-221-s80-numeric_token_divergence** → `dismissed` — resolved by normaliser fix: the L.N. citation is canonicalised consistently in both languages after editorial-note stripping was narrowed; no substantive numeric difference remains.
  - Note: no longer present in the current candidate list (see reason above).
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en)
- **HK-D4-221-s83Q-numeric_token_divergence** → `confirmed candidate (still needs lawyer review)` — zh states the 28-day period four times, en twice — genuine drafting/translation difference in repeated numeric wording.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en)
- **HK-D4-221-s83T-numeric_token_divergence** → `confirmed candidate (still needs lawyer review)` — zh repeats '根據第83S條' twice while en mentions section 83S once; en also has 'section 9(5)' where zh omits the (5). Genuine numeric/reference difference; low significance.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en)
- **HK-D4-279-s57A-numeric_token_divergence** → `dismissed` — differences are zh digit-one ('1個校長遴選委員會', '1個適合的人' vs en 'a principal selection committee', 'a suitable person') and zh '該4款' vs en 'those subsections'. Translation style.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en)
- **HK-D4-279-s87-numeric_token_divergence** → `dismissed` — difference is zh digit-one ('1間未經註冊學校') and a duplicated 2 in zh penalty wording; en uses articles. Translation style.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279!en)
- **HK-D4-221-s109AA-numeric_token_divergence** → `dismissed` — zh digit-one for articles ('1段...監管期') plus zh repetition of '3個月或多於3個月' already collapsed by normaliser; remaining excess is numeral style, not a threshold change.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap221!en)
- **HK-D4-279C-s9-numeric_token_divergence** → `dismissed` — zh repeats the year in the second mention of 《1982年補助學校公積金(修訂)規則》 while en uses 'the Amendment Rules 1982' once; translation style.
  - Reviewed: 2026-12-16
  - 法源 · Sources: [Chinese official text](https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK) · [English official text](https://www.elegislation.gov.hk/hk/cap279C!en)

## 6. 法源 · Sources

**Authoritative version.** Under the Legislation Publication Ordinance (Cap. 614), s.5, the **Verified Copy PDF**
on e-Legislation is authoritative; the HKeL open data XML used here is for information and machine comparison only.
Every external citation or finding must carry the official e-Legislation link.

### 6.1 Official dataset and download endpoints

| Purpose | URL | Updated |
|---|---|---|
| Legislation list (Traditional Chinese) | https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_zh-Hant.json | 2026-12-14T21:18:20 |
| Legislation list (English) | https://resource.data.one.gov.hk/doj/data/hkel_list_c_all_en.json | 2026-12-14T21:18:15 |
| XML ZIP `hkel_c_leg_cap_1_cap_300_en.zip` | https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_en.zip | 2026-12-14T21:00:04 |
| XML ZIP `hkel_c_leg_cap_1_cap_300_zh-Hant.zip` | https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_1_cap_300_zh-Hant.zip | 2026-12-14T21:00:04 |
| XML ZIP `hkel_c_leg_cap_301_cap_600_en.zip` | https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_301_cap_600_en.zip | 2026-12-14T21:00:04 |
| XML ZIP `hkel_c_leg_cap_301_cap_600_zh-Hant.zip` | https://resource.data.one.gov.hk/doj/data/hkel_c_leg_cap_301_cap_600_zh-Hant.zip | 2026-12-14T21:00:04 |

- Dataset: data.gov.hk “Hong Kong e-Legislation — Hong Kong Legislation (Current Version)” (Department of Justice).
- Download policy: only `resource.data.one.gov.hk` and `elegislation.gov.hk` / `www.elegislation.gov.hk` are contacted.
- ZIP verification: the `zips` block in `data/sources.json` records official vs actual `sha256`, byte size and the `verified` flag.

### 6.2 Legislation versions and official links used in this report

| Cap | Ordinance | Version date | Status | Chinese official text | English official text |
|---|---|---|---|---|---|
| 279 | Education Ordinance | 2026-08-01 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279!en) |
| 279A | Education Regulations | 2026-08-01 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279A!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279A!en) |
| 279B | Education (Exemption) Order | 2018-04-26 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279B!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279B!en) |
| 279C | Grant Schools Provident Fund Rules | 2025-05-01 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279C!en) |
| 279D | Subsidized Schools Provident Fund Rules | 2025-05-01 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279D!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279D!en) |
| 279E | Education (Overseas Tertiary Institutions) (Exemption) Order (Repealed) | 1997-12-01 | NoLongerInEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279E!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279E!en) |
| 279F | Education (Exemption) (Private Schools Offering Non-Formal Curriculum) Order | 2026-08-01 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap279F!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap279F!en) |
| 1 | Interpretation and General Clauses Ordinance | 2026-07-31 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap1!en) |
| 221 | Criminal Procedure Ordinance | 2026-05-14 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap221!en) |
| 486 | Personal Data (Privacy) Ordinance | 2022-10-01 | InEffect | [zh-Hant-HK](https://www.elegislation.gov.hk/hk/cap486!zh-Hant-HK) | [en](https://www.elegislation.gov.hk/hk/cap486!en) |

### 6.3 XML provenance (SHA-256)

| Cap | Language | File | Bytes | SHA-256 |
|---|---|---|---|---|
| 279 | zh-Hant | `corpus/raw/xml/zh-Hant/cap_279_20260801000000_zh-Hant_c.xml` | 423223 | `6a20a8defcf2d133fe09a0f3a95c5c90de6d60649c441f85ce13a052e3e73e4e` |
| 279 | en | `corpus/raw/xml/en/cap_279_20260801000000_en_c.xml` | 496737 | `37ff4f3b6ec94e79d966fe14cfe9d7e382c83905405d8a4a5b351f68e71ec8bf` |
| 279A | zh-Hant | `corpus/raw/xml/zh-Hant/cap_279A_20260801000000_zh-Hant_c.xml` | 150082 | `02bd696709d5d899e3537bae60e5e39e7237768e7d8f290b07b42d7f69926d01` |
| 279A | en | `corpus/raw/xml/en/cap_279A_20260801000000_en_c.xml` | 174012 | `9b922c304937c12daefeb3f62837ec123f8defcff1c9997ae9b97f0dd7a52928` |
| 279B | zh-Hant | `corpus/raw/xml/zh-Hant/cap_279B_20180426000000_zh-Hant_c.xml` | 6835 | `2fcf0b55dcb144556382684c6c61330755cb349055b706cfc315bbbda0eded10` |
| 279B | en | `corpus/raw/xml/en/cap_279B_20180426000000_en_c.xml` | 6898 | `870bb8c2d0175635a2ddc68b94dd9be0267b3a9a21a6723a9b7fe2c6a8d325cf` |
| 279C | zh-Hant | `corpus/raw/xml/zh-Hant/cap_279C_20250501000000_zh-Hant_c.xml` | 88217 | `43c22441eee88548f0696c5b2403c0f9d0f0cafe1bbdb6415214e009da9ec9e4` |
| 279C | en | `corpus/raw/xml/en/cap_279C_20250501000000_en_c.xml` | 107225 | `ad741146b3aa7d64eae6ca8122eaba0144278f02f2b31c89b3276f4bdbbd74ab` |
| 279D | zh-Hant | `corpus/raw/xml/zh-Hant/cap_279D_20250501000000_zh-Hant_c.xml` | 95178 | `d39318dfbaf7c9640c9a97c5eb045f9ef228048cbe911c778f81333bb9cd965c` |
| 279D | en | `corpus/raw/xml/en/cap_279D_20250501000000_en_c.xml` | 119827 | `8fe08c4b6eacca51431c5b933e29e0e2550f31ceb3ec32b7331e49fc9062990a` |
| 279E | zh-Hant | `corpus/raw/xml/zh-Hant/cap_279E_19971201000000_zh-Hant_c.xml` | 2774 | `00ff47ff9f1d35474a5cc574df9c2fb2f895f07be3794000caca16df10c530e5` |
| 279E | en | `corpus/raw/xml/en/cap_279E_19971201000000_en_c.xml` | 2469 | `70a8c4a32277b5c9d96f1509132d7a3c460ba334925a7ca812bb24d5c6f183d9` |
| 279F | zh-Hant | `corpus/raw/xml/zh-Hant/cap_279F_20260801000000_zh-Hant_c.xml` | 39529 | `c58d6d8344a24a43b5230ec1591e3a0bd62e26f18467113e2c97b4f495ccde08` |
| 279F | en | `corpus/raw/xml/en/cap_279F_20260801000000_en_c.xml` | 45457 | `27fa93a54e743dca5c35a24cbba5bef985a6369582c0636366f8d002c1595cc0` |
| 1 | zh-Hant | `corpus/raw/xml/zh-Hant/cap_1_20260731000000_zh-Hant_c.xml` | 237312 | `ae411d7571f9f3865a1b6651d12d0a3e5e8b6491fdc89503d4ac6455ead74e2b` |
| 1 | en | `corpus/raw/xml/en/cap_1_20260731000000_en_c.xml` | 281572 | `86616e6ddf268c716fb5a26467a5cb1cb35821a6fb1f3b14b7ede31dd4c589da` |
| 221 | zh-Hant | `corpus/raw/xml/zh-Hant/cap_221_20260514000000_zh-Hant_c.xml` | 601840 | `72cb6fc4f15c0994afd44772a9e4133e8033642448242a3b13fc00769ec99c4a` |
| 221 | en | `corpus/raw/xml/en/cap_221_20260514000000_en_c.xml` | 671884 | `34570367b37df2da1cab8ee3ed88e5cdf76a12bca40aa97eabdebada958e04b4` |
| 486 | zh-Hant | `corpus/raw/xml/zh-Hant/cap_486_20221001000000_zh-Hant_c.xml` | 455455 | `42aaccf483c282fd23c8b91081cff763ad1e9936d4c402a4d7a12235efa5f68d` |
| 486 | en | `corpus/raw/xml/en/cap_486_20221001000000_en_c.xml` | 504212 | `57189e97b8cbcc32855d9b524a5bf825c670858c9017da281cd84648fd86825f` |

### 6.4 Citation format

- Ordinance: Education Ordinance (Cap. 279), s.40AL(3).
- Subsidiary legislation: Education Regulations (Cap. 279A), s.88(c).
- Always cite `https://www.elegislation.gov.hk/hk/cap<CAP>!en` (Chinese: `...!zh-Hant-HK`).

### 6.5 Limitations

- Not covered by this report: facts, discretion, case law, authoritative legal interpretation, day-of-service
  and period computation (e.g. Interpretation and General Clauses Ordinance, s.71) — these are L5 and explicitly outside the kernel.
- `version_date` is the commencement/version date of the text, not necessarily the version applicable to a particular event;
  historical application is a human-review matter.
- `data/snapshot_manifest.json` is the reviewed source of expected values; `report/FINDINGS.md` is the language index,
  and this page plus `report/FINDINGS.zh-Hant.md` are the report pages.

## 7. Reproduction

```bash
python scripts/pipeline.py   # verify_corpus -> extract -> citation_audit -> gen_lean -> gen_audit -> lake build -> audit.py -> report
```

