module
public import Terminal
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Descent of real splitting through signed Graeffe steps.
A split real polynomial composed with −X² splits over ℂ by factoring
each quadratic separately. The descent then uses the reality of the
preceding polynomial's complex roots. -/
@[expose] public section
namespace Graeffe
open Polynomial
noncomputable section

theorem real_square {r : ℝ} (hr : 0 ≤ r) : ∃ s : ℝ, s^2 = r := by
  have hc : Continuous (fun x : ℝ => x^2) := continuous_pow 2
  have hb : 0 ≤ r + 1 := by linarith
  have ha : r ∈ Set.Icc ((0 : ℝ)^2) ((r+1)^2) :=
    ⟨by simpa using hr, by nlinarith only [hr, sq_nonneg r]⟩
  obtain ⟨s, _, hs⟩ := intermediate_value_Icc hb hc.continuousOn ha
  exact ⟨s, hs⟩

theorem complex_square_of_real (r : ℝ) : ∃ z : ℂ, z^2 = Complex.ofRealHom r := by
  rcases le_total 0 r with hr | hr
  · obtain ⟨s, hs⟩ := real_square hr
    exact ⟨Complex.ofRealHom s, by rw [← map_pow, hs]⟩
  · obtain ⟨s, hs⟩ := real_square (neg_nonneg.mpr hr)
    refine ⟨Complex.I * Complex.ofRealHom s, ?_⟩
    rw [mul_pow, Complex.I_sq, ← map_pow, hs, map_neg, neg_one_mul, neg_neg]

theorem quadratic_splits (r : ℝ) :
    (((X - C r).comp (-(X ^ 2))).map Complex.ofRealHom).Splits := by
  obtain ⟨z, hz⟩ := complex_square_of_real (-r)
  rw [sub_comp, X_comp, C_comp, Polynomial.map_sub, Polynomial.map_neg,
    Polynomial.map_pow, map_X, map_C]
  have hf : -(X ^ 2) - C (Complex.ofRealHom r) = -((X + C z) * (X - C z)) := by
    rw [← sq_sub_sq, ← map_pow, hz, map_neg, map_neg]
    ring
  rw [hf]
  exact ((Splits.X_add_C z).mul (Splits.X_sub_C z)).neg

theorem pullback_splits {q : ℝ[X]} (hs : q.Splits) :
    ((q.comp (-(X ^ 2))).map Complex.ofRealHom).Splits := by
  rw [hs.eq_prod_roots, mul_comp, C_comp, multiset_prod_comp,
    Polynomial.map_mul, map_C, Polynomial.map_multiset_prod]
  refine (Splits.C _).mul (Splits.multisetProd ?_)
  simp only [Multiset.mem_map]
  rintro _ ⟨_, ⟨_, ⟨r, _, rfl⟩, rfl⟩, rfl⟩
  exact quadratic_splits r

theorem splits_of_step {p q : ℝ[X]} (step : Step p q) (hs : q.Splits) (hg : Good p) :
    p.Splits := by
  have hp0 : (p.map Complex.ofRealHom).eval 0 ≠ 0 :=
    fun he => (hg 0 he).2.1 rfl
  have hn : (p.map Complex.ofRealHom) * ((p.comp (-X)).map Complex.ofRealHom) ≠ 0 := by
    intro he
    have h := congrArg (Polynomial.eval (0 : ℂ)) he
    simp only [eval_mul, map_comp, Polynomial.map_neg, map_X, eval_comp, eval_neg,
      eval_X, neg_zero, eval_zero] at h
    exact mul_ne_zero hp0 hp0 h
  have hprod := pullback_splits hs
  unfold Step at step
  rw [← step, Polynomial.map_mul] at hprod
  have hmap : (p.map Complex.ofRealHom).Splits := hprod.of_dvd hn (dvd_mul_right _ _)
  apply Splits.of_splits_map Complex.ofRealHom hmap
  intro z hz
  have him := (hg z (Polynomial.isRoot_of_mem_roots hz)).1
  exact ⟨z.re, Complex.ext rfl (by simp [him])⟩

theorem splits_of_chain (p : ℕ → ℝ[X]) (n : ℕ)
    (steps : ∀ i < n, Step (p i) (p (i+1)))
    (hs : (p n).Splits) (hg : Good (p n)) : (p 0).Splits := by
  induction n with
  | zero => exact hs
  | succ n ih =>
    have step := steps n (Nat.lt_succ_self n)
    have hprev := of_step step hg
    exact ih (fun i hi => steps i (Nat.lt_succ_of_lt hi)) (splits_of_step step hs hprev) hprev

#print axioms real_square
#print axioms complex_square_of_real
#print axioms quadratic_splits
#print axioms pullback_splits
#print axioms splits_of_step
#print axioms splits_of_chain
end
end Graeffe

namespace Kurtz
open Polynomial
noncomputable section

/-- The initial coefficients need no sign hypothesis for real splitting. -/
theorem splits_certificate (p : ℕ → ℝ[X]) (n : ℕ)
    (steps : ∀ i < n, Graeffe.Step (p i) (p (i+1)))
    (last : Strict (p n).coeff (p n).natDegree) : (p 0).Splits :=
  Graeffe.splits_of_chain p n steps (splits last).1 (good last)

theorem simple_negative_certificate (p : ℕ → ℝ[X]) (n : ℕ)
    (steps : ∀ i < n, Graeffe.Step (p i) (p (i+1)))
    (last : Strict (p n).coeff (p n).natDegree)
    (hc : ∀ i, 0 ≤ (p 0).coeff i) (h0 : 0 < (p 0).coeff 0) :
    (p 0).Splits ∧ (p 0).roots.Nodup ∧ ∀ r ∈ (p 0).roots, r < 0 := by
  have hp : p 0 ≠ 0 := by
    intro he
    simp [he] at h0
  have cert (r : ℝ) (hr : (p 0).IsRoot r) :=
    certificate p n steps last hc h0 (Complex.ofRealHom r)
      (by rw [eval_map_apply, IsRoot.def.mp hr, map_zero])
  refine ⟨splits_certificate p n steps last, Multiset.nodup_iff_count_le_one.mpr ?_, ?_⟩
  · intro r
    rw [Polynomial.count_roots]
    apply le_of_not_gt
    intro hmult
    obtain ⟨hr, hd⟩ := (one_lt_rootMultiplicity_iff_isRoot hp).mp hmult
    apply (cert r hr).2.2
    rw [derivative_map, eval_map_apply, IsRoot.def.mp hd, map_zero]
  · intro r hr
    exact (cert r (Polynomial.isRoot_of_mem_roots hr)).2.1

/-- Each row may use its own number of signed Graeffe steps. -/
theorem first_failure (rows : ℕ → ℝ[X]) (m : ℕ) (fail : ¬ (rows m).Splits)
    (prior : ∀ k < m, ∃ (p : ℕ → ℝ[X]) (n : ℕ), p 0 = rows k ∧
      (∀ i < n, Graeffe.Step (p i) (p (i+1))) ∧ Strict (p n).coeff (p n).natDegree) :
    IsLeast {k : ℕ | ¬ (rows k).Splits} m := by
  refine ⟨fail, ?_⟩
  intro k hk
  apply le_of_not_gt
  intro hkm
  obtain ⟨p, n, h0, steps, last⟩ := prior k hkm
  apply hk
  rw [← h0]
  exact splits_certificate p n steps last

#print axioms splits_certificate
#print axioms simple_negative_certificate
#print axioms first_failure
end
end Kurtz
