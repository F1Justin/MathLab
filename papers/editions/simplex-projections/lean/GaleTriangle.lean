module

public import GaleOrder
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# Weighted three-point configurations

The second moments of a Gale frame force a nondegenerate triangle, even
when three repeated values supplied by the stationary argument were not
assumed distinct. The same identities evaluate its signed area.
-/

namespace Gale
open Complex Finset

noncomputable section

variable {N d : ℕ} {u : Fin N → ℂ} {A B C : ℕ} {x y z : ℂ}

/-- A discrete measure with three named, possibly equal atoms. -/
def Tally (u : Fin N → ℂ) (A B C : ℕ) (x y z : ℂ) : Prop :=
  ∀ f : ℂ → ℝ, ∑ i, f (u i) = A * f x + B * f y + C * f z

theorem tally_of_perm
    (hp : (List.ofFn u).Perm (List.replicate A x ++ List.replicate B y ++ List.replicate C z)) :
    Tally u A B C x y z := by
  intro f
  have h := (hp.map f).sum_eq
  simpa only [List.map_ofFn, List.sum_ofFn, Function.comp_apply, List.map_append,
    List.map_replicate, List.sum_append, List.sum_replicate, nsmul_eq_mul] using h

theorem Tally.size (h : Tally u A B C x y z) : N = A + B + C := by
  have e := h (fun _ => 1)
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one] at e
  exact_mod_cast e

/-- Identities of the weighted triangle, with a common signed determinant. -/
structure Triangle (A B C : ℝ) (x y z : ℂ) : Prop where
  posA : 0 < A
  posB : 0 < B
  posC : 0 < C
  re : A * x.re + B * y.re + C * z.re = 0
  im : A * x.im + B * y.im + C * z.im = 0
  yz : C * bracket y z = A * bracket x y
  zx : C * bracket z x = B * bracket x y
  det : (A+B+C) * (A * B * bracket x y)^2 = A * B * C

private theorem triangle_of_moments {A B C : ℝ}
    (ha : 0 < A) (hb : 0 < B) (hc : 0 < C)
    (hr : A * x.re + B * y.re + C * z.re = 0)
    (hi : A * x.im + B * y.im + C * z.im = 0)
    (hrr : A * (x.re * x.re) + B * (y.re * y.re) + C * (z.re * z.re) = 1)
    (hii : A * (x.im * x.im) + B * (y.im * y.im) + C * (z.im * z.im) = 1)
    (hri : A * (x.re * x.im) + B * (y.re * y.im) + C * (z.re * z.im) = 0) :
    Triangle A B C x y z := by
  have h₁ : C * bracket y z = A * bracket x y := by
    unfold bracket
    linear_combination y.re * hi - y.im * hr
  have h₂ : C * bracket z x = B * bracket x y := by
    unfold bracket
    linear_combination x.im * hr - x.re * hi
  have hd : A*B*(bracket x y)^2 + B*C*(bracket y z)^2 + C*A*(bracket z x)^2 = 1 := by
    calc
      _ = (A * (x.re * x.re) + B * (y.re * y.re) + C * (z.re * z.re)) *
          (A * (x.im * x.im) + B * (y.im * y.im) + C * (z.im * z.im)) -
          (A * (x.re * x.im) + B * (y.re * y.im) + C * (z.re * z.im))^2 := by
            unfold bracket
            ring
      _ = 1 := by rw [hrr,hii,hri]; norm_num
  refine ⟨ha,hb,hc,hr,hi,h₁,h₂,?_⟩
  apply mul_left_cancel₀ hc.ne'
  calc
    _ = A*B * (A*B*C^2*(bracket x y)^2 +
          B*C*(A * bracket x y)^2 + C*A*(B * bracket x y)^2) := by ring
    _ = A*B*C^2 * (A*B*(bracket x y)^2 + B*C*(bracket y z)^2 + C*A*(bracket z x)^2) := by
      rw [← h₁, ← h₂]
      ring
    _ = _ := by rw [hd]; ring

theorem FiberFrame.triangle {p : Fin N → Fin d → ℝ} {a b : Fin N → ℝ}
    (hf : FiberFrame p a b) (ht : Tally (columns a b) A B C x y z)
    (ha : 0 < A) (hb : 0 < B) (hc : 0 < C) :
    Triangle A B C x y z := by
  refine triangle_of_moments (by exact_mod_cast ha) (by exact_mod_cast hb)
    (by exact_mod_cast hc) ?_ ?_ ?_ ?_ ?_
  · exact (ht Complex.re).symm.trans hf.sum_a
  · exact (ht Complex.im).symm.trans hf.sum_b
  · exact (ht (fun w => w.re * w.re)).symm.trans hf.aa
  · exact (ht (fun w => w.im * w.im)).symm.trans hf.bb
  · exact (ht (fun w => w.re * w.im)).symm.trans hf.ab

namespace Triangle
variable {A B C : ℝ}

theorem nonzero (h : Triangle A B C x y z) : bracket x y ≠ 0 := by
  intro e
  have hd := h.det
  rw [e,mul_zero,zero_pow (by decide : 2 ≠ 0),mul_zero] at hd
  exact (mul_pos (mul_pos h.posA h.posB) h.posC).ne hd

theorem distinct (h : Triangle A B C x y z) : x ≠ y ∧ y ≠ z ∧ z ≠ x := by
  have e (w : ℂ) : bracket w w = 0 := by unfold bracket; ring
  refine ⟨fun eq => h.nonzero (by rw [eq,e]), ?_, ?_⟩
  · intro eq
    have hy := h.yz
    rw [eq,e,mul_zero] at hy
    exact (mul_ne_zero h.posA.ne' (show bracket x z ≠ 0 by rw [← eq]; exact h.nonzero)) hy.symm
  · intro eq
    have hz := h.zx
    rw [eq,e,mul_zero] at hz
    exact (mul_ne_zero h.posB.ne' h.nonzero) hz.symm

/-- The only affine dependence of three distinct non-collinear atoms with
zero total weight is the trivial one. -/
theorem affine (h : Triangle A B C x y z) {s t r : ℝ}
    (hs : s + t + r = 0)
    (hr : s * x.re + t * y.re + r * z.re = 0)
    (hi : s * x.im + t * y.im + r * z.im = 0) : s = 0 ∧ t = 0 ∧ r = 0 := by
  have h₁ : r * bracket y z = s * bracket x y := by
    unfold bracket
    linear_combination y.re * hi - y.im * hr
  have h₂ : r * bracket z x = t * bracket x y := by
    unfold bracket
    linear_combination x.im * hr - x.re * hi
  have h₃ : C*s = A*r := by
    apply mul_right_cancel₀ h.nonzero
    linear_combination r * h.yz - C * h₁
  have h₄ : C*t = B*r := by
    apply mul_right_cancel₀ h.nonzero
    linear_combination r * h.zx - C * h₂
  have hr' : r = 0 := by
    apply mul_left_cancel₀ (add_pos (add_pos h.posA h.posB) h.posC).ne'
    linear_combination C * hs - h₃ - h₄
  rw [hr', mul_zero] at h₃ h₄
  exact ⟨(mul_eq_zero.mp h₃).resolve_left h.posC.ne', (mul_eq_zero.mp h₄).resolve_left h.posC.ne',
    hr'⟩

end Triangle

end
end Gale
