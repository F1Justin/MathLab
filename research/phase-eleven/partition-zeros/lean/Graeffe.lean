module
public import Mathlib.Algebra.Polynomial.Splits
public import Mathlib.Algebra.Polynomial.Derivative
public import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Signed Graeffe iteration.  A purely imaginary root and its conjugate
would give the same square, contradicting simplicity at the next step. -/
@[expose] public section
namespace Graeffe
open Polynomial
open scoped ComplexConjugate
noncomputable section

def Good (p : ℝ[X]) : Prop :=
  ∀ z : ℂ, (p.map Complex.ofRealHom).eval z = 0 →
    z.im = 0 ∧ z ≠ 0 ∧ (p.map Complex.ofRealHom).derivative.eval z ≠ 0

def Step (p q : ℝ[X]) : Prop :=
  p * p.comp (-X) = q.comp (-(X ^ 2))

theorem step_of_parts {p q : ℝ[X]} (e o : ℝ[X])
    (hp : p = e.comp (X ^ 2) + X * o.comp (X ^ 2))
    (hq : q = e.comp (-X) ^ 2 + X * o.comp (-X) ^ 2) : Step p q := by
  rw [Step, hp, hq]
  simp only [add_comp, mul_comp, pow_comp, comp_assoc, X_comp, neg_comp, neg_neg, neg_sq]
  ring

theorem conj_root {p : ℝ[X]} {z : ℂ}
    (hz : (p.map Complex.ofRealHom).eval z = 0) :
    (p.map Complex.ofRealHom).eval (conj z) = 0 := by
  have hc : (starRingEnd ℂ).comp Complex.ofRealHom = Complex.ofRealHom := by
    apply RingHom.ext
    intro r
    exact Complex.conj_ofReal r
  have hm : ((p.map Complex.ofRealHom).map (starRingEnd ℂ)).eval (conj z) = 0 := by
    rw [eval_map_apply, hz, map_zero]
  rwa [map_map, hc] at hm

/-- No sign hypothesis is needed on the roots of the transformed polynomial. -/
theorem of_step {p q : ℝ[X]} (h : Step p q) (hq : Good q) : Good p := by
  intro z hz
  unfold Step at h
  have hc := congrArg (Polynomial.map Complex.ofRealHom) h
  simp only [Polynomial.map_mul, map_comp, Polynomial.map_neg, Polynomial.map_pow, map_X] at hc
  have he := congrArg (Polynomial.eval z) hc
  simp only [eval_mul, eval_comp, eval_neg, eval_pow, eval_X, hz, zero_mul] at he
  obtain ⟨him, hn, hdq⟩ := hq (-(z ^ 2)) he.symm
  have hnz : z ≠ 0 := by
    intro hz0
    exact hn (by simp [hz0])
  have hd := congrArg (fun f : ℂ[X] => f.derivative.eval z) hc
  simp only [derivative_mul, derivative_comp, derivative_neg, derivative_X_sq,
    eval_add, eval_mul, eval_comp, eval_neg, eval_pow, eval_X, eval_C, hz, zero_mul, add_zero] at hd
  have hprod : (p.map Complex.ofRealHom).derivative.eval z *
      (p.map Complex.ofRealHom).eval (-z) ≠ 0 := by
    rw [hd]
    exact mul_ne_zero (neg_ne_zero.mpr (mul_ne_zero two_ne_zero hnz)) hdq
  have hre : z.re ≠ 0 := by
    intro hr
    have heq : conj z = -z := Complex.ext (by simp [hr]) (by simp)
    apply right_ne_zero_of_mul hprod
    rw [← heq]
    exact conj_root hz
  refine ⟨?_, hnz, left_ne_zero_of_mul hprod⟩
  have hri : z.re * z.im = 0 := by
    rw [Complex.neg_im, pow_two, Complex.mul_im] at him
    linarith
  exact (mul_eq_zero.mp hri).resolve_left hre

theorem of_chain (p : ℕ → ℝ[X]) (n : ℕ) (steps : ∀ i < n, Step (p i) (p (i+1)))
    (last : Good (p n)) : Good (p 0) := by
  induction n with
  | zero => exact last
  | succ n ih =>
    exact ih (fun i hi => steps i (Nat.lt_succ_of_lt hi))
      (of_step (steps n (Nat.lt_succ_self n)) last)

theorem negative_of_nonneg {p : ℝ[X]} (hg : Good p)
    (hc : ∀ i, 0 ≤ p.coeff i) (h0 : 0 < p.coeff 0) :
    ∀ z : ℂ, (p.map Complex.ofRealHom).eval z = 0 →
      z.im = 0 ∧ z.re < 0 ∧ (p.map Complex.ofRealHom).derivative.eval z ≠ 0 := by
  intro z hz
  obtain ⟨him, _, hd⟩ := hg z hz
  refine ⟨him, ?_, hd⟩
  apply lt_of_not_ge
  intro h
  have he : 0 < p.eval z.re := by
    rw [eval_eq_sum, sum_def]
    refine Finset.sum_pos' (fun i _ => mul_nonneg (hc i) (pow_nonneg h i)) ?_
    exact ⟨0, mem_support_iff.mpr h0.ne', by simpa using h0⟩
  have hr : Complex.ofRealHom z.re = z := Complex.ext rfl (by simp [him])
  have he0 : (p.map Complex.ofRealHom).eval (Complex.ofRealHom z.re) = 0 := by
    rw [hr]
    exact hz
  rw [eval_map_apply, Complex.ofRealHom_eq_coe, Complex.ofReal_eq_zero] at he0
  exact he.ne' he0

#print axioms step_of_parts
#print axioms conj_root
#print axioms of_step
#print axioms of_chain
#print axioms negative_of_nonneg
end
end Graeffe
