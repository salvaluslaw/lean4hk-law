import Lean4HKLaw

/-!
# Audit.lean — axiom audit for every public theorem

`scripts/audit.py` runs `lake env lean Audit.lean` and fails if any theorem
rests on anything beyond Lean's three standard axioms
(`propext`, `Classical.choice`, `Quot.sound`), or on no axioms at all.

Zero-trust rules enforced by the same script (lexical scan of all `.lean`):
no `sorry`, `admit`, `native_decide`, custom `axiom`, `@[extern`, `implemented_by`,
`unsafe`, `partial`.
-/

-- Ladder / kernel boundary
#print axioms Lean4HKLaw.kernel_boundary_L5
#print axioms Lean4HKLaw.kernel_boundary_L0
#print axioms Lean4HKLaw.kernel_L1
#print axioms Lean4HKLaw.kernel_L2
#print axioms Lean4HKLaw.kernel_L3
#print axioms Lean4HKLaw.kernel_L4

-- L3 statutory rules — Cap. 221 Schedule 8 fine levels
#print axioms Lean4HKLaw.Rules.Education.fineLevel_1
#print axioms Lean4HKLaw.Rules.Education.fineLevel_2
#print axioms Lean4HKLaw.Rules.Education.fineLevel_3
#print axioms Lean4HKLaw.Rules.Education.fineLevel_4
#print axioms Lean4HKLaw.Rules.Education.fineLevel_5
#print axioms Lean4HKLaw.Rules.Education.fineLevel_6
#print axioms Lean4HKLaw.Rules.Education.fineLevel_7_none

-- L3 statutory rules — Cap. 279 appeals
#print axioms Lean4HKLaw.Rules.Education.appeal_day21_ok
#print axioms Lean4HKLaw.Rules.Education.appeal_day22_out_of_time
#print axioms Lean4HKLaw.Rules.Education.further_appeal_day14_ok
#print axioms Lean4HKLaw.Rules.Education.further_appeal_day15_late
#print axioms Lean4HKLaw.Rules.Education.appeal_board_composition
#print axioms Lean4HKLaw.Rules.Education.teacher_quorum_feasible
#print axioms Lean4HKLaw.Rules.Education.teacher_quorum_not_whole_board
#print axioms Lean4HKLaw.Rules.Education.hearing_notice_14

-- L3 statutory rules — Cap. 279 s.40AL sponsor ceiling
#print axioms Lean4HKLaw.Rules.Education.sponsorCap_is_maximal
#print axioms Lean4HKLaw.Rules.Education.sponsorCap_9
#print axioms Lean4HKLaw.Rules.Education.sponsorCap_15
#print axioms Lean4HKLaw.Rules.Education.sponsorCap_16

-- L3 statutory rules — Cap. 279 s.58A, s.30, Cap. 279A s.88/s.19/s.28/s.89A/s.79
#print axioms Lean4HKLaw.Rules.Education.s58A_age_limit
#print axioms Lean4HKLaw.Rules.Education.manager_age_thresholds
#print axioms Lean4HKLaw.Rules.Education.classSize_earlyChildhood
#print axioms Lean4HKLaw.Rules.Education.classSize_kindergarten
#print axioms Lean4HKLaw.Rules.Education.classSize_fullDayKindergarten
#print axioms Lean4HKLaw.Rules.Education.classSize_primaryNoIMC
#print axioms Lean4HKLaw.Rules.Education.classSize_primaryWithIMC_unset
#print axioms Lean4HKLaw.Rules.Education.roof_gt_workshop

-- L3 statutory rules — penalty tiers
#print axioms Lean4HKLaw.Rules.Education.s87_1_above_level6
#print axioms Lean4HKLaw.Rules.Education.s87_2_is_level6
#print axioms Lean4HKLaw.Rules.Education.s87_3_is_level5
#print axioms Lean4HKLaw.Rules.Education.s87_3A_is_level3

-- Generated kernel checks — scope census
#print axioms Lean4HKLaw.Generated.Checks.scopeCaps_count
#print axioms Lean4HKLaw.Generated.Checks.cap279_status
#print axioms Lean4HKLaw.Generated.Checks.cap279E_status
#print axioms Lean4HKLaw.Generated.Checks.cap221_status

-- Generated kernel checks — Cap. 279 census and citation graph
#print axioms Lean4HKLaw.Generated.Checks.cap279_section_count_zh
#print axioms Lean4HKLaw.Generated.Checks.cap279_section_count_en
#print axioms Lean4HKLaw.Generated.Checks.cap279_zh_en_section_parity
#print axioms Lean4HKLaw.Generated.Checks.cap279_repealed_sections
#print axioms Lean4HKLaw.Generated.Checks.cap279_no_dangling_internal_refs
#print axioms Lean4HKLaw.Generated.Checks.cap279_no_repealed_internal_targets

-- Generated kernel checks — Cap. 279A census and citation graph
#print axioms Lean4HKLaw.Generated.Checks.cap279A_section_count_zh
#print axioms Lean4HKLaw.Generated.Checks.cap279A_section_count_en
#print axioms Lean4HKLaw.Generated.Checks.cap279A_zh_en_section_parity
#print axioms Lean4HKLaw.Generated.Checks.cap279A_repealed_sections
#print axioms Lean4HKLaw.Generated.Checks.cap279A_no_dangling_internal_refs
#print axioms Lean4HKLaw.Generated.Checks.cap279A_no_repealed_internal_targets
