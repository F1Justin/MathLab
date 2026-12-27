module

public import Mathlib.Analysis.Convex.Topology
public import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional
public import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
public import Mathlib.MeasureTheory.Measure.Real

@[expose] public section

/-! Haar-null intersections and finite unions, without any general position assumption. -/

open MeasureTheory Set

namespace Gale

variable {d : ℕ} {ι κ : Type*}

/-- At most `d` labels span a null convex hull in dimension `d`, even with repetitions. -/
theorem volume_hull_zero (p : ι → Fin d → ℝ) {s : Set ι}
    (hs : s.Finite) (hn : s.ncard ≤ d) :
    volume (convexHull ℝ (p '' s)) = 0 := by
  refine measure_mono_null (convexHull_subset_affineSpan (p '' s))
    (Measure.addHaar_affineSubspace volume _ ?_)
  refine affineSpan_image_ne_top_of_encard_le_finrank ℝ ?_ p
  rw [← hs.cast_ncard_eq, Module.finrank_pi, Fintype.card_fin]
  exact Nat.cast_le.mpr hn

/-- Compact pieces may meet along any null sets, including lower-dimensional faces. -/
theorem volume_finite_cover {s : Finset κ} {C : κ → Set (Fin d → ℝ)}
    {P : Set (Fin d → ℝ)} (hcover : P = ⋃ q ∈ s, C q)
    (hcompact : ∀ q ∈ s, IsCompact (C q))
    (hnull : ∀ q ∈ s, ∀ r ∈ s, q ≠ r → volume (C q ∩ C r) = 0) :
    volume.real P = ∑ q ∈ s, volume.real (C q) := by
  rw [hcover]
  exact measureReal_biUnion_finset₀
    (fun q hq r hr hqr => hnull q hq r hr hqr)
    (fun q hq => (hcompact q hq).measurableSet.nullMeasurableSet)
    (fun q hq => (hcompact q hq).measure_ne_top)

/-- A reusable criterion for finite polytopal decompositions. -/
theorem volume_hull_cover [Finite ι] {p : ι → Fin d → ℝ} {s : Finset κ}
    {labels : κ → Set ι} {P : Set (Fin d → ℝ)}
    (hcover : P = ⋃ q ∈ s, convexHull ℝ (p '' labels q))
    (hcard : ∀ q ∈ s, ∀ r ∈ s, q ≠ r → (labels q ∩ labels r).ncard ≤ d)
    (hinter : ∀ q ∈ s, ∀ r ∈ s, q ≠ r →
      convexHull ℝ (p '' labels q) ∩ convexHull ℝ (p '' labels r) ⊆
        convexHull ℝ (p '' (labels q ∩ labels r))) :
    volume.real P = ∑ q ∈ s, volume.real (convexHull ℝ (p '' labels q)) := by
  refine volume_finite_cover hcover
    (fun q _ => ((labels q).toFinite.image p).isCompact_convexHull ℝ) ?_
  intro q hq r hr hqr
  exact measure_mono_null (hinter q hq r hr hqr)
    (volume_hull_zero p (Set.toFinite _) (hcard q hq r hr hqr))

end Gale
