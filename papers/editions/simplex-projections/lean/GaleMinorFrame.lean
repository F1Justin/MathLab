module

public import GaleFiberFrame
public import Mathlib.Data.Matrix.Block
public import Mathlib.Data.Fin.VecNotation

@[expose] public section

/-! Gram matrix of the frame with its unnormalized constant row. -/

noncomputable section
namespace Gale
open Matrix
variable {ι : Type*} {d : ℕ} {p : ι → Fin d → ℝ} {a b : ι → ℝ}

def frameMatrix (p : ι → Fin d → ℝ) (a b : ι → ℝ) :
    Matrix (Fin (d+1) ⊕ Fin 2) ι ℝ :=
  Matrix.of (Sum.elim (aug p) ![a, b])

def topGram (d : ℕ) : Matrix (Fin (d+1)) (Fin (d+1)) ℝ :=
  diagonal (Fin.cons ((d : ℝ) + 3) (fun _ => 1))

@[simp]
theorem frameMatrix_inl (k : Fin (d+1)) (i : ι) :
    frameMatrix p a b (.inl k) i = aug p k i := rfl

@[simp]
theorem frameMatrix_inr_zero (i : ι) :
    frameMatrix p a b (.inr 0) i = a i := rfl

@[simp]
theorem frameMatrix_inr_one (i : ι) :
    frameMatrix p a b (.inr 1) i = b i := rfl

variable [Fintype ι]

theorem FiberFrame.gram (hf : FiberFrame p a b) :
    frameMatrix p a b * (frameMatrix p a b)ᵀ =
      fromBlocks (topGram d) 0 0 (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  have htwo : ∀ i : Fin 2, i = 0 ∨ i = 1 := by decide
  ext u v
  rw [Matrix.mul_apply]
  simp only [transpose_apply]
  rcases u with k | i <;> rcases v with l | j
  · rw [fromBlocks_apply₁₁]
    cases k using Fin.cases <;> cases l using Fin.cases
    · simp [topGram, hf.card]
    · simp [topGram, hf.sum_p]
      exact (diagonal_apply_ne _ (Fin.succ_ne_zero _).symm).symm
    · simp [topGram, hf.sum_p]
    · simp [topGram, diagonal_apply, hf.pp]
  · rw [fromBlocks_apply₁₂]
    rcases htwo j with rfl | rfl
    · cases k using Fin.cases
      · simpa using hf.sum_a
      · rename_i k
        simpa [mul_comm] using hf.ap k
    · cases k using Fin.cases
      · simpa using hf.sum_b
      · rename_i k
        simpa [mul_comm] using hf.bp k
  · rw [fromBlocks_apply₂₁]
    rcases htwo i with rfl | rfl
    · cases l using Fin.cases
      · simpa using hf.sum_a
      · rename_i l
        simpa using hf.ap l
    · cases l using Fin.cases
      · simpa using hf.sum_b
      · rename_i l
        simpa using hf.bp l
  · rw [fromBlocks_apply₂₂]
    rcases htwo i with rfl | rfl <;> rcases htwo j with rfl | rfl
    · simpa using hf.aa
    · simpa [one_apply] using hf.ab
    · simpa [one_apply, mul_comm] using hf.ab
    · simpa using hf.bb

end Gale
end
