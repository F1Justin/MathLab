module

public import Mirror.Code
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# The minimal supports of the odd coset

A separating functional supported on the complement of a set is a
second witness. It belongs to the same coset. Minimality then gives
a sharp bound on the sizes of the supports by puncturing the code.
-/

open Finset
open scoped Classical
noncomputable section

namespace Lubell.Mirror

variable {m d : ℕ}

def word (s : Finset (Fin m)) : Vec m := fun i => if i ∈ s then 1 else 0

private def supp (x : Vec m) : Finset (Fin m) :=
  univ.filter (fun i => x i = 1)

private theorem word_supp (x : Vec m) : word (supp x) = x := by
  funext i
  rcases bit (x i) with h | h <;> simp [word, supp, h]

private theorem mem_supp {x : Vec m} {i : Fin m} : i ∈ supp x ↔ x i = 1 := by
  simp [supp]

theorem word_dot (s t : Finset (Fin m)) :
    word s ⬝ᵥ word t = ((s ∩ t).card : K) := by
  calc
    _ = ∑ i : Fin m, if i ∈ s ∩ t then (1 : K) else 0 := by
      refine sum_congr rfl fun i _ => ?_
      by_cases hs : i ∈ s <;> by_cases ht : i ∈ t <;> simp [word, hs, ht]
    _ = _ := by rw [sum_boole, filter_mem_eq_of_subset (subset_univ _)]

theorem word_one (s : Finset (Fin m)) : word s ⬝ᵥ 1 = (s.card : K) := by
  rw [← self_dot, word_dot, inter_self]

def Witness (D : Code m) (s : Finset (Fin m)) : Prop := word s + 1 ∈ D.val

def low (D : Code m) : Family m := univ.filter (Minimal (Witness D))

theorem mem_low {D : Code m} {s : Finset (Fin m)} :
    s ∈ low D ↔ Minimal (Witness D) s := by
  rw [low, mem_filter, and_iff_right (mem_univ _)]

theorem low_witness {D : Code m} {s : Finset (Fin m)} (hs : s ∈ low D) :
    word s + 1 ∈ D.val :=
  (mem_low.mp hs).1

/-- The two intersections with the all-ones word vanish on the code. -/
theorem low_odd (hm : Odd m) {D : Code m} {s t : Finset (Fin m)}
    (hs : s ∈ low D) (ht : t ∈ low D) : Odd (s ∩ t).card := by
  let x := word s + 1
  let y := word t + 1
  have hx : x ∈ D.val := low_witness hs
  have hy : y ∈ D.val := low_witness ht
  have ex : word s = x + 1 := by dsimp [x]; rw [add_assoc, twice, add_zero]
  have ey : word t = y + 1 := by dsimp [y]; rw [add_assoc, twice, add_zero]
  rw [← ZMod.natCast_eq_one_iff_odd, ← word_dot, ex, ey, add_dotProduct,
    dotProduct_add x y 1, dotProduct_add 1 y 1, orth_code D hx hy, even_code D hx,
    dotProduct_comm 1 y, even_code D hy, ones_dot hm]
  simp

theorem low_size_odd (hm : Odd m) {D : Code m} {s : Finset (Fin m)}
    (hs : s ∈ low D) : Odd s.card := by
  simpa only [inter_self] using low_odd hm hs hs

private def onSet (s : Finset (Fin m)) : Space m where
  carrier := {x | ∀ i, i ∉ s → x i = 0}
  zero_mem' := by intro i _; rfl
  add_mem' := by
    intro x y hx hy i hi
    rw [Pi.add_apply, hx i hi, hy i hi, zero_add]
  smul_mem' := by
    intro c x hx i hi
    rw [Pi.smul_apply, hx i hi, smul_zero]

private theorem unit_onSet {s : Finset (Fin m)} {i : Fin m} (hi : i ∈ s) :
    Pi.single i 1 ∈ onSet s := by
  intro j hj
  exact Pi.single_eq_of_ne (by rintro rfl; exact hj hi) _

private theorem support_choice (hm : Odd m) (D : Code m) (s : Finset (Fin m)) :
    ∃ t, Witness D t ∧ (t ⊆ s ∨ t ⊆ sᶜ) := by
  by_cases h : (1 : Vec m) ∈ D.val ⊔ onSet s
  · obtain ⟨a, ha, b, hb, he⟩ := Submodule.mem_sup.mp h
    refine ⟨supp b, ?_, Or.inl ?_⟩
    · unfold Witness
      rw [word_supp, add_comm b, ← he, add_assoc, twice, add_zero]
      exact ha
    · intro i hi
      by_contra hn
      exact zero_ne_one ((hb i hn).symm.trans (mem_supp.mp hi))
  · obtain ⟨f, h1, hf⟩ := Submodule.exists_dual_map_eq_bot_of_notMem h inferInstance
    obtain ⟨x, rfl⟩ := (dotProductEquiv K (Fin m)).surjective f
    have hz : ∀ y ∈ D.val ⊔ onSet s, x ⬝ᵥ y = 0 := by
      intro y hy
      exact LinearMap.mem_ker.mp ((LinearMap.le_ker_iff_map.mpr hf) hy)
    refine ⟨supp x, ?_, Or.inr ?_⟩
    · unfold Witness
      rw [word_supp]
      exact translate_mem hm D ((bit _).resolve_left h1)
        (fun y hy => hz y (Submodule.mem_sup_left hy))
    · intro i hi
      refine mem_compl.mpr fun his => ?_
      have h0 := hz _ (Submodule.mem_sup_right (unit_onSet his))
      rw [dotProduct_single_one, mem_supp.mp hi] at h0
      exact one_ne_zero h0

/-- A minimal support is contained wholly in one side of every cut. -/
theorem blocker (hm : Odd m) (D : Code m) (s : Finset (Fin m)) :
    ∃ t ∈ low D, t ⊆ s ∨ t ⊆ sᶜ := by
  obtain ⟨u, hu, hus⟩ := support_choice hm D s
  obtain ⟨t, htu, ht⟩ := Finite.exists_le_minimal (p := Witness D) (a := u) hu
  exact ⟨t, mem_low.mpr ht, hus.imp (fun h => htu.trans h) (fun h => htu.trans h)⟩

private theorem no_supported_word {D : Code m} {s : Finset (Fin m)} (hs : s ∈ low D)
    {x : Vec m} (hx : x ∈ D.val) (h0 : ∀ i, i ∉ s → x i = 0) : x = 0 := by
  have hw : Witness D (supp (word s + x)) := by
    unfold Witness
    rw [word_supp, add_right_comm]
    exact D.val.add_mem (low_witness hs) hx
  have hsub : supp (word s + x) ⊆ s := by
    intro i hi
    by_contra hi'
    have h := mem_supp.mp hi
    simp [word, hi', h0 i hi'] at h
  have he := (mem_low.mp hs).eq_of_ge hw hsub
  have ht := congrArg word he
  rw [word_supp] at ht
  exact add_left_cancel (ht.symm.trans (add_zero (word s)).symm)

/-- Restriction to the coordinates outside a minimal support is injective
on the code. This proves the rank cap, including equality. -/
theorem low_size (hm : m = 2 * d + 1) {D : Code m} {s : Finset (Fin m)}
    (hs : s ∈ low D) : s.card ≤ d + 1 := by
  let f : D.val → (↥(sᶜ) → K) := fun x i => x.val i.val
  have hinj : Function.Injective f := by
    intro x y h
    apply Subtype.ext
    have hz : x.val + y.val = 0 := by
      apply no_supported_word hs (D.val.add_mem x.property y.property)
      intro i hi
      have he : x.val i = y.val i := congrFun h ⟨i, mem_compl.mpr hi⟩
      rw [Pi.add_apply, he, CharTwo.add_self_eq_zero]
    exact add_right_cancel (hz.trans (twice y.val).symm)
  have hcard := Fintype.card_le_of_injective f hinj
  rw [code_card hm D, Fintype.card_fun, ZMod.card, Fintype.card_coe,
    Finset.card_compl, Fintype.card_fin] at hcard
  have hle := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hcard
  have hs' : s.card ≤ m := by simpa using s.card_le_univ
  omega

end Lubell.Mirror
