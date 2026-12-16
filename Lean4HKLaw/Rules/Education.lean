/-!
# Lean4HKLaw.Rules.Education — L3 executable rules, Hong Kong education law

Each `def` encodes a **stated numeric rule** from the official HKeL text
(pinned versions: Cap. 279 of 2026-08-01; Cap. 279A of 2026-08-01;
Cap. 221 of 2026-05-14). Theorems record consequences of the encoding.

⚠️ Epistemic status: these are models of hard rules (thresholds, deadlines,
quorums, penalties). They do NOT model discretion, defences, or
interpretation — those sit at L5 outside the kernel. "設有法團校董會學校除外"
in Cap. 279A s.88(c) is encoded literally as `classSizeCap ... = none`; it is
a candidate observation for review, not a legal conclusion.
-/
namespace Lean4HKLaw.Rules.Education

-- ============================================================
-- Cap. 221 Schedule 8 — 罪行的罰款級數 (levels of fines)
-- ============================================================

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

/-- `true` iff the appeal notice is served within 21 days after the s.60 notice. -/
def appealWithin21 (noticeDay appealDay : Nat) : Bool :=
  appealDay ≤ noticeDay + 21

theorem appeal_day21_ok : appealWithin21 100 121 = true := by decide
theorem appeal_day22_out_of_time : appealWithin21 100 122 = false := by decide

-- ============================================================
-- Cap. 279 s.65 — further appeal to CE in Council within 14 days
-- ============================================================

def furtherAppealWithin14 (noticeDay appealDay : Nat) : Bool :=
  appealDay ≤ noticeDay + 14

theorem further_appeal_day14_ok : furtherAppealWithin14 100 114 = true := by decide
theorem further_appeal_day15_late : furtherAppealWithin14 100 115 = false := by decide

-- ============================================================
-- Cap. 279 s.62(1A),(1B) — composition of an Appeal Board
-- ============================================================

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

def hearingNoticeDays : Nat := 14

theorem hearing_notice_14 : hearingNoticeDays = 14 := by decide

-- ============================================================
-- Cap. 279 s.40AL(3),(4) — IMC sponsor-manager ceiling (60 % rule)
-- ============================================================

/-- Maximum number of sponsor managers = floor(60 % × max managers). -/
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

def aidedTeacherAgeLimit : Nat := 60

theorem s58A_age_limit : aidedTeacherAgeLimit = 60 := by decide

-- ============================================================
-- Cap. 279 s.30(1A) — manager registration filters
-- ============================================================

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

/-- Cap. 279A s.88: statutory per-teacher maxima (unless special permission). -/
def classSizeCap : SchoolKind → Option Nat
  | .earlyChildhood => some 20
  | .kindergarten => some 30
  | .fullDayKindergarten => some 20
  | .primarySecondaryOrOtherNoIMC => some 45
  | .primarySecondaryOrOtherWithIMC => none

theorem classSize_earlyChildhood : classSizeCap .earlyChildhood = some 20 := by decide
theorem classSize_kindergarten : classSizeCap .kindergarten = some 30 := by decide
theorem classSize_fullDayKindergarten : classSizeCap .fullDayKindergarten = some 20 := by decide
theorem classSize_primaryNoIMC : classSizeCap .primarySecondaryOrOtherNoIMC = some 45 := by decide
/-- Literal reading of s.88(c): the 45 cap expressly excludes schools with an IMC. -/
theorem classSize_primaryWithIMC_unset : classSizeCap .primarySecondaryOrOtherWithIMC = none := by decide

-- ============================================================
-- Cap. 279A s.19 / s.28 / s.89A — other hard numeric rules
-- ============================================================

/-- s.19(1): roof playground — ≤ 60 students at one time under one teacher. -/
def roofPlaygroundCap : Nat := 60

/-- s.28: school workshop — ≤ 20 students at one time per teacher without approval. -/
def workshopPerTeacherCap : Nat := 20

/-- s.79: holiday notice to the Permanent Secretary before 15 August each year. -/
def holidayNoticeMonth : Nat := 8
def holidayNoticeDay : Nat := 15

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
