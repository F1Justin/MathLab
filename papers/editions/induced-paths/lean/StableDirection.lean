module

public import Independence
public import PhaseCriterion
public import FiniteCriterion
public import Forbidden
public import Mathlib.Analysis.SpecialFunctions.Complex.Arg

@[expose] public section

/-!
# The sufficient directions

The common half-plane for the rotated activities may have a nonzero
tilt. Comparing arguments with a threshold is nevertheless one real
linear test on the original coefficient rows.
-/

noncomputable section
open Finset
open scoped Real ComplexConjugate
namespace InducedPaths

variable {V ι : Type*} {G : SimpleGraph V}

theorem upper_ne {z : ℂ} (hz : 0 < z.im) : z ≠ 0 := by
  intro h
  rw [h, Complex.zero_im] at hz
  exact (lt_irrefl _ hz)

theorem upper_angle {z : ℂ} (hz : 0 < z.im) :
    0 < z.arg ∧ z.arg < π := by
  have hn := Complex.arg_nonneg_iff.mpr hz.le
  exact ⟨hn.lt_of_ne (fun h => hz.ne' (Complex.arg_eq_zero_iff.mp h.symm).2),
    Complex.arg_lt_pi_iff.mpr (.inr hz.ne')⟩

private theorem polar_ratio (u z : ℂ) (c : ℝ) :
    (c : ℂ) * u / z = ((c * ‖u‖ / ‖z‖ : ℝ) : ℂ) *
      Complex.exp (((u.arg - z.arg : ℝ) : ℂ) * Complex.I) := by
  rw [Complex.ofReal_div, Complex.ofReal_mul, Complex.ofReal_sub, sub_mul,
    Complex.exp_sub, div_mul_div_comm, mul_assoc, Complex.norm_mul_exp_arg_mul_I,
    Complex.norm_mul_exp_arg_mul_I]

section Signed
variable {s : V → ℝ}

private theorem signed_upper (hg : ClawFree G) (hs : Signs s) (hp : PathParity G s)
    (W : Finset V) {b : V → ℝ} (hb : AllPositive b) {t : ℂ} (ht : 0 < t.im) :
    indSum G W (fun v => ((b v * s v : ℝ) : ℂ) * t) ≠ 0 := by
  let f := fun v => if s v = 1 then t.arg else t.arg - π
  have hf : Levels G f := by
    intro r p n hpath i j hi hj ci cj
    have step (x y : V) (h : Cross 0 (f x - r) (f y - r)) : Cross 0 (s x) (s y) := by
      apply (hs.cross_iff x y).mpr
      intro he
      apply h.ne
      simp [f, he]
    exact hp p n hpath i j hi hj (step _ _ ci) (step _ _ cj)
  have hz : Polar (fun v => ((b v * s v : ℝ) : ℂ) * t) (fun v => b v * ‖t‖) f := by
    intro v
    change ((b v * s v : ℝ) : ℂ) * t = ((b v * ‖t‖ : ℝ) : ℂ) *
      Complex.exp ((f v : ℂ) * Complex.I)
    rw [Complex.ofReal_mul, Complex.ofReal_mul, mul_assoc, mul_assoc]
    rcases hs v with h | h
    · simp [f, h]
    · have he : f v = (-t).arg := by
        rw [Complex.arg_neg_eq_arg_sub_pi_of_im_pos ht]
        norm_num [f, h]
      rw [he, ← norm_neg t, Complex.norm_mul_exp_arg_mul_I]
      simp [h]
  obtain ⟨ha, hb'⟩ := upper_angle ht
  have bounds (v : V) : -(π - t.arg) ≤ f v ∧ f v ≤ t.arg := by
    unfold f
    split <;> constructor <;> linarith only [Real.pi_pos]
  have harg (v : V) : |f v| < π := by
    obtain ⟨h₁,h₂⟩ := bounds v
    exact abs_lt.mpr ⟨by linarith only [h₁, ha], h₂.trans_lt hb'⟩
  exact phase_criterion hg W hz (fun v => mul_pos (hb v) (norm_pos_iff.mpr (upper_ne ht)))
    harg hf (sub_nonneg.mpr hb'.le) ha.le (by linarith)
    (fun v => (bounds v).1) (fun v => (bounds v).2)

theorem signed_roots_of_parity [Fintype V] (hg : ClawFree G) (hs : Signs s)
    (hp : PathParity G s) : SignedRoots G s := by
  intro b hb t ht
  rcases lt_or_gt_of_ne ht with h | h
  · have hu : 0 < (conj t).im := by rw [Complex.conj_im]; exact neg_pos.mpr h
    intro he
    have hc := congrArg (starRingEnd ℂ) he
    rw [indSum_map] at hc
    simp only [map_mul, Complex.conj_ofReal, map_zero] at hc
    exact signed_upper hg hs hp univ hb hu hc
  · exact signed_upper hg hs hp univ hb h

end Signed

section Linear
variable [Fintype ι] [Fintype V] {L : V → ι → ℝ}

/-- Even nongeneric real tests cannot give two strict crossings of
opposite parity, by the already proved geometric equivalence. -/
theorem all_real_tests (hL : ∀ v, NonnegativeForm (L v)) (h : SignTest G L) :
    ∀ t, PathParity G (fun v => value (L v) t) := by
  have hd := (sign_iff_geometry G L hL).mp h
  intro t p n hp i j hi hj ci cj
  by_contra hne
  exact (hd p n hp i j hi hj hne).separated t 0
    ((cross_normalized (hL _) (hL _) t).mpr ci)
    ((cross_normalized (hL _) (hL _) t).mpr cj)

/-- The signed ordinate after rotating X through angle -h. -/
def ordinate (X : ι → ℂ) (h : ℝ) : ι → ℝ :=
  fun i => Real.cos h * (X i).im + (- Real.sin h) * (X i).re

omit [Fintype V] in
theorem value_ordinate (A : ι → ℝ) (X : ι → ℂ) (h : ℝ) :
    value A (ordinate X h) = ‖cValue A X‖ * Real.sin ((cValue A X).arg - h) := by
  unfold ordinate
  rw [value_add, value_scale, value_scale, ← cValue_im, ← cValue_re, Real.sin_sub,
    mul_sub, ← mul_assoc, ← mul_assoc ‖cValue A X‖ (Real.cos _),
    Complex.norm_mul_sin_arg, Complex.norm_mul_cos_arg]
  ring

private theorem rotated_levels (hL : ∀ v, NonnegativeForm (L v)) (h : SignTest G L)
    {X : ι → ℂ} (hX : ∀ i, 0 < (X i).im) (γ : ℝ) :
    Levels G (fun v => (cValue (L v) X).arg - γ) := by
  let u := fun v => cValue (L v) X
  have ht (v : V) : 0 < (u v).im := cValue_upper (hL v) hX
  have harg (v : V) : 0 < (u v).arg ∧ (u v).arg < π := upper_angle (ht v)
  have hnorm (v : V) : 0 < ‖u v‖ := norm_pos_iff.mpr (upper_ne (ht v))
  intro r p n hp i j hi hj ci cj
  have inc (x y : V) (hx : (u x).arg - γ - r < 0) (hy : 0 < (u y).arg - γ - r) :
      value (L x) (ordinate X (γ+r)) < 0 ∧ 0 < value (L y) (ordinate X (γ+r)) := by
    rw [value_ordinate, value_ordinate]
    have hlo : 0 < γ + r := by linarith only [(harg x).1, hx]
    have hhi : γ + r < π := by linarith only [(harg y).2, hy]
    exact ⟨mul_neg_of_pos_of_neg (hnorm x)
      (Real.sin_neg_of_neg_of_neg_pi_lt (by change (u x).arg - _ < _; linarith only [hx])
        (by change _ < (u x).arg - _; linarith only [(harg x).1, hhi])),
      mul_pos (hnorm y)
      (Real.sin_pos_of_pos_of_lt_pi (by change _ < (u y).arg - _; linarith only [hy])
        (by change (u y).arg - _ < _; linarith only [(harg y).2, hlo]))⟩
  have lift (x y : V) (hc : Cross 0 ((u x).arg - γ - r) ((u y).arg - γ - r)) :
      Cross 0 (value (L x) (ordinate X (γ+r))) (value (L y) (ordinate X (γ+r))) := by
    rcases hc with hc | hc
    · exact .inl (inc x y hc.1 hc.2)
    · exact .inr (inc y x hc.1 hc.2)
  exact all_real_tests hL h (ordinate X (γ+r)) p n hp i j hi hj
    (lift _ _ ci) (lift _ _ cj)

theorem stable_ratio (hL : ∀ v, NonnegativeForm (L v)) (hg : ClawFree G)
    (h : SignTest G L) {b : V → ℝ} (hb : AllPositive b) {X : ι → ℂ}
    (hX : ∀ i, 0 < (X i).im) {z : ℂ} (hz : z ≠ 0) (hγ : 0 ≤ z.arg) :
    indSum G univ (fun v => (b v : ℂ) * cValue (L v) X / z) ≠ 0 := by
  let u := fun v => cValue (L v) X
  have ht (v : V) : 0 < (u v).im := cValue_upper (hL v) hX
  have hρ (v : V) : 0 < b v * ‖u v‖ / ‖z‖ :=
    div_pos (mul_pos (hb v) (norm_pos_iff.mpr (upper_ne (ht v)))) (norm_pos_iff.mpr hz)
  have harg (v : V) : |(u v).arg - z.arg| < π := by
    obtain ⟨h₁, h₂⟩ := upper_angle (ht v)
    exact abs_lt.mpr ⟨by linarith only [h₁, Complex.arg_le_pi z], by linarith only [h₂, hγ]⟩
  exact phase_criterion hg univ (fun v => polar_ratio _ _ _) hρ harg
    (rotated_levels hL h hX z.arg) hγ (sub_nonneg.mpr (Complex.arg_le_pi z))
    (by linarith) (fun v => by change -z.arg ≤ (u v).arg - z.arg
                               linarith only [(upper_angle (ht v)).1])
    (fun v => sub_le_sub_right (upper_angle (ht v)).2.le _)

theorem stableI_of_sign (hL : ∀ v, NonnegativeForm (L v)) (hg : ClawFree G)
    (h : SignTest G L) : StableI G L := by
  intro b hb X hX
  simpa only [div_one] using stable_ratio hL hg h hb hX one_ne_zero
    (show 0 ≤ (1 : ℂ).arg by simp)

theorem stableF_of_sign (hL : ∀ v, NonnegativeForm (L v)) (hg : ClawFree G)
    (h : SignTest G L) : StableF G L := by
  intro b hb z hz X hX
  rw [homSum_div G _ (upper_ne hz)]
  exact mul_ne_zero (pow_ne_zero _ (upper_ne hz))
    (stable_ratio hL hg h hb hX (upper_ne hz) (upper_angle hz).1.le)


end Linear
end InducedPaths
