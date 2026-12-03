import ScalarBridge
import ScalarResidual
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace MathLab.PhaseNine.Partitions
open Finset

/-- Evaluate the marked set-partition row with a common upper limit on the marks. -/
noncomputable def markedValue (L n j : ℕ) (t : ℝ) : ℝ :=
  ∑ k ∈ range (L+1), (coefficient n j k : ℝ) * t^k

private theorem markedShift (L n j : ℕ) (hn : n<L) (hj : 0<j) (t : ℝ) :
    (∑ k ∈ range (L+1),
      ((if k=0 then 0 else coefficient n j (k-1) : ℕ) : ℝ)*t^k) =
      t * markedValue L n j t := by
  have ht : coefficient n j L = 0 :=
    coefficient_vanish n j L (lt_of_lt_of_le hn (Nat.le_mul_of_pos_right L hj))
  unfold markedValue
  rw [Finset.sum_range_succ' (f := fun k =>
       ((if k=0 then 0 else coefficient n j (k-1) : ℕ) : ℝ)*t^k)]
  simp only [Nat.add_eq_zero_iff, Nat.one_ne_zero, and_false, ite_false,
    Nat.add_sub_cancel, ite_true, Nat.cast_zero, zero_mul, add_zero]
  rw [Finset.sum_range_succ, ht]
  simp only [Nat.cast_zero, zero_mul, add_zero, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro k _
  rw [pow_succ]
  ring

/-- At every real mark the polynomial of actual labelled set partitions
satisfies the first-block recurrence with a single scalar multiplier. -/
theorem marked_first_block (L m j : ℕ) (hm : m<L) (hj : 0<j) (t : ℝ) :
    markedValue L (m+1) j t =
      ∑ h ∈ range (m+1), (m.choose h : ℝ) *
        ((if j ≤ h+1 then t else 1) * markedValue L (m-h) j t) := by
  unfold markedValue
  simp_rw [full_first_block m j, Nat.cast_sum, Nat.cast_mul, Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro h _
  simp_rw [mul_assoc]
  rw [← Finset.mul_sum]
  congr 1
  split_ifs with hlarge
  · exact markedShift L (m-h) j (by omega) hj t
  · simp

/-- Divide by label factorials and scale the variable. -/
noncomputable def scaledValue (L n j : ℕ) (t a : ℝ) : ℝ :=
  a^n / n.factorial * markedValue L n j t

private theorem choose_factor (m h : ℕ) (hh : h≤m) (a : ℝ) :
    (a^(m+1) / m.factorial) * m.choose h =
      (a^(h+1) / h.factorial) * (a^(m-h) / (m-h).factorial) := by
  have hf := Nat.choose_mul_factorial_mul_factorial hh
  have hfr : (m.choose h : ℝ) * h.factorial * (m-h).factorial = m.factorial := by
    exact_mod_cast hf
  have hp : a^(h+1) * a^(m-h) = a^(m+1) := by
    rw [← pow_add, show h+1+(m-h)=m+1 by omega]
  have h0 : (m.factorial : ℝ) ≠ 0 := by positivity
  have h1 : (h.factorial : ℝ) ≠ 0 := by positivity
  have h2 : ((m-h).factorial : ℝ) ≠ 0 := by positivity
  field_simp
  calc
    _ = a^(m+1) * ((m.choose h : ℝ)*h.factorial*(m-h).factorial) := by ring
    _ = (m.factorial : ℝ) * (a^(h+1)*a^(m-h)) := by rw [hfr, hp, mul_comm]
    _ = _ := by ring

/-- These are the exact coefficients to which the scalar residual theorem applies. -/
theorem scaled_marked_recurrence (L m j : ℕ) (hm : m<L) (hj : 0<j) (t a : ℝ) :
    (m+1:ℝ)*scaledValue L (m+1) j t a =
      ∑ h ∈ range (m+1), (a^(h+1)/h.factorial * (if j≤h+1 then t else 1)) *
        scaledValue L (m-h) j t a := by
  unfold scaledValue
  rw [marked_first_block L m j hm hj, Nat.factorial_succ, Nat.cast_mul, Nat.cast_add,
      Nat.cast_one]
  have hn : (m+1 : ℝ) ≠ 0 := by positivity
  have hf : (m.factorial : ℝ) ≠ 0 := by positivity
  rw [← mul_assoc, show (m+1:ℝ)*(a^(m+1)/((m+1)*m.factorial)) =
          a^(m+1)/m.factorial by field_simp, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro h hh
  have hle : h≤m := Nat.lt_succ_iff.mp (Finset.mem_range.mp hh)
  rw [← mul_assoc, choose_factor m h hle]
  ring

#print axioms marked_first_block
#print axioms scaled_marked_recurrence
end MathLab.PhaseNine.Partitions
