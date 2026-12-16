/-!
# Lean4HKLaw.Core

Shared types for the Hong Kong teaching-law formalisation.

Nothing in this file interprets the law. It only gives names to the
structural objects that the rest of the project reasons about:

* `Cap`      — an instrument in the Hong Kong e-Legislation (HKeL) corpus
* `Section`  — a section / regulation of an instrument, with the status
               recorded in the official XML (`reason="inEffect"` / `"repealed"`)
* `RefEdge`  — a parsed internal cross-reference ("第 25 條" / "section 25")

`danglingTargets` and `repealedTargets` are the kernel-checkable core of
the HK-D1 / HK-D2 citation audit. They are pure functions over the pinned
data in `Lean4HKLaw.Generated.Data`.
-/
namespace Lean4HKLaw

inductive Status where
  | inForce
  | repealed
  | notYetInEffect
  | omitted
  | unknown
  deriving DecidableEq, Repr

def Status.label : Status → String
  | .inForce => "InEffect"
  | .repealed => "NoLongerInEffect"
  | .notYetInEffect => "NotYetInEffect"
  | .omitted => "Omitted"
  | .unknown => "Unknown"

structure Cap where
  id : String         -- Cap number, e.g. "279", "279A"
  titleEn : String
  titleZh : String
  status : Status
  versionDate : String
  deriving DecidableEq, Repr

structure Section where
  cap : String
  num : String        -- section number as printed, e.g. "40AL", "279A-s88"
  heading : String
  reason : String     -- "inEffect" | "repealed" | ""
  startPeriod : String
  deriving DecidableEq, Repr

/-- A section is repealed when the official XML marks `reason="repealed"`. -/
def Section.isRepealed (s : Section) : Bool := s.reason == "repealed"

/-- Parsed internal reference edge: section `sourceSec` cites section `target`. -/
structure RefEdge where
  sourceSec : String
  target : String
  deriving DecidableEq, Repr

/-- Provenance anchor attached to an L3 encoded rule: instrument, provision and
pinned version date of the official text the encoding was read from. -/
structure RuleAnchor where
  cap : String
  provision : String
  versionDate : String
  deriving DecidableEq, Repr

/-- Targets that do not exist in the instrument's section census. -/
def danglingTargets (sectionNums : List String) (edges : List RefEdge) : List RefEdge :=
  edges.filter (fun e => !sectionNums.contains e.target)

/-- Targets that exist but are marked repealed in the current consolidated text. -/
def repealedTargets (sections : List Section) (edges : List RefEdge) : List RefEdge :=
  edges.filter (fun e => sections.any (fun s => s.num == e.target && s.isRepealed))

/-- Look up an instrument's status in a census table. -/
def capStatus? (caps : List Cap) (id : String) : Option Status :=
  (caps.find? (fun c => c.id == id)).map (fun c => c.status)

def Cap.isInForce (c : Cap) : Bool := c.status == .inForce

end Lean4HKLaw
