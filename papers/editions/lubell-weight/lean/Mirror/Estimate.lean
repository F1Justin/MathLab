module

public import Lubell.Layer
public import Mirror.Family
public import Mirror.Incidence

@[expose] public section

/-!
# Finite averaging with ambient binomial denominators

Only odd levels through d+1 can be present. We count the possible supports
on 2d+1 points and pay for each of them at its weight on the full n points.
-/

open Finset
open scoped Classical
noncomputable section

namespace Lubell.Mirror

variable {m n d : ℕ}

private def levels (d : ℕ) := (range (d + 2)).filter Odd

private theorem occurrences (hm : m = 2 * d + 1) (hd : 1 ≤ d)
    (s : Finset (Fin m)) (hs : s.card ∈ levels d) :
    ((univ.filter (fun D : Code m => s ∈ low D)).card : ℝ) ≤
      (Fintype.card (Code m) : ℝ) / (2 ^ d + 1) := by
  have hodd : Odd s.card := (mem_filter.mp hs).2
  have hslt := mem_range.mp (mem_filter.mp hs).1
  have he : (word s + 1) ⬝ᵥ 1 = 0 := by
    rw [add_dotProduct, word_one, hodd.natCast_zmod_two, ones_dot (odd_length hm),
      CharTwo.add_self_eq_zero]
  have hn : word s + 1 ≠ 0 := by
    intro h
    have hall : s = univ := by
      apply eq_univ_of_forall
      intro i
      by_contra hi
      have hi' := congrFun h i
      simp [word, hi] at hi'
    have hcard : s.card = m := by rw [hall, card_univ, Fintype.card_fin]
    omega
  rw [← hits_exact hm hd he hn, hits, sum_boole]
  apply Nat.cast_le.mpr
  apply card_le_card
  intro D hD
  exact mem_filter.mpr ⟨mem_univ D, low_witness (mem_filter.mp hD).2⟩

private theorem expand (hm : m = 2 * d + 1) (n : ℕ) (D : Code m) :
    (∑ s ∈ low D, (n.choose s.card : ℝ)⁻¹) =
      ∑ j ∈ levels d, ∑ s ∈ (univ : Family m) with s.card = j,
        if s ∈ low D then (n.choose j : ℝ)⁻¹ else 0 := by
  have h : ∀ s ∈ low D, s.card ∈ levels d := by
    intro s hs
    have ht := low_size hm hs
    exact mem_filter.mpr ⟨mem_range.mpr (by omega), low_size_odd (odd_length hm) hs⟩
  rw [← sum_fiberwise_of_maps_to' h (fun j => (n.choose j : ℝ)⁻¹)]
  refine sum_congr rfl fun j _ => ?_
  rw [← sum_filter]
  have he : (low D).filter (fun s => s.card = j) =
      ((univ : Family m).filter (fun s => s.card = j)).filter (· ∈ low D) := by
    ext s
    simp [and_comm]
  rw [he]

private theorem one_level (hm : m = 2 * d + 1) (hd : 1 ≤ d) (n : ℕ)
    (j : ℕ) (hj : j ∈ levels d) :
    (∑ D : Code m, ∑ s ∈ (univ : Family m) with s.card = j,
        if s ∈ low D then (n.choose j : ℝ)⁻¹ else 0) ≤
      (Fintype.card (Code m) : ℝ) *
        ((m.choose j : ℝ) / (n.choose j : ℝ) / (2 ^ d + 1)) := by
  rw [sum_comm]
  calc
    _ ≤ ∑ _s ∈ (univ : Family m) with _s.card = j,
          (Fintype.card (Code m) : ℝ) / (2 ^ d + 1) * (n.choose j : ℝ)⁻¹ := by
      refine sum_le_sum fun s hs => ?_
      have he : s.card = j := (mem_filter.mp hs).2
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (occurrences hm hd s (he.symm ▸ hj))
        (inv_nonneg.mpr (Nat.cast_nonneg _))
    _ = _ := by
      rw [sum_const, univ_filter_card_eq, card_powersetCard, card_univ,
        Fintype.card_fin, nsmul_eq_mul]
      ring

theorem small_code (hm : m = 2 * d + 1) (hd : 1 ≤ d) (n : ℕ) :
    ∃ D : Code m, (∑ s ∈ low D, (n.choose s.card : ℝ)⁻¹) ≤
      (∑ j ∈ (range (d + 2)).filter Odd, (m.choose j : ℝ) / (n.choose j : ℝ)) /
        (2 ^ d + 1) := by
  have : Nonempty (Code m) := code_exists m
  let b := (∑ j ∈ levels d, (m.choose j : ℝ) / (n.choose j : ℝ)) / (2 ^ d + 1)
  have h : (∑ D : Code m, ∑ s ∈ low D, (n.choose s.card : ℝ)⁻¹) ≤
      ∑ _ : Code m, b := by
    simp_rw [expand hm n]
    dsimp only [b]
    rw [sum_comm, sum_const, card_univ, nsmul_eq_mul, sum_div, mul_sum]
    exact sum_le_sum (one_level hm hd n)
  obtain ⟨D, _, hD⟩ := exists_le_of_sum_le univ_nonempty h
  exact ⟨D, hD⟩

end Lubell.Mirror
