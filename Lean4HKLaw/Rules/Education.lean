import Lean4HKLaw.Core

/-!
# Lean4HKLaw.Rules.Education — L3 executable rules, Hong Kong education law

Each `def` encodes a **stated numeric rule** from the official HKeL text
(pinned versions: Cap. 279 of 2026-08-01; Cap. 279A of 2026-08-01;
Cap. 221 of 2026-05-14). Theorems record consequences of the encoding.

⚠️ Epistemic status: these are models of hard rules (thresholds, deadlines,
quorums, penalties). They do NOT model discretion, defences, or
interpretation — those sit at L5 outside the kernel. The literal reading of
"設有法團校董會學校除外" in Cap. 279A s.88(c) is encoded as the distinct case
`ClassSizeRule.notApplicable`; it is a candidate observation for review, not a
legal conclusion.

⚠️ Constant theorems such as `aidedTeacherAgeLimit = 60` are regression guards
for the encoding: they catch an accidental edit of the constant, they do not
prove that 60 is the legally correct rule. Legal correctness needs review
against the anchored official text (see `RuleAnchor`). -/
namespace Lean4HKLaw.Rules.Education

-- ============================================================
-- Cap. 221 Schedule 8 — 罪行的罰款級數 (levels of fines)
-- ============================================================

/-- Provenance anchor: Cap. 221 Schedule 8 (verified against the official XML of 2026-05-14). -/
def fineLevelAnchor : RuleAnchor :=
  { cap := "221", provision := "Sch. 8", versionDate := "2026-05-14" }

/-- Fine level → HKD amount, per Cap. 221 Schedule 8. -/
def fineLevel : Nat → Option Nat
  | 1 => some 2000
  | 2 => some 5000
  | 3 => some 10000
  | 4 => some 25000
  | 5 => some 50000
  | 6 => some 100000
  | _ => none

theorem fineLevel_1 : fineLevel 1 = some 2000 := by decide
theorem fineLevel_2 : fineLevel 2 = some 5000 := by decide
theorem fineLevel_3 : fineLevel 3 = some 10000 := by decide
theorem fineLevel_4 : fineLevel 4 = some 25000 := by decide
theorem fineLevel_5 : fineLevel 5 = some 50000 := by decide
theorem fineLevel_6 : fineLevel 6 = some 100000 := by decide
theorem fineLevel_7_none : fineLevel 7 = none := by decide

-- ============================================================
-- Cap. 279 s.61 — appeal to the Appeal Board within 21 days
-- ============================================================

/-- Provenance anchor: Cap. 279 s.61(1) (official XML of 2026-08-01). -/
def appeal21Anchor : RuleAnchor :=
  { cap := "279", provision := "s.61(1)", versionDate := "2026-08-01" }

/-- `true` iff an appeal day falls on or after the s.60 notice day and no later
than 21 days after it (encoded model: day numbers only, inclusive of both ends).

Not modelled (L5 / separate rules): the day of service, how days are counted
under Cap. 1 (Interpretation and General Clauses Ordinance) s.71, and any
extension of time. Those must be added to the model explicitly. -/
def appealWithin21 (noticeDay appealDay : Nat) : Bool :=
  noticeDay ≤ appealDay && appealDay ≤ noticeDay + 21

-- Boundary cases: before notice, same day, day 21 (in time), day 22 (late).
theorem appeal_day_before_notice_out_of_time : appealWithin21 100 99 = false := by decide
theorem appeal_day0_same_day_ok : appealWithin21 100 100 = true := by decide
theorem appeal_day21_ok : appealWithin21 100 121 = true := by decide
theorem appeal_day22_out_of_time : appealWithin21 100 122 = false := by decide

-- ============================================================
-- Cap. 279 s.65 — further appeal to CE in Council within 14 days
-- ============================================================

/-- Provenance anchor: Cap. 279 s.65 (official XML of 2026-08-01). -/
def furtherAppeal14Anchor : RuleAnchor :=
  { cap := "279", provision := "s.65", versionDate := "2026-08-01" }

/-- `true` iff an appeal day falls on or after the s.64 notice day and no later
than 14 days after it (encoded model; day-of-service and Cap. 1 s.71 day
counting are not modelled). -/
def furtherAppealWithin14 (noticeDay appealDay : Nat) : Bool :=
  noticeDay ≤ appealDay && appealDay ≤ noticeDay + 14

-- Boundary cases: before notice, same day, day 14 (in time), day 15 (late).
theorem further_appeal_day_before_notice_out_of_time : furtherAppealWithin14 100 99 = false := by decide
theorem further_appeal_day0_same_day_ok : furtherAppealWithin14 100 100 = true := by decide
theorem further_appeal_day14_ok : furtherAppealWithin14 100 114 = true := by decide
theorem further_appeal_day15_late : furtherAppealWithin14 100 115 = false := by decide

-- ============================================================
-- Cap. 279 s.62(1A),(1B) — composition of an Appeal Board
-- ============================================================

/-- Provenance anchor: Cap. 279 s.62(1A)–(1C) (official XML of 2026-08-01). -/
def appealBoardAnchor : RuleAnchor :=
  { cap := "279", provision := "s.62(1A)-(1C)", versionDate := "2026-08-01" }

/-- s.62(1A): 5 members — the chairman or a deputy chairman + 4 other members. -/
def appealBoardSize : Nat := 5
def appealBoardChairOrDeputy : Nat := 1
def appealBoardOtherMembers : Nat := 4

theorem appeal_board_composition :
    appealBoardChairOrDeputy + appealBoardOtherMembers = appealBoardSize := by decide

/-- s.62(1B): teacher-registration appeals need ≥ 3 registered teachers on the board. -/
def teacherAppealMinRegisteredTeachers : Nat := 3

theorem teacher_quorum_feasible :
    teacherAppealMinRegisteredTeachers ≤ appealBoardSize := by decide

theorem teacher_quorum_not_whole_board :
    teacherAppealMinRegisteredTeachers < appealBoardSize := by decide

-- ============================================================
-- Cap. 279 s.62(1)(c) — notice of hearing at least 14 days before
-- ============================================================

/-- Provenance anchor: Cap. 279 s.62(1)(c) (official XML of 2026-08-01). -/
def hearingNoticeAnchor : RuleAnchor :=
  { cap := "279", provision := "s.62(1)(c)", versionDate := "2026-08-01" }

/-- s.62(1)(c): notice of the hearing must be given at least 14 days before it. -/
def hearingNoticeDays : Nat := 14

theorem hearing_notice_14 : hearingNoticeDays = 14 := by decide

-- ============================================================
-- Cap. 279 s.40AL(3),(4) — IMC sponsor-manager ceiling (60 % rule)
-- ============================================================

/-- Provenance anchor: Cap. 279 s.40AL(3)–(4) (official XML of 2026-08-01). -/
def sponsorCapAnchor : RuleAnchor :=
  { cap := "279", provision := "s.40AL(3)-(4)", versionDate := "2026-08-01" }

/-- Maximum number of sponsor managers = floor(60 % × max managers).
`s.40AL(4)` exclusions (alternate managers and s.41 appointees) are not modelled;
`maxManagers` is the maximum number of managers under the constitution. -/
def sponsorCap (maxManagers : Nat) : Nat := (60 * maxManagers) / 100

/-- The cap is exact: `sponsorCap n` satisfies the 60 % ceiling and
`sponsorCap n + 1` already breaches it. -/
theorem sponsorCap_is_maximal (n : Nat) :
    sponsorCap n * 100 ≤ 60 * n ∧ (sponsorCap n + 1) * 100 > 60 * n := by
  unfold sponsorCap
  omega

theorem sponsorCap_9 : sponsorCap 9 = 5 := by decide
theorem sponsorCap_15 : sponsorCap 15 = 9 := by decide
theorem sponsorCap_16 : sponsorCap 16 = 9 := by decide

-- ============================================================
-- Cap. 279 s.58A — aided schools: no new employment at/after 60
-- ============================================================

/-- Provenance anchor: Cap. 279 s.58A(1) (official XML of 2026-08-01). -/
def aidedTeacherAgeAnchor : RuleAnchor :=
  { cap := "279", provision := "s.58A(1)", versionDate := "2026-08-01" }

/-- s.58A(1): a person aged 60 or more may not commence or continue employment
as a teacher/principal of an aided school. Not modelled: s.58A(2) exceptions
(temporary replacement; posts outside the approved teaching staff establishment)
and permission under s.58B(2)(a). -/
def aidedTeacherAgeLimit : Nat := 60

theorem s58A_age_limit : aidedTeacherAgeLimit = 60 := by decide

-- ============================================================
-- Cap. 279 s.30(1A) — manager registration filters
-- ============================================================

/-- Provenance anchor: Cap. 279 s.30(1A) (official XML of 2026-08-01). -/
def managerRegistrationAnchor : RuleAnchor :=
  { cap := "279", provision := "s.30(1A)", versionDate := "2026-08-01" }

/-- s.30(1A)(b): an applicant under 18 may be refused. -/
def managerMinimumAge : Nat := 18

/-- s.30(1A)(c)(i): at age 70+, a recent medical certificate is required. -/
def managerMedicalCertAge : Nat := 70

/-- s.30(1A)(c)(i): medical certificate issued within 2 months before application. -/
def managerMedicalCertMonths : Nat := 2

/-- s.30(1A)(d): registered as manager of 5 or more schools → may be refused. -/
def managerSchoolLimit : Nat := 5

theorem manager_age_thresholds : managerMinimumAge < managerMedicalCertAge := by decide

-- ============================================================
-- Cap. 279A s.88 — maximum students per teacher at any one time
-- ============================================================

inductive SchoolKind where
  | earlyChildhood          -- 幼兒教育
  | kindergarten            -- 幼稚園
  | fullDayKindergarten     -- 全日制幼稚園
  | primarySecondaryOrOtherNoIMC   -- 小學/中學/專上/其他 (設有法團校董會學校除外)
  | primarySecondaryOrOtherWithIMC
  deriving DecidableEq, Repr

/-- Explicit result type for an encoded class-size rule.

`s.capped n`  — a flat statutory maximum of `n` students per teacher,
`notApplicable` — the provision expressly does not apply to this school kind,
`permissionDependent` — the provision depends on a permission/approval we have
                       not modelled,
`notModelled` — the rule is not yet encoded.

Keeping these cases distinct stops "the section does not apply" from being
silently read as "no limit" or "not yet encoded". -/
inductive ClassSizeRule where
  | notApplicable
  | capped (students : Nat)
  | permissionDependent
  | notModelled
  deriving DecidableEq, Repr

/-- Provenance anchor for the s.88 class-size encoding. -/
def classSizeRuleAnchor : RuleAnchor :=
  { cap := "279A", provision := "s.88", versionDate := "2026-08-01" }

/-- Cap. 279A s.88: statutory per-teacher maxima (unless special permission).
The proviso in s.88 ("except in special cases with the permission of the
Permanent Secretary" / 「除非在特別情況下並獲得常任秘書長准許」) is not modelled
case-by-case; cases covered by that proviso would be `permissionDependent`. -/
def classSizeCap : SchoolKind → ClassSizeRule
  | .earlyChildhood => .capped 20
  | .kindergarten => .capped 30
  | .fullDayKindergarten => .capped 20
  | .primarySecondaryOrOtherNoIMC => .capped 45
  | .primarySecondaryOrOtherWithIMC => .notApplicable

theorem classSize_earlyChildhood : classSizeCap .earlyChildhood = .capped 20 := by decide
theorem classSize_kindergarten : classSizeCap .kindergarten = .capped 30 := by decide
theorem classSize_fullDayKindergarten : classSizeCap .fullDayKindergarten = .capped 20 := by decide
theorem classSize_primaryNoIMC : classSizeCap .primarySecondaryOrOtherNoIMC = .capped 45 := by decide
/-- Literal reading of s.88(c): the 45 cap expressly excludes schools with an IMC. -/
theorem classSize_primaryWithIMC_notApplicable :
    classSizeCap .primarySecondaryOrOtherWithIMC = .notApplicable := by decide
/-- "not applicable" is a distinct case from "capped 0" and from "not modelled". -/
theorem classSize_notApplicable_distinct :
    ClassSizeRule.notApplicable ≠ .capped 0 ∧ ClassSizeRule.notApplicable ≠ .notModelled := by decide

-- ============================================================
-- Cap. 279A s.19 / s.28 / s.89A — other hard numeric rules
-- ============================================================

/-- Provenance anchor: Cap. 279A s.19(1) (official XML of 2026-08-01). -/
def roofPlaygroundAnchor : RuleAnchor :=
  { cap := "279A", provision := "s.19(1)", versionDate := "2026-08-01" }

/-- s.19(1): roof playground — ≤ 60 students at one time under one teacher. -/
def roofPlaygroundCap : Nat := 60

/-- Provenance anchor: Cap. 279A s.28 (official XML of 2026-08-01). -/
def workshopAnchor : RuleAnchor :=
  { cap := "279A", provision := "s.28", versionDate := "2026-08-01" }

/-- s.28: school workshop — ≤ 20 students at one time per teacher without approval. -/
def workshopPerTeacherCap : Nat := 20

/-- Provenance anchor: Cap. 279A s.79 (official XML of 2026-08-01). -/
def holidayNoticeAnchor : RuleAnchor :=
  { cap := "279A", provision := "s.79", versionDate := "2026-08-01" }

/-- s.79: holiday notice to the Permanent Secretary before 15 August each year. -/
def holidayNoticeMonth : Nat := 8
def holidayNoticeDay : Nat := 15

/-- Provenance anchor: Cap. 279A s.89A (official XML of 2026-08-01). -/
def earlyChildhoodCutoffAnchor : RuleAnchor :=
  { cap := "279A", provision := "s.89A", versionDate := "2026-08-01" }

/-- s.89A: early-childhood classes start and end either both before 1 p.m. or both after. -/
def earlyChildhoodCutoffHour : Nat := 13

theorem roof_gt_workshop : roofPlaygroundCap > workshopPerTeacherCap := by decide

-- ============================================================
-- Cap. 279 s.87 / Cap. 279A s.102 — penalty tiers
-- ============================================================

inductive Offence where
  | cap279_s87_1   -- $250,000 + 2 years
  | cap279_s87_2   -- level 6 + 2 years
  | cap279_s87_3   -- level 5 + 2 years
  | cap279_s87_3A  -- level 3 + 3 months
  | cap279_s87_3B  -- level 3
  | cap279A_s102_1 -- level 5 + 1 year
  | cap279A_s102_2 -- $250,000 + 1 year
  deriving DecidableEq, Repr

/-- Provenance anchors: Cap. 279 s.87 and Cap. 279A s.102. -/
def offenceTier279Anchor : RuleAnchor :=
  { cap := "279", provision := "s.87", versionDate := "2026-08-01" }
def offenceTier279AAnchor : RuleAnchor :=
  { cap := "279A", provision := "s.102", versionDate := "2026-08-01" }

/-- Maximum fine (HKD) for each tier, expressed as a fine level or an explicit sum. -/
def offenceMaxFine : Offence → Nat
  | .cap279_s87_1 => 250000
  | .cap279_s87_2 => 100000
  | .cap279_s87_3 => 50000
  | .cap279_s87_3A => 10000
  | .cap279_s87_3B => 10000
  | .cap279A_s102_1 => 50000
  | .cap279A_s102_2 => 250000

/-- Maximum imprisonment in months (0 = none stated). -/
def offenceMaxMonths : Offence → Nat
  | .cap279_s87_1 => 24
  | .cap279_s87_2 => 24
  | .cap279_s87_3 => 24
  | .cap279_s87_3A => 3
  | .cap279_s87_3B => 0
  | .cap279A_s102_1 => 12
  | .cap279A_s102_2 => 12

/-- The explicit $250,000 fine in s.87(1) is higher than the top fine level (level 6). -/
theorem s87_1_above_level6 : offenceMaxFine .cap279_s87_1 > 100000 := by decide
theorem s87_2_is_level6 : offenceMaxFine .cap279_s87_2 = 100000 := by decide
theorem s87_3_is_level5 : offenceMaxFine .cap279_s87_3 = 50000 := by decide
theorem s87_3A_is_level3 : offenceMaxFine .cap279_s87_3A = 10000 := by decide

end Lean4HKLaw.Rules.Education
