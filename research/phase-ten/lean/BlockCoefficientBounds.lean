import BlockPacketEvaluation

/-! Carry bounds for all the lanes of a joined block, including the low
and high lanes that are outside its middle extraction mask. -/
namespace MathLab.PhaseTen.BlockConvolution

open Finset

private theorem sum_range_bound (n C : ℕ) (f : ℕ → ℤ)
    (bound : ∀ i, i<n → (f i).natAbs≤C) :
    (∑ i ∈ range n, f i).natAbs ≤ n*C := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.succ_mul]
    exact (Int.natAbs_add_le _ _).trans (Nat.add_le_add
      (ih (fun i hi => bound i (Nat.lt_trans hi (Nat.lt_succ_self n))))
      (bound n (Nat.lt_succ_self n)))

theorem pairCoeff_natAbs_le (L h k i A X : ℕ) (a x : ℕ → ℤ)
    (ha : ∀ n, (a n).natAbs≤A) (hx : ∀ n, (x n).natAbs≤X) :
    (pairCoeff L a x h k i).natAbs ≤ L*(A*X) := by
  unfold pairCoeff
  apply sum_range_bound
  intro r _
  by_cases inside : r≤i ∧ i-r<L
  · rw [if_pos inside, Int.natAbs_mul]
    exact Nat.mul_le_mul (ha _) (hx _)
  · simp [inside]

theorem diagonal_natAbs_le (L b i A X : ℕ) (a x : ℕ → ℤ)
    (ha : ∀ n, (a n).natAbs≤A) (hx : ∀ n, (x n).natAbs≤X) :
    (diagonal L a x b i).natAbs ≤ (b+1)*(L*(A*X)) ∧
      (previous L a x b i).natAbs ≤ b*(L*(A*X)) := by
  constructor
  · unfold diagonal
    exact sum_range_bound _ _ _ (fun h _ => pairCoeff_natAbs_le L h (b-h) i A X a x ha hx)
  · unfold previous
    exact sum_range_bound _ _ _ (fun h _ => pairCoeff_natAbs_le L h (b-1-h) i A X a x ha hx)

private theorem shifted_natAbs_le (L i C : ℕ) (P : Polynomial ℤ)
    (h : ∀ n, (P.coeff n).natAbs ≤ C) :
    ((Polynomial.X^L*P).coeff i).natAbs ≤ C := by
  rw [Polynomial.coeff_X_pow_mul']
  split
  · exact h _
  · simp

/-- Uniform for every coefficient of the signed integer polynomial: the
two contributing diagonals contain at most 2(b+1)L products. -/
theorem joined_coeff_natAbs_le (L b i A X : ℕ) (a x : ℕ → ℤ)
    (ha : ∀ n, (a n).natAbs≤A) (hx : ∀ n, (x n).natAbs≤X) :
    ((joinedPoly L b a x).coeff i).natAbs ≤ 2*(b+1)*L*A*X := by
  have cur : ((Polynomial.X^L*diagonalPoly L a x b).coeff i).natAbs ≤ (b+1)*(L*(A*X)) :=
    shifted_natAbs_le _ _ _ _ (fun n => by
      rw [diagonalPoly_coeff]
      exact (diagonal_natAbs_le L b n A X a x ha hx).1)
  have prev : ((previousPoly L a x b).coeff i).natAbs ≤ (b+1)*(L*(A*X)) := by
    rw [previousPoly_coeff]
    exact (diagonal_natAbs_le L b i A X a x ha hx).2.trans
      (Nat.mul_le_mul_right _ (Nat.le_succ b))
  rw [joinedPoly, Polynomial.coeff_add]
  calc
    _ ≤ _ := Int.natAbs_add_le _ _
    _ ≤ (b+1)*(L*(A*X))+(b+1)*(L*(A*X)) := Nat.add_le_add cur prev
    _ = 2*((b+1)*(L*(A*X))) := (two_mul _).symm
    _ = _ := by ac_rfl

/-- Each of the two cap inequalities and the radius inequality in
checkBlock has one of these two signs. D bounds its scaled local row,
including the cap, before the convolution is added or subtracted. -/
theorem checkBlock_coeff_bounds (L b i A X D : ℕ) (a x : ℕ → ℤ) (P : Polynomial ℤ)
    (ha : ∀ n, (a n).natAbs≤A) (hx : ∀ n, (x n).natAbs≤X)
    (direct : ∀ n, (P.coeff n).natAbs≤D) :
    ((Polynomial.X^L*P + joinedPoly L b a x).coeff i).natAbs ≤ D+2*(b+1)*L*A*X ∧
    ((Polynomial.X^L*P - joinedPoly L b a x).coeff i).natAbs ≤ D+2*(b+1)*L*A*X := by
  have h₁ := shifted_natAbs_le L i D P direct
  have h₂ := joined_coeff_natAbs_le L b i A X a x ha hx
  rw [Polynomial.coeff_add, Polynomial.coeff_sub, sub_eq_add_neg]
  exact ⟨(Int.natAbs_add_le _ _).trans (Nat.add_le_add h₁ h₂),
    (Int.natAbs_add_le _ _).trans (Nat.add_le_add h₁ (by simpa using h₂))⟩

/-- The strict half-radix bound supplies exactly the two tests on each
coefficient in Digits.middle_sound. -/
theorem guard_of_natAbs_lt (w : ℕ) (hw : 0<w) (z : ℤ)
    (small : z.natAbs < 2^(w-1)) :
    0 ≤ z+((2^(w-1) : ℕ) : ℤ) ∧ (z+((2^(w-1) : ℕ) : ℤ)).toNat < 2^w := by
  have hp : (2:ℕ)^w = 2^(w-1)+2^(w-1) := by
    calc
      (2:ℕ)^w = 2^((w-1)+1) := by rw [show (w-1)+1=w by omega]
      _ = _ := by rw [pow_succ, Nat.mul_two]
  rw [hp]
  have pos : z ≤ (z.natAbs : ℤ) := Int.le_natAbs
  have neg : -z ≤ (z.natAbs : ℤ) := by
    simpa only [Int.natAbs_neg] using (Int.le_natAbs (a := -z))
  have bound : (z.natAbs : ℤ) < ((2^(w-1) : ℕ) : ℤ) := by exact_mod_cast small
  omega

set_option exponentiation.threshold 20000

/-- One common numerical allowance covers both center and radius checks.
The local indexed term can use the largest padded physical index, 18431. -/
theorem actual_local_limit :
    (2:ℕ)^7736+2^7700*18431*2^7050 ≤ 2^14770 := by decide +kernel

theorem actual_carry_limit (b : ℕ) (hb : b<288) :
    (2:ℕ)^14770+2*(b+1)*64*2^7720*2^7050 < 2^(MathLab.PhaseTen.Packets.width-1) := by
  have h1 := Nat.mul_le_mul_left 2 (show b+1≤288 by omega)
  have h2 := Nat.mul_le_mul_right 64 h1
  have h3 := Nat.mul_le_mul_right (2^7720) h2
  have h4 := Nat.mul_le_mul_right (2^7050) h3
  exact (Nat.add_le_add_left h4 _).trans_lt (by decide +kernel)

#print axioms joined_coeff_natAbs_le
#print axioms checkBlock_coeff_bounds
#print axioms guard_of_natAbs_lt
#print axioms actual_carry_limit

end MathLab.PhaseTen.BlockConvolution
