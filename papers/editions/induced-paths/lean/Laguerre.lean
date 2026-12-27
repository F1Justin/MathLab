module

public import Mathlib.Analysis.Complex.Polynomial.Basic
public import Mathlib.Algebra.Polynomial.Splits
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# A quadratic obstruction to real-rootedness

Only the first three coefficients are needed. The Laguerre inequality
is multiplicative in the form of an exact product rule, so it follows
directly from splitting into real linear factors.
-/

noncomputable section
open Polynomial
open scoped ComplexConjugate
namespace InducedPaths

def ceval (t : ℂ) : ℝ[X] →+* ℂ := eval₂RingHom Complex.ofRealHom t

@[simp] theorem ceval_C (t : ℂ) (x : ℝ) : ceval t (C x) = (x : ℂ) := by
  simp [ceval]

@[simp] theorem ceval_X (t : ℂ) : ceval t X = t := by
  simp [ceval]

theorem ceval_conj (p : ℝ[X]) (t : ℂ) : ceval (conj t) p = conj (ceval t p) := by
  change p.eval₂ Complex.ofRealHom (conj t) = conj (p.eval₂ Complex.ofRealHom t)
  simp only [eval₂_eq_sum, Polynomial.sum, map_sum, map_mul, map_pow, Complex.ofRealHom_eq_coe,
    Complex.conj_ofReal]

def NoUpperZero (p : ℝ[X]) : Prop := ∀ t : ℂ, 0 < t.im → ceval t p ≠ 0

theorem NoUpperZero.splits {p : ℝ[X]} (h : NoUpperZero p) : p.Splits := by
  apply Splits.of_splits_map Complex.ofRealHom (IsAlgClosed.splits _)
  intro t ht
  have he : ceval t p = 0 := by
    change p.eval₂ Complex.ofRealHom t = 0
    rw [← eval_map]
    exact (mem_roots'.mp ht).2
  rcases lt_trichotomy t.im 0 with him | him | him
  · have hc := h (conj t) (by rw [Complex.conj_im]; exact neg_pos.mpr him)
    exact False.elim (hc (by rw [ceval_conj, he, map_zero]))
  · exact ⟨t.re, Complex.ext rfl him.symm⟩
  · exact False.elim (h t him he)

theorem mul_coeff_two (p q : ℝ[X]) :
    (p * q).coeff 2 = p.coeff 0 * q.coeff 2 + p.coeff 1 * q.coeff 1 +
      p.coeff 2 * q.coeff 0 := by
  rw [coeff_mul, Finset.Nat.antidiagonal_eq_map]
  norm_num [Finset.sum_range_succ]
  rfl

/-- The value of p'(0)^2 - p(0) p''(0). -/
def lag (p : ℝ[X]) : ℝ := (p.coeff 1)^2 - 2 * p.coeff 0 * p.coeff 2

theorem lag_mul (p q : ℝ[X]) :
    lag (p*q) = lag p * (q.coeff 0)^2 + lag q * (p.coeff 0)^2 := by
  unfold lag
  rw [mul_coeff_one, mul_coeff_zero, mul_coeff_two]
  ring

theorem lag_mul_nonneg {p q : ℝ[X]} (hp : 0 ≤ lag p) (hq : 0 ≤ lag q) :
    0 ≤ lag (p*q) := by
  rw [lag_mul]
  exact add_nonneg (mul_nonneg hp (sq_nonneg _)) (mul_nonneg hq (sq_nonneg _))

theorem lag_linear_factors (s : Multiset ℝ) :
    0 ≤ lag (s.map (fun r => X - C r)).prod := by
  induction s using Multiset.induction_on with
  | empty => norm_num [lag, coeff_one]
  | cons r s ih =>
    rw [Multiset.map_cons, Multiset.prod_cons]
    apply lag_mul_nonneg _ ih
    norm_num [lag, coeff_sub, coeff_X, coeff_C]

theorem lag_of_splits {p : ℝ[X]} (h : p.Splits) : 0 ≤ lag p := by
  rw [h.eq_prod_roots]
  apply lag_mul_nonneg _ (lag_linear_factors _)
  norm_num [lag, coeff_C]

theorem NoUpperZero.lag_nonneg {p : ℝ[X]} (h : NoUpperZero p) : 0 ≤ lag p :=
  lag_of_splits h.splits

/-- A positive first-order perturbation of a double root whose two
factors have equal derivative sign violates the inequality. -/
theorem negative_lag_perturbation {p q r : ℝ[X]} (hp : p.coeff 0 = 0)
    (hq : q.coeff 0 = 0) (hp' : 0 < p.coeff 1) (hq' : 0 < q.coeff 1)
    (hr : 0 < r.coeff 0) :
    ∃ c : ℝ, 0 < c ∧ lag (p * q + C c * r) < 0 := by
  let d := 2 * r.coeff 0 * (p.coeff 1 * q.coeff 1)
  have hd : 0 < d := mul_pos (mul_pos zero_lt_two hr) (mul_pos hp' hq')
  have small : ∃ c, 0 < c ∧ c * lag r < d := by
    by_cases h : 0 < lag r
    · obtain ⟨c, hc, hc'⟩ := exists_between (div_pos hd h)
      exact ⟨c, hc, (lt_div_iff₀ h).mp hc'⟩
    · exact ⟨1, zero_lt_one, by rw [one_mul]; exact (le_of_not_gt h).trans_lt hd⟩
  obtain ⟨c, hc, hc'⟩ := small
  refine ⟨c, hc, ?_⟩
  have he : lag (p * q + C c * r) = c * (c * lag r - d) := by
    unfold lag d
    simp only [coeff_add, coeff_C_mul, mul_coeff_zero, mul_coeff_one, mul_coeff_two, hp, hq]
    norm_num [coeff_C]
    ring
  rw [he]
  exact mul_neg_of_pos_of_neg hc (sub_neg.mpr hc')


end InducedPaths
