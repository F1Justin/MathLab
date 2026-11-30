import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathLab

/-- At a zero of the updated lower polynomial, the interlacing sign is exactly
the sampled Turán sign. `slope` is the derivative of the updated lower polynomial.
The pole calculation in the written proof supplies `orientation`. -/
theorem sampledTuranSign {t a b U L D slope : ℝ}
    (point : t < 1) (anchor : L + b * (1-t) * D = 0)
    (orientation : L * slope < 0) :
    (U + a * (1-t) * L) * slope < 0 ↔ 0 < a * L^2 - b * U * D := by
  have Lne : L ≠ 0 := by
    intro zero
    simp [zero] at orientation
  have positive : 0 < 1-t := by linarith
  have rearranged : L = -(b * (1-t) * D) := by linarith only [anchor]
  have mixed : L * U = -(1-t) * (b * U * D) := by rw [rearranged]; ring
  have product :
      L^2 * ((U + a * (1-t) * L) * slope) =
        (L * slope) * ((1-t) * (a * L^2 - b * U * D)) := by
    calc
      _ = (L * slope) * (L * U + (1-t) * (a * L^2)) := by ring
      _ = _ := by rw [mixed]; ring
  have square : 0 < L^2 := sq_pos_of_ne_zero Lne
  constructor
  · intro left
    have negative := mul_neg_of_pos_of_neg square left
    rw [product] at negative
    by_contra! nonpositive
    have inner := mul_nonpos_of_nonneg_of_nonpos positive.le nonpositive
    exact (not_lt_of_ge (mul_nonneg_of_nonpos_of_nonpos orientation.le inner)) negative
  · intro right
    have negative := mul_neg_of_neg_of_pos orientation (mul_pos positive right)
    rw [← product] at negative
    by_contra! nonnegative
    exact (not_lt_of_ge (mul_nonneg square.le nonnegative)) negative

#print axioms sampledTuranSign

end MathLab
