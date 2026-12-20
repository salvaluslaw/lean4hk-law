import Lean4HKLaw.Core
import Lean4HKLaw.Generated.Data

/-! # Generated kernel checks (do not edit — run scripts/gen_lean.py)

Expected values in this file come from `data/snapshot_manifest.json`, the
reviewed snapshot manifest — *not* from the freshly extracted corpus. If
the official text drifts, these `decide` theorems fail the build.
-/

namespace Lean4HKLaw.Generated.Checks
open Lean4HKLaw

set_option maxRecDepth 200000
set_option maxHeartbeats 800000

/-- 10 phase-1 instruments in the reviewed manifest. -/
theorem scopeCaps_count : Lean4HKLaw.Generated.scopeCaps.length = 10 := by decide
theorem cap279_status : capStatus? Lean4HKLaw.Generated.scopeCaps "279" = some .inForce := by decide
theorem cap279A_status : capStatus? Lean4HKLaw.Generated.scopeCaps "279A" = some .inForce := by decide
theorem cap279B_status : capStatus? Lean4HKLaw.Generated.scopeCaps "279B" = some .inForce := by decide
theorem cap279C_status : capStatus? Lean4HKLaw.Generated.scopeCaps "279C" = some .inForce := by decide
theorem cap279D_status : capStatus? Lean4HKLaw.Generated.scopeCaps "279D" = some .inForce := by decide
theorem cap279E_status : capStatus? Lean4HKLaw.Generated.scopeCaps "279E" = some .repealed := by decide
theorem cap279F_status : capStatus? Lean4HKLaw.Generated.scopeCaps "279F" = some .inForce := by decide
theorem cap1_status : capStatus? Lean4HKLaw.Generated.scopeCaps "1" = some .inForce := by decide
theorem cap221_status : capStatus? Lean4HKLaw.Generated.scopeCaps "221" = some .inForce := by decide
theorem cap486_status : capStatus? Lean4HKLaw.Generated.scopeCaps "486" = some .inForce := by decide

theorem cap279_section_count_zh : Lean4HKLaw.Generated.cap279SectionsZh.length = 165 := by decide
theorem cap279_section_count_en : Lean4HKLaw.Generated.cap279SectionsEn.length = 165 := by decide
theorem cap279_zh_en_section_parity : Lean4HKLaw.Generated.cap279SectionsZh = Lean4HKLaw.Generated.cap279SectionsEn := by decide
/-- Repealed sections of Cap 279 accepted in the snapshot manifest. -/
theorem cap279_repealed_sections : (Lean4HKLaw.Generated.cap279SectionsDetail.filter Section.isRepealed).map Section.num = ["4", "7", "7A", "23", "24", "25", "26", "68", "69", "70", "75", "76", "77"] := by decide
theorem cap279_internal_ref_count : Lean4HKLaw.Generated.cap279InternalRefs.length = 215 := by decide
theorem cap279_no_dangling_internal_refs : danglingTargets (Lean4HKLaw.Generated.cap279SectionsDetail.map Section.num) Lean4HKLaw.Generated.cap279InternalRefs = [] := by decide
theorem cap279_no_repealed_internal_targets : repealedTargets Lean4HKLaw.Generated.cap279SectionsDetail Lean4HKLaw.Generated.cap279InternalRefs = [] := by decide

theorem cap279A_section_count_zh : Lean4HKLaw.Generated.cap279ASectionsZh.length = 115 := by decide
theorem cap279A_section_count_en : Lean4HKLaw.Generated.cap279ASectionsEn.length = 115 := by decide
theorem cap279A_zh_en_section_parity : Lean4HKLaw.Generated.cap279ASectionsZh = Lean4HKLaw.Generated.cap279ASectionsEn := by decide
/-- Repealed sections of Cap 279A accepted in the snapshot manifest. -/
theorem cap279A_repealed_sections : (Lean4HKLaw.Generated.cap279ASectionsDetail.filter Section.isRepealed).map Section.num = ["59", "71", "72", "73", "74", "89", "95", "99", "103"] := by decide
theorem cap279A_internal_ref_count : Lean4HKLaw.Generated.cap279AInternalRefs.length = 16 := by decide
theorem cap279A_no_dangling_internal_refs : danglingTargets (Lean4HKLaw.Generated.cap279ASectionsDetail.map Section.num) Lean4HKLaw.Generated.cap279AInternalRefs = [] := by decide
theorem cap279A_no_repealed_internal_targets : repealedTargets Lean4HKLaw.Generated.cap279ASectionsDetail Lean4HKLaw.Generated.cap279AInternalRefs = [] := by decide

theorem cap279B_section_count_zh : Lean4HKLaw.Generated.cap279BSectionsZh.length = 2 := by decide
theorem cap279B_section_count_en : Lean4HKLaw.Generated.cap279BSectionsEn.length = 2 := by decide

theorem cap279C_section_count_zh : Lean4HKLaw.Generated.cap279CSectionsZh.length = 23 := by decide
theorem cap279C_section_count_en : Lean4HKLaw.Generated.cap279CSectionsEn.length = 23 := by decide

theorem cap279D_section_count_zh : Lean4HKLaw.Generated.cap279DSectionsZh.length = 22 := by decide
theorem cap279D_section_count_en : Lean4HKLaw.Generated.cap279DSectionsEn.length = 22 := by decide

theorem cap279E_section_count_zh : Lean4HKLaw.Generated.cap279ESectionsZh.length = 3 := by decide
theorem cap279E_section_count_en : Lean4HKLaw.Generated.cap279ESectionsEn.length = 3 := by decide

theorem cap279F_section_count_zh : Lean4HKLaw.Generated.cap279FSectionsZh.length = 7 := by decide
theorem cap279F_section_count_en : Lean4HKLaw.Generated.cap279FSectionsEn.length = 7 := by decide

theorem cap1_section_count_zh : Lean4HKLaw.Generated.cap1SectionsZh.length = 121 := by decide
theorem cap1_section_count_en : Lean4HKLaw.Generated.cap1SectionsEn.length = 121 := by decide

theorem cap221_section_count_zh : Lean4HKLaw.Generated.cap221SectionsZh.length = 266 := by decide
theorem cap221_section_count_en : Lean4HKLaw.Generated.cap221SectionsEn.length = 266 := by decide

theorem cap486_section_count_zh : Lean4HKLaw.Generated.cap486SectionsZh.length = 124 := by decide
theorem cap486_section_count_en : Lean4HKLaw.Generated.cap486SectionsEn.length = 124 := by decide
theorem cap486_zh_en_section_parity : Lean4HKLaw.Generated.cap486SectionsZh = Lean4HKLaw.Generated.cap486SectionsEn := by decide
/-- Repealed sections of Cap 486 accepted in the snapshot manifest. -/
theorem cap486_repealed_sections : (Lean4HKLaw.Generated.cap486SectionsDetail.filter Section.isRepealed).map Section.num = ["34"] := by decide
theorem cap486_internal_ref_count : Lean4HKLaw.Generated.cap486InternalRefs.length = 112 := by decide
theorem cap486_no_dangling_internal_refs : danglingTargets (Lean4HKLaw.Generated.cap486SectionsDetail.map Section.num) Lean4HKLaw.Generated.cap486InternalRefs = [] := by decide
theorem cap486_no_repealed_internal_targets : repealedTargets Lean4HKLaw.Generated.cap486SectionsDetail Lean4HKLaw.Generated.cap486InternalRefs = [] := by decide

end Lean4HKLaw.Generated.Checks
