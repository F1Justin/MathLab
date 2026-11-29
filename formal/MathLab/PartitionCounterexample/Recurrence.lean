import MathLab.PartitionCounterexample.Arithmetic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.IntervalCases

namespace PartitionCounterexample

theorem binomial_eq_choose (m k : ℕ) : binomial m k = m.choose k := by
  induction k with
  | zero => simp [binomial]
  | succ k ih =>
    rw [binomial, ih, ← Nat.choose_succ_right_eq, Nat.mul_div_cancel _ (Nat.succ_pos k)]

/-- Coefficient of degree k obtained by distinguishing the block of the new
element. For h from 1 to 7 the block gains no mark. For h = 8 it gains one. -/
def coefficientStep (m : ℕ) (r : Array Row) (k : ℕ) : ℕ :=
  (k+1) * r[8]!.getD k 0 + m * r[7]!.getD k 0 +
  m.choose 2 * r[6]!.getD k 0 + m.choose 3 * r[5]!.getD k 0 +
  m.choose 4 * r[4]!.getD k 0 + m.choose 5 * r[3]!.getD k 0 +
  m.choose 6 * r[2]!.getD k 0 + m.choose 7 * r[1]!.getD k 0 +
  (if k = 0 then 0 else m.choose 8 * r[0]!.getD (k-1) 0)

theorem nextRow_eq (m : ℕ) (r : Array Row) :
    nextRow m r = ((List.range ((m+1)/9+1)).map (coefficientStep m r)).toArray := by
  simp [nextRow, coefficientStep, Std.Legacy.Range.forIn_eq_forIn_range',
    List.forIn_pure_yield_eq_foldl, binomial_eq_choose, Std.Legacy.Range.size,
    List.range_eq_range']

/-- The ordinary nine-row history of an arbitrary sequence. Negative indices
are empty, and slot eight is the current row. -/
def history (C : ℕ → Row) (m : ℕ) : Array Row :=
  Array.ofFn (n := 9) fun i => if 8 ≤ m+i.val then C (m+i.val-8) else #[]

private theorem history_zero (C : ℕ → Row) (h : C 0 = #[1]) :
    history C 0 = initialRows := by
  apply Array.ext
  · simp [history, initialRows]
  · intro i h₁ h₂
    have hi : i < 9 := by simpa [history] using h₁
    interval_cases i <;> simp [history, initialRows, Array.getElem_push, h]

private theorem history_succ (C : ℕ → Row) (m : ℕ) :
    history C (m+1) = ((history C m).extract 1 9).push (C (m+1)) := by
  apply Array.ext
  · simp [history]
  · intro i h₁ h₂
    have hi : i < 9 := by simpa [history] using h₁
    by_cases h : i < 8
    · simp [history, Array.getElem_push, h, Nat.add_comm, Nat.add_left_comm]
    · have : i = 8 := by omega
      subst i
      simp [history, Array.getElem_push]

/-- The executable rows agree with *every* coefficient sequence satisfying
the initial row and the labelled-partition recurrence using Nat.choose. -/
theorem coefficients_of_recurrence (C : ℕ → Row) (h0 : C 0 = #[1])
    (hs : ∀ m, C (m+1) = ((List.range ((m+1)/9+1)).map (coefficientStep m (history C m))).toArray)
    (n : ℕ) : coefficients n = (C n).toList := by
  have hw : ∀ m, window m = history C m := by
    intro m
    induction m with
    | zero => exact (history_zero C h0).symm
    | succ m ih => rw [window, ih, history_succ, hs m, nextRow_eq]
  simp [coefficients, hw, history]

end PartitionCounterexample
