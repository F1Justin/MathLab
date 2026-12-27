module

public import Lubell.Negative
public import Lubell.Sharp
public import Lubell.Limit
public import Lubell.Transfer

@[expose] public section

/-!
# Minimum Lubell weight of maximal antichains

Theorem 1 and Questions 1 and 2 of Horn, Paprzycki and Walsh, Section 6,
arXiv:2612.22488v1. The integer divisions in the lower bound implement
the ceiling of n/2 followed by the floor of half that integer.
-/

namespace Lubell

open Filter
open scoped Topology

/-- A matrix exists for which the two boundary contributions together
satisfy the stated finite upper estimate. -/
theorem upper (n r : ℕ) (hr : 1 ≤ r) (hrn : r ≤ n) :
    ∃ A : Family n, IsMaxAC A ∧ lubell A ≤ (r : ℝ) / 2 ^ r +
      (((n : ℝ) - r + 3) * (2 : ℝ) ^ (r - 1) / 2 ^ n - 1 / 2 ^ n) :=
  sharp_from_neg negative_bound n r hr hrn

/-- Theorem 1, finite bounds. All powers with natural exponents are
written as quotients with positive denominators. -/
theorem finite_bounds (n r : ℕ) (hr : 1 ≤ r) (hrn : r ≤ n) :
    (1 : ℝ) / (((n + 1) / 2).choose (((n + 1) / 2) / 2) : ℝ) ≤ minWeight n ∧
    minWeight n ≤ (r : ℝ) / 2 ^ r +
      (((n : ℝ) - r + 3) * (2 : ℝ) ^ (r - 1) / 2 ^ n - 1 / 2 ^ n) := by
  obtain ⟨A, hA, hw⟩ := minimum_attained n
  obtain ⟨B, hB, hu⟩ := upper n r hr hrn
  exact ⟨(lower_middle A hA).trans_eq hw, (minWeight_le hB).trans hu⟩

/-- Question 1. A sequence of inclusion-maximal antichains attaining
the minimum in every dimension has sublinear exponent error. -/
theorem hpw_one :
    ∃ (A : ∀ n : ℕ, Family n) (e : ℕ → ℝ),
      (∀ n : ℕ, IsMaxAntichain (· ≤ ·) (↑(A n) : Set (Finset (Fin n))) ∧
        lubell (A n) = minWeight n ∧ minWeight n = (2 : ℝ) ^ (-(n : ℝ) / 2 + e n)) ∧
      e =O[atTop] (fun n : ℕ => Real.logb 2 n) ∧ e =o[atTop] (fun n : ℕ => (n : ℝ)) :=
  exponential_witness lower (upper_of_sharp upper)

/-- Question 2. The minimum weight has a limit after taking nth roots. -/
theorem hpw_two :
    Tendsto (fun n : ℕ => (minWeight n) ^ ((1 : ℝ) / n)) atTop
      (𝓝 (1 / Real.sqrt 2)) :=
  rate lower (upper_of_sharp upper)

end Lubell
