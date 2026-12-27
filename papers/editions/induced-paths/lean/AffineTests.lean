module

public import ContinuousFamilies
public import Deletion

@[expose] public section

/-!
# From universal root conditions to the same local test

Take the affine line x + t · 1 in the substitution variables. In the
homogeneous case first take z = 1 + εt, then use coefficient continuity
at ε = 0. For signed weights use an affine reparametrization of t.
-/

noncomputable section
open Finset Polynomial
namespace InducedPaths

variable {V ι : Type*} [Fintype V] {G : SimpleGraph V}

theorem SignedRoots.lag_test {s : V → ℝ} (hs : SignedRoots G s)
    {k : ℝ} (hk : k ≠ 0) :
    LagTest G univ (fun v => linePoly (-(s v * k)) (s v * k)) := by
  intro b hb
  apply NoUpperZero.lag_nonneg
  intro t ht
  have hn : ((k : ℂ) * (t - 1)).im ≠ 0 := by
    simp only [Complex.mul_im, Complex.ofReal_im, Complex.ofReal_re, Complex.sub_im,
      Complex.one_im, sub_zero, zero_mul, add_zero]
    exact mul_ne_zero hk ht.ne'
  have he := hs b (fun v => hb v (mem_univ v)) _ hn
  rw [indSum_map]
  have hfun : (fun v => ceval t (scaled b (fun v => linePoly (-(s v * k)) (s v * k)) v)) =
      (fun v => ((b v * s v : ℝ) : ℂ) * ((k : ℂ) * (t - 1))) := by
    funext v
    simp only [scaled, map_mul, ceval_C, ceval_linePoly, Complex.ofReal_neg, Complex.ofReal_mul]
    ring
  rw [hfun]
  exact he

variable [Fintype ι] {L : V → ι → ℝ}

def rowLine (L : V → ι → ℝ) (x : ι → ℝ) (v : V) : ℝ[X] :=
  linePoly (value (L v) x) (∑ i, L v i)

def ray (x : ι → ℝ) (t : ℂ) : ι → ℂ := fun i => (x i : ℂ) + t

omit [Fintype V] [Fintype ι] in
theorem ray_upper (x : ι → ℝ) {t : ℂ} (ht : 0 < t.im) (i : ι) :
    0 < (ray x t i).im := by simpa [ray] using ht

omit [Fintype V] in
theorem ceval_rowLine (L : V → ι → ℝ) (x : ι → ℝ) (b : V → ℝ) (t : ℂ) (v : V) :
    ceval t (scaled b (rowLine L x) v) = (b v : ℂ) * cValue (L v) (ray x t) := by
  simp only [scaled, rowLine, map_mul, ceval_C, ceval_linePoly, value, cValue, ray,
    Complex.ofReal_sum, Complex.ofReal_mul, mul_add, sum_add_distrib, sum_mul]

theorem StableI.lag_test (h : StableI G L) (x : ι → ℝ) : LagTest G univ (rowLine L x) := by
  intro b hb
  apply NoUpperZero.lag_nonneg
  intro t ht
  rw [indSum_map]
  simp_rw [ceval_rowLine]
  exact h b (fun v => hb v (mem_univ v)) (ray x t) (ray_upper x ht)

theorem StableF.lag_test (h : StableF G L) (x : ι → ℝ) : LagTest G univ (rowLine L x) := by
  intro b hb
  let z := fun ε : ℝ => (1 : ℝ[X]) + C ε * X
  have hz : CoeffCont z := (coeffCont_const 1).add
    ((coeffCont_C continuous_id).mul (coeffCont_const X))
  let w := scaled b (rowLine L x)
  have hc := coeffCont_homSum G univ hz (fun _ => w) (fun v => coeffCont_const _)
  have hpos (ε : ℝ) (hε : 0 < ε) : 0 ≤ lag (homSum G univ (z ε) w) := by
    apply NoUpperZero.lag_nonneg
    intro t ht
    have he : 0 < (ceval t (z ε)).im := by
      simpa [z] using mul_pos hε ht
    rw [homSum_map]
    unfold w
    simp_rw [ceval_rowLine]
    exact h b (fun v => hb v (mem_univ v)) _ he (ray x t) (ray_upper x ht)
  have hlim : 0 ≤ lag (homSum G univ (z 0) w) := hc.limit_nonneg hpos
  rwa [show z 0 = 1 by simp [z], homSum_one] at hlim

def LineTests (G : SimpleGraph V) (L : V → ι → ℝ) : Prop :=
  ∀ x : ι → ℝ, LagTest G univ (rowLine L x)

theorem line_tests_of_stable (h : StableI G L ∨ StableF G L) : LineTests G L := by
  rcases h with h | h
  · exact h.lag_test
  · exact h.lag_test

private theorem claw_lag :
    lag ((1 + linePoly (-2) 1) * ((1 + linePoly (-2) 1) * (1 + linePoly (-2) 1)) +
      linePoly (-2) 1) = -2 := by
  norm_num [lag, linePoly, coeff_add, mul_coeff_two, mul_coeff_one, coeff_C, coeff_X, coeff_one]

theorem LineTests.claw_free (hl : LineTests G L) (hL : ∀ v, NonnegativeForm (L v)) :
    ClawFree G := by
  classical
  intro o x y z ex ey ez hxy hxz hyz
  by_contra hn
  obtain ⟨nxy, hn'⟩ := not_or.mp hn
  obtain ⟨nxz, nyz⟩ := not_or.mp hn'
  let a : ι → ℝ := fun _ => -2
  let b := fun v => (∑ i, L v i)⁻¹
  have hb (v : V) : 0 < b v := inv_pos.mpr (hL v).total_pos
  have hconst (v : V) : scaled b (rowLine L a) v = linePoly (-2) 1 := by
    have ht := (hL v).total_pos.ne'
    have ha : value (L v) a = (∑ i, L v i) * (-2) := by
      simp only [value, a, sum_mul]
    unfold scaled b rowLine linePoly
    rw [ha, mul_add, ← mul_assoc, ← map_mul, ← map_mul, ← mul_assoc,
      inv_mul_cancel₀ ht, one_mul]
  have h := (hl a).restrict (subset_univ ({o,x,y,z} : Finset V)) b (fun v _ => hb v)
  rw [indSum_claw G _ ex ey ez hxy hxz hyz nxy nxz nyz, hconst, hconst, hconst, hconst,
    claw_lag] at h
  norm_num at h


end InducedPaths
