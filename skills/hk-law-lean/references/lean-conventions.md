# Lean 撰寫規矩（lean-conventions）

## 基本

- Lean 4.36.0，**零外部依賴**（沒有 Mathlib）。`lakefile.toml` 只有 `[[lean_lib]] name = "Lean4HKLaw"`。
- 所有 theorem 必須 kernel-checkable：`decide`、`omega`、`rfl`、`simp`、結構歸納或直接 term。
- 禁用：`sorry`、`admit`、`native_decide`、`axiom`、`@[extern]`、`implemented_by`、`unsafe`、`partial`。
- 每個 public theorem 要加入 `Audit.lean` 嘅 `#print axioms Lean4HKLaw...<name>`。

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

-- 選項值
theorem classSize_primaryWithIMC_unset :
    classSizeCap .primarySecondaryOrOtherWithIMC = none := by decide
```

## 大數據 `decide`

- `decide` 對幾百個 String 可能超過預設 recursion depth；喺檔案頂部加：
  ```lean
  set_option maxRecDepth 200000
  set_option maxHeartbeats 800000
  ```
- 如果慢到唔可行，將定理拆細（per-section / per-cap），唔好用 `native_decide`（會引入 `Lean.ofReduceBool` axiom）。

## Generated files

- `Lean4HKLaw/Generated/Data.lean`：`scopeCaps`、`cap<CAP>SectionsZh/En`、`cap<CAP>SectionsDetail`、
  `cap<CAP>InternalRefs`（只限 279/279A）。
- `Lean4HKLaw/Generated/Checks.lean`：theorem list 由 `scripts/gen_lean.py` 決定。
- 改生成邏輯：改 `scripts/gen_lean.py` → `python scripts/gen_lean.py` → `lake build`。
  唔好直接改 `.lean` 生成檔（下次 regenerate 會覆蓋）。

## 加新 L3 module

1. 新增 `Lean4HKLaw/Rules/<Topic>.lean`，`namespace Lean4HKLaw.Rules.<Topic>`。
2. 喺 `Lean4HKLaw.lean` 加 `import Lean4HKLaw.Rules.<Topic>`。
3. 喺 `Audit.lean` 加 `#print axioms`。
4. `lake build && python scripts/audit.py`。
