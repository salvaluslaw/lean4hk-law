/-!
# Lean4HKLaw.Ladder — 五層形式化階梯（五層 + 一層明示在 Lean kernel 之外）

Adapted from the five-level ladder used by `lean-mexican-law` and the
epistemic discipline of `polish-law-lean` / `lawlean`.

| Level | Name            | What Lean checks                                   | In kernel |
|-------|-----------------|----------------------------------------------------|-----------|
| L0    | Corpus          | SHA-256 pinned official XML/JSON (no Lean)          | no        |
| L1    | Census          | Instruments, sections, version dates, statuses      | yes       |
| L2    | Citation graph  | Internal/external references resolve; repealed refs | yes       |
| L3    | Executable rules| Numeric thresholds, deadlines, penalties, quorums   | yes       |
| L4    | Reasoning model | Explicit-assumption models of statutory reasoning   | yes       |
| L5    | Outside kernel  | Facts, discretion, case law, authority, open texture| NO        |

L5 is deliberately *outside* the kernel. Lean proves properties of the
encoded model; it never decides a lawsuit or gives legal advice.
-/
namespace Lean4HKLaw

inductive Level where
  | L0_corpus
  | L1_census
  | L2_citation
  | L3_rules
  | L4_reasoning
  | L5_outside
  deriving DecidableEq, Repr

/-- Which levels are intended to be machine-checked inside the Lean kernel. -/
def inKernel : Level → Bool
  | .L0_corpus => false
  | .L1_census => true
  | .L2_citation => true
  | .L3_rules => true
  | .L4_reasoning => true
  | .L5_outside => false

def Level.name : Level → String
  | .L0_corpus => "L0 corpus (pinned, outside Lean)"
  | .L1_census => "L1 structural census"
  | .L2_citation => "L2 citation integrity"
  | .L3_rules => "L3 executable statutory rules"
  | .L4_reasoning => "L4 explicit-assumption reasoning models"
  | .L5_outside => "L5 facts, discretion, precedent, authority (outside kernel)"

theorem kernel_boundary_L5 : inKernel .L5_outside = false := by decide
theorem kernel_boundary_L0 : inKernel .L0_corpus = false := by decide
theorem kernel_L1 : inKernel .L1_census = true := by decide
theorem kernel_L2 : inKernel .L2_citation = true := by decide
theorem kernel_L3 : inKernel .L3_rules = true := by decide
theorem kernel_L4 : inKernel .L4_reasoning = true := by decide

end Lean4HKLaw
