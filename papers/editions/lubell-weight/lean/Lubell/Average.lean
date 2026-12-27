module

public import Lubell.Layer
public import Mathlib.Tactic.SimpRw

@[expose] public section

/-!
The family is sampled from a finite space. Counting per set and then
summing by rank turns pointwise bounds into a bound for one outcome.
-/

open Finset

namespace Lubell

/-- No independence assumptions are needed. The bound on the count of
outcomes containing each set is allowed to depend on the size of that set. -/
theorem exists_small_lubell {Ω : Type*} [Fintype Ω] [Nonempty Ω] {n : ℕ}
    (F : Ω → Family n) (p : ℕ → ℝ)
    (h : ∀ s : Finset (Fin n), ((univ.filter fun ω ↦ s ∈ F ω).card : ℝ) ≤
      (Fintype.card Ω : ℝ) * p s.card) :
    ∃ ω, lubell (F ω) ≤ ∑ k ∈ range (n + 1), p k := by
  have expand (ω : Ω) :
      lubell (F ω) = ∑ s ∈ (univ : Family n),
        if s ∈ F ω then (n.choose s.card : ℝ)⁻¹ else 0 := by
    rw [← sum_filter, filter_mem_eq_of_subset (subset_univ _), lubell]
  have hsum : (∑ ω, lubell (F ω)) ≤ ∑ _ω : Ω, ∑ k ∈ range (n + 1), p k := by
    simp_rw [expand]
    rw [sum_comm, sum_const, card_univ, nsmul_eq_mul, ← sum_by_layer n p, mul_sum]
    refine sum_le_sum fun s _ ↦ ?_
    rw [← sum_filter, sum_const, nsmul_eq_mul, ← mul_assoc]
    exact mul_le_mul_of_nonneg_right (h s) (inv_nonneg.mpr (Nat.cast_nonneg _))
  obtain ⟨ω, _, hω⟩ := exists_le_of_sum_le univ_nonempty hsum
  exact ⟨ω, hω⟩

end Lubell
