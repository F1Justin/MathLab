module

public import GaleFiberDefs
public import GaleMeasureUnion
public import Mathlib.Logic.Embedding.Set

@[expose] public section

/-! Combinatorial control of the intersections in the Gale decomposition. -/

open MeasureTheory Set

namespace Gale

variable {d : ℕ} {ι : Type*} [Fintype ι] {a b : ι → ℝ} {q r : ι × ι}

omit [Fintype ι] in
private theorem opposite_labels {i j : ι} (hi : 0 < b i) (hj : b j < 0) : i ≠ j :=
  fun h => (hj.trans hi).ne (congrArg b h.symm)

theorem ncard_keep (hc : Fintype.card ι = d + 3) (hq : q ∈ cuttingPairs a b) :
    (keep q).ncard = d + 1 := by
  obtain ⟨h₁, h₂, _⟩ := mem_cuttingPairs.mp hq
  have he : keep q = ({q.1, q.2} : Set ι)ᶜ := by
    ext i
    simp [keep]
  rw [he, ncard_compl, Nat.card_eq_fintype_card, hc, ncard_pair (opposite_labels h₁ h₂)]
  exact Nat.add_sub_cancel (d + 1) 2

/-- Enumerate the remaining labels without assuming that their images are distinct. -/
theorem exists_keep_embedding (hc : Fintype.card ι = d + 3) (hq : q ∈ cuttingPairs a b) :
    ∃ σ : Fin (d + 1) ↪ ι, range σ = keep q := by
  classical
  have hn : Fintype.card (keep q) = d + 1 :=
    (fintypeCard_eq_ncard _).trans (ncard_keep hc hq)
  let e : Fin (d + 1) ≃ ↥(keep q) := (Fintype.equivFinOfCardEq hn).symm
  exact ⟨e.asEmbedding, e.asEmbedding_range⟩

/-- The signs distinguish an ordered pair from its reverse. Thus distinct
cutting pairs omit at least three different labels between them. -/
theorem ncard_keep_inter_le (hc : Fintype.card ι = d + 3) (hq : q ∈ cuttingPairs a b)
    (hr : r ∈ cuttingPairs a b) (hqr : q ≠ r) :
    (keep q ∩ keep r).ncard ≤ d := by
  obtain ⟨hq₁, hq₂, _⟩ := mem_cuttingPairs.mp hq
  obtain ⟨hr₁, hr₂, _⟩ := mem_cuttingPairs.mp hr
  have hproper : keep q ∩ keep r ⊂ keep q := by
    refine ⟨inter_subset_left, ?_⟩
    intro h
    apply hqr
    apply Prod.ext
    · by_contra hne
      have hx : r.1 ∈ keep q := ⟨Ne.symm hne, opposite_labels hr₁ hq₂⟩
      exact (h hx).2.1 rfl
    · by_contra hne
      have hx : r.2 ∈ keep q := ⟨(opposite_labels hq₁ hr₂).symm, Ne.symm hne⟩
      exact (h hx).2.2 rfl
  have hlt := ncard_lt_ncard hproper
  rw [ncard_keep hc hq] at hlt
  exact Nat.lt_succ_iff.mp hlt

theorem volume_cells {p : ι → Fin d → ℝ} (hc : Fintype.card ι = d + 3)
    (hcover : convexHull ℝ (range p) = ⋃ q ∈ cuttingPairs a b, cell p q)
    (hinter : ∀ q ∈ cuttingPairs a b, ∀ r ∈ cuttingPairs a b, q ≠ r →
      cell p q ∩ cell p r ⊆ convexHull ℝ (p '' (keep q ∩ keep r))) :
    volume.real (convexHull ℝ (range p)) = ∑ q ∈ cuttingPairs a b, volume.real (cell p q) :=
  volume_hull_cover (labels := keep) (p := p) (s := cuttingPairs a b) hcover
    (fun _ hq _ hr hqr => ncard_keep_inter_le hc hq hr hqr) hinter

end Gale
