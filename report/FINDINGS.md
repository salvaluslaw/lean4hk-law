# Lean4HK_Law — Findings（覆核候選）

Generated: 2026-12-16T21:36:45+08:00 · detector v0.2.0

> **Epistemic status.** 以下全部係 **覆核候選（review candidates），唔係裁決，亦唔係法律意見**。
> Detector 只係從 pinned 官方文本（HKeL open data XML）機械式抽取差異；每條候選必須由 agent 讀上下文、
> 對照官方 e-Legislation verified copy，公開前更要經人手律師覆核。

## 一、範圍（phase-1：香港教學法律）

> **覆蓋範圍分清楚**：Lean 內完整 section detail、內部引用圖同 kernel 引用檢查只涵蓋 **Cap. 279 同 279A**；
> 其餘 phase-1 Cap 只有條文數量／狀態檢查。以下「候選數」係 detector 輸出，唔係法例問題數量。

| Cap | 版本日期 | 條文數 (中/英) | 候選數 | Lean 覆蓋 |
|---|---|---|---|---|
| 279 | 2026-08-01 | 165 / 165 | 11 | section detail + refs + checks |
| 279A | 2026-08-01 | 115 / 115 | 0 | section detail + refs + checks |
| 279B | 2018-04-26 | 2 / 2 | 0 | section count + status only |
| 279C | 2025-05-01 | 23 / 23 | 3 | section count + status only |
| 279D | 2025-05-01 | 22 / 22 | 4 | section count + status only |
| 279E | 1997-12-01 | 3 / 3 | 0 | section count + status only |
| 279F | 2026-08-01 | 7 / 7 | 0 | section count + status only |
| 1 | 2026-07-31 | 121 / 121 | 4 | section count + status only |
| 221 | 2026-05-14 | 266 / 266 | 16 | section count + status only |

## 二、候選統計

| 類別 | 數量 |
|---|---|
| HK-D4 中英文本差異 — 結構／數字 (bilingual structural / numeric divergence) | 38 |
| 已自動剔除（triage log，附原因） | 279 |

自動剔除原因分類：numeric difference limited to token '1' (zh numeral-one vs E × 199；XML <ref> markup asymmetry: every differing section number a × 67；official XML subsection @name attribute disagrees with displ × 11；historical reference in savings/repeal context × 2

> 每個候選嘅 `id` 係穩定 slug（class-cap-section-subtype），重跑 pipeline 唔會重新編號。
> `data/findings/agent_triage.json` 記錄人手抽樣覆核（reviewer／理由／官方 evidence URL／決定）。

## 三、候選明細

### HK-D4 中英文本差異 — 結構／數字 (bilingual structural / numeric divergence)

- **HK-D4-279-s14-paragraph_count_divergence** Cap. 279 s14 · `paragraph_count_divergence` · {"zh_paragraph_count": 14, "en_paragraph_count": 15}
  - 中：14.拒絕為學校註冊的理由(1)如常任秘書長覺得有以下情況，可拒絕為有關學校註冊 —— (a)(b)建議的校舍由於任何理由不適合或相當可能不適合作學校用途；(c)就該學校而言，有人正在違反或將違反本條例任何條文；(d)在考慮維持及用以營辦該學校的成本及將提供的教育水平後，所建議的費用總額過高；(e)-(f) (g)該學校會使用的器材將不容許該學校在授教的學科
  - EN: 14.Grounds for refusal to register school(1)The Permanent Secretary may refuse to register a school if it appears to him— (a)(b)that the proposed school premises are or are likely 
- **HK-D4-279-s3-numeric_token_divergence** Cap. 279 s3 · `numeric_token_divergence` · only_zh={'2': 6} only_en={}
  - 中：3.釋義(1)在本條例中，除文意另有所指外 —— 上訴委員會 (Appeal Board)指根據第62(1)(aa)條委任的上訴委員會； 上訴委員團 (Appeal Boards Panel)指根據第59(1)(a)條委任的上訴委員團； 小學 (primary school)指提供小學教育的學校； 小學教育 (primary education)指通常於兒童
  - EN: 3.Interpretation(1)In this Ordinance, unless the context otherwise requires— aided school (資助學校) means any school that receives subsidies from the Government in accordance with the
- **HK-D4-279-s40BT-numeric_token_divergence** Cap. 279 s40BT · `numeric_token_divergence` · only_zh={} only_en={'5': 1}
  - 中：40BT.就籌辦中的直資學校設立法團校董會如任何直資學校的預計開課日期是在2005年1月1日當日或之後，其辦學團體可將它就該校設立法團校董會的意向，以書面通知常任秘書長。
  - EN: 40BT.Establishment of incorporated management committee in respect of planned DSS schoolThe sponsoring body of a DSS school the scheduled opening date of which falls on or after 1 
- **HK-D4-279-s57A-numeric_token_divergence** Cap. 279 s57A · `numeric_token_divergence` · only_zh={'1': 2, '4': 1} only_en={}
  - 中：57A.設有法團校董會學校校長的遴選(1)本條適用於設有法團校董會學校。(2)在根據第57條推薦任何人之前，法團校董會須委出一個校長遴選委員會。(3)校長遴選委員會須 ——(a)向法團校董會負責；及(b)由以下人士組成 ——(i)有關學校的辦學團體的代表；(ii)作為法團校董會的代表的該校校董；及(iii)(如適用的話)法團校董會的章程所規定的其他人。(4)
  - EN: 57A.Selection of principal of IMC school(1)This section applies to an IMC school.(2)Before recommending any person under section 57, the incorporated management committee shall app
- **HK-D4-279-s58C-numeric_token_divergence** Cap. 279 s58C · `numeric_token_divergence` · only_zh={'9': 1, '8': 1, '31': 1} only_en={}
  - 中：58C.學年的涵義就第58A及58B條而言，學年 (school year)指每段自本條生效一周年後的每年9月1日起至下一年8月31日止的期間。
  - EN: 58C.Meaning of school yearFor the purposes of sections 58A and 58B, school year (學年) means any period after the first anniversary of the commencement of this section that begins on
- **HK-D4-279-s61-numeric_token_divergence** Cap. 279 s61 · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - 中：61.向上訴委員會提出上訴的權利(1)任何人獲根據第60(1)條送達的通知書，可於該通知書送達後21天內，按照第(2)款將一式兩份的上訴通知書遞交上訴委員團秘書，向上訴委員會提出上訴，反對常任秘書長在該通知書中所提述的決定。 (2)每份上訴通知書須以書面提交，並須指明 ——(a)該上訴所反對的由常任秘書長作出的決定；及(b)提出上訴的理由。
  - EN: 61.Right of appeal to Appeal Board(1)A person on whom a notice is served under section 60(1) may, within 21 days after the service of the notice, appeal to an Appeal Board against 
- **HK-D4-279-s74-numeric_token_divergence** Cap. 279 s74 · `numeric_token_divergence` · only_zh={'1': 2, '3': 1} only_en={}
  - 中：74.常任秘書長命令於小學或中學就學的權力(1)如常任秘書長覺得有任何兒童不在小學或中學就學而無合理辯解，可在進行他認為需要的探究後，採用指明格式向該名兒童的一名家長發出入學令，規定其安排該兒童定時就學於該命令所指名的小學或中學。 (2)常任秘書長可於任何時間向入學令所關乎的兒童的家長送達書面通知而 —— (a)更改該項命令，以另一間小學或中學取代入學令內所
  - EN: 74.Power of Permanent Secretary to order attendance at primary school or secondary school(1)Where it appears to the Permanent Secretary that a child is not attending primary school
- **HK-D4-279-s87-numeric_token_divergence** Cap. 279 s87 · `numeric_token_divergence` · only_zh={'1': 2, '2': 1} only_en={}
  - 中：87.罪行及刑罰(1A)在不損害對任何其他人提出檢控的原則下，法團校董會無須對本條例所訂的罪行負上法律責任。 (1)任何人如 ——(a)屬非註冊學校或非臨時註冊學校的擁有人或教員； (aa)管理或參與管理一間未經註冊或臨時註冊的學校； (b)屬違反第19(1)條而營辦的不設法團校董會學校的擁有人或校董； (c)違反第27條； (d)妨礙 ——(i)常任秘書長
  - EN: 87.Offences and penalties(1A)Without prejudice to the prosecution of any other person, an incorporated management committee is not to be held liable for any offence under this Ordi
- **HK-D4-279-s88-numeric_token_divergence** Cap. 279 s88 · `numeric_token_divergence` · only_zh={'21': 1} only_en={'1': 1}
  - 中：88.證據在檢控違反本條例的罪行中 ——(a)如證明在任何地方發現屬教育性質或適合學校用途的任何設備、物料或文件，則須推定該地方曾作營辦學校之用，直至相反證明成立；(b)如證明任何人曾作出與組織或用以營辦學校有關的任何作為，則須推定該人曾參與該學校的管理，直至相反證明成立；及(c)如證明任何人曾在任何校舍內主管任何21歲以下的人，或發出指示給任何21歲以下的
  - EN: 88.EvidenceIn any prosecution for an offence against this Ordinance—(a)if it is proved that any equipment, materials or documents of an educational nature or suitable for the purpo
- **HK-D4-279-s9-numeric_token_divergence** Cap. 279 s9 · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - 中：9.豁免學校受本條例管限(1A) 在本條中，利害關係人 (interested persons)就學校而言指 —— (a)該校的擁有人；(b)該校的校董；(c)該校的教員；(d)並非該校的擁有人、校董或教員但管理或參與管理該校的人；或(e)該校的學生。 (1)以下學校及其利害關係人均豁免受本條例管限 —— (a)完全由政府營辦及管制的學校；(aa)純粹提供《
  - EN: 9.Exemption of schools from Ordinance(1A)In this section, interested persons (利害關係人) means, in relation to a school— (a)the owners of the school;(b)the managers of the school;(c)th
- **HK-D4-279-s99-numeric_token_divergence** Cap. 279 s99 · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - 中：99.保留條文即使《1952年教育條例》(Education Ordinance 1952)(第279章，1964年版)已廢除，但根據兩條已廢除條例之一作出的委任而又在緊接本部生效日期前生效者，須繼續有效，猶如該項委任在作出之日，是根據本條例作出一樣。
  - EN: 99.SavingNotwithstanding the repeal of the Education Ordinance 1952 (Cap. 279, 1964 Ed.), any appointment which has been made under either of the repealed Ordinances and which was 
- **HK-D4-279C-s13A-numeric_token_divergence** Cap. 279C s13A · `numeric_token_divergence` · only_zh={'3': 1, '2': 2} only_en={}
  - 中：13A.繼續保留已去世供款人的帳目(1)即使第13條的條文已有規定，已去世的供款人的帳目須予繼續保留，而按照第12條宣布的任何款額的股息須記入死亡者帳目的貸方，為期最長3年，至供款人的第三個忌辰止，或由供款人死亡之日起至遺囑認證書或遺產管理書(視屬何情況而定)的日期止，兩個日期中以較早者為準。 (2)第(1)款所適用的帳目 ——(a)在供款人的第三個忌辰的日
  - EN: 13A.Account of deceased contributor kept open(1)Notwithstanding the provisions of rule 13, the account of a deceased contributor shall be kept open and the amount of any dividends,
- **HK-D4-279C-s14-numeric_token_divergence** Cap. 279C s14 · `numeric_token_divergence` · only_zh={'9': 2, '2': 3} only_en={}
  - 中：14.付款和按比例計算股息(1)按照本規則須付給供款人的付款，須由秘書及司庫核證，而就此筆付款以及就由基金中墊付的任何其他款項而發出的支票，須由委員會主席與司庫簽署，如主席不在香港或因任何其他理由而不能簽署，則由副主席與司庫簽署支票。 (2)任何供款人的帳目如根據第13或13A條終結，而在憲報刊登公告後，從帳目終結日期起計3年內並無合法申索提出，則該帳目貸方
  - EN: 14.Payments out and pro rata of dividends(1)Payments due to contributors under these rules shall be certified by the secretary and treasurer, and cheques in respect thereof and in 
- **HK-D4-279C-s9-numeric_token_divergence** Cap. 279C s9 · `numeric_token_divergence` · only_zh={'1982': 1} only_en={'1': 1}
  - 中：9.政府贈款(1)政府須就每名受僱於補助學校的供款人的每筆供款，相應將一筆在本規則內稱為政府贈款的款項付入基金。 (2)政府贈款須於每月在受僱於補助學校的供款人到期供款時付入基金，如屬根據第8(2A)條須繳付的供款，則在從供款人薪金中扣除供款時付入基金，政府贈款的款額須相等於供款人底薪(包括經常任秘書長批准作為底薪的任何津貼)的下述百分率 —— (a)如其供
  - EN: 9.Government donation(1)For each contribution by a contributor employed in a grant school, Government shall pay to the fund a sum referred to in these rules as a Government donatio
- **HK-D4-279D-s13A-numeric_token_divergence** Cap. 279D s13A · `numeric_token_divergence` · only_zh={'3': 1, '2': 2} only_en={}
  - 中：13A.繼續保留已去世供款人的帳目(1)即使第13條的條文已有規定，已去世的供款人的帳目須予繼續保留，而按照第12條宣布的任何款額的股息須記入死者帳目的貸方，為期最長3年，至供款人的第三個忌辰止，或由供款人死亡之日起至遺囑認證書或遺產管理書(視屬何情況而定)的日期止，兩個日期中以較早者為準。 (2)第(1)款所適用的帳目 ——(a)在供款人的第三個忌辰的日期
  - EN: 13A.Account of deceased contributor kept open(1)Notwithstanding the provisions of rule 13, the account of a deceased contributor shall be kept open and the amount of any dividends,
- **HK-D4-279D-s14-numeric_token_divergence** Cap. 279D s14 · `numeric_token_divergence` · only_zh={'9': 2, '2': 3} only_en={}
  - 中：14.付款和按比例計算股息(1)按照本規則須付給供款人的付款，須由秘書及司庫核證，而就此筆付款以及就由基金中墊付的任何其他款項而發出的支票，須由委員會主席與司庫簽署，如主席不在香港或因任何其他理由而不能簽署，則由副主席與司庫簽署支票。 (2)任何供款人的帳目如按照第13或13A條終結，而在憲報刊登公告後，從帳目終結日期起計3年內並無合法申索提出，則該帳目貸方
  - EN: 14.Payments out and pro rata of dividends(1)Payments due to contributors in accordance with these rules shall be certified by the secretary and by the treasurer; and cheques drawn 
- **HK-D4-279D-s5-numeric_token_divergence** Cap. 279D s5 · `numeric_token_divergence` · only_zh={} only_en={'1': 1, '9': 1}
  - 中：5.基金的管理(1)除本規則條文另有規定外，基金須由管理委員會管理，委員會則由以下各成員組成 —— (a) 主席一名，由(e)段所提述的18名成員互選出任： 但如主席一職由根據(e)(i)至(iii)段委任的9名成員獲選出任，則副主席一職須由根據(e)(iv)至(vi)段選出的成員獲選出任； (b) 副主席一名，由(e)段所提述的18名成員互選出任： 但如副
  - EN: 5.Control of the Fund(1)The Fund shall be controlled, subject to the provisions of these rules, by a board of control consisting of the following members— (a) a Chairman, who shall
- **HK-D4-279D-s9-numeric_token_divergence** Cap. 279D s9 · `numeric_token_divergence` · only_zh={'1982': 1, 'INSTR:1982/240': 1} only_en={'1': 1}
  - 中：9.政府贈款(1)政府須就每名受僱於津貼學校的供款人的每筆供款，相應將一筆在本規則內稱為政府贈款的款項付入基金。 (2)政府贈款須於每月在受僱於津貼學校的供款人到期供款時付入基金，如屬根據第8(2A)條須繳付的供款，則在從供款人薪金中扣除供款時付入基金，政府贈款的款額須相等於供款人底薪(包括經常任秘書長批准作為底薪的任何津貼)的下述百分率 —— (a)如其供
  - EN: 9.Government donation(1)For each contribution by a contributor employed in a subsidized school, Government shall pay to the Fund a sum referred to in these rules as a Government do
- **HK-D4-1-s3-numeric_token_divergence** Cap. 1 s3 · `numeric_token_divergence` · only_zh={'2': 2} only_en={'1': 6}
  - 中：3.詞語和詞句的釋義九龍(Kowloon)指附表4指明的範圍；人、人士、個人、人物、人選(person)包括法團或並非法團組織的任何公共機構和團體，即使這些詞語出現於訂出罪行或與罪行有關的條文內，或出現於追收罰款或追收補償的條文內，本定義亦適用； 上訴法庭(Court of Appeal)指高等法院上訴法庭； 土地審裁處(Lands Tribunal)指根據
  - EN: 3.Interpretation of words and expressionsact (作為), when used with reference to an offence or civil wrong, includes a series of acts, an illegal omission and a series of illegal omi
- **HK-D4-1-s3AA-numeric_token_divergence** Cap. 1 s3AA · `numeric_token_divergence` · only_zh={} only_en={'2': 1}
  - 中：3AA.對擁護《基本法》、效忠特區的提述(1)就施行條例而言，任何人如 ——(a)擁護《中華人民共和國憲法》及《基本法》確立的香港特別行政區的憲制秩序；(b)擁護中華人民共和國國家主權、統一、領土完整和國家安全；(c)擁護 ——(i)香港特別行政區是中華人民共和國不可分離的部分；(ii)中華人民共和國對香港特別行政區行使主權；及(iii)中央根據《基本法》對
  - EN: 3AA.References to upholding Basic Law and bearing allegiance to HKSAR(1)For the purposes of an Ordinance, a person upholds the Basic Law and bears allegiance to the Hong Kong Speci
- **HK-D4-1-s52-numeric_token_divergence** Cap. 1 s52 · `numeric_token_divergence` · only_zh={'3': 1} only_en={}
  - 中：52.多數的權力及權力的行使(1)凡條例向不少於3人組成的團體，或不少於3人的一組人授予權力或委以職責，該權力或職責可由該團體或該組人中的多數成員，以該團體或該組人的名義行使或執行。(2)每當該團體或該組人集會時，對所有以表決方式決定的事項，不論以何種名目進行表決，該集會的主席或主持集會的成員除有權投普通票外，並有權投決定票。(3)賦給該團體或該組人的權力，
  - EN: 52.Power of majority and exercise of powers(1)Where any Ordinance confers a power or imposes a duty upon a body or number of persons consisting of or being not less than 3, such po
- **HK-D4-1-s86-numeric_token_divergence** Cap. 1 s86 · `numeric_token_divergence` · only_zh={'85': 1, '1': 1} only_en={}
  - 中：86.為第85條所訂手令而訂定的進一步條文(1)除第85(7)條適用的手令外，根據第85條發出的手令須 ——(a)指明申請人的姓名及發出手令的法院；(b)載有一項陳述，列明 ——(i)憑藉該條第(6)款而適用的手令條款；(ii)根據第87條而賦予於指明期間內申請立即交還根據手令檢取的新聞材料的權利，以及該條所規定沒有如此申請的後果。(2)執行或尋求執行該手令
  - EN: 86.Further provision for warrants under section 85(1)A warrant issued under section 85, other than a warrant to which subsection (7) of that section applies, shall—(a)specify the n
- **HK-D4-221-s101D-numeric_token_divergence** Cap. 221 s101D · `numeric_token_divergence` · only_zh={'2': 1, '1': 1} only_en={}
  - 中：101D.構成兩項或多項罪行的作為凡構成兩項或多項罪行的作為，不論是否屬同一條例內的罪項，罪犯可因其中涉及的任何或全部罪行而被檢控及受懲罰，但不得因同一罪行而受兩次懲罰。
  - EN: 101D.Acts constituting 2 or more offencesWhere any act constitutes 2 or more offences, whether under the same Ordinance or otherwise, the offender shall be liable to be prosecuted 
- **HK-D4-221-s109A-numeric_token_divergence** Cap. 221 s109A · `numeric_token_divergence` · only_zh={'16': 1} only_en={}
  - 中：109A.對監禁年齡在16至21歲之間的人的限制(1)對任何年屆16歲或超過16歲而未屆21歲的人，法庭除非認為沒有其他適當的方法可處置該人，否則不得判處監禁；就決定任何其他處置該人的方法是否適當而言，法庭須取得和考慮有關情況的資料，並須顧及在法庭席前的任何關於該人的品格與其健康及精神狀況的資料。(1A)本條不適用於就附表3宣布為例外罪行的罪行而被定罪的人。
  - EN: 109A.Restriction on imprisonment of persons between 16 and 21 years of age(1)No court shall sentence a person of or over 16 and under 21 years of age to imprisonment unless the cou
- **HK-D4-221-s109AA-numeric_token_divergence** Cap. 221 s109AA · `numeric_token_divergence` · only_zh={'1': 2, '3': 2} only_en={}
  - 中：109AA.監管令(1)任何人如在年屆25歲前獲釋出獄，或如此獲釋後服滿一段根據《囚犯(監管下釋放)條例》(第325章)第7(2)條命令作出的監管期，則除本條第(1A)和(2)款的條文另有規定外，如該人已服滿的或根據該條例第7(2)條作出的命令所關乎的監禁刑罰的刑期是 ——(a)3個月或多於3個月；(b)非因欠繳某筆款項而判處；並且(c)於以下時間由該人開始
  - EN: 109AA.Supervision orders(1)In the case of a person who, before attaining the age of 25 years, is released from imprisonment or completes after such release a period of supervision 
- **HK-D4-221-s10B-numeric_token_divergence** Cap. 221 s10B · `numeric_token_divergence` · only_zh={'10': 1} only_en={}
  - 中：10B.被控人的釋放(1)凡律政司司長沒有在第10A(1)條指明的期間內遵從該條的規定，或(凡已根據第10A(2)條獲批給延展)沒有在獲批給的延展期間內遵從第10A(1)條的規定 —— (a)則法庭須在所指定的展開審訊日期(或如該日期已押後，則在該較後的日期)主動指示；或(b)如在所指定的展開審訊之日前(或如該日期已押後，則在該較後的日期前)，被控人以該等規
  - EN: 10B.Discharge of the accused(1)Where the Secretary for Justice fails to comply with the requirements of section 10A(1) within the period specified in that section or where an exten
- **HK-D4-221-s45-numeric_token_divergence** Cap. 221 s45 · `numeric_token_divergence` · only_zh={'3': 1} only_en={}
  - 中：45.被控人不出現時的法律程序(1)凡就執達主任作出的回報所見，公訴書的文本及審訊通知已妥為送達，而在所指定審訊當天，被控人在經過三次傳召後仍沒有出現，如被控人已獲准保釋，則可代表控方動議就被控人的擔保人(如有的話)所作擔保而傳召被控人的擔保人，如後者不出現，則該擔保可予以沒收。 (2)在有任何該等申請提出時，法庭須作出其認為公正的命令。
  - EN: 45.Proceedings on non-appearance of accused person(1)Where it appears by the return made by the bailiff that the copy of the indictment and notice of trial has been duly served, an
- **HK-D4-221-s58-numeric_token_divergence** Cap. 221 s58 · `numeric_token_divergence` · only_zh={'54': 1, '57': 1} only_en={}
  - 中：58.適用範圍儘管在制定第54至57A條時有任何其他有效的條文，第54至57A條仍適用於所有刑事法律程序，而在第54至57A條中，法庭 (court)包括區域法院及裁判官。[比照 1898 c. 36 s. 6 U.K.]
  - EN: 58.ApplicationSections 54 to 57A shall apply to all criminal proceedings, notwithstanding any other provision in force at the time of their enactment, and in sections 54 to 57A, co
- **HK-D4-221-s65H-numeric_token_divergence** Cap. 221 s65H · `numeric_token_divergence` · only_zh={'65': 1} only_en={}
  - 中：65H.在多名被告人或多項控罪的情況下可提出申請(1)要求根據第65F(4)條作出命令的申請，可在任何法律程序中就一名或多於一名被控人提出，或就公訴書內一項或多於一項的罪名提出。(2)在第10A、14(1)(aa)、16(1)、24A(1)、65F(第65F條的第(9)款除外)及65G條中對法律程序的任何提述，須解釋為對就第(1)款所提述命令所關乎的被控人而
  - EN: 65H.Application may be made in a multi-defendant or multi-count situation(1)An application for an order under section 65F(4) may be made in relation to one or more accused persons 
- **HK-D4-221-s67F-numeric_token_divergence** Cap. 221 s67F · `numeric_token_divergence` · only_zh={'67': 1, '15': 1} only_en={}
  - 中：67F.第67C條的裁定對根據《長期監禁刑罰覆核條例》第15(1)(b)條作出的原先命令的影響(1)凡在根據第67C(3)條(不論是否亦因第67C(4)(a)條的適用而根據第67C(3)條)就某訂明囚犯作出任何裁定之前，已根據《長期監禁刑罰覆核條例》(第524章)第15(1)(b)條就該囚犯作出任何命令(不論該命令是否已根據該條例第15(4)條續期) ——(
  - EN: 67F.Effect of section 67C determinations on previous orders under section 15(1)(b) of Long-term Prison Sentences Review Ordinance(1)Where, before any determination is made under se
- **HK-D4-221-s76A-numeric_token_divergence** Cap. 221 s76A · `numeric_token_divergence` · only_zh={'2': 1, '1': 1} only_en={}
  - 中：76A.控方提出精神錯亂或減責神志失常的證據凡在謀殺的審訊中，被控人辯稱 ——(a)在犯指稱的罪行時，他是精神錯亂以至按照法律他無須為自己的行為負責；或(b)在犯上述罪行時，他正是如《殺人罪行條例》(第339章)第3(1)條所指明般神志失常(減責神志失常)，則法庭須容許控方援引或引出傾向於證明該兩項辯稱中的另一項辯稱的證據，並可就控方在法律程序中可援引該證據
  - EN: 76A.Evidence by prosecution of insanity or diminished responsibilityWhere on a trial for murder the accused person contends—(a)that at the time of the alleged offence he was insane
- **HK-D4-221-s79A-numeric_token_divergence** Cap. 221 s79A · `numeric_token_divergence` · only_zh={'17': 1, '14': 1} only_en={}
  - 中：79A.釋義在本部中，除文意另有所指外 ——兒童 (child)指以下的人 ——(a)在性虐待罪行的個案中 ——(i)指不足17歲的人；或(ii)就第79C條而言，則指不足18歲的人(如接受第79C條適用的錄影紀錄的人當其時不足17歲)；或(b)在本部適用的罪行的個案中(性虐待罪行除外) ——(i)指不足14歲的人；或(ii)就第79C條而言，則指不足15歲
  - EN: 79A.InterpretationIn this Part, unless the context otherwise requires— child (兒童) means a person who— (a)in the case of an offence of sexual abuse—(i)is under 17 years of age; or(i
- **HK-D4-221-s81A-numeric_token_divergence** Cap. 221 s81A · `numeric_token_divergence` · only_zh={'21': 1, '1': 2, '7': 1} only_en={}
  - 中：81A.由律政司司長申請覆核刑罰(1)律政司司長經上訴法庭許可，可就上訴法庭以外任何法庭所判處的刑罰(法律所固定的刑罰除外)，基於該刑罰並非經法律認可、原則上錯誤、或明顯過重或明顯不足的理由，向上訴法庭申請覆核。 (2)根據第(1)款提出的申請 ——(a)須以書面提出並由律政司司長簽署； (b)須附有第(2A)款所指明的文件或文件的副本；(c)須於判處刑罰之
  - EN: 81A.Application by Secretary for Justice for review of sentence(1)The Secretary for Justice may, with the leave of the Court of Appeal, apply to the Court of Appeal for the review 
- **HK-D4-221-s83H-numeric_token_divergence** Cap. 221 s83H · `numeric_token_divergence` · only_zh={'6': 1} only_en={'1': 3}
  - 中：83H.針對在原訟法庭處理的其他案件中判處的刑罰而提出的上訴(1)如任何人就他並非循公訴程序被定罪的罪行而由原訟法庭處置(來自裁判官的上訴除外)，則本條就提供針對刑罰而提出上訴的權利方面具有效力。 (2)根據本條有權針對刑罰而提出的上訴所來自的法律程序為 ——(a)罪犯經裁判官根據《裁判官條例》(第227章)第81B(3)條交付審判的法律程序；或(b)罪犯是
  - EN: 83H.Appeal against sentence in other cases dealt with at the Court of First Instance(1)This section has effect for providing rights of appeal against sentence when a person is deal
- **HK-D4-221-s83I-numeric_token_divergence** Cap. 221 s83I · `numeric_token_divergence` · only_zh={'2': 1} only_en={}
  - 中：83I.關於針對刑罰的上訴的補充條文(1)針對刑罰的上訴，不論是根據第83G或83H條提出，均須經上訴法庭許可始有權提出。 (2)凡法庭在處置循公訴程序被定罪的罪犯時或在第83H(2)條適用的法律程序中，於同一法律程序中(該詞在本款中具有的涵義與為施行第83H條而具有者相同)對該罪犯判處2項或多於2項的刑罰，而該等刑罰根據第83G或83H條是可被針對而提出上
  - EN: 83I.Supplementary provisions as to appeal against sentence(1)An appeal against sentence, whether under section 83G or 83H, lies only with the leave of the Court of Appeal.(2)Where 
- **HK-D4-221-s83Q-numeric_token_divergence** Cap. 221 s83Q · `numeric_token_divergence` · only_zh={'28': 2} only_en={}
  - 中：83Q.提出上訴的程序(1)擬根據本部向上訴法庭提出上訴或向上訴法庭取得上訴許可的人，須以根據第9條訂立的規則及作出的命令所規定的方式，發出上訴通知或申請上訴許可的通知(視屬何情況而定)。 (2) 上訴通知或申請上訴許可的通知，須自上訴所針對的定罪、裁決或裁斷之日起計28天內提出，或如屬針對刑罰而提出的上訴，則自判處刑罰之日起計28天內提出，或如屬定罪時作出
  - EN: 83Q.Initiating procedure(1)A person who wishes to appeal under this Part to the Court of Appeal, or to obtain the leave of that Court to appeal, shall give notice of appeal or, as 
- **HK-D4-221-s83T-numeric_token_divergence** Cap. 221 s83T · `numeric_token_divergence` · only_zh={'83': 1} only_en={'5': 1}
  - 中：83T.案件聆訊的準備(1)司法常務官須 ——(a)採取所有必需步驟為任何已向他發出通知的上訴或申請取得聆訊(如該上訴並非根據第83S條轉交和並未根據第83S條循簡易程序遭駁回)；及(b)取得看來是對該上訴或申請作正確裁定所需的文件、證物及其他物件，並以妥當方式提交上訴法庭。(2)根據第9條訂立的規則及作出的命令，可使上訴人能向司法常務官取得其上訴所需的任何
  - EN: 83T.Preparation of case for hearing(1)The Registrar shall—(a)take all necessary steps for obtaining a hearing of any appeal or application of which notice is given to him and which
- **HK-D4-221-s9B-paragraph_count_divergence** Cap. 221 s9B · `paragraph_count_divergence` · {"zh_paragraph_count": 8, "en_paragraph_count": 5}
  - 中：9B.向證人支付津貼的規則(1)規則委員會經立法會批准，可訂立規則規定向在任何法庭席前進行的刑事法律程序中的證人支付津貼，該等規則特別可規定 —— (a)證人的分類；(b)向不同類別的證人支付不同款額的津貼；及(c)可支付予某一類別證人的津貼款額。(2)根據上述規則支付的津貼所需開支，由立法會的撥款支付。(3)在本條中 ——(a)法庭 (court)包括區域
  - EN: 9B.Rules for payment of allowance to witnesses(1)The Rules Committee may, with the approval of the Legislative Council, make rules providing for the payment of an allowance to witn

## 四、Triage log（已剔除，附原因）

- HK-D2 Cap. 279 s100 — historical reference in savings/repeal context · {"target": "23", "lang": "en", "ref_text": "sections 23 to 26 of this Ordinance by the Education (Amendment) Ordinance 1993 ("}
- HK-D2 Cap. 279 s100 — historical reference in savings/repeal context · {"target": "26", "lang": "en", "ref_text": "sections 23 to 26 of this Ordinance by the Education (Amendment) Ordinance 1993 ("}
- HK-D4 Cap. 279 s10 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279 s100 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s23", "s26"]}
- HK-D4 Cap. 279 s101 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s15 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279 s18 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s20A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279 s22 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279 s22 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s14"]}
- HK-D4 Cap. 279 s31 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279 s31 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s30"]}
- HK-D4 Cap. 279 s34 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D5 Cap. 279 s40 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s38"], "only_en": []}
- HK-D4 Cap. 279 s40AB — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s40AG — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 279 s40AJ — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279 s40AL — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s40AM — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s40AR — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D5 Cap. 279 s40AR — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s22", "s31"]}
- HK-D4 Cap. 279 s40AS — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279 s40AV — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s40AQ"]}
- HK-D4 Cap. 279 s40AY — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s40AZ — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s40BB — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s40BD — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s40BF — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s40BH — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s40BK — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s40BN — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D5 Cap. 279 s40BO — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s40BN"], "only_en": []}
- HK-D4 Cap. 279 s40BQ — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279 s40BX — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D5 Cap. 279 s40BY — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s40BX"], "only_en": []}
- HK-D4 Cap. 279 s40CB — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279 s45 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s50 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279 s51 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s46"]}
- HK-D5 Cap. 279 s52 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s47", "s51"]}
- HK-D4 Cap. 279 s53 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D5 Cap. 279 s58AA — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s40AL", "s55"]}
- HK-D4 Cap. 279 s58B — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279 s59 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279 s60 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279 s60 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s9"]}
- HK-D4 Cap. 279 s62 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 279 s66 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s72A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279 s72A — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s30", "s31"]}
- HK-D4 Cap. 279 s8 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 279 s81 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s81A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279 s81B — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s81", "s81A"]}
- HK-D4 Cap. 279 s82 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279 s86A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279 s87 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s18", "s72"]}
- HK-D4 Cap. 279 s89 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279A s101 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "5B", "display_label": "5A"}
- HK-D5 Cap. 279A s101 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s61", "s92"], "only_en": []}
- HK-D5 Cap. 279A s102 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s87"], "only_en": []}
- HK-D4 Cap. 279A s15 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279A s2 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 279A s22A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279A s22B — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s21", "s22A"], "only_en": []}
- HK-D4 Cap. 279A s28 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s29 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279A s32 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279A s32 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s31"], "only_en": []}
- HK-D5 Cap. 279A s33 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s32"], "only_en": []}
- HK-D4 Cap. 279A s38 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 279A s46A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 279A s54 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s55 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 5}}
- HK-D4 Cap. 279A s56 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279A s57 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279A s60A — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s65"], "only_en": []}
- HK-D5 Cap. 279A s61 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s60A", "s67", "s99A"], "only_en": []}
- HK-D4 Cap. 279A s62 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D5 Cap. 279A s67 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s60A"], "only_en": []}
- HK-D4 Cap. 279A s75 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279A s80 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s79"], "only_en": []}
- HK-D5 Cap. 279A s83 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s79", "s81"], "only_en": []}
- HK-D4 Cap. 279A s88 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 279A s89A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279A s97 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s96"], "only_en": []}
- HK-D4 Cap. 279A s99A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279C s11 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 7}, "only_en": {}}
- HK-D5 Cap. 279C s11 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s12", "s13"], "only_en": []}
- HK-D4 Cap. 279C s12 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D5 Cap. 279C s12 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s11"], "only_en": []}
- HK-D4 Cap. 279C s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "8"}
- HK-D4 Cap. 279C s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "9"}
- HK-D4 Cap. 279C s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "10"}
- HK-D4 Cap. 279C s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "11"}
- HK-D4 Cap. 279C s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "12"}
- HK-D5 Cap. 279C s13 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s14", "s18", "s7B", "s8"], "only_en": []}
- HK-D5 Cap. 279C s13A — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s12", "s13"], "only_en": []}
- HK-D5 Cap. 279C s13B — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s14", "s7"], "only_en": []}
- HK-D5 Cap. 279C s14 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s12", "s13", "s13A"], "only_en": []}
- HK-D4 Cap. 279C s15 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279C s16 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279C s16 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s15"], "only_en": []}
- HK-D4 Cap. 279C s18 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279C s18 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s13", "s14"], "only_en": []}
- HK-D4 Cap. 279C s2 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D5 Cap. 279C s2 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s5", "s6", "s8"], "only_en": []}
- HK-D4 Cap. 279C s4 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 279C s5 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279C s6 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s4"], "only_en": []}
- HK-D4 Cap. 279C s7 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 5}}
- HK-D5 Cap. 279C s7 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s7A", "s8"], "only_en": []}
- HK-D4 Cap. 279C s7A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D5 Cap. 279C s7A — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s13", "s14"], "only_en": []}
- HK-D4 Cap. 279C s7B — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D5 Cap. 279C s7B — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s13", "s14", "s7A"], "only_en": []}
- HK-D4 Cap. 279C s8 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 279C s8 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s9", "s9A"], "only_en": []}
- HK-D5 Cap. 279C s9 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s13", "s14", "s8"], "only_en": []}
- HK-D4 Cap. 279D s11 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 8}, "only_en": {}}
- HK-D5 Cap. 279D s11 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s12", "s13"], "only_en": []}
- HK-D4 Cap. 279D s12 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D5 Cap. 279D s12 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s11"], "only_en": []}
- HK-D4 Cap. 279D s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "8"}
- HK-D4 Cap. 279D s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "9"}
- HK-D4 Cap. 279D s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "10"}
- HK-D4 Cap. 279D s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "11"}
- HK-D4 Cap. 279D s13 — official XML subsection @name attribute disagrees with displayed <num> label; extractor uses displayed label · {"lang": "zh-Hant", "attr_name": "1", "display_label": "12"}
- HK-D5 Cap. 279D s13 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s14", "s15", "s8"], "only_en": []}
- HK-D5 Cap. 279D s13A — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s12", "s13"], "only_en": []}
- HK-D5 Cap. 279D s13B — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s14", "s7"], "only_en": []}
- HK-D5 Cap. 279D s14 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s12", "s13", "s13A"], "only_en": []}
- HK-D4 Cap. 279D s15 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279D s15 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s13", "s14"], "only_en": []}
- HK-D4 Cap. 279D s16 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 279D s17 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279D s17 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s16"], "only_en": []}
- HK-D4 Cap. 279D s2 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D5 Cap. 279D s2 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s3", "s5", "s8", "s9"], "only_en": []}
- HK-D4 Cap. 279D s3 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 279D s3 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s8", "s9", "s9A"], "only_en": []}
- HK-D4 Cap. 279D s7 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 4}}
- HK-D5 Cap. 279D s7 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s7A", "s8"], "only_en": []}
- HK-D5 Cap. 279D s7A — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s13", "s14"], "only_en": []}
- HK-D5 Cap. 279D s8 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s9", "s9A"], "only_en": []}
- HK-D5 Cap. 279D s9 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s13", "s14", "s8"], "only_en": []}
- HK-D4 Cap. 1 s10E — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s11 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s15 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s16 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s17 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 1 s2 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s20 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 1 s23 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s24 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s25 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s28 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 1 s29A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s31 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s37 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s42 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 1 s43 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s44 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s46 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s50 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 1 s56 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s57 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s59 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 1 s66 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s2A", "s66"]}
- HK-D4 Cap. 1 s67 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 1 s69 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 1 s71 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 9}, "only_en": {}}
- HK-D4 Cap. 1 s72 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 1 s80A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s82 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 1 s84 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 1 s85 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s101 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s101E — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s101G — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s101I — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s101J — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s106A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s108 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s109AB — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s109AC — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s109B — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s109C — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s109E — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D5 Cap. 221 s109G — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s109C"]}
- HK-D4 Cap. 221 s10A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s11 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s110 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s111 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s112 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s113 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s113A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s113B — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s113C — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s114 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s116 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s12 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s14 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s14B — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s16 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 221 s16 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s14"]}
- HK-D4 Cap. 221 s2 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s22 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s23 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 5}, "only_en": {}}
- HK-D4 Cap. 221 s24A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s28 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s32 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s34 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s35 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s37 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s38 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s41 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s46 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s49 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s5 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s51 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s53 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s54 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s63 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 221 s64 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s65C — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s65DA — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s65F — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s65G — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D5 Cap. 221 s65H — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s10A", "s14"]}
- HK-D4 Cap. 221 s67C — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 221 s67F — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s12", "s15"]}
- HK-D5 Cap. 221 s67G — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s67B"]}
- HK-D4 Cap. 221 s68 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s73 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s75 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s76 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s79 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s79B — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s79C — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s79F — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D5 Cap. 221 s79F — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s24A"]}
- HK-D4 Cap. 221 s81AAC — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s81AAD — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s81AAI — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 5}, "only_en": {}}
- HK-D5 Cap. 221 s81AAI — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s81AAD"]}
- HK-D4 Cap. 221 s81D — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 221 s81E — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s16", "s79G"], "only_en": []}
- HK-D4 Cap. 221 s82 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 221 s83 — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": ["s82"], "only_en": []}
- HK-D4 Cap. 221 s83D — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 221 s83E — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 221 s83F — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s83J — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s83K — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s83M — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s83N — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D5 Cap. 221 s83O — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s83", "s83K"]}
- HK-D4 Cap. 221 s83S — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s83V — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s83W — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D5 Cap. 221 s83W — XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a ref tag · {"only_zh": [], "only_en": ["s83A", "s83B"]}
- HK-D4 Cap. 221 s83Y — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 4}, "only_en": {}}
- HK-D4 Cap. 221 s84 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s84A — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s84B — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s85 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s86 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s89 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s9 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 6}, "only_en": {}}
- HK-D4 Cap. 221 s91 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s95 — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s9C — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 2}}
- HK-D4 Cap. 221 s9G — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {}, "only_en": {"1": 1}}
- HK-D4 Cap. 221 s9K — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 2}, "only_en": {}}
- HK-D4 Cap. 221 s9N — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s9O — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}
- HK-D4 Cap. 221 s9P — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 3}, "only_en": {}}
- HK-D4 Cap. 221 s9Q — numeric difference limited to token '1' (zh numeral-one vs English article/same; translation style) · {"only_zh": {"1": 1}, "only_en": {}}

## 五、人手抽樣覆核（agent_triage.json）

Precision sample: HK-D4 numeric_token_divergence · population 36 · sampled 12 · confirmed 4 · dismissed 8 — deterministic hand review sample of 12 after normaliser v1.1; small n, indicative only. Reviewed items: 2 became resolved by the L.N. normaliser fix, 6 are translation/numeral style, 4 are genuine text differences (cross-reference counts / repeated numbers), all low legal significance.

Reviewer: lean4hk-law (agent review; model deepseek-flash) — automated candidate triage, NOT legal advice; publishes need human lawyer review · reviewed_at: 2026-12-16

- **HK-D4-279A-s101-subsection_structure_divergence** → `dismissed` — resolved by extractor fix: official XML attribute defect, not a bilingual text divergence: in the zh-Hant XML the subsection displayed as <num>(5A)</num> carries name="5B"/value="5B"; displayed text of both languages is symmetric (5A, 5B). Extractor now uses the displayed <num> label and records subsection_attr_mismatches; candidate no longer reproduces.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap279A!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap279A!en
- **HK-D4-279-s14-paragraph_count_divergence** → `dismissed` — XML markup difference only: en wraps the repealed range as a separate <paragraph name="e...f"> element (15 paragraph elements); zh leaves '(e)-(f)' as unlabelled inline text (14 paragraph elements). Lettered grounds (a)-(p) and content match in both languages.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap279!en
- **HK-D4-221-s9B-paragraph_count_divergence** → `dismissed` — XML markup difference only: zh wraps the (A)/(B)/(C) exclusions in <paragraph> elements (8 paragraph elements); en places the same (A)/(B)/(C) text inline inside paragraph (b) (5 paragraph elements). Wording and numbering match.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap221!en
- **HK-D4-1-s2A-numeric_token_divergence** → `dismissed` — resolved by normaliser fix: en '(L.N. 386 of 1997)' is now canonicalised to INSTR:1997/386, matching zh 《1997年全國性法律公布(第2號)》; official texts align — format difference only.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap1!en
- **HK-D4-1-s3-numeric_token_divergence** → `confirmed_candidate` — zh includes 1997年第379號 (L.N. 379) for the Promulgation of National Laws; en omits the L.N. number. Genuine numeric cross-reference difference; low legal significance.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap1!en
- **HK-D4-1-s52-numeric_token_divergence** → `dismissed` — zh repeats the number in '不少於3人組成的團體，或不少於3人的一組人' where en states 'not less than 3' once. Translation style (duplicated numeric phrase); dismissed.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap1!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap1!en
- **HK-D4-279-s61-numeric_token_divergence** → `dismissed` — zh '一式2份的上訴通知書' has no numeric counterpart in en ('notice of appeal ... in the specified form'): translation style, no threshold difference.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap279!en
- **HK-D4-221-s65H-numeric_token_divergence** → `confirmed_candidate` — zh repeats the cross-reference 65F ('第65F條(第65F條的第...款除外)') where en says '65F (other than in subsection ...)' once, and zh uses digit-one twice extra. Genuine wording/reference-count difference; low significance.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap221!en
- **HK-D4-221-s80-numeric_token_divergence** → `dismissed` — resolved by normaliser fix: the L.N. citation is canonicalised consistently in both languages after editorial-note stripping was narrowed; no substantive numeric difference remains.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap221!en
- **HK-D4-221-s83Q-numeric_token_divergence** → `confirmed_candidate` — zh states the 28-day period four times, en twice — genuine drafting/translation difference in repeated numeric wording.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap221!en
- **HK-D4-221-s83T-numeric_token_divergence** → `confirmed_candidate` — zh repeats '根據第83S條' twice while en mentions section 83S once; en also has 'section 9(5)' where zh omits the (5). Genuine numeric/reference difference; low significance.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap221!en
- **HK-D4-279-s57A-numeric_token_divergence** → `dismissed` — differences are zh digit-one ('1個校長遴選委員會', '1個適合的人' vs en 'a principal selection committee', 'a suitable person') and zh '該4款' vs en 'those subsections'. Translation style.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap279!en
- **HK-D4-279-s87-numeric_token_divergence** → `dismissed` — difference is zh digit-one ('1間未經註冊學校') and a duplicated 2 in zh penalty wording; en uses articles. Translation style.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap279!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap279!en
- **HK-D4-221-s109AA-numeric_token_divergence** → `dismissed` — zh digit-one for articles ('1段...監管期') plus zh repetition of '3個月或多於3個月' already collapsed by normaliser; remaining excess is numeral style, not a threshold change.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap221!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap221!en
- **HK-D4-279C-s9-numeric_token_divergence** → `dismissed` — zh repeats the year in the second mention of 《1982年補助學校公積金(修訂)規則》 while en uses 'the Amendment Rules 1982' once; translation style.
  - 官方來源：https://www.elegislation.gov.hk/hk/cap279C!zh-Hant-HK · EN: https://www.elegislation.gov.hk/hk/cap279C!en

## 六、重現

```bash
python scripts/pipeline.py --skip-fetch   # extract → audit → gen_lean → lake build → audit.py → report
```

