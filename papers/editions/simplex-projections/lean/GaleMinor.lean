module

public import GaleMinorFrame
public import GaleMinorBlock
public import Mathlib.Data.Fintype.EquivFin
public import Mathlib.Tactic.Positivity

@[expose] public section

/-! Volume factor of the simplex obtained by omitting a cutting pair. -/

namespace Gale
open Matrix
variable {ι : Type*} [Fintype ι] {d : ℕ} {p : ι → Fin d → ℝ} {a b : ι → ℝ}
  {q : ι × ι}

theorem det_topGram (d : ℕ) : (topGram d).det = (d : ℝ) + 3 := by
  simp [topGram, det_diagonal, Fin.prod_univ_succ]

/-- The enumeration of the surviving columns may be chosen arbitrarily. -/
theorem cell_det (hf : FiberFrame p a b) (hq : q ∈ cuttingPairs a b)
    (σ : Fin (d+1) ↪ ι) (hσ : Set.range σ = keep q) :
    |(aug (p ∘ σ)).det| = Real.sqrt (d+3 : ℝ) * (b q.1 * a q.2 - a q.1 * b q.2) := by
  let f : Fin (d+1) ⊕ Fin 2 → ι := Sum.elim σ ![q.1, q.2]
  have hf' : Function.Bijective f := by
    apply (Fintype.bijective_iff_surjective_and_card f).mpr
    refine ⟨?_, by simp [hf.card]⟩
    intro i
    by_cases hi : i = q.1
    · exact ⟨.inr 0, hi.symm⟩
    by_cases hj : i = q.2
    · exact ⟨.inr 1, hj.symm⟩
    have hm : i ∈ Set.range σ := hσ.symm ▸ (show i ∈ keep q from ⟨hi, hj⟩)
    obtain ⟨k, hk⟩ := hm
    exact ⟨.inl k, hk⟩
  let e : Fin (d+1) ⊕ Fin 2 ≃ ι := Equiv.ofBijective f hf'
  let M := (frameMatrix p a b).submatrix id e
  have hM : M * Mᵀ = fromBlocks (topGram d) 0 0 (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
    unfold M
    rw [transpose_submatrix, submatrix_mul_transpose_submatrix, hf.gram]
  have hA : M.toBlocks₁₁ = aug (p ∘ σ) := by
    ext k i
    cases k using Fin.cases
    · rfl
    · rfl
  have hD : |M.toBlocks₂₂.det| = b q.1 * a q.2 - a q.1 * b q.2 := by
    rw [det_fin_two]
    change |a q.1 * b q.2 - a q.2 * b q.1| = _
    rw [mul_comm (a q.2), abs_sub_comm, abs_of_pos (mem_cuttingPairs.mp hq).2.2]
  rw [← fromBlocks_toBlocks M] at hM
  have h := block_minor hM (by rw [det_topGram]; positivity)
  rwa [hA, det_topGram, hD] at h


end Gale
