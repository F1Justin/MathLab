module

public import GaleMeasureSimplex
public import GaleMeasureLabels

@[expose] public section

/-! Assemble the measure and minor computations for a cutting direction. -/

open MeasureTheory Set

namespace Gale

variable {d : ℕ} {ι : Type*} [Fintype ι] {p : ι → Fin d → ℝ} {a b : ι → ℝ}

omit [Fintype ι] in
/-- A cell may be enumerated by any embedding with the prescribed range. -/
theorem volume_cell (p : ι → Fin d → ℝ) {q : ι × ι}
    (σ : Fin (d+1) ↪ ι) (hσ : range σ = keep q) :
    (d.factorial : ℝ) * volume.real (cell p q) = |(aug (p ∘ σ)).det| := by
  rw [← volume_simplex, range_comp, hσ, cell]

/-- Sum the absolute minors over the cutting pairs. The only overlap
assumption needed is containment in the hull of the common labels. -/
theorem volume_cuttingPairs (hc : Fintype.card ι = d + 3)
    (hcover : convexHull ℝ (range p) = ⋃ q ∈ cuttingPairs a b, cell p q)
    (hinter : ∀ q ∈ cuttingPairs a b, ∀ r ∈ cuttingPairs a b, q ≠ r →
      cell p q ∩ cell p r ⊆ convexHull ℝ (p '' (keep q ∩ keep r)))
    (hminor : ∀ q ∈ cuttingPairs a b, ∀ σ : Fin (d+1) ↪ ι, range σ = keep q →
      |(aug (p ∘ σ)).det| = Real.sqrt (d+3 : ℝ) * (b q.1 * a q.2 - a q.1 * b q.2)) :
    (d.factorial : ℝ) * volume.real (convexHull ℝ (range p)) =
      Real.sqrt (d+3 : ℝ) * ∑ q ∈ cuttingPairs a b, (b q.1 * a q.2 - a q.1 * b q.2) := by
  rw [volume_cells hc hcover hinter, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun q hq => ?_
  obtain ⟨σ, hσ⟩ := exists_keep_embedding hc hq
  exact (volume_cell p σ hσ).trans (hminor q hq σ hσ)

end Gale
