module

public import GaleSpectral
public import Mathlib.Basic.Complex.BigOperators

@[expose] public section

/-!
# A quadratic form for a fixed two-colour word

A positive letter before a negative letter contributes the bracket with
the negative vector as its first argument. We keep the word fixed when
moving the vectors, with no angular constraints in the variation.
-/

namespace Gale
open Complex Finset

noncomputable section

variable {N : ℕ}

/-- The scalar product in the oriented plane. -/
def planeDot (x y : ℂ) : ℝ := x.re * y.re + x.im * y.im

/-- The determinant of two planar columns. -/
def bracket (x y : ℂ) : ℝ := x.re * y.im - x.im * y.re

def energy (u : Fin N → ℂ) : ℝ := ∑ i, normSq (u i)

def form (s : Fin N → Bool) (u : Fin N → ℂ) : ℝ :=
  ∑ i, ∑ j, if s i = true ∧ s j = false ∧ i.val < j.val
    then bracket (u j) (u i) else 0

def plusBefore (s : Fin N → Bool) (u : Fin N → ℂ) (k : ℕ) : ℂ :=
  ∑ i, if s i = true ∧ i.val < k then u i else 0

def minusFrom (s : Fin N → Bool) (u : Fin N → ℂ) (k : ℕ) : ℂ :=
  ∑ i, if s i = false ∧ k ≤ i.val then u i else 0

def velocity (s : Fin N → Bool) (u : Fin N → ℂ) (i : Fin N) : ℂ :=
  if s i = true then minusFrom s u (i.val+1) else -plusBefore s u i.val

def move (u v : Fin N → ℂ) (r : ℝ) : Fin N → ℂ := fun i => u i + (r:ℂ)*v i

theorem planeDot_self (x : ℂ) : planeDot x x = normSq x := rfl

theorem planeDot_sub_left (x y z : ℂ) : planeDot (x-y) z = planeDot x z - planeDot y z := by
  simp only [planeDot, sub_re, sub_im]
  ring

theorem planeDot_sub_right (x y z : ℂ) : planeDot x (y-z) = planeDot x y - planeDot x z := by
  simp only [planeDot, sub_re, sub_im]
  ring

theorem planeDot_mul_real (r : ℝ) (x y : ℂ) : planeDot ((r:ℂ)*x) y = r * planeDot x y := by
  simp [planeDot]
  ring

theorem planeDot_I (x y : ℂ) : planeDot (I*x) y = bracket x y := by
  simp [planeDot, bracket]
  ring

theorem bracket_flip (x y : ℂ) : bracket y x = -bracket x y := by
  unfold bracket
  ring

theorem bracket_sum_left {ι : Type*} (S : Finset ι) (x : ι → ℂ) (y : ℂ) :
    bracket (∑ i ∈ S, x i) y = ∑ i ∈ S, bracket (x i) y := by
  simp only [bracket, re_sum, im_sum, Finset.sum_mul, Finset.sum_sub_distrib]

theorem bracket_sum_right {ι : Type*} (S : Finset ι) (x : ℂ) (y : ι → ℂ) :
    bracket x (∑ i ∈ S, y i) = ∑ i ∈ S, bracket x (y i) := by
  simp only [bracket, re_sum, im_sum, Finset.mul_sum, Finset.sum_sub_distrib]

theorem energy_nonneg (u : Fin N → ℂ) : 0 ≤ energy u :=
  sum_nonneg fun _ _ => normSq_nonneg _

theorem zero_of_energy (u : Fin N → ℂ) (hu : energy u = 0) : u = 0 := by
  funext i
  exact normSq_eq_zero.mp ((sum_eq_zero_iff_of_nonneg (fun j _ => normSq_nonneg (u j))).mp
    hu i (mem_univ _))

theorem energy_scale (r : ℝ) (u : Fin N → ℂ) :
    energy (fun i => (r:ℂ)*u i) = r^2 * energy u := by
  simp only [energy, Finset.mul_sum, map_mul, normSq_ofReal, sq]

theorem form_scale (r : ℝ) (s : Fin N → Bool) (u : Fin N → ℂ) :
    form s (fun i => (r:ℂ)*u i) = r^2 * form s u := by
  unfold form
  rw [Finset.mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine sum_congr rfl fun j _ => ?_
  split
  · simp [bracket]
    ring
  · simp

theorem energy_move (u v : Fin N → ℂ) (r : ℝ) :
    energy (move u v r) = energy u + 2*r*(∑ i, planeDot (u i) (v i)) + r^2 * energy v := by
  simp only [energy, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  simp [move, normSq_apply, planeDot]
  ring

private theorem first_variation (s : Fin N → Bool) (u v : Fin N → ℂ) :
    (∑ i, ∑ j, if s i = true ∧ s j = false ∧ i.val < j.val
      then bracket (u j) (v i) + bracket (v j) (u i) else 0) =
    ∑ i, planeDot (I * velocity s u i) (v i) := by
  have pair (i j : Fin N) :
      (if s i = true ∧ s j = false ∧ i.val < j.val
        then bracket (u j) (v i) + bracket (v j) (u i) else 0) =
      (if s i = true ∧ s j = false ∧ i.val < j.val then bracket (u j) (v i) else 0) +
      (if s i = true ∧ s j = false ∧ i.val < j.val then bracket (v j) (u i) else 0) := by
    split <;> simp
  simp only [pair, Finset.sum_add_distrib]
  rw [Finset.sum_comm (f := fun i j =>
    if s i = true ∧ s j = false ∧ i.val < j.val then bracket (v j) (u i) else 0)]
  rw [← Finset.sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [planeDot_I, velocity]
  cases hi : s i with
  | true =>
    simp only [ite_true, Bool.true_eq_false, and_false, false_and, true_and, ite_false,
      Finset.sum_const_zero, add_zero, minusFrom, bracket_sum_left]
    refine sum_congr rfl fun j _ => ?_
    simp only [Nat.succ_le_iff]
    split <;> simp [bracket]
  | false =>
    rw [ite_eq_right (by decide)]
    rw [bracket_flip, plusBefore]
    have he (x : ℂ) : - bracket (v i) (-x) = bracket (v i) x := by
      simp [bracket]
      ring
    rw [he, bracket_sum_right]
    simp only [Bool.false_eq_true, false_and, ite_false, Finset.sum_const_zero, zero_add, true_and]
    refine sum_congr rfl fun j _ => ?_
    split <;> simp [bracket]

theorem form_move (s : Fin N → Bool) (u v : Fin N → ℂ) (r : ℝ) :
    form s (move u v r) =
    form s u + r * (∑ i, planeDot (I*velocity s u i) (v i)) + r^2 * form s v := by
  rw [← first_variation]
  simp only [form, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  split
  · simp [move, bracket]
    ring
  · ring

end
end Gale
