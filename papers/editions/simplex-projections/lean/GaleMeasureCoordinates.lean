module

public import Mathlib.Analysis.Convex.Hull
public import Mathlib.MeasureTheory.Measure.Haar.InnerProductSpace

@[expose] public section

/-! Transport intrinsic volume to real product coordinates in an orthonormal basis. -/

open MeasureTheory Set

namespace Gale

variable {d : ℕ} {ι E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

/-- No Jacobian factor is incurred on passing to the ordinary real coordinates
of an orthonormal basis. The index type of the vertices need not be finite. -/
theorem measure_hull_coordinates (B : OrthonormalBasis (Fin d) ℝ E) (v : ι → E) :
    volume (convexHull ℝ (range v)) =
      volume (convexHull ℝ (range (fun i k => B.repr (v i) k))) := by
  let e : E ≃ᵐ (Fin d → ℝ) :=
    B.measurableEquiv.trans (MeasurableEquiv.toLp 2 (Fin d → ℝ)).symm
  have he : MeasurePreserving e :=
    (PiLp.volume_preserving_ofLp (Fin d)).comp B.measurePreserving_repr
  let L : E →ₗ[ℝ] (Fin d → ℝ) :=
    (WithLp.linearEquiv 2 ℝ (Fin d → ℝ)).toLinearMap.comp B.repr.toLinearEquiv.toLinearMap
  calc
    _ = volume (e '' convexHull ℝ (range v)) := by
      rw [← he.measure_preimage_equiv (e '' convexHull ℝ (range v)),
        e.injective.preimage_image]
    _ = _ := by
      change volume (L '' convexHull ℝ (range v)) =
        volume (convexHull ℝ (range (L ∘ v)))
      rw [LinearMap.image_convexHull, range_comp]

theorem volume_hull_coordinates (B : OrthonormalBasis (Fin d) ℝ E) (v : ι → E) :
    volume.real (convexHull ℝ (range v)) =
      volume.real (convexHull ℝ (range (fun i k => B.repr (v i) k))) :=
  congrArg ENNReal.toReal (measure_hull_coordinates B v)

end Gale
