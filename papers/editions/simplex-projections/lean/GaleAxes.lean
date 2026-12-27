module

public import GaleEuclidean
public import Mathlib.Analysis.Normed.Module.RCLike.Basic
public import Mathlib.Data.Set.Finite.Basic

@[expose] public section

/-! A choice of orthonormal coordinates transverse to every nonzero column. -/

namespace Gale
open Module
open scoped RealInnerProductSpace
variable {N : ℕ}

/-- A coordinate can vanish on the chosen second axis only when it vanishes
identically on the plane. The first axis may be either orthogonal unit vector. -/
theorem exists_cut_basis (K : Submodule ℝ (Ambient N)) (hd : finrank ℝ K = 2) :
    ∃ g : OrthonormalBasis (Fin 2) ℝ K, ∀ i, row (g 1) i = 0 → row (g 0) i = 0 := by
  let f := (stdOrthonormalBasis ℝ K).reindex (finCongr hd)
  obtain ⟨c,hc⟩ := (Set.finite_range (fun i => -row (f 1) i / row (f 0) i)).exists_notMem
  let w := f 1 + c • f 0
  have hw : w ≠ 0 := by
    have he : ⟪f 1, w⟫ = 1 := by
      unfold w
      rw [inner_add_right, real_inner_smul_right (f 1) (f 0) c, f.inner_eq_one,
        f.inner_eq_zero one_ne_zero,
        mul_zero, add_zero]
    intro e
    rw [e, inner_zero_right] at he
    exact zero_ne_one he
  let v : K := ‖w‖⁻¹ • w
  let s : Set (Fin 2) := {1}
  have hv : Orthonormal ℝ (s.domRestrict (fun _ => v)) :=
    ⟨fun _ => norm_smul_inv_norm (𝕜 := ℝ) hw, Subsingleton.pairwise⟩
  obtain ⟨g,hg⟩ := hv.exists_orthonormalBasis_extension_of_card_eq (by
    rw [hd, Fintype.card_fin])
  refine ⟨g, fun i hi => ?_⟩
  rw [hg 1 (Set.mem_singleton _)] at hi
  change ‖w‖⁻¹ * (row (f 1) i + c * row (f 0) i) = 0 at hi
  have h := (mul_eq_zero.mp hi).resolve_left (inv_ne_zero (norm_ne_zero_iff.mpr hw))
  have h₀ : row (f 0) i = 0 := by
    by_contra h₀
    apply hc
    exact ⟨i, (div_eq_iff h₀).mpr (neg_eq_of_add_eq_zero_right h)⟩
  have h₁ : row (f 1) i = 0 := by simpa [h₀] using h
  obtain ⟨x,y,e⟩ := two_row_expansion f (g 0)
  rw [e i, h₀, h₁, zero_mul, zero_mul, add_zero]

end Gale
