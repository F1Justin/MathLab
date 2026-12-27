module

public import GaleMeasure
public import GaleFiberWeights
public import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
public import Mathlib.LinearAlgebra.Determinant

@[expose] public section

/-! The determinant formula for a simplex, including dependent vertex lists. -/

open MeasureTheory Set

noncomputable section
namespace Gale

variable {d : ℕ}

/-- Edge vectors based at vertex zero, written as columns. -/
def edgeMatrix (v : Fin (d+1) → Fin d → ℝ) : Matrix (Fin d) (Fin d) ℝ :=
  Matrix.of fun k i => v i.succ k - v 0 k

theorem det_aug_eq_edgeMatrix (v : Fin (d+1) → Fin d → ℝ) :
    (aug v).det = (edgeMatrix v).det := by
  let M := aug (fun i => v i - v 0)
  have ht : M.det = (aug v).det := by
    refine Matrix.det_eq_of_forall_row_eq_smul_add_const
      (Fin.cons 0 (fun k => -v 0 k)) 0 (by simp) ?_
    intro i j
    cases i using Fin.cases with
    | zero => simp [M]
    | succ k => simp [M, sub_eq_add_neg]
  rw [← ht, Matrix.det_succ_column_zero, Finset.sum_eq_single 0]
  · simp only [Fin.val_zero, pow_zero, M, aug_zero, one_mul]
    apply congrArg Matrix.det
    ext k i
    simp [edgeMatrix]
  · intro i _ hi
    cases i using Fin.cases with
    | zero => exact (hi rfl).elim
    | succ k => simp [M]
  · simp

private theorem edge_eval (v : Fin (d+1) → Fin d → ℝ) (z : Fin d → ℝ) (k : Fin d) :
    (v 0 + (edgeMatrix v).toLin' z) k =
      (1 - ∑ i, z i) * v 0 k + ∑ i, z i * v i.succ k := by
  have hc : ∀ i, edgeMatrix v k i * z i = z i * v i.succ k - z i * v 0 k := by
    intro i
    simp only [edgeMatrix, Matrix.of_apply]
    ring
  rw [Pi.add_apply, Matrix.toLin'_apply, Matrix.mulVec_apply_eq_sum]
  simp only [hc, Finset.sum_sub_distrib, sub_mul, one_mul, Finset.sum_mul]
  ring

theorem hull_eq_corner_image (v : Fin (d+1) → Fin d → ℝ) :
    convexHull ℝ (range v) = (v 0 + ·) '' ((edgeMatrix v).toLin' '' corner d 1) := by
  ext y
  rw [mem_hull_range]
  constructor
  · rintro ⟨w, hw, hs, he⟩
    rw [Fin.sum_univ_succ] at hs
    have h₀ : 1 - ∑ i : Fin d, w i.succ = w 0 := sub_eq_of_eq_add hs.symm
    have hsum : ∑ i : Fin d, w i.succ ≤ 1 := sub_nonneg.mp (h₀.symm ▸ hw 0)
    refine ⟨_, ⟨fun i => w i.succ, ⟨fun i => hw i.succ, hsum⟩, rfl⟩, ?_⟩
    funext k
    change (v 0 + (edgeMatrix v).toLin' (fun i => w i.succ)) k = y k
    rw [edge_eval, h₀, ← he k, Fin.sum_univ_succ]
  · rintro ⟨_, ⟨z, hz, rfl⟩, rfl⟩
    refine ⟨Fin.cons (1 - ∑ i, z i) z, ?_, ?_, ?_⟩
    · rw [Fin.forall_fin_succ]
      simpa only [Fin.cons_zero, Fin.cons_succ] using And.intro (sub_nonneg.mpr hz.2) hz.1
    · simp [Fin.sum_univ_succ]
    · intro k
      simp only [Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ, edge_eval]

/-- The original measure before passing to real-valued volume. This holds for
repeated vertices and singular edge matrices. -/
theorem measure_simplex (v : Fin (d+1) → Fin d → ℝ) :
    volume (convexHull ℝ (range v)) = ENNReal.ofReal (|(aug v).det| / d.factorial) := by
  rw [hull_eq_corner_image, image_add_left, measure_preimage_add,
    Measure.addHaar_image_linearMap, LinearMap.det_toLin', volume_corner d zero_le_one,
    one_pow, ← ENNReal.ofReal_mul (abs_nonneg _), mul_one_div, det_aug_eq_edgeMatrix]

/-- The factorial-normalized volume equals the absolute augmented determinant. -/
theorem volume_simplex (v : Fin (d+1) → Fin d → ℝ) :
    (d.factorial : ℝ) * volume.real (convexHull ℝ (range v)) = |(aug v).det| := by
  have hfac : 0 < (d.factorial : ℝ) := Nat.cast_pos.mpr d.factorial_pos
  rw [measureReal_def, measure_simplex, ENNReal.toReal_ofReal
    (div_nonneg (abs_nonneg _) hfac.le), mul_div_cancel₀ _ hfac.ne']

end Gale
end
