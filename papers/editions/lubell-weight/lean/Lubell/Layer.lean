module

public import Lubell.Basic
public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Algebra.Ring.GeomSum
public import Mathlib.Data.Nat.Choose.Bounds
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
Counting in the Boolean lattice. The lower estimate is the middle-layer
argument of Horn, Paprzycki and Walsh. The proof uses only comparability
with the family and keeps the central binomial coefficient with its rounding.
-/

open Finset

namespace Lubell

/-- For any function of the rank, the reciprocal binomial weight cancels
the multiplicity of each layer. -/
theorem sum_by_layer (n : ℕ) (f : ℕ → ℝ) :
    (∑ s ∈ (univ : Family n), f s.card * (n.choose s.card : ℝ)⁻¹) =
      ∑ k ∈ range (n + 1), f k := by
  calc
    (∑ s ∈ (univ : Family n), f s.card * (n.choose s.card : ℝ)⁻¹) =
        ∑ k ∈ range (n + 1), ∑ s ∈ (univ : Family n) with s.card = k,
          f k * (n.choose k : ℝ)⁻¹ := by
      rw [sum_fiberwise_of_maps_to']
      intro s _
      exact mem_range.mpr (Nat.lt_succ_of_le (by simpa using s.card_le_univ))
    _ = ∑ k ∈ range (n + 1), f k := by
      refine sum_congr rfl fun k hk ↦ ?_
      have hk' : (n.choose k : ℝ) ≠ 0 := by
        exact_mod_cast Nat.choose_ne_zero (Nat.le_of_lt_succ (mem_range.mp hk))
      rw [univ_filter_card_eq, sum_const, card_powersetCard, card_univ, Fintype.card_fin,
        nsmul_eq_mul, mul_left_comm, mul_inv_cancel₀ hk', mul_one]

/-- Each layer contributes one unit of Lubell weight. -/
theorem total (n : ℕ) : lubell (univ : Family n) = (n : ℝ) + 1 := by
  simpa [lubell] using sum_by_layer n (fun _ ↦ 1)

/-- The minimal positive sets lie on levels one through r. -/
theorem sum_positive (n r : ℕ) (hrn : r ≤ n) :
    (∑ k ∈ range (n + 1), if 1 ≤ k ∧ k ≤ r then (1 : ℝ) / 2 ^ r else 0) =
      (r : ℝ) / 2 ^ r := by
  have levels : (range (n + 1)).filter (fun k ↦ 1 ≤ k ∧ k ≤ r) = Icc 1 r := by
    ext k
    simp only [mem_filter, mem_range, mem_Icc]
    omega
  rw [← sum_filter, levels, sum_const, Nat.card_Icc, Nat.add_sub_cancel, nsmul_eq_mul,
    ← mul_div_assoc, mul_one]

/-- The negative-set estimate grows geometrically up to level r − 1,
then remains constant on all higher levels. -/
theorem sum_negative (n r : ℕ) (hr : 1 ≤ r) (hrn : r ≤ n) :
    (∑ k ∈ range (n + 1), (2 : ℝ) ^ min k (r - 1) / 2 ^ n) =
      ((n : ℝ) - r + 3) * (2 : ℝ) ^ (r - 1) / 2 ^ n - 1 / 2 ^ n := by
  have low : (∑ k ∈ range (r - 1), (2 : ℝ) ^ min k (r - 1)) =
      (2 : ℝ) ^ (r - 1) - 1 := by
    calc
      _ = ∑ k ∈ range (r - 1), (2 : ℝ) ^ k := by
        refine sum_congr rfl fun k hk ↦ ?_
        rw [min_eq_left (mem_range.mp hk).le]
      _ = _ := by
        have hg := geom_sum_mul (2 : ℝ) (r - 1)
        rwa [show (2 : ℝ) - 1 = 1 by norm_num, mul_one] at hg
  have high : (∑ k ∈ range (n - r + 2), (2 : ℝ) ^ min (r - 1 + k) (r - 1)) =
      ((n : ℝ) - r + 2) * (2 : ℝ) ^ (r - 1) := by
    simp only [min_eq_right (Nat.le_add_right _ _), sum_const, card_range, nsmul_eq_mul,
      Nat.cast_add, Nat.cast_sub hrn, Nat.cast_ofNat]
  rw [← Finset.sum_div, ← sub_div, show n + 1 = (r - 1) + (n - r + 2) by omega,
    sum_range_add, low, high]
  ring

/-- The sets on level k comparable with s. -/
private def comparable {n : ℕ} (k : ℕ) (s : Finset (Fin n)) : Family n :=
  if s.card ≤ k then
    ((univ : Finset (Fin n)).powersetCard k).filter (s ⊆ ·)
  else
    s.powersetCard k

private theorem level_cover {n k : ℕ} {A : Family n}
    (h : ∀ t : Finset (Fin n), ∃ s ∈ A, t ⊆ s ∨ s ⊆ t) :
    n.choose k ≤ ∑ s ∈ A, (comparable k s).card := by
  have hs : (univ : Finset (Fin n)).powersetCard k ⊆ A.biUnion (comparable k) := by
    intro t ht
    have ht' := mem_powersetCard_univ.mp ht
    obtain ⟨s, hs, hst⟩ := h t
    refine mem_biUnion.mpr ⟨s, hs, ?_⟩
    unfold comparable
    split
    · rename_i hsk
      refine mem_filter.mpr ⟨ht, ?_⟩
      rcases hst with hts | hts
      · exact (eq_of_subset_of_card_le hts (hsk.trans ht'.ge)).symm.subset
      · exact hts
    · rename_i hsk
      refine mem_powersetCard.mpr ⟨?_, ht'⟩
      exact hst.resolve_right fun hts ↦ hsk ((card_le_card hts).trans ht'.le)
  simpa only [card_powersetCard, card_univ, Fintype.card_fin] using
    (card_le_card hs).trans card_biUnion_le

/-- Count nested pairs in both orders, keeping all factors integral. -/
private theorem count_comparable {n k m : ℕ} (s : Finset (Fin n))
    (hl : k ≤ m) (hr : n - k ≤ m) :
    n.choose s.card * (comparable k s).card ≤ n.choose k * m.choose (m / 2) := by
  unfold comparable
  by_cases h : s.card ≤ k
  · rw [ite_eq_left h, card_filter_powersetCard_subset s univ k (subset_univ s) h,
      card_univ, Fintype.card_fin, ← Nat.choose_mul h]
    exact Nat.mul_le_mul_left _ ((Nat.choose_le_choose _ hl).trans (Nat.choose_le_middle _ _))
  · rw [ite_eq_right h, card_powersetCard, Nat.choose_mul (le_of_not_ge h)]
    exact Nat.mul_le_mul_left _ ((Nat.choose_le_choose _ hr).trans (Nat.choose_le_middle _ _))

/-- A level-cover bound for any family comparable with every subset.
The parameter m bounds both the size of a level-k set and that of its complement. -/
theorem lower_level {n k m : ℕ} (A : Family n)
    (h : ∀ t : Finset (Fin n), ∃ s ∈ A, t ⊆ s ∨ s ⊆ t)
    (hk : k ≤ n) (hl : k ≤ m) (hr : n - k ≤ m) :
    (1 : ℝ) / (m.choose (m / 2) : ℝ) ≤ lubell A := by
  have h₁ : 0 < (m.choose (m / 2) : ℝ) := by
    exact_mod_cast Nat.choose_pos (Nat.div_le_self m 2)
  have h₂ : 0 < (n.choose k : ℝ) := by exact_mod_cast Nat.choose_pos hk
  apply (div_le_iff₀' h₁).2
  apply (mul_le_mul_iff_right₀ h₂).1
  rw [mul_one, ← mul_assoc]
  calc
    (n.choose k : ℝ) ≤ ∑ s ∈ A, ((comparable k s).card : ℝ) := by
      exact_mod_cast level_cover (k := k) h
    _ ≤ (n.choose k : ℝ) * (m.choose (m / 2) : ℝ) * lubell A := by
      rw [lubell, mul_sum]
      refine sum_le_sum fun s _ ↦ ?_
      have hs : 0 < (n.choose s.card : ℝ) := by
        have hs' : s.card ≤ n := by simpa using s.card_le_univ
        exact_mod_cast Nat.choose_pos hs'
      rw [← div_eq_mul_inv, le_div_iff₀' hs]
      exact_mod_cast count_comparable s hl hr

/-- The sharp middle-layer estimate used in the paper. -/
theorem lower_middle {n : ℕ} (A : Family n) (h : IsMaxAC A) :
    (1 : ℝ) / (((n + 1) / 2).choose (((n + 1) / 2) / 2) : ℝ) ≤ lubell A :=
  lower_level (k := n / 2) A h.2 (Nat.div_le_self n 2) (by omega) (by omega)

/-- Simpler exponential lower estimate, valid also on the empty ground set. -/
theorem lower {n : ℕ} (A : Family n) (h : IsMaxAC A) :
    (1 : ℝ) / 2 ^ ((n + 1) / 2) ≤ lubell A := by
  refine le_trans ?_ (lower_middle A h)
  apply one_div_le_one_div_of_le
  · exact_mod_cast Nat.choose_pos (Nat.div_le_self ((n + 1) / 2) 2)
  · exact_mod_cast Nat.choose_le_two_pow ((n + 1) / 2) (((n + 1) / 2) / 2)

end Lubell
