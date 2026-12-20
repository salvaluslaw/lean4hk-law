# 法律條文編碼覆核（RULE VERIFICATION）

**覆核日期**：2026-12-20
**方法**：對照 `data/extracted/cap_<CAP>_{zh-Hant,en}.json`（由已驗證 SHA-256 的官方 HKeL XML 抽取），逐條核對
`Lean4HKLaw/Rules/Education.lean` 內所有編碼常數／門檻／期限與中英文官方文本；每條規則設 `RuleAnchor`（cap／provision／versionDate）。
**結果**：全部數值與官方文本一致；未能以單一常數表達的例外、許可及裁量均已明示為「未建模（L5）」。

| Lean 定義／定理 | 條文 | 官方文本數值（中／英） | 版本日期 | 結果 | Anchor |
|---|---|---|---|---|---|
| `fineLevel` 1–6（$2,000／$5,000／$10,000／$25,000／$50,000／$100,000；7 以上 `none`） | Cap. 221 Sch. 8 | 第1級至第6級：$2,000／$5,000／$10,000／$25,000／$50,000／$100,000 | 2026-05-14 | 一致 | `fineLevelAnchor` |
| `appealWithin21`（21 日；含通知日及第 21 日邊界） | Cap. 279 s.61(1) | 「送達後21天內」／“within 21 days after the service” | 2026-08-01 | 一致（送達日及 Cap. 1 s.71 計日規則未建模） | `appeal21Anchor` |
| `furtherAppealWithin14`（14 日） | Cap. 279 s.65 | 「送達後14天內」／“within 14 days after being served” | 2026-08-01 | 一致（同上） | `furtherAppeal14Anchor` |
| `appealBoardSize = 5`（主席或副主席 1 + 其他成員 4） | Cap. 279 s.62(1A) | 「5名成員……(a)主席或一名副主席；及(b)4名其他成員」／“5 members…the Chairman or a Deputy Chairman…and 4 other members” | 2026-08-01 | 一致 | `appealBoardAnchor` |
| `teacherAppealMinRegisteredTeachers = 3` | Cap. 279 s.62(1B) | 「最少必須有3名檢定教員」／“at least 3 of its members must be registered teachers” | 2026-08-01 | 一致 | `appealBoardAnchor` |
| `hearingNoticeDays = 14` | Cap. 279 s.62(1)(c) | 「不遲於上訴聆訊的14天前」／“not less than 14 days’ notice” | 2026-08-01 | 一致 | `hearingNoticeAnchor` |
| `sponsorCap`（floor(60% × n)） | Cap. 279 s.40AL(3)–(4) | 「不得超過……校董人數上限的60%」／“shall not exceed 60% of the maximum number of managers” | 2026-08-01 | 一致；s.40AL(4) 的替代校董及 s.41 委任校董不計入的細節未建模 | `sponsorCapAnchor` |
| `aidedTeacherAgeLimit = 60` | Cap. 279 s.58A(1) | 「年滿60歲」／“aged 60 years or more” | 2026-08-01 | 一致；s.58A(2) 例外（臨時替代、編制外職位）及 s.58B(2)(a) 准許未建模 | `aidedTeacherAgeAnchor` |
| `managerMinimumAge = 18` | Cap. 279 s.30(1A)(b) | 「未滿18歲」／“under the age of 18 years” | 2026-08-01 | 一致 | `managerRegistrationAnchor` |
| `managerMedicalCertAge = 70`、`managerMedicalCertMonths = 2` | Cap. 279 s.30(1A)(c)(i) | 「已年滿70歲……申請的日期前兩個月內」／“attained the age of 70 years…within 2 months before the date of his application” | 2026-08-01 | 一致 | `managerRegistrationAnchor` |
| `managerSchoolLimit = 5` | Cap. 279 s.30(1A)(d) | 「已註冊為5間或多於5間學校的校董」／“registered as a manager of 5 or more schools” | 2026-08-01 | 一致 | `managerRegistrationAnchor` |
| `classSizeCap`（幼兒 20／幼稚園 30／全日制幼稚園 20／小學中學專上其他 45；IMC 學校 `notApplicable`） | Cap. 279A s.88(aa),(a),(b),(c) | 20／30／20／45；「(設有法團校董會學校除外)」／“(other than an IMC school)” | 2026-08-01 | 一致；s.88 但書「除非在特別情況下並獲得常任秘書長准許」未逐案建模（`permissionDependent`） | `classSizeRuleAnchor` |
| `roofPlaygroundCap = 60` | Cap. 279A s.19(1) | 「不得超過60人」／“not be more than 60 pupils” | 2026-08-01 | 一致 | `roofPlaygroundAnchor` |
| `workshopPerTeacherCap = 20` | Cap. 279A s.28 | 「不得超過20名」／“Not more than 20 pupils” | 2026-08-01 | 一致（未經常任秘書長批准的情況） | `workshopAnchor` |
| `holidayNoticeMonth = 8`、`holidayNoticeDay = 15` | Cap. 279A s.79 | 「每年8月15日前」／“before 15 August in each year” | 2026-08-01 | 一致 | `holidayNoticeAnchor` |
| `earlyChildhoodCutoffHour = 13` | Cap. 279A s.89A | 「下午1時之前……或均在當日下午1時之後」／“before or after 1 p.m.” | 2026-08-01 | 一致 | `earlyChildhoodCutoffAnchor` |
| `offenceMaxFine`／`offenceMaxMonths`（s.87(1) $250,000+2年；s.87(2) 第6級+2年；s.87(3) 第5級+2年；s.87(3A) 第3級+3個月；s.87(3B) 第3級；s.102(1) 第5級+1年；s.102(2) $250,000+1年） | Cap. 279 s.87；Cap. 279A s.102 | 與上述刑罰級數逐項相符 | 2026-08-01 | 一致 | `offenceTier279Anchor`、`offenceTier279AAnchor` |

## 覆核備註

- 上表只涵蓋 L3 硬性數值規則；`Lean4HKLaw.Rules.Education` 內所有 `RuleAnchor` 的 `cap` 與 `versionDate` 均與 `data/sources.json` 一致。
- 官方 XML 更新後，`Checks.lean` 的 `decide` 定理會失敗；屆時須按 `docs/REPRODUCE.md` 的 snapshot 流程重新審核。
- 本覆核為編碼與官方文本的字面一致性檢查，不構成法律意見；法律正確性仍需律師覆核（L5）。
