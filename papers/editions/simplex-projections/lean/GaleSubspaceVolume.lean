module

public import GaleSubspace
public import GaleMeasureSpace

@[expose] public section

/-! Intrinsic volume of the projection expressed in a basis of its Gale plane. -/

namespace Gale
open MeasureTheory Module

variable {N d : ℕ} {H : Submodule ℝ (Ambient N)}

/-- The signed weights of the omitted pairs in any transverse basis. -/
noncomputable def galeSum (g : OrthonormalBasis (Fin 2) ℝ (galePlane H)) : ℝ :=
  ∑ q ∈ cuttingPairs (row (g 0)) (row (g 1)),
    (row (g 1) q.1 * row (g 0) q.2 - row (g 0) q.1 * row (g 1) q.2)

/-- The intrinsic volume formula holds for every transverse orthonormal
basis of the two-dimensional complement in the centered hyperplane. -/
theorem volume_projection_gale (hN : N = d+3) (hH : H ≤ centered N)
    (hd : finrank ℝ H = d) (g : OrthonormalBasis (Fin 2) ℝ (galePlane H))
    (hcut : ∀ i, row (g 1) i = 0 → row (g 0) i = 0) :
    (d.factorial : ℝ) * volume.real (H.orthogonalProjectionOnto ''
      convexHull ℝ (Set.range (fun i : Fin N => EuclideanSpace.single i (1 : ℝ)))) =
      Real.sqrt (N : ℝ) * galeSum g := by
  let B := (stdOrthonormalBasis ℝ H).reindex (finCongr hd)
  have he : (N : ℝ) = (d : ℝ) + 3 := by exact_mod_cast hN
  rw [he]
  exact volume_projection_frame H B (rows_frame hN hH B g) hcut

/-- Transverse choices, including reflections of the Gale plane, give
the same sum without any assumption of general position. -/
theorem galeSum_eq (hN : N = d+3) (hH : H ≤ centered N) (hd : finrank ℝ H = d)
    (g f : OrthonormalBasis (Fin 2) ℝ (galePlane H))
    (hg : ∀ i, row (g 1) i = 0 → row (g 0) i = 0)
    (hf : ∀ i, row (f 1) i = 0 → row (f 0) i = 0) :
    galeSum g = galeSum f := by
  have hp : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  exact mul_left_cancel₀ (Real.sqrt_pos.mpr hp).ne'
    ((volume_projection_gale hN hH hd g hg).symm.trans (volume_projection_gale hN hH hd f hf))

end Gale
