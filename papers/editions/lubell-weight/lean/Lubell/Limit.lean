module

public import Lubell.Basic
public import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Topology.Order.Compact
public import Mathlib.Tactic.Choose
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.SimpRw

@[expose] public section

/-! Attainment and the passage from finite bounds to the exponential rate. -/

namespace Lubell

open Filter
open scoped Topology

/-- Equivalence with maximality under inclusion in Mathlib's order-theoretic definition. -/
theorem isMaxAC_iff {n : ℕ} (A : Family n) :
    IsMaxAC A ↔ IsMaxAntichain (· ≤ ·) (↑A : Set (Finset (Fin n))) := by
  constructor
  · rintro ⟨hA, hc⟩
    refine ⟨hA, ?_⟩
    intro B hB hAB
    refine Set.Subset.antisymm hAB ?_
    intro s hs
    obtain ⟨t, ht, hst⟩ := hc s
    have he : s = t := hst.elim (hB.eq hs (hAB ht)) (hB.eq' hs (hAB ht))
    exact he.symm ▸ ht
  · intro h
    refine ⟨h.1, ?_⟩
    intro s
    by_contra hc
    have hin : IsAntichain (· ≤ ·) (insert s (↑A : Set (Finset (Fin n)))) :=
      isAntichain_insert.mpr ⟨h.1, fun t ht _ =>
        ⟨fun hst => hc ⟨t, ht, Or.inl hst⟩, fun hts => hc ⟨t, ht, Or.inr hts⟩⟩⟩
    have he := h.2 hin (Set.subset_insert s _)
    have hs : s ∈ (↑A : Set (Finset (Fin n))) := he.symm ▸ Set.mem_insert s _
    exact hc ⟨s, hs, Or.inl (Finset.Subset.refl _)⟩

private theorem weights_finite (n : ℕ) :
    {x : ℝ | ∃ A : Family n, IsMaxAC A ∧ lubell A = x}.Finite := by
  refine (Set.finite_range (fun A : Family n => lubell A)).subset ?_
  rintro x ⟨A, _, hA⟩
  exact ⟨A, hA⟩

/-- The family consisting just of the empty set supplies a candidate even at rank zero. -/
theorem minimum_attained (n : ℕ) :
    ∃ A : Family n, IsMaxAC A ∧ lubell A = minWeight n := by
  have h : IsMaxAC ({∅} : Family n) := by
    refine ⟨by simp, fun s => ⟨∅, by simp, Or.inr (Finset.empty_subset s)⟩⟩
  exact (weights_finite n).isCompact.sInf_mem ⟨_, _, h, rfl⟩

theorem minWeight_le {n : ℕ} {A : Family n} (h : IsMaxAC A) :
    minWeight n ≤ lubell A :=
  csInf_le (weights_finite n).isCompact.bddBelow ⟨A, h, rfl⟩

private theorem sqrt_two_pow_twice (k : ℕ) :
    Real.sqrt 2 ^ (2 * k) = (2 : ℝ) ^ k := by
  rw [pow_mul, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]

/-- Choosing half the dimension absorbs all rounding losses in a constant factor. -/
theorem half_dimension_bound (n : ℕ) :
    ((n : ℝ) + 1) * (1 / (2 : ℝ) ^ (n / 2) + 2 ^ (n / 2) / (2 : ℝ) ^ n) ≤
      (3 * ((n : ℝ) + 1)) / Real.sqrt 2 ^ n := by
  have hs : 1 ≤ Real.sqrt 2 := Real.one_le_sqrt.mpr (by norm_num)
  have h₁ : 1 / (2 : ℝ) ^ (n / 2) ≤ 2 / Real.sqrt 2 ^ n := by
    rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul,
        ← sqrt_two_pow_twice (n / 2)]
    calc
      _ ≤ Real.sqrt 2 ^ (2 + 2 * (n / 2)) := pow_le_pow_right₀ hs (by omega)
      _ = _ := by rw [pow_add, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
  have h₂ : (2 : ℝ) ^ (n / 2) / 2 ^ n ≤ 1 / Real.sqrt 2 ^ n := by
    rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul,
        ← sqrt_two_pow_twice (n / 2), ← sqrt_two_pow_twice n, ← pow_add]
    exact pow_le_pow_right₀ hs (by omega)
  calc
    _ ≤ ((n : ℝ) + 1) * (2 / Real.sqrt 2 ^ n + 1 / Real.sqrt 2 ^ n) :=
        mul_le_mul_of_nonneg_left (add_le_add h₁ h₂) (by positivity)
    _ = _ := by ring

/-- The lower and upper estimates have a common exponential factor. -/
theorem scaled_bounds
    (hl : ∀ {n : ℕ} (A : Family n), IsMaxAC A → (1 : ℝ) / 2^((n+1)/2) ≤ lubell A)
    (hu : ∀ n r : ℕ, ∃ A : Family n, IsMaxAC A ∧
      lubell A ≤ ((n : ℝ) + 1) * ((1 : ℝ) / 2^r + (2 : ℝ)^r / 2^n))
    (n : ℕ) :
    (1 / Real.sqrt 2) / Real.sqrt 2 ^ n ≤ minWeight n ∧
    minWeight n ≤ (3 * ((n : ℝ) + 1)) / Real.sqrt 2 ^ n := by
  constructor
  · obtain ⟨A, hA, he⟩ := minimum_attained n
    rw [← he, div_div, ← pow_succ']
    refine le_trans ?_ (hl A hA)
    apply one_div_le_one_div_of_le (by positivity)
    rw [← sqrt_two_pow_twice]
    exact pow_le_pow_right₀ (Real.one_le_sqrt.mpr (by norm_num)) (by omega)
  · obtain ⟨A, hA, hw⟩ := hu n (n / 2)
    exact (minWeight_le hA).trans (hw.trans (half_dimension_bound n))

private theorem const_root {c : ℝ} (hc : 0 < c) :
    Tendsto (fun n : ℕ => c ^ ((1 : ℝ) / n)) atTop (𝓝 1) := by
  simpa only [Real.rpow_zero] using
    (tendsto_const_nhds (x := c)).rpow
      (tendsto_one_div_atTop_nhds_zero_nat (𝕜 := ℝ)) (Or.inl hc.ne')

private theorem linear_root :
    Tendsto (fun n : ℕ => ((6 : ℝ) * n) ^ ((1 : ℝ) / n)) atTop (𝓝 1) := by
  have hx : Tendsto (fun n : ℕ => (n : ℝ) ^ ((1 : ℝ) / n)) atTop (𝓝 1) :=
    tendsto_rpow_div.comp tendsto_natCast_atTop_atTop
  simp_rw [Real.mul_rpow (by norm_num : (0 : ℝ) ≤ 6) (Nat.cast_nonneg _)]
  simpa only [one_mul] using (const_root (show (0 : ℝ) < 6 by norm_num)).mul hx

private theorem root_div (n : ℕ) (hn : 0 < n) (x : ℝ) (hx : 0 ≤ x) :
    (x / Real.sqrt 2 ^ n) ^ ((1 : ℝ) / n) = x ^ ((1 : ℝ) / n) / Real.sqrt 2 := by
  rw [Real.div_rpow hx (by positivity), one_div, Real.pow_rpow_inv_natCast
    (Real.sqrt_nonneg _) hn.ne']

/-- The two finite bounds imply convergence for the whole sequence of dimensions. -/
theorem rate
    (hl : ∀ {n : ℕ} (A : Family n), IsMaxAC A → (1 : ℝ) / 2^((n+1)/2) ≤ lubell A)
    (hu : ∀ n r : ℕ, ∃ A : Family n, IsMaxAC A ∧
      lubell A ≤ ((n : ℝ) + 1) * ((1 : ℝ) / 2^r + (2 : ℝ)^r / 2^n)) :
    Tendsto (fun n : ℕ => (minWeight n) ^ ((1 : ℝ) / n)) atTop
      (𝓝 (1 / Real.sqrt 2)) := by
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
    ((const_root (show 0 < 1 / Real.sqrt 2 by positivity)).div_const (Real.sqrt 2))
    (linear_root.div_const (Real.sqrt 2)) ?_ ?_
  · filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
    rw [← root_div n hn (1 / Real.sqrt 2) (by positivity)]
    exact Real.rpow_le_rpow (by positivity) (scaled_bounds hl hu n).1 (by positivity)
  · filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
    rw [← root_div n hn (6 * n) (by positivity)]
    have hn' : (1 : ℝ) ≤ n := by exact_mod_cast Nat.succ_le_of_lt hn
    obtain ⟨hlow, hupp⟩ := scaled_bounds hl hu n
    exact Real.rpow_le_rpow (le_trans (by positivity) hlow)
      (hupp.trans (div_le_div_of_nonneg_right (by linarith only [hn']) (by positivity)))
      (by positivity)

open Asymptotics

private theorem logarithmic_error
    (hb : ∀ n : ℕ, (1 / Real.sqrt 2) / Real.sqrt 2 ^ n ≤ minWeight n ∧
      minWeight n ≤ (3 * ((n : ℝ) + 1)) / Real.sqrt 2 ^ n) :
    (fun n : ℕ => Real.logb 2 (minWeight n) + (n : ℝ) / 2)
      =O[atTop] (fun n : ℕ => Real.logb 2 n) := by
  refine isBigO_iff.mpr ⟨2, ?_⟩
  filter_upwards [eventually_ge_atTop (6 : ℕ)] with n hn
  have hn' : (6 : ℝ) ≤ n := by exact_mod_cast hn
  have hn0 : (0 : ℝ) < n := by linarith
  have hp : 0 < minWeight n := lt_of_lt_of_le (by positivity) (hb n).1
  have hlo : ((n : ℝ) ^ 2)⁻¹ ≤ minWeight n * Real.sqrt 2 ^ n := by
    rw [← one_div]
    have hsq : Real.sqrt 2 ≤ (n : ℝ) ^ 2 := by
      have h : Real.sqrt 2 ≤ 2 := by
        nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
      exact h.trans (by nlinarith)
    exact (one_div_le_one_div_of_le (by positivity) hsq).trans
      ((div_le_iff₀ (by positivity)).mp (hb n).1)
  have hhi : minWeight n * Real.sqrt 2 ^ n ≤ (n : ℝ) ^ 2 := by
    exact ((le_div_iff₀ (by positivity)).mp (hb n).2).trans (by nlinarith)
  have hlog : Real.logb 2 (minWeight n * Real.sqrt 2 ^ n) =
      Real.logb 2 (minWeight n) + (n : ℝ) / 2 := by
    rw [Real.logb_mul hp.ne' (by positivity), Real.logb_pow, Real.sqrt_eq_rpow,
        Real.logb_rpow (by norm_num : (0 : ℝ) < 2) (by norm_num)]
    ring
  have h₁ := Real.logb_le_logb_of_le (show (1 : ℝ) < 2 by norm_num) (by positivity) hlo
  have h₂ := Real.logb_le_logb_of_le (show (1 : ℝ) < 2 by norm_num) (by positivity) hhi
  rw [Real.logb_inv, Real.logb_pow, hlog, Nat.cast_ofNat] at h₁
  rw [hlog, Real.logb_pow, Nat.cast_ofNat] at h₂
  rw [Real.norm_eq_abs, Real.norm_eq_abs]
  exact (abs_le.mpr ⟨h₁, h₂⟩).trans (mul_le_mul_of_nonneg_left (le_abs_self _) (by norm_num))

/-- A sequence of attaining maximal antichains. The exponent error is logarithmic,
and in particular sublinear, as requested in the first question. -/
theorem exponential_witness
    (hl : ∀ {n : ℕ} (A : Family n), IsMaxAC A → (1 : ℝ) / 2^((n+1)/2) ≤ lubell A)
    (hu : ∀ n r : ℕ, ∃ A : Family n, IsMaxAC A ∧
      lubell A ≤ ((n : ℝ) + 1) * ((1 : ℝ) / 2^r + (2 : ℝ)^r / 2^n)) :
    ∃ (A : ∀ n : ℕ, Family n) (e : ℕ → ℝ),
      (∀ n : ℕ, IsMaxAntichain (· ≤ ·) (↑(A n) : Set (Finset (Fin n))) ∧
        lubell (A n) = minWeight n ∧ minWeight n = (2 : ℝ) ^ (-(n : ℝ) / 2 + e n)) ∧
      e =O[atTop] (fun n : ℕ => Real.logb 2 n) ∧ e =o[atTop] (fun n : ℕ => (n : ℝ)) := by
  choose A hmax hmin using minimum_attained
  have hb := scaled_bounds hl hu
  have he := logarithmic_error hb
  refine ⟨A, fun n => Real.logb 2 (minWeight n) + (n : ℝ) / 2, ?_, he, ?_⟩
  · intro n
    refine ⟨(isMaxAC_iff _).mp (hmax n), hmin n, ?_⟩
    have hp : 0 < minWeight n := lt_of_lt_of_le (by positivity) (hb n).1
    rw [show -(n : ℝ) / 2 + (Real.logb 2 (minWeight n) + (n : ℝ) / 2)
          = Real.logb 2 (minWeight n) by ring,
        Real.rpow_logb (by norm_num : (0 : ℝ) < 2) (by norm_num) hp]
  · exact he.trans_isLittleO
      ((Real.isLittleO_logb_id_atTop (b := 2)).comp_tendsto tendsto_natCast_atTop_atTop)

end Lubell
