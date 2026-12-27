module

public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.Analysis.Real.Sqrt

@[expose] public section

/-! Complementary minors of a row-orthogonal matrix by a block-triangular product. -/

namespace Gale
open Matrix

/-- The top rows can have an arbitrary nonsingular Gram matrix. The bottom
rows are orthonormal and orthogonal to every top row. -/
theorem block_minor {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    {A G : Matrix m m ℝ} {B : Matrix m n ℝ} {C : Matrix n m ℝ} {D : Matrix n n ℝ}
    (h : fromBlocks A B C D * (fromBlocks A B C D)ᵀ =
       fromBlocks G 0 0 (1 : Matrix n n ℝ)) (hg : G.det ≠ 0) :
    |A.det| = Real.sqrt G.det * |D.det| := by
  let M := fromBlocks A B C D
  have hM : M.det * M.det = G.det := by
    simpa only [det_mul, det_transpose, det_fromBlocks_zero₁₂, det_one, mul_one]
      using congrArg Matrix.det h
  have hn : M.det ≠ 0 := fun he => hg (by rw [← hM, he, zero_mul])
  have hP : fromBlocks A B 0 (1 : Matrix n n ℝ) * Mᵀ = fromBlocks G 0 Bᵀ Dᵀ := by
    rw [fromBlocks_transpose, fromBlocks_multiply, fromBlocks_inj] at h
    unfold M
    rw [fromBlocks_transpose, fromBlocks_multiply, h.1, h.2.1, Matrix.zero_mul,
      Matrix.zero_mul, Matrix.one_mul, Matrix.one_mul, zero_add, zero_add]
  have hA : A.det * M.det = G.det * D.det := by
    simpa only [det_mul, det_transpose, det_fromBlocks_zero₁₂, det_fromBlocks_zero₂₁,
      det_one, mul_one] using congrArg Matrix.det hP
  have hdet : A.det = M.det * D.det := by
    apply mul_right_cancel₀ hn
    rw [hA, ← hM, mul_right_comm M.det D.det]
  rw [hdet, abs_mul, ← hM, ← pow_two, Real.sqrt_sq_eq_abs]

end Gale
