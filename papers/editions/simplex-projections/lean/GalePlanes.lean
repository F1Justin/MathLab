module

public import GaleEquality
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

@[expose] public section

/-!
# Balanced coordinate-sum planes exist in every dimension
-/

namespace Gale
open Finset Module

noncomputable section

variable {N : ℕ} {S T U : Finset (Fin N)}

/-- The geometric equality condition in ordinary Euclidean coordinates. -/
def BalancedPlane (H : Submodule ℝ (EuclideanSpace ℝ (Fin N))) : Prop :=
  ∃ S T U, BalancedPartition S T U ∧
    ∀ v : EuclideanSpace ℝ (Fin N), v ∈ H ↔ BlockSums S T U (fun i => v i)

theorem exists_balanced_partition (hN : 3 ≤ N) :
    ∃ S T U : Finset (Fin N), BalancedPartition S T U := by
  have hn : (univ : Finset (Fin N)).card = N := by simp
  obtain ⟨S,hS,hA⟩ := exists_subset_card_eq (show N/3 ≤ (univ : Finset (Fin N)).card by omega)
  have h₁ := card_sdiff_of_subset hS
  obtain ⟨T,hT,hB⟩ := exists_subset_card_eq (show (N+1)/3 ≤ (univ \ S).card by omega)
  let U := (univ \ S) \ T
  have h₂ : U.card = (univ \ S).card - T.card := card_sdiff_of_subset hT
  have hC : U.card = (N+2)/3 := by omega
  refine ⟨S,T,U,?_,disjoint_sdiff.mono_right hT,disjoint_sdiff.mono_right sdiff_subset,
    disjoint_sdiff,by omega,by omega,by omega,?_⟩
  · rw [union_assoc,show T ∪ U = univ \ S from union_sdiff_of_subset hT,
      union_sdiff_of_subset hS]
  · intro i hi j hj
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hi hj
    omega

def sumThree (S T U : Finset (Fin N)) :
    EuclideanSpace ℝ (Fin N) →ₗ[ℝ] (ℝ × ℝ × ℝ) where
  toFun v := (∑ i ∈ S, v i, ∑ i ∈ T, v i, ∑ i ∈ U, v i)
  map_add' x y := by simp [sum_add_distrib]
  map_smul' r x := by simp [mul_sum]

theorem mem_sumThree_ker (v : EuclideanSpace ℝ (Fin N)) :
    v ∈ (sumThree S T U).ker ↔ BlockSums S T U (fun i => v i) := by
  simp [LinearMap.mem_ker, sumThree, BlockSums, Prod.mk_eq_zero]

theorem BalancedPartition.surjective (h : BalancedPartition S T U) :
    Function.Surjective (sumThree S T U) := by
  obtain ⟨i,hi⟩ := card_pos.mp h.posS
  obtain ⟨j,hj⟩ := card_pos.mp h.posT
  obtain ⟨k,hk⟩ := card_pos.mp h.posU
  rintro ⟨a,b,c⟩
  refine ⟨EuclideanSpace.single i a + EuclideanSpace.single j b + EuclideanSpace.single k c,?_⟩
  have hs (A : Finset (Fin N)) (l : Fin N) (r : ℝ) :
      ∑ q ∈ A, (EuclideanSpace.single l r : EuclideanSpace ℝ (Fin N)) q =
        if l ∈ A then r else 0 := by
    simp [PiLp.single_apply]
  simp only [sumThree,LinearMap.coe_mk,AddHom.coe_mk,PiLp.add_apply,sum_add_distrib,hs]
  simp [hi,hj,hk,disjoint_left.mp h.st hi,disjoint_left.mp h.su hi,
    disjoint_left.mp h.st.symm hj,disjoint_left.mp h.tu hj,disjoint_left.mp h.su.symm hk,
    disjoint_left.mp h.tu.symm hk]

theorem BalancedPartition.dimension (h : BalancedPartition S T U) :
    finrank ℝ (sumThree S T U).ker + 3 = N := by
  have he := (sumThree S T U).finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr h.surjective,finrank_top,finrank_euclideanSpace_fin] at he
  have e : finrank ℝ (ℝ × ℝ × ℝ) = 3 := by simp [Module.finrank_prod]
  rw [e, Nat.add_comm] at he
  exact he

theorem BalancedPartition.zero_sum (h : BalancedPartition S T U)
    (v : EuclideanSpace ℝ (Fin N)) (hv : v ∈ (sumThree S T U).ker) : ∑ i, v i = 0 := by
  obtain ⟨hs,ht,hu⟩ := (mem_sumThree_ker v).mp hv
  rw [h.sum (fun i => v i),hs,ht,hu,add_zero,add_zero]

theorem exists_balanced_plane (hN : 3 ≤ N) :
    ∃ H : Submodule ℝ (EuclideanSpace ℝ (Fin N)), finrank ℝ H + 3 = N ∧
      (∀ v ∈ H, ∑ i, v i = 0) ∧ BalancedPlane H := by
  obtain ⟨S,T,U,h⟩ := exists_balanced_partition hN
  exact ⟨(sumThree S T U).ker,h.dimension,h.zero_sum,S,T,U,h,mem_sumThree_ker⟩

end
end Gale
