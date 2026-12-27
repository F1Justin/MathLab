module

public import Lubell.Basic
public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Order.Preorder.Finite
public import Mathlib.LinearAlgebra.Finsupp.LinearCombination
public import Mathlib.LinearAlgebra.Dual.Lemmas

@[expose] public section

/-!
# Two witnesses for the members of a maximal antichain

For a family of binary columns and a target, call a set positive if some
subset sums to the target. Minimal positive sets certify their own sum.
Maximal negative sets are the zero sets of separating functionals.
-/

namespace Lubell

/- Retain every minimal positive set, then discard any maximal negative
   set that lies below a retained set. A set covered by a discarded
   negative set is still covered by the positive set above it. -/
private theorem cut {n : ℕ} (P : Finset (Fin n) → Prop) (hP : Monotone P) :
    ∃ A : Family n, IsMaxAC A ∧
      ∀ s ∈ A, Minimal P s ∨ Maximal (fun t => ¬ P t) s := by
  classical
  let keep (s : Finset (Fin n)) :=
    Minimal P s ∨ (Maximal (fun t => ¬ P t) s ∧ ¬ ∃ t, Minimal P t ∧ s ≤ t)
  let A : Family n := Finset.univ.filter keep
  have mem (s : Finset (Fin n)) : s ∈ A ↔ keep s := by simp [A]
  refine ⟨A, ⟨?_, ?_⟩, ?_⟩
  · intro s hs t ht hne hst
    rcases (mem s).mp hs with hs | ⟨hs, hkeep⟩ <;>
      rcases (mem t).mp ht with ht | ⟨ht, _⟩
    · exact hne (ht.eq_of_le hs.1 hst)
    · exact ht.1 (hP hst hs.1)
    · exact hkeep ⟨t, ht, hst⟩
    · exact hne (le_antisymm hst (hs.2 ht.1 hst))
  · intro s
    by_cases hs : P s
    · obtain ⟨t, hts, ht⟩ := Finite.exists_le_minimal (p := P) (a := s) hs
      exact ⟨t, (mem t).mpr (.inl ht), .inr hts⟩
    · obtain ⟨t, hst, ht⟩ := Finite.exists_le_maximal (p := fun u => ¬ P u) (a := s) hs
      by_cases h : ∃ u, Minimal P u ∧ t ≤ u
      · obtain ⟨u, hu, htu⟩ := h
        exact ⟨u, (mem u).mpr (.inl hu), .inl (hst.trans htu)⟩
      · exact ⟨t, (mem t).mpr (.inr ⟨ht, h⟩), .inl hst⟩
  · intro s hs
    exact ((mem s).mp hs).imp_right And.left

private theorem bit : ∀ a : ZMod 2, a = 0 ∨ a = 1 := by decide

/-- Over the binary field a linear combination is exactly the sum over
   the support of the coefficient function. The indices, not the columns,
   are filtered, so repeated and zero columns are allowed. -/
theorem subset_sum {n r : ℕ} (v : Fin n → Vec r) (y : Vec r)
    (s : Finset (Fin n)) (hy : y ∈ Submodule.span (ZMod 2) (v '' ↑s)) :
    ∃ t ≤ s, (∑ i ∈ t, v i) = y := by
  rw [Submodule.mem_span_image_finset_iff_exists_fun'] at hy
  obtain ⟨c, hc⟩ := hy
  refine ⟨s.filter (fun i => c i = 1), Finset.filter_subset _ _, ?_⟩
  rw [Finset.sum_filter, ← hc]
  refine Finset.sum_congr rfl ?_
  intro i _
  rcases bit (c i) with h | h <;> simp [h]

/-- Some subset of the indicated indices sums to the target. -/
def positive {n r : ℕ} (v : Fin n → Vec r) (y : Vec r) (s : Finset (Fin n)) : Prop :=
  ∃ t ≤ s, (∑ i ∈ t, v i) = y

/-- Every functional separating a maximal negative set from the target
has exactly that set as its zero set on the columns. -/
theorem exact_zero_set {n r : ℕ} {v : Fin n → Vec r} {y : Vec r} {s : Finset (Fin n)}
    (h : Maximal (fun t => ¬ positive v y t) s)
    (f : Dual r) (hfy : f y ≠ 0) (hf : ∀ i ∈ s, f (v i) = 0) :
    ∀ i : Fin n, i ∈ s ↔ f (v i) = 0 := by
  let z := Finset.univ.filter (fun i : Fin n => f (v i) = 0)
  have hsz : s ≤ z := by
    intro i hi
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ i, hf i hi⟩
  have hz : ¬ positive v y z := by
    rintro ⟨t, htz, ht⟩
    apply hfy
    rw [← ht, map_sum]
    exact Finset.sum_eq_zero (fun i hi => (Finset.mem_filter.mp (htz hi)).2)
  have heq : s = z := le_antisymm hsz (h.2 hz hsz)
  intro i
  simp [heq, z]

/-- Retain minimality and maximality alongside the witnesses. These
properties also determine rank and multiplicity bounds. -/
theorem witnessed_cut (n r : ℕ) (v : Fin n → Vec r) (y : Vec r) :
    ∃ A : Family n, IsMaxAC A ∧ ∀ s ∈ A,
      (Minimal (positive v y) s ∧ (∑ i ∈ s, v i) = y) ∨
      (Maximal (fun t => ¬ positive v y t) s ∧
        ∃ f : Dual r, f y = 1 ∧ ∀ i : Fin n, (i ∈ s ↔ f (v i) = 0)) := by
  have hP : Monotone (positive v y) := by
    intro s t hst
    rintro ⟨u, hus, hu⟩
    exact ⟨u, hus.trans hst, hu⟩
  obtain ⟨A, hA, hcut⟩ := cut (positive v y) hP
  refine ⟨A, hA, ?_⟩
  intro s hs
  rcases hcut s hs with h | h
  · obtain ⟨t, hts, ht⟩ := h.1
    have heq : s = t := h.eq_of_ge ⟨t, le_rfl, ht⟩ hts
    exact Or.inl ⟨h, heq.symm ▸ ht⟩
  · have hy : y ∉ Submodule.span (ZMod 2) (v '' ↑s) :=
      fun hy => h.1 (subset_sum v y s hy)
    obtain ⟨f, hfy, hf⟩ := Submodule.exists_dual_map_eq_bot_of_notMem hy inferInstance
    refine Or.inr ⟨h, f, (bit (f y)).resolve_left hfy, exact_zero_set h f hfy ?_⟩
    intro i hi
    apply LinearMap.mem_ker.mp
    exact (LinearMap.le_ker_iff_map.mpr hf) (Submodule.subset_span ⟨i, hi, rfl⟩)

/-- The construction works for every matrix, even at rank zero and with
target zero. Each retained member has one of the two displayed witnesses. -/
theorem boundary (n r : ℕ) (v : Fin n → Vec r) (y : Vec r) :
    ∃ A : Family n, IsMaxAC A ∧ ∀ s ∈ A,
      (∑ i ∈ s, v i) = y ∨ ∃ f : Dual r, f y = 1 ∧ ∀ i : Fin n, (i ∈ s ↔ f (v i) = 0) := by
  obtain ⟨A, hA, hcut⟩ := witnessed_cut n r v y
  exact ⟨A, hA, fun s hs => (hcut s hs).imp And.right And.right⟩

end Lubell
