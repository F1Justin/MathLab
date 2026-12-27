module

public import SchubertRoots
public import Mathlib.Algebra.Polynomial.BigOperators
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.FunProp

@[expose] public section

/-!
Motzkin coefficients and the change of variable from x to t. A path with b up-steps contributes
(1+t)^(n-2b) t^b to Z, and contributes y^(n-2b) ((y^2-1)/4)^b to F.
No positivity assumptions on the coefficient arrays are needed for this reduction.
-/

open Finset Polynomial
noncomputable section
namespace Schubert

def motzkin (n : ℕ) (a : ℕ → ℝ) (y : ℝ) : ℝ :=
  ∑ b ∈ range (n / 2 + 1), a b * (y ^ (n - 2 * b) * ((y ^ 2 - 1) / 4) ^ b)

def zPoly (n : ℕ) (a : ℕ → ℝ) : ℝ[X] :=
  ∑ b ∈ range (n / 2 + 1), C (a b) * ((X + C 1) ^ (n - 2 * b) * X ^ b)

theorem degree_bound (n : ℕ) (a : ℕ → ℝ) : (zPoly n a).natDegree ≤ n := by
  apply natDegree_sum_le_of_forall_le
  intro b hb
  have h := mem_range.mp hb
  apply natDegree_mul_le.trans
  rw [natDegree_C, zero_add]
  apply natDegree_mul_le.trans
  rw [natDegree_pow, natDegree_X_add_C, natDegree_X_pow]
  omega

theorem motzkin_continuous (n : ℕ) (a : ℕ → ℝ) : Continuous (motzkin n a) := by
  unfold motzkin
  fun_prop

theorem motzkin_one (n : ℕ) (a : ℕ → ℝ) : motzkin n a 1 = a 0 := by
  unfold motzkin
  rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
  · simp
  · intro b _ hb
    simp [zero_pow hb]

theorem motzkin_parity (n : ℕ) (a : ℕ → ℝ) (y : ℝ) :
    motzkin n a (-y) = (-1 : ℝ) ^ n * motzkin n a y := by
  unfold motzkin
  rw [mul_sum]
  apply sum_congr rfl
  intro b hb
  have h := mem_range.mp hb
  have he : (-1 : ℝ) ^ n = (-1 : ℝ) ^ (n - 2 * b) := by
    calc
      _ = (-1 : ℝ) ^ ((n - 2 * b) + 2 * b) := by rw [show n - 2 * b + 2 * b = n by omega]
      _ = _ := by rw [pow_add, pow_mul]; simp
  rw [neg_sq, neg_eq_neg_one_mul y, mul_pow, he]
  ring

theorem motzkin_transform (n : ℕ) (a : ℕ → ℝ) {y : ℝ} (hy : -1 < y) :
    (zPoly n a).eval (mobius y) = (2 / (y + 1)) ^ n * motzkin n a y := by
  let u := 2 / (y + 1)
  have den : y + 1 ≠ 0 := by linarith only [hy]
  have h1 : mobius y + 1 = u * y := by
    unfold mobius u
    field_simp
    ring
  have h2 : mobius y = u ^ 2 * ((y ^ 2 - 1) / 4) := by
    unfold mobius u
    field_simp
    ring
  unfold zPoly motzkin
  rw [eval_finsetSum, mul_sum]
  apply sum_congr rfl
  intro b hb
  have h := mem_range.mp hb
  have hp : u ^ (n - 2 * b) * (u ^ 2) ^ b = u ^ n := by
    rw [← pow_mul, ← pow_add, show n - 2 * b + 2 * b = n by omega]
  simp only [eval_mul, eval_C, eval_pow, eval_add, eval_X, h1]
  rw [h2, mul_pow u, mul_pow (u ^ 2)]
  change _ = u ^ n * _
  rw [← hp]
  ring

theorem motzkin_scale (n : ℕ) (c : ℝ) (a : ℕ → ℝ) (y : ℝ) :
    motzkin n (fun b => c * a b) y = c * motzkin n a y := by
  simp only [motzkin, mul_sum, mul_assoc]

theorem motzkin_sum {ι : Type*} (n : ℕ) (s : Finset ι) (a : ι → ℕ → ℝ) (y : ℝ) :
    motzkin n (fun b => ∑ i ∈ s, a i b) y = ∑ i ∈ s, motzkin n (a i) y := by
  simp only [motzkin, sum_mul]
  rw [sum_comm]

end Schubert
