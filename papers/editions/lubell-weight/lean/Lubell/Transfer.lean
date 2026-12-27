module

public import Lubell.Basic
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Positivity

@[expose] public section

/-! The sharp finite estimate implies the all-parameter input of the limit argument. -/

namespace Lubell

/-- For ranks outside the range of the finite bound, the family consisting
of the empty set has weight one and already satisfies the relaxed estimate. -/
theorem upper_of_sharp
    (sharp : ∀ (n r : ℕ), 1 ≤ r → r ≤ n →
      ∃ A : Family n, IsMaxAC A ∧ lubell A ≤ (r : ℝ) / 2 ^ r +
        (((n : ℝ) - r + 3) * (2 : ℝ) ^ (r - 1) / 2 ^ n - 1 / 2 ^ n))
    (n r : ℕ) :
    ∃ A : Family n, IsMaxAC A ∧ lubell A ≤
      ((n : ℝ) + 1) * ((1 : ℝ) / 2 ^ r + (2 : ℝ) ^ r / 2 ^ n) := by
  by_cases h : 1 ≤ r ∧ r ≤ n
  · obtain ⟨hr, hrn⟩ := h
    obtain ⟨A, hA, hw⟩ := sharp n r hr hrn
    refine ⟨A, hA, hw.trans ?_⟩
    have hr' : (1 : ℝ) ≤ r := by exact_mod_cast hr
    have hrn' : (r : ℝ) ≤ n := by exact_mod_cast hrn
    rw [mul_add, ← mul_div_assoc, ← mul_div_assoc, mul_one]
    refine add_le_add (div_le_div_of_nonneg_right (by linarith) (by positivity)) ?_
    refine (sub_le_self _ (by positivity)).trans (div_le_div_of_nonneg_right ?_ (by positivity))
    calc
      _ ≤ ((n : ℝ) + 1) * 2 * 2 ^ (r - 1) :=
        mul_le_mul_of_nonneg_right (by linarith) (by positivity)
      _ = _ := by rw [mul_assoc, ← pow_succ', Nat.sub_add_cancel hr]
  · have hA : IsMaxAC ({∅} : Family n) := by
      refine ⟨by simp, fun s => ⟨∅, by simp, Or.inr (Finset.empty_subset s)⟩⟩
    refine ⟨{∅}, hA, ?_⟩
    rw [show lubell ({∅} : Family n) = 1 by simp [lubell]]
    apply one_le_mul_of_one_le_of_one_le (by linarith [Nat.cast_nonneg (α := ℝ) n])
    by_cases hr : r = 0
    · exact le_add_of_le_of_nonneg (by simp [hr]) (by positivity)
    · have hnr : n ≤ r := by omega
      exact le_add_of_nonneg_of_le (by positivity)
        ((one_le_div (by positivity)).mpr (pow_le_pow_right₀ (by norm_num) hnr))

end Lubell
