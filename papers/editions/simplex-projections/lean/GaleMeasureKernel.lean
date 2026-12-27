module

public import GaleMinorFrame
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
public import Mathlib.LinearAlgebra.Matrix.ToLin
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
The two Gale rows span the kernel of the augmented vertex matrix.
The Gram matrix is diagonal, and the number of rows equals the number of labels.
-/

namespace Gale

open Matrix

variable {ι : Type*} [Fintype ι] {d : ℕ} {p : ι → Fin d → ℝ} {a b : ι → ℝ}

theorem FiberFrame.frame_injective (hf : FiberFrame p a b) :
    Function.Injective (frameMatrix p a b).mulVec := by
  classical
  have hu : IsUnit (frameMatrix p a b * (frameMatrix p a b)ᵀ) := by
    rw [Matrix.isUnit_iff_isUnit_det, hf.gram, Matrix.det_fromBlocks_zero₁₂, Matrix.det_one,
      mul_one, isUnit_iff_ne_zero]
    simp only [topGram, det_diagonal, Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ,
      Finset.prod_const_one, mul_one]
    positivity
  have hdim : Module.finrank ℝ (ι → ℝ) = Module.finrank ℝ ((Fin (d+1) ⊕ Fin 2) → ℝ) := by
    rw [Module.finrank_pi, Module.finrank_pi, hf.card, Fintype.card_sum,
      Fintype.card_fin, Fintype.card_fin]
  change Function.Injective (frameMatrix p a b).toLin'
  refine (LinearMap.injective_iff_surjective_of_finrank_eq_finrank hdim).mpr ?_
  intro y
  obtain ⟨w, hw⟩ := Matrix.mulVec_surjective_iff_isUnit.mpr hu y
  refine ⟨(frameMatrix p a b)ᵀ *ᵥ w, ?_⟩
  rw [Matrix.toLin'_apply, Matrix.mulVec_mulVec, hw]

/-- An augmented fiber difference is recovered from its two Gale coordinates. -/
theorem FiberFrame.kernel (hf : FiberFrame p a b) : FiberKernel p a b := by
  intro z hz hp
  let x := frameMatrix p a b *ᵥ z
  have hx : x ∘ Sum.inl = 0 := by
    funext i
    change (frameMatrix p a b *ᵥ z) (.inl i) = 0
    cases i using Fin.cases with
    | zero => simp [mulVec_apply_eq_sum, hz]
    | succ k => simpa [mulVec_apply_eq_sum, mul_comm] using hp k
  have he : (frameMatrix p a b)ᵀ *ᵥ x = z := by
    apply hf.frame_injective
    rw [Matrix.mulVec_mulVec, hf.gram, Matrix.fromBlocks_mulVec, hx, Matrix.mulVec_zero,
      Matrix.zero_mulVec, Matrix.zero_mulVec, Matrix.one_mulVec, add_zero, zero_add]
    change Sum.elim (0 : Fin (d+1) → ℝ) (x ∘ Sum.inr) = x
    funext i
    cases i with
    | inl j => exact (congrFun hx j).symm
    | inr j => rfl
  refine ⟨x (.inr 0), x (.inr 1), ?_⟩
  intro i
  have hx' : ∀ j, x (.inl j) = 0 := fun j => congrFun hx j
  exact (congrFun he i).symm.trans (by
    simp [mulVec_apply_eq_sum, Fintype.sum_sum_type, hx', Fin.sum_univ_two])

end Gale
