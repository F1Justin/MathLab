module

public import GaleMeasureCoordinates
public import GaleMeasureProjection
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional

@[expose] public section

/-!
Intrinsic volume of the orthogonal image of the standard simplex.
The codomain is the subspace itself, with its Euclidean volume measure.
-/

open MeasureTheory Set

namespace Gale

variable {d : ℕ} {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem repr_projection_single (H : Submodule ℝ (EuclideanSpace ℝ ι))
    (B : OrthonormalBasis (Fin d) ℝ H) (i : ι) (k : Fin d) :
    B.repr (H.orthogonalProjectionOnto (EuclideanSpace.single i (1 : ℝ))) k =
      (B k : EuclideanSpace ℝ ι) i := by
  rw [B.repr_apply_apply, Submodule.inner_orthogonalProjectionOnto_eq_of_mem_left,
    EuclideanSpace.inner_single_right]
  simp

theorem measure_projection_coordinates (H : Submodule ℝ (EuclideanSpace ℝ ι))
    (B : OrthonormalBasis (Fin d) ℝ H) :
    volume (H.orthogonalProjectionOnto ''
      convexHull ℝ (range (fun i : ι => EuclideanSpace.single i (1 : ℝ)))) =
      volume (convexHull ℝ (range (fun i k => (B k : EuclideanSpace ℝ ι) i))) := by
  let e : ι → EuclideanSpace ℝ ι := fun i => EuclideanSpace.single i 1
  let L := H.orthogonalProjectionOnto.toLinearMap
  have hv : (fun i k => B.repr ((L ∘ e) i) k) =
      (fun i k => (B k : EuclideanSpace ℝ ι) i) :=
    funext fun i => funext fun k => repr_projection_single H B i k
  change volume (L '' convexHull ℝ (range e)) = _
  rw [L.image_convexHull, ← range_comp, measure_hull_coordinates B, hv]

theorem volume_projection_coordinates (H : Submodule ℝ (EuclideanSpace ℝ ι))
    (B : OrthonormalBasis (Fin d) ℝ H) :
    volume.real (H.orthogonalProjectionOnto ''
      convexHull ℝ (range (fun i : ι => EuclideanSpace.single i (1 : ℝ)))) =
      volume.real (convexHull ℝ (range (fun i k => (B k : EuclideanSpace ℝ ι) i))) :=
  congrArg ENNReal.toReal (measure_projection_coordinates H B)

/-- For any transverse cutting direction the normalized intrinsic volume
is the weighted sum over pairs of omitted labels. -/
theorem volume_projection_frame (H : Submodule ℝ (EuclideanSpace ℝ ι))
    (B : OrthonormalBasis (Fin d) ℝ H) {a b : ι → ℝ}
    (hf : FiberFrame (fun i k => (B k : EuclideanSpace ℝ ι) i) a b)
    (hcut : ∀ i, b i = 0 → a i = 0) :
    (d.factorial : ℝ) * volume.real (H.orthogonalProjectionOnto ''
      convexHull ℝ (range (fun i : ι => EuclideanSpace.single i (1 : ℝ)))) =
      Real.sqrt (d+3 : ℝ) * ∑ q ∈ cuttingPairs a b, (b q.1 * a q.2 - a q.1 * b q.2) := by
  rw [volume_projection_coordinates H B]
  exact hf.volume_eq hcut

end Gale
