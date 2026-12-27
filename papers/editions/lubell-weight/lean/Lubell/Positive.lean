module

public import Lubell.Basic
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Finset.Prod

@[expose] public section

/-!
Uniformity of the sum of a nonempty collection of columns. The argument
is an injection, with the shift recovered by summing the shifted columns.
-/

open Finset

namespace Lubell

private theorem positive_shift_count {n r : ℕ} (y : Vec r) (s : Finset (Fin n))
    (hs : s.Nonempty) :
    (univ.filter fun v : Fin n → Vec r => (∑ i ∈ s, v i) = y ∧ s.card ≤ r).card * 2 ^ r ≤
      Fintype.card (Fin n → Vec r) := by
  obtain ⟨j, hj⟩ := hs
  let good := univ.filter fun v : Fin n → Vec r => (∑ i ∈ s, v i) = y ∧ s.card ≤ r
  let pairs := good ×ˢ (univ : Finset (Vec r))
  let shift : (Fin n → Vec r) × Vec r → (Fin n → Vec r) :=
    fun p i => p.1 i + if i = j then p.2 else 0
  have recover (p : (Fin n → Vec r) × Vec r) (hp : p ∈ pairs) :
      (∑ i ∈ s, shift p i) = y + p.2 := by
    have hv : (∑ i ∈ s, p.1 i) = y := (mem_filter.mp (mem_product.mp hp).1).2.1
    simp [shift, sum_add_distrib, hv, hj]
  have hinj : Set.InjOn shift ↑pairs := by
    intro p hp q hq heq
    have hz : p.2 = q.2 := by
      apply add_left_cancel (a := y)
      rw [← recover p hp, ← recover q hq, heq]
    refine Prod.ext ?_ hz
    funext i
    have hi := congrFun heq i
    simp only [shift, hz] at hi
    exact add_right_cancel hi
  have hcard : pairs.card ≤ (univ : Finset (Fin n → Vec r)).card :=
    card_le_card_of_injOn shift (fun _ _ => mem_univ _) hinj
  have hc : Fintype.card (Vec r) = 2 ^ r := by
    change Fintype.card (Fin r → ZMod 2) = 2 ^ r
    rw [Fintype.card_pi_const, ZMod.card]
  unfold pairs at hcard
  rw [card_product, card_univ, card_univ, hc] at hcard
  exact hcard

/-- For a fixed nonzero target, count positive witnesses with the
necessary rank restriction. The empty set has no such witness. -/
theorem positive_bound {n r : ℕ} (y : Vec r) (hy : y ≠ 0) (s : Finset (Fin n)) :
    ((univ.filter fun v : Fin n → Vec r => (∑ i ∈ s, v i) = y ∧ s.card ≤ r).card : ℝ) ≤
      (Fintype.card (Fin n → Vec r) : ℝ) *
        (if 1 ≤ s.card ∧ s.card ≤ r then (1 : ℝ) / 2 ^ r else 0) := by
  by_cases hs : 1 ≤ s.card ∧ s.card ≤ r
  · rw [ite_eq_left hs, ← mul_div_assoc, mul_one,
      le_div_iff₀ (pow_pos (zero_lt_two : (0 : ℝ) < 2) r)]
    exact_mod_cast positive_shift_count y s (card_pos.mp hs.1)
  · rw [ite_eq_right hs]
    rcases s.eq_empty_or_nonempty with rfl | hne
    · simp [Ne.symm hy]
    · have hr : ¬ s.card ≤ r := fun h => hs ⟨card_pos.mpr hne, h⟩
      simp [hr]

end Lubell
