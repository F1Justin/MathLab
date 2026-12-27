module

public import Mirror.Blocker
public import Mathlib.Data.Fin.Embedding
public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Order.BooleanAlgebra.Basic

@[expose] public section

/-!
# Lifting a self-blocking clutter into a complement-closed antichain

At least one unused point is essential for the reverse non-comparison.
The lower family is kept on its original ground set in the statement.
-/

open Finset
open scoped Classical
noncomputable section

namespace Lubell.Mirror

variable {m n : ℕ}

/-- Embed each set into the initial segment and take both it and its
complement in the full ground set. -/
def double (h : m < n) (A : Family m) : Family n :=
  A.image (fun s => s.map (Fin.castLEEmb h.le)) ∪
    A.image (fun s => (s.map (Fin.castLEEmb h.le))ᶜ)

private theorem missing (h : m < n) (s : Finset (Fin m)) :
    (⟨m, h⟩ : Fin n) ∉ s.map (Fin.castLEEmb h.le) := by
  intro hx
  obtain ⟨i, _, hi⟩ := mem_map.mp hx
  have he : i.val = m := congrArg Fin.val hi
  exact i.isLt.ne he

private theorem reverse_impossible (h : m < n) (s t : Finset (Fin m)) :
    ¬ (s.map (Fin.castLEEmb h.le))ᶜ ⊆ t.map (Fin.castLEEmb h.le) := by
  intro hst
  exact missing h t (hst (mem_compl.mpr (missing h s)))

private theorem forward_impossible (h : m < n) {s t : Finset (Fin m)}
    (ho : Odd (s ∩ t).card) :
    ¬ s.map (Fin.castLEEmb h.le) ⊆ (t.map (Fin.castLEEmb h.le))ᶜ := by
  intro hst
  have hpos : 0 < (s ∩ t).card := by obtain ⟨j, hj⟩ := ho; omega
  obtain ⟨i, hi⟩ := card_pos.mp hpos
  obtain ⟨his, hit⟩ := mem_inter.mp hi
  exact mem_compl.mp (hst (mem_map_of_mem _ his)) (mem_map_of_mem _ hit)

theorem double_closed (h : m < n) (A : Family m) :
    ∀ s ∈ double h A, sᶜ ∈ double h A := by
  intro s hs
  rcases mem_union.mp hs with hs | hs
  · obtain ⟨t, ht, rfl⟩ := mem_image.mp hs
    exact mem_union.mpr (.inr (mem_image.mpr ⟨t, ht, rfl⟩))
  · obtain ⟨t, ht, rfl⟩ := mem_image.mp hs
    rw [compl_compl]
    exact mem_union.mpr (.inl (mem_image.mpr ⟨t, ht, rfl⟩))

private theorem low_eq {D : Code m} {s t : Finset (Fin m)}
    (hs : s ∈ low D) (ht : t ∈ low D) (h : s ⊆ t) : s = t :=
  (mem_low.mp ht).eq_of_le (mem_low.mp hs).1 h

theorem double_maximal (h : m < n) (hm : Odd m) (D : Code m) :
    IsMaxAC (double h (low D)) := by
  let e := Fin.castLEEmb h.le
  constructor
  · intro s hs t ht hne hst
    rcases mem_union.mp hs with hs | hs <;>
      rcases mem_union.mp ht with ht | ht <;>
      obtain ⟨a, ha, rfl⟩ := mem_image.mp hs <;>
      obtain ⟨b, hb, rfl⟩ := mem_image.mp ht
    · have he := low_eq ha hb (map_subset_map.mp hst)
      exact hne (congrArg (fun u => u.map e) he)
    · exact forward_impossible h (low_odd hm ha hb) hst
    · exact reverse_impossible h a b hst
    · have he := low_eq hb ha (map_subset_map.mp (compl_le_compl_iff_le.mp hst))
      exact hne (congrArg (fun u => (u.map e)ᶜ) he.symm)
  · intro s
    let X : Finset (Fin m) := univ.filter (fun i => e i ∈ s)
    obtain ⟨t, ht, hts | hts⟩ := blocker hm D X
    · refine ⟨t.map e, mem_union.mpr (.inl (mem_image.mpr ⟨t, ht, rfl⟩)), .inr ?_⟩
      intro i hi
      obtain ⟨j, hj, rfl⟩ := mem_map.mp hi
      exact (mem_filter.mp (hts hj)).2
    · refine ⟨(t.map e)ᶜ, mem_union.mpr (.inr (mem_image.mpr ⟨t, ht, rfl⟩)), .inl ?_⟩
      intro i hi
      apply mem_compl.mpr
      intro hit
      obtain ⟨j, hj, rfl⟩ := mem_map.mp hit
      exact mem_compl.mp (hts hj) (mem_filter.mpr ⟨mem_univ _, hi⟩)

/-- Each of the two lifted copies has the same reciprocal binomial
weight. The denominator here is the ambient n, even on the lower half. -/
theorem double_weight (h : m < n) (A : Family m) :
    lubell (double h A) = 2 * ∑ s ∈ A, (n.choose s.card : ℝ)⁻¹ := by
  let e := Fin.castLEEmb h.le
  have hd : Disjoint (A.image (fun s => s.map e)) (A.image (fun s => (s.map e)ᶜ)) := by
    apply disjoint_left.mpr
    intro u hu hv
    obtain ⟨s, _, rfl⟩ := mem_image.mp hu
    obtain ⟨t, _, he⟩ := mem_image.mp hv
    exact reverse_impossible h t s he.subset
  have hinj : Function.Injective (fun s : Finset (Fin m) => (s.map e)ᶜ) :=
    fun _ _ he => map_injective e (compl_injective he)
  rw [lubell, double, sum_union hd, sum_image (map_injective e).injOn,
    sum_image hinj.injOn, two_mul]
  congr 1
  · exact sum_congr rfl fun s _ => by rw [card_map]
  · refine sum_congr rfl fun s _ => ?_
    have hsn : s.card ≤ n := by
      exact (show s.card ≤ m by simpa using s.card_le_univ).trans h.le
    rw [Finset.card_compl, Fintype.card_fin, card_map, Nat.choose_symm hsn]

end Lubell.Mirror
