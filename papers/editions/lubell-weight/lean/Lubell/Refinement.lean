module

public import Lubell.Boundary
public import Mathlib.FieldTheory.Finiteness
public import Mathlib.RingTheory.Finiteness.Cardinality
public import Mathlib.SetTheory.Cardinal.Finite

@[expose] public section

/-!
# The dimension and multiplicity refinements of the binary witnesses

The columns indexed by a minimal positive set are independent. On the
negative side one can vary a separating functional by the annihilator
of the span of the target and all the columns in the set.
-/

namespace Lubell

variable {n r : ℕ} {v : Fin n → Vec r} {y : Vec r} {s : Finset (Fin n)}

/-- A redundant column could be removed while leaving the target in the span. -/
theorem positive_card_le (h : Minimal (positive v y) s) (hs : (∑ i ∈ s, v i) = y) :
    s.card ≤ r := by
  have hli : LinearIndepOn (ZMod 2) v (↑s : Set (Fin n)) := by
    rw [linearIndepOn_iff_notMem_span]
    intro i hi hin
    rw [← Finset.coe_erase] at hin
    let U := Submodule.span (ZMod 2) (v '' ↑(s.erase i))
    have hy : y ∈ U := by
      rw [← hs]
      apply U.sum_mem
      intro j hj
      by_cases heq : j = i
      · subst j
        exact hin
      · exact Submodule.subset_span ⟨j, Finset.mem_erase.mpr ⟨heq, hj⟩, rfl⟩
    have hle : s ≤ s.erase i :=
      h.2 (subset_sum v y (s.erase i) hy) (Finset.erase_subset i s)
    exact Finset.notMem_erase i s (hle hi)
  have hfull : LinearIndependent (ZMod 2) (fun i : s => v i) := hli
  simpa [Vec] using hfull.fintype_card_le_finrank

/-- Every separator of a maximal negative set has at least this many
translates that keep the very same zero set. The exponent uses truncated
subtraction so the bound is always at least one. -/
theorem negative_multiplicity (h : Maximal (fun t => ¬ positive v y t) s)
    (f : Dual r) (hfy : f y = 1) (hf : ∀ i ∈ s, f (v i) = 0) :
    2 ^ (r - 1 - s.card) ≤
      Nat.card {g : Dual r // g y = 1 ∧ ∀ i : Fin n, (i ∈ s ↔ g (v i) = 0)} := by
  classical
  let T := insert y (s.image v)
  let W := Submodule.span (ZMod 2) (↑T : Set (Vec r))
  have hdim : Module.finrank (ZMod 2) W ≤ s.card + 1 := by
    exact (finrank_span_finset_le_card (R := ZMod 2) T).trans
      ((Finset.card_insert_le y (s.image v)).trans (Nat.add_le_add_right Finset.card_image_le 1))
  have hcodim : r - 1 - s.card ≤ Module.finrank (ZMod 2) W.dualAnnihilator := by
    have hrank := Subspace.finrank_add_finrank_dualAnnihilator_eq W
    rw [show Module.finrank (ZMod 2) (Vec r) = r from Module.finrank_fin_fun _] at hrank
    omega
  have hsize : 2 ^ (r - 1 - s.card) ≤ Nat.card W.dualAnnihilator := by
    rw [Module.natCard_eq_pow_finrank (K := ZMod 2), Nat.card_zmod]
    exact Nat.pow_le_pow_right (by decide) hcodim
  have hy : y ∈ W := Submodule.subset_span (Finset.mem_insert_self y (s.image v))
  have hv (i : Fin n) (hi : i ∈ s) : v i ∈ W :=
    Submodule.subset_span (Finset.mem_insert_of_mem (Finset.mem_image_of_mem v hi))
  have translate (g : W.dualAnnihilator) :
      (f + g.val) y = 1 ∧ ∀ i : Fin n, (i ∈ s ↔ (f + g.val) (v i) = 0) := by
    have hg : ∀ x ∈ W, g.val x = 0 := (Submodule.mem_dualAnnihilator g.val).mp g.property
    have hone : (f + g.val) y = 1 := by rw [LinearMap.add_apply, hfy, hg y hy, add_zero]
    refine ⟨hone, exact_zero_set h (f + g.val) (by rw [hone]; exact one_ne_zero) ?_⟩
    intro i hi
    rw [LinearMap.add_apply, hf i hi, hg (v i) (hv i hi), add_zero]
  have : Finite (Dual r) := Module.finite_of_finite (ZMod 2)
  refine hsize.trans (Nat.card_le_card_of_injective
    (fun g : W.dualAnnihilator => ⟨f + g.val, translate g⟩) ?_)
  intro g k hgk
  exact Subtype.ext (add_left_cancel (congrArg Subtype.val hgk))

/-- The two boundary events with their finite-rank improvements. -/
theorem refined_boundary (n r : ℕ) (v : Fin n → Vec r) (y : Vec r) :
    ∃ A : Family n, IsMaxAC A ∧ ∀ s ∈ A,
      ((∑ i ∈ s, v i) = y ∧ s.card ≤ r) ∨
      2 ^ (r - 1 - s.card) ≤
        Nat.card {f : Dual r // f y = 1 ∧ ∀ i : Fin n, (i ∈ s ↔ f (v i) = 0)} := by
  obtain ⟨A, hA, hcut⟩ := witnessed_cut n r v y
  refine ⟨A, hA, ?_⟩
  intro s hs
  rcases hcut s hs with ⟨h, hsum⟩ | ⟨h, f, hfy, hf⟩
  · exact Or.inl ⟨hsum, positive_card_le h hsum⟩
  · exact Or.inr (negative_multiplicity h f hfy (fun i hi => (hf i).mp hi))

end Lubell
