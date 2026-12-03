import MarkedScalar

namespace MathLab.PhaseNine.Partitions
open Finset

set_option maxHeartbeats 25000

/-- Mark one of the large blocks and then remove the whole block.
The other k marks stay on the remaining n-h labels. -/
theorem pointed_coefficient (n j k : ℕ) (hj : 0<j) :
    coefficient n j (k+1) * (k+1) =
      ∑ h ∈ range (n+1), n.choose h *
        (if j≤h then coefficient (n-h) j k else 0) := by
  classical
  by_cases hn : n<j
  · have hw : n < (k+1)*j :=
      lt_of_lt_of_le hn (Nat.le_mul_of_pos_left j (Nat.succ_pos k))
    rw [coefficient_vanish n j (k+1) hw, zero_mul]
    symm
    apply Finset.sum_eq_zero
    intro h hh
    have ht := Finset.mem_range.mp hh
    simp only [if_neg (show ¬j≤h by omega), mul_zero]
  · let a := fun h => n.choose h * (if j≤h+1 then coefficient (n-h) j k
                                      else coefficient (n-h) j (k+1))
    have hfull : coefficient (n+1) j (k+1) = ∑ h ∈ range (n+1), a h := by
      simpa only [a, Nat.add_one_ne_zero, ite_false, Nat.add_sub_cancel] using
        full_first_block n j (k+1)
    have hshort : coefficient (n+1) j (k+1) =
        coefficient n j (k+1)*(k+1) + ∑ h ∈ range j, a h := by
      simpa only [a, Nat.add_one_ne_zero, ite_false, Nat.add_sub_cancel] using
        binomial_recurrence n j (k+1) hj
    have small : ((range (n+1)).filter fun h => h<j) = range j := by
      ext h
      simp only [Finset.mem_filter, Finset.mem_range]
      omega
    have split := Finset.sum_filter_add_sum_filter_not (range (n+1)) (fun h => h<j) a
    rw [small, ← hfull, hshort, Nat.add_comm (coefficient n j (k+1)*(k+1))] at split
    have he := Nat.add_left_cancel split
    rw [← he, Finset.sum_filter]
    apply Finset.sum_congr rfl
    intro h _
    by_cases hh : j≤h
    · simp only [if_pos hh, not_lt.mpr hh, not_false_eq_true, ite_true, a,
                 if_pos (show j≤h+1 by omega)]
    · simp [a,hh,Nat.lt_of_not_ge hh]

#print axioms pointed_coefficient

/-- Coefficients after d formal differentiations in the mark. -/
noncomputable def jetCoefficient (n j : ℕ) : ℕ → ℕ → ℕ
  | 0, k => coefficient n j k
  | d+1, k => jetCoefficient n j d (k+1)*(k+1)

theorem pointed_jet (n j d k : ℕ) (hj : 0<j) :
    jetCoefficient n j (d+1) k = ∑ h ∈ range (n+1),
      n.choose h * (if j≤h then jetCoefficient (n-h) j d k else 0) := by
  induction d generalizing k with
  | zero => exact pointed_coefficient n j k hj
  | succ d ih =>
    rw [jetCoefficient, ih, Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro h _
    by_cases hl : j≤h
    · simp only [if_pos hl,jetCoefficient, mul_assoc]
    · simp [hl]

#print axioms pointed_jet

noncomputable def jetValue (L n j d : ℕ) (t : ℝ) : ℝ :=
  ∑ k ∈ range (L+1), (jetCoefficient n j d k : ℝ)*t^k

/-- Each mark derivative introduces a convolution by the large-block series.
This identity has no mark cutoff error, for all derivative orders d. -/
theorem pointed_value (L n j d : ℕ) (hj : 0<j) (t : ℝ) :
    jetValue L n j (d+1) t = ∑ h ∈ range (n+1), (n.choose h : ℝ) *
      (if j≤h then jetValue L (n-h) j d t else 0) := by
  unfold jetValue
  simp_rw [pointed_jet n j d _ hj, Nat.cast_sum, Nat.cast_mul, Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro h _
  simp_rw [mul_assoc]
  rw [← Finset.mul_sum]
  by_cases hi : j≤h <;> simp [hi]

#print axioms pointed_value
end MathLab.PhaseNine.Partitions
