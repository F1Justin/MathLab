import MarkedJets
import MathLab.PartitionCounterexample.Horner
import Mathlib.Algebra.Polynomial.Eval.Degree

namespace MathLab.PhaseNine.Partitions
open PartitionCounterexample Polynomial

private theorem hornerCoefficient (cs : List ℕ) (k : ℕ) :
    (polynomial cs).coeff k = ((cs[k]?).getD 0 : ℕ) := by
  induction cs generalizing k with
  | nil => simp [polynomial]
  | cons c cs ih =>
    cases k <;> simp [polynomial, coeff_X_mul, coeff_X_mul_zero, ih]

/-- Coefficients of every mark derivative of the original executable polynomial. -/
theorem original_jet_coefficient (n d k : ℕ) :
    ((Polynomial.derivative^[d]) (polynomial (coefficients n))).coeff k =
      (jetCoefficient n 9 d k : ℝ) := by
  induction d generalizing k with
  | zero =>
    simp only [Function.iterate_zero_apply, jetCoefficient,hornerCoefficient,
      executable_labelled_counts, List.getElem?_map, List.getElem?_range]
    by_cases hk : k<n/9+1
    · simp [hk]
    · have bound : n<k*9 := by omega
      simp [hk,coefficient_vanish n 9 k bound]
  | succ d ih =>
    rw [Function.iterate_succ_apply',coeff_derivative, ih]
    simp [jetCoefficient,Nat.cast_mul]

private theorem outsideJet (n d k : ℕ) (hk : n/9<k) : jetCoefficient n 9 d k=0 := by
  induction d generalizing k with
  | zero => exact coefficient_vanish n 9 k (by omega)
  | succ d ih =>
    rw [jetCoefficient, ih (k+1) (by omega),zero_mul]

/-- The scalar convolution addresses the true d-th derivative, including
the value, slope and curvature used in the Laguerre certificate at n=18420. -/
theorem original_jet_value (n L d : ℕ) (hL : n/9≤L) (t : ℝ) :
    ((Polynomial.derivative^[d]) (polynomial (coefficients n))).eval t =
      jetValue L n 9 d t := by
  have he : ((Polynomial.derivative^[d]) (polynomial (coefficients n))).natDegree ≤ L := by
    apply Polynomial.natDegree_le_iff_coeff_eq_zero.mpr
    intro k hk
    rw [original_jet_coefficient, outsideJet n d k (by omega), Nat.cast_zero]
  rw [Polynomial.eval_eq_sum_range' (Nat.lt_succ_of_le he) t]
  simp only [jetValue,original_jet_coefficient]

#print axioms original_jet_coefficient
#print axioms original_jet_value
end MathLab.PhaseNine.Partitions
