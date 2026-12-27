module

public import GalePlanes
public import GaleFrameBound
public import GaleMeasureSpace
public import GaleSubspace

@[expose] public section

/-!
# Maximum volume in codimension two for a regular simplex

The vertices are the standard coordinate vectors, so the side length is
sqrt 2. Projection takes values in the subspace H. In particular its
measure is the intrinsic Euclidean volume, including at degenerate cuts.
-/

namespace Gale
open MeasureTheory Module

noncomputable section

variable {N : ℕ} {H : Submodule ℝ (EuclideanSpace ℝ (Fin N))}

/-- The regular simplex with vertices the coordinate unit vectors. -/
def simplex (N : ℕ) : Set (EuclideanSpace ℝ (Fin N)) :=
  convexHull ℝ (Set.range (fun i : Fin N => EuclideanSpace.single i (1 : ℝ)))

/-- Intrinsic volume multiplied by the factorial of the projection dimension. -/
def projectionContent (H : Submodule ℝ (EuclideanSpace ℝ (Fin N))) : ℝ :=
  ((N-3).factorial : ℝ) * volume.real (H.orthogonalProjectionOnto '' simplex N)

theorem kernel_iff_plane {a b : Fin N → ℝ}
    (hk : ∀ v : EuclideanSpace ℝ (Fin N), v ∈ H ↔ GaleNull a b (fun i => v i)) :
    BalancedKernel a b ↔ BalancedPlane H := by
  constructor
  · rintro ⟨S,T,U,hp,h⟩
    exact ⟨S,T,U,hp,fun v => (hk v).trans (h _)⟩
  · rintro ⟨S,T,U,hp,h⟩
    exact ⟨S,T,U,hp,fun v => (hk (WithLp.toLp 2 v)).symm.trans (h _)⟩

/-- Theorem 1. The equality statement is an equivalence. -/
theorem simplex_projection (hN : 4 ≤ N)
    (hH : ∀ v ∈ H, ∑ i, v i = 0) (hd : finrank ℝ H = N-3) :
    projectionContent H ≤ Real.sqrt (best N) ∧
    (projectionContent H = Real.sqrt (best N) ↔ BalancedPlane H) := by
  obtain ⟨e,a,b,hf,hcut,hnull⟩ := subspace_frame H hd (by omega) hH
  have hk : ∀ v : EuclideanSpace ℝ (Fin N), v ∈ H ↔ GaleNull a b (fun i => v i) :=
    fun v => hnull (fun i => v i)
  obtain ⟨h₁,h₂⟩ := hf.volume_bound hcut
  unfold projectionContent simplex
  rw [volume_projection_coordinates H e]
  exact ⟨h₁,h₂.trans (kernel_iff_plane hk)⟩

/-- An admissible plane realizes the stated value for every N, so the
supremum is attained. -/
theorem simplex_maximum (N : ℕ) (hN : 4 ≤ N) :
    IsGreatest
      {w : ℝ | ∃ H : Submodule ℝ (EuclideanSpace ℝ (Fin N)),
        (∀ v ∈ H, ∑ i, v i = 0) ∧ finrank ℝ H = N-3 ∧ w = projectionContent H}
      (Real.sqrt (best N)) := by
  constructor
  · obtain ⟨K,hk,hc,hb⟩ := exists_balanced_plane (show 3 ≤ N by omega)
    have hd : finrank ℝ K = N-3 := by omega
    exact ⟨K,hc,hd,((simplex_projection hN hc hd).2.mpr hb).symm⟩
  · rintro w ⟨K,hc,hd,rfl⟩
    exact (simplex_projection hN hc hd).1

end
end Gale
