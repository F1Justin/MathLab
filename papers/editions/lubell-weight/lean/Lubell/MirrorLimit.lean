module

public import Lubell.Layer
public import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
public import Mathlib.Topology.Order.Compact
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.SimpRw

@[expose] public section

/-! Complement-closed maximal antichains. We take the finite construction as
input, retain its exact odd-rank sum, and extract both asymptotic assertions. -/

namespace Lubell

open Filter Finset Asymptotics
open scoped Topology

/-- Closure under complementation in the entire ground set. -/
def IsClosed {n : ℕ} (A : Family n) : Prop := ∀ s ∈ A, sᶜ ∈ A

/-- This infimum is used as a minimum only in dimensions where the family exists. -/
noncomputable def closedMinWeight (n : ℕ) : ℝ :=
  sInf {x : ℝ | ∃ A : Family n, IsMaxAC A ∧ IsClosed A ∧ lubell A = x}

/-- The odd-rank estimate of the complement-closed construction on 2d+1 coordinates. -/
noncomputable def mirrorBound (n d : ℕ) : ℝ :=
  (2 / ((2 : ℝ)^d + 1)) * ∑ j ∈ (range (d+2)).filter Odd,
    ((2*d+1).choose j : ℝ) / (n.choose j : ℝ)

private theorem closed_weights_finite (n : ℕ) :
    {x : ℝ | ∃ A : Family n, IsMaxAC A ∧ IsClosed A ∧ lubell A = x}.Finite := by
  refine (Set.finite_range (fun A : Family n => lubell A)).subset ?_
  rintro x ⟨A, _, _, hA⟩
  exact ⟨A, hA⟩

theorem closedMinWeight_le {n : ℕ} {A : Family n} (hm : IsMaxAC A) (hc : IsClosed A) :
    closedMinWeight n ≤ lubell A :=
  csInf_le (closed_weights_finite n).isCompact.bddBelow ⟨A, hm, hc, rfl⟩

/-- Each binomial ratio is at most one. The two rounding choices cost at most
a factor four when replacing 2^d by the exponential factor (√2)^n. -/
theorem mirrorBound_le (n : ℕ) (hn : 4 ≤ n) :
    mirrorBound n ((n - 2) / 2) ≤ 8 * (n : ℝ) / Real.sqrt 2 ^ n := by
  let d := (n - 2) / 2
  have hm : 2*d+1 ≤ n := by unfold d; omega
  have hdn : d+2 ≤ n := by unfold d; omega
  have hsum : (∑ j ∈ (range (d+2)).filter Odd,
      ((2*d+1).choose j : ℝ) / (n.choose j : ℝ)) ≤ (n : ℝ) := by
    calc
      _ ≤ ∑ _j ∈ (range (d+2)).filter Odd, (1 : ℝ) := by
        refine sum_le_sum ?_
        intro j hj
        have hj' := mem_range.mp (mem_filter.mp hj).1
        have hp : 0 < (n.choose j : ℝ) := by exact_mod_cast Nat.choose_pos (by omega : j ≤ n)
        exact (div_le_one hp).mpr (by exact_mod_cast Nat.choose_le_choose j hm)
      _ = (((range (d+2)).filter Odd).card : ℝ) := by simp
      _ ≤ (n : ℝ) := by
        have hcard := card_filter_le (range (d+2)) Odd
        rw [card_range] at hcard
        exact_mod_cast hcard.trans hdn
  have hexp : Real.sqrt 2 ^ n ≤ 4 * (2 : ℝ) ^ d := by
    calc
      _ ≤ Real.sqrt 2 ^ (2 * (d + 2)) :=
        pow_le_pow_right₀ (Real.one_le_sqrt.mpr (by norm_num)) (by unfold d; omega)
      _ = _ := by rw [pow_mul, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2), pow_add]; ring
  have hc : 2 / ((2 : ℝ)^d + 1) ≤ 8 / Real.sqrt 2 ^ n := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    linarith only [hexp]
  unfold mirrorBound
  refine (mul_le_mul_of_nonneg_left hsum (by positivity)).trans ?_
  exact (mul_le_mul_of_nonneg_right hc (Nat.cast_nonneg _)).trans_eq (by ring)

private theorem geometric_order {f : ℕ → ℝ}
    (h : ∀ n : ℕ, 4 ≤ n → 0 ≤ f n ∧ f n ≤ 8 * (n : ℝ) / Real.sqrt 2 ^ n) :
    f =O[atTop] (fun n : ℕ => (n : ℝ) * (2 : ℝ) ^ (-(n : ℝ) / 2)) := by
  refine isBigO_iff.mpr ⟨8, ?_⟩
  filter_upwards [eventually_ge_atTop (4 : ℕ)] with n hn
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (h n hn).1,
      abs_of_nonneg (by positivity), neg_div, Real.rpow_neg (by norm_num : (0 : ℝ) ≤ 2)]
  refine (h n hn).2.trans_eq ?_
  rw [Real.sqrt_eq_rpow, ← Real.rpow_mul_natCast (by norm_num : (0 : ℝ) ≤ 2),
      show (1 : ℝ) / 2 * n = (n : ℝ) / 2 by ring, div_eq_mul_inv, mul_assoc]

/-- The numeric bound itself has the stated order, independently of the construction. -/
theorem mirrorBound_bigO :
    (fun n : ℕ => mirrorBound n ((n - 2) / 2))
      =O[atTop] (fun n : ℕ => (n : ℝ) * (2 : ℝ) ^ (-(n : ℝ) / 2)) := by
  refine geometric_order (fun n hn => ⟨?_, mirrorBound_le n hn⟩)
  unfold mirrorBound
  exact mul_nonneg (by positivity) (sum_nonneg fun _ _ => by positivity)

private theorem constant_root {c : ℝ} (hc : 0 < c) :
    Tendsto (fun n : ℕ => c ^ ((1 : ℝ) / n)) atTop (𝓝 1) := by
  simpa only [Real.rpow_zero] using
    (tendsto_const_nhds (x := c)).rpow
      (tendsto_one_div_atTop_nhds_zero_nat (𝕜 := ℝ)) (Or.inl hc.ne')

private theorem eight_n_root :
    Tendsto (fun n : ℕ => ((8 : ℝ) * n) ^ ((1 : ℝ) / n)) atTop (𝓝 1) := by
  have hx : Tendsto (fun n : ℕ => (n : ℝ) ^ ((1 : ℝ) / n)) atTop (𝓝 1) :=
    tendsto_rpow_div.comp tendsto_natCast_atTop_atTop
  simp_rw [Real.mul_rpow (by norm_num : (0 : ℝ) ≤ 8) (Nat.cast_nonneg _)]
  simpa only [one_mul] using (constant_root (show (0 : ℝ) < 8 by norm_num)).mul hx

private theorem geometric_root (n : ℕ) (hn : 0 < n) (x : ℝ) (hx : 0 ≤ x) :
    (x / Real.sqrt 2 ^ n) ^ ((1 : ℝ) / n) = x ^ ((1 : ℝ) / n) / Real.sqrt 2 := by
  rw [Real.div_rpow hx (by positivity), one_div, Real.pow_rpow_inv_natCast
    (Real.sqrt_nonneg _) hn.ne']

section Construction

variable (hc : ∀ n : ℕ, 4 ≤ n → ∃ A : Family n, IsMaxAC A ∧ IsClosed A ∧
  lubell A ≤ mirrorBound n ((n - 2) / 2))
include hc

theorem closed_attained (n : ℕ) (hn : 4 ≤ n) :
    ∃ A : Family n, IsMaxAC A ∧ IsClosed A ∧ lubell A = closedMinWeight n := by
  obtain ⟨A, hm, hcl, _⟩ := hc n hn
  exact (closed_weights_finite n).isCompact.sInf_mem ⟨_, A, hm, hcl, rfl⟩

theorem closed_bounds (n : ℕ) (hn : 4 ≤ n) :
    (1 / Real.sqrt 2) / Real.sqrt 2 ^ n ≤ closedMinWeight n ∧
    closedMinWeight n ≤ mirrorBound n ((n - 2) / 2) := by
  constructor
  · obtain ⟨A, hm, _, he⟩ := closed_attained hc n hn
    rw [← he, div_div, ← pow_succ']
    refine le_trans ?_ (lower A hm)
    apply one_div_le_one_div_of_le (by positivity)
    calc
      _ = Real.sqrt 2 ^ (2 * ((n + 1) / 2)) := by
        rw [pow_mul, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
      _ ≤ _ := pow_le_pow_right₀ (Real.one_le_sqrt.mpr (by norm_num)) (by omega)
  · obtain ⟨A, hm, hcl, hw⟩ := hc n hn
    exact (closedMinWeight_le hm hcl).trans hw

theorem closedMinWeight_bigO :
    closedMinWeight =O[atTop] (fun n : ℕ => (n : ℝ) * (2 : ℝ) ^ (-(n : ℝ) / 2)) := by
  apply geometric_order
  intro n hn
  obtain ⟨hl, hu⟩ := closed_bounds hc n hn
  exact ⟨le_trans (by positivity) hl, hu.trans (mirrorBound_le n hn)⟩

/-- The complement-closed minimum has the same exponential rate. -/
theorem closed_rate :
    Tendsto (fun n : ℕ => closedMinWeight n ^ ((1 : ℝ) / n)) atTop
      (𝓝 (1 / Real.sqrt 2)) := by
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
    ((constant_root (show 0 < 1 / Real.sqrt 2 by positivity)).div_const (Real.sqrt 2))
    (eight_n_root.div_const (Real.sqrt 2)) ?_ ?_
  · filter_upwards [eventually_ge_atTop (4 : ℕ)] with n hn
    rw [← geometric_root n (by omega) (1 / Real.sqrt 2) (by positivity)]
    exact Real.rpow_le_rpow (by positivity) (closed_bounds hc n hn).1 (by positivity)
  · filter_upwards [eventually_ge_atTop (4 : ℕ)] with n hn
    rw [← geometric_root n (by omega) (8 * n) (by positivity)]
    obtain ⟨hlo, hhi⟩ := closed_bounds hc n hn
    exact Real.rpow_le_rpow (le_trans (by positivity) hlo)
      (hhi.trans (mirrorBound_le n hn)) (by positivity)

end Construction
end Lubell
