import ActualScalarRecurrence
import RowMaskSemantics

namespace MathLab.PhaseTen.Actual
open Finset Packets BlockConvolution

private theorem absolute_cast (z : ℤ) : |(z:ℝ)|=(z.natAbs:ℝ) := by
  cases z <;> simp [Int.negSucc_eq]

private theorem real_abs_bound (z : ℤ) (C : ℕ) (h : z.natAbs≤C) :
    |(z:ℝ)|≤(C:ℝ) := by
  rw [absolute_cast]
  exact_mod_cast h

private theorem real_limit (z d : ℤ) (hd : 0≤d) (h : z.natAbs<d.toNat) :
    |(z:ℝ)|≤(d:ℝ) :=
  (real_abs_bound z d.toNat h.le).trans_eq
    ((nat_int_real d.toNat).symm.trans (congrArg (fun v : ℤ => (v:ℝ)) (Int.toNat_of_nonneg hd)))

private theorem shifted_convolution (m : ℕ) (a v : ℕ → ℤ) (base : a 0=0) :
    ((convolution a v (m+1) : ℤ):ℝ) =
      ∑ h ∈ range (m+1), (a (h+1):ℝ)*(v (m-h):ℝ) := by
  unfold convolution
  rw [sum_range_succ']
  simp only [base, zero_mul, add_zero, Nat.add_sub_add_right, Int.cast_sum, Int.cast_mul]

private theorem succ_cast (m : ℕ) : (((m+1:ℕ):ℤ):ℝ)=(m:ℝ)+1 :=
  (nat_int_real (m+1)).trans (by rw [Nat.cast_add, Nat.cast_one])

private theorem cast_step (m : ℕ) (a p r : ℕ → ℤ) (s d : ℤ) (dpos : 0≤d)
    (a0 : a 0=0)
    (bounds : (s*((m+1:ℕ):ℤ)*p (m+1)-convolution a p (m+1)).natAbs<d.toNat ∧
      2*d≤s*((m+1:ℕ):ℤ)*r (m+1)-
        convolution (fun i => Int.ofNat (a i).natAbs) r (m+1)) :
    |(s:ℝ)*(m+1:ℝ)*(p (m+1):ℝ)-
      ∑ h ∈ range (m+1), (a (h+1):ℝ)*(p (m-h):ℝ)|≤(d:ℝ) ∧
    (∑ h ∈ range (m+1), |(a (h+1):ℝ)| * (r (m-h):ℝ))+2*(d:ℝ) ≤
      (s:ℝ)*(m+1:ℝ)*(r (m+1):ℝ) := by
  constructor
  · have h := real_limit _ d dpos bounds.1
    simpa only [Int.cast_sub, Int.cast_mul, succ_cast, Int.cast_add, Int.cast_natCast,
      Nat.cast_add, Int.cast_one, Nat.cast_one, shifted_convolution m a p a0] using h
  · let aAbs := fun i => Int.ofNat (a i).natAbs
    have aZero : aAbs 0=0 := by simp [aAbs,a0]
    have castAbs (i : ℕ) : (aAbs i:ℝ) = |(a i:ℝ)| :=
      (nat_int_real _).trans (absolute_cast _).symm
    have hz : ((2*d:ℤ):ℝ) ≤ ((s*((m+1:ℕ):ℤ)*r (m+1)-convolution aAbs r (m+1) : ℤ):ℝ) := by
      exact_mod_cast bounds.2
    simp only [Int.cast_sub, Int.cast_mul, succ_cast, Int.cast_add, Int.cast_natCast,
      Int.cast_ofNat, Nat.cast_add, Int.cast_one, Nat.cast_one,
      shifted_convolution m aAbs r aZero, castAbs] at hz
    linarith only [hz]

#print axioms cast_step

private theorem first_kernel : k 0=0 := by rfl
private theorem first_center : p 0 = Int.ofNat Qnat := by rfl

theorem radius_nonneg (i : ℕ) : 0≤r i := by
  unfold r tape
  cases e : (radii (i/length))[i%length]? with
  | none => exact le_refl 0
  | some z => exact (radius_entries _ z (List.mem_of_getElem? e)).1

set_option exponentiation.threshold 20000 in
private theorem budget_nat : 18420*((2:ℕ)^6900+2^7050)≤(1 <<< 7735) := by decide +kernel

private theorem budget_real :
    (18420:ℝ)*(((2^6900:ℕ):ℝ)+((2^7050:ℕ):ℝ))≤(defectLimit:ℝ) := by
  have n : ((18420*((2:ℕ)^6900+2^7050):ℕ):ℝ) ≤ ((1 <<< 7735 : ℕ):ℝ) :=
    Nat.cast_le.mpr budget_nat
  have rhs : (defectLimit:ℝ)=((1 <<< 7735 : ℕ):ℝ) := nat_int_real _
  rw [rhs]
  simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_ofNat] using n

private theorem scale_positive : 0<(scale:ℝ) := by
  have natpos : 0<Input.T := by
    rw [Input.T, Nat.shiftLeft_eq, Nat.one_mul]
    exact Nat.two_pow_pos _
  rw [scale_real]
  exact_mod_cast natpos

/-- The actual center/radius entries enclose the labelled partition row,
scaled by Q times the exact factorial-normalized exponential variable. -/
theorem true_row_enclosed (i : ℕ) (hi : i≤18420) : |trueX i-(p i:ℝ)|≤(r i:ℝ) := by
  have base : |trueX 0-(p 0:ℝ)|≤(r 0:ℝ) := by
    rw [trueX_zero, first_center, nat_int_real, sub_self, abs_zero]
    exact_mod_cast radius_nonneg 0
  have rows (m : ℕ) (hm : m<18420) := cast_step m k p r scale defectLimit
    (Int.ofNat_nonneg _) first_kernel (actual_row_residual (m+1) (Nat.succ_pos m) hm)
  exact Scalar.residual_enclosure 18420 (fun h => Input.exactK (h+1))
    (fun h => (k (h+1):ℝ)) trueX (fun j => (p j:ℝ)) (fun j => (r j:ℝ))
    (scale:ℝ) (defectLimit:ℝ) ((2^6900:ℕ):ℝ) ((2^7050:ℕ):ℝ)
    scale_positive base trueX_step (fun h _ => (rounded (h+1)).1)
    (fun j _ => real_abs_bound _ _ (caps j).1)
    (fun j _ => (le_abs_self _).trans (real_abs_bound _ _ (caps j).2))
    budget_real (fun m hm => (rows m hm).1) (fun m hm => (rows m hm).2) i hi

#print axioms true_row_enclosed
end MathLab.PhaseTen.Actual
