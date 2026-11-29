import MathLab.PartitionCounterexample.Arithmetic
import MathLab.PartitionCounterexample.RealZeroTests
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace PartitionCounterexample
open Polynomial

noncomputable def polynomial : List Nat → ℝ[X]
  | [] => 0
  | c :: cs => C (c : ℝ) + X * polynomial cs

private theorem jet_spec (cs : List Nat) :
    ((jet cs).value : ℝ) = ((jet cs).den : ℝ) * (polynomial cs).eval (-1 / 2) ∧
    ((jet cs).first : ℝ) = ((jet cs).den : ℝ) * (polynomial cs).derivative.eval (-1 / 2) ∧
    ((jet cs).second : ℝ) = ((jet cs).den : ℝ) *
      (polynomial cs).derivative.derivative.eval (-1 / 2) := by
  induction cs with
  | nil => simp [jet, polynomial]
  | cons c cs ih =>
    obtain ⟨hv, hd, hdd⟩ := ih
    simp only [jet, polynomial, derivative_add, derivative_C, derivative_mul,
      derivative_X, zero_add, one_mul, eval_add, eval_C, eval_mul, eval_X]
    push_cast
    rw [hv, hd, hdd]
    constructor
    · ring
    constructor <;> ring

/-- A true integer comparison for a row is a certificate of a non-real root. -/
theorem not_splits_of_fails (n : Nat) (failure : rowFails n = true) :
    ¬ (polynomial (coefficients n)).Splits := by
  let t := jet (coefficients n)
  have hInt : 5 * t.first ^ 2 < t.value * t.second := of_decide_eq_true failure
  have hReal : (5 : ℝ) * (t.first : ℝ) ^ 2 < (t.value : ℝ) * (t.second : ℝ) := by
    exact_mod_cast hInt
  obtain ⟨hv, hd, hdd⟩ := jet_spec (coefficients n)
  dsimp [t] at hReal
  rw [hv, hd, hdd] at hReal
  apply RealZeroTests.not_splits_of_row_test _ (-1 / 2)
  by_contra! h
  have hprod := mul_nonneg (sq_nonneg ((jet (coefficients n)).den : ℝ)) (sub_nonneg.mpr h)
  nlinarith only [hprod, hReal]

end PartitionCounterexample
