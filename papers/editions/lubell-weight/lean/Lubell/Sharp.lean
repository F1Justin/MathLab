module

public import Lubell.Average
public import Lubell.DualCount
public import Lubell.Positive
public import Lubell.Refinement
public import Mathlib.Tactic.Choose

@[expose] public section

/-! Assemble the two witness counts and sum the resulting estimates over the layers. -/

open Finset

namespace Lubell

/-- Given the multiplicity-adjusted negative count, choose a family for
each matrix. The union bound controls membership in the chosen family
regardless of how the choice was made. -/
theorem sharp_from_neg
    (neg : ∀ {n r : ℕ} (y : Vec r), y ≠ 0 → ∀ s : Finset (Fin n),
      ((univ.filter fun v : Fin n → Vec r => 2 ^ (r - 1 - s.card) ≤
        Nat.card {f : Dual r // f y = 1 ∧ ∀ i, (i ∈ s ↔ f (v i) = 0)}).card : ℝ) ≤
        (Fintype.card (Fin n → Vec r) : ℝ) * ((2 : ℝ) ^ min s.card (r - 1) / 2 ^ n))
    (n r : ℕ) (hr : 1 ≤ r) (hrn : r ≤ n) :
    ∃ A : Family n, IsMaxAC A ∧ lubell A ≤ (r : ℝ) / 2 ^ r +
      (((n : ℝ) - r + 3) * (2 : ℝ) ^ (r - 1) / 2 ^ n - 1 / 2 ^ n) := by
  obtain ⟨y, hy⟩ := exists_nonzero_vec r hr
  choose F hF hcut using fun v : Fin n → Vec r => refined_boundary n r v y
  let p (k : ℕ) := (if 1 ≤ k ∧ k ≤ r then (1 : ℝ) / 2 ^ r else 0) +
    (2 : ℝ) ^ min k (r - 1) / 2 ^ n
  have h (s : Finset (Fin n)) :
      ((univ.filter fun v => s ∈ F v).card : ℝ) ≤
        (Fintype.card (Fin n → Vec r) : ℝ) * p s.card := by
    let P := univ.filter fun v : Fin n → Vec r => (∑ i ∈ s, v i) = y ∧ s.card ≤ r
    let N := univ.filter fun v : Fin n → Vec r => 2 ^ (r - 1 - s.card) ≤
      Nat.card {f : Dual r // f y = 1 ∧ ∀ i, (i ∈ s ↔ f (v i) = 0)}
    have hs : (univ.filter fun v => s ∈ F v) ⊆ P ∪ N := by
      intro v hv
      apply mem_union.mpr
      rcases hcut v s (mem_filter.mp hv).2 with hp | hn
      · exact Or.inl (mem_filter.mpr ⟨mem_univ _, hp⟩)
      · exact Or.inr (mem_filter.mpr ⟨mem_univ _, hn⟩)
    have hc : ((univ.filter fun v => s ∈ F v).card : ℝ) ≤ (P.card : ℝ) + N.card := by
      exact_mod_cast (card_le_card hs).trans (card_union_le P N)
    unfold p
    rw [mul_add]
    exact hc.trans (add_le_add (positive_bound y hy s) (neg y hy s))
  obtain ⟨v, hv⟩ := exists_small_lubell F p h
  unfold p at hv
  rw [sum_add_distrib, sum_positive n r hrn, sum_negative n r hr hrn] at hv
  exact ⟨F v, hF v, hv⟩

end Lubell
