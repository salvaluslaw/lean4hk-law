# Lean 撰寫規矩（lean-conventions）

## 基本

- Lean 4.36.0，**零外部依賴**（沒有 Mathlib）。`lakefile.toml` 只有 `[[lean_lib]] name = "Lean4HKLaw"`。
- 所有 theorem 必須 kernel-checkable：`decide`、`omega`、`rfl`、`simp`、結構歸納或直接 term。
- 禁用：`sorry`、`admit`、`native_decide`、`axiom`、`@[extern]`、`implemented_by`、`unsafe`、`partial`。
- 唔好手改 `Audit.lean`：跑 `python scripts/gen_audit.py` 會枚舉所有 theorem 宣告並生成 `#print axioms`；
  `scripts/audit.py` 做 exact-set 檢查（漏／多一個都 fail）。

## 命名同 doc

- theorem 名：`cap279_no_dangling_internal_refs`、`appeal_day21_ok`、`sponsorCap_is_maximal`。
- L3 model 每個 `def` 上方 docstring 要寫：
  `Cap. 279 s.61 (version 2026-08-01): appeal notice within 21 days. Encoded model.`
- 唔好將解釋／裁量寫成 `def`；如必要（L4），要分開 `ReadingA`/`ReadingB` 並明示假設。

## 常用證明片段

```lean
-- 有限資料枚舉
theorem cap279E_status :
    capStatus? Lean4HKLaw.Generated.scopeCaps "279E" = some .repealed := by decide

-- 線性算術
theorem sponsorCap_is_maximal (n : Nat) :
    sponsorCap n * 100 ≤ 60 * n ∧ (sponsorCap n + 1) * 100 > 60 * n := by
  unfold sponsorCap
  omega

-- 明確 sum type（唔好用 Option.none 代表「唔適用／未建模」）
theorem classSize_primaryWithIMC_notApplicable :
    classSizeCap .primarySecondaryOrOtherWithIMC = .notApplicable := by decide

-- 期限要同時有上下限同邊界測試（通知前／當日／最後一日／超期一日）
def appealWithin21 (noticeDay appealDay : Nat) : Bool :=
  noticeDay ≤ appealDay && appealDay ≤ noticeDay + 21
theorem appeal_day_before_notice_out_of_time : appealWithin21 100 99 = false := by decide
theorem appeal_day0_same_day_ok : appealWithin21 100 100 = true := by decide
theorem appeal_day21_ok : appealWithin21 100 121 = true := by decide
theorem appeal_day22_out_of_time : appealWithin21 100 122 = false := by decide
```

## RuleAnchor 同 L3 界限

- 每條 L3 規則寫 `RuleAnchor`（`cap`、`provision`、`versionDate`）記低讀自邊個版本嘅官方文本。
- 常數定理（`aidedTeacherAgeLimit = 60`）只係 regression guard，唔證明法律正確；法律正確性要靠 anchor＋人手覆核（L5）。
- 唔好加純常數定理充數；優先做有 anchor、中英對照、涵蓋例外／許可嘅規則 IR。

## 大數據 `decide`

- `decide` 對幾百個 String 可能超過預設 recursion depth；喺檔案頂部加：
  ```lean
  set_option maxRecDepth 200000
  set_option maxHeartbeats 800000
  ```
- 如果慢到唔可行，將定理拆細（per-section / per-cap），唔好用 `native_decide`（會引入 `Lean.ofReduceBool` axiom）。

## Generated files

- `Lean4HKLaw/Generated/Data.lean`：`scopeCaps`、`cap<CAP>SectionsZh/En`、`cap<CAP>SectionsDetail`、
  `cap<CAP>InternalRefs`（只限 manifest `detail: true` 嘅 279/279A）。
- `Lean4HKLaw/Generated/Checks.lean`：theorem 期望值嚟自 `data/snapshot_manifest.json`（獨立經審核 manifest），
  唔係即場由 extracted JSON 生成；改快照要 `snapshot_manifest.py --accept`。
- 改生成邏輯：改 `scripts/gen_lean.py` → `python scripts/gen_lean.py` → `python scripts/gen_audit.py` → `lake build`。
  唔好直接改 `.lean` 生成檔（下次 regenerate 會覆蓋；CI 會 diff fail）。

## 加新 L3 module

1. 新增 `Lean4HKLaw/Rules/<Topic>.lean`，檔案最頂 `import Lean4HKLaw.Core`（如用 Core 類型），
   `namespace Lean4HKLaw.Rules.<Topic>`。
2. 喺 `Lean4HKLaw.lean` 加 `import Lean4HKLaw.Rules.<Topic>`。
3. 跑 `python scripts/gen_audit.py` 自動更新 `Audit.lean`（唔好手改）。
4. `lake build && python scripts/audit.py`。
