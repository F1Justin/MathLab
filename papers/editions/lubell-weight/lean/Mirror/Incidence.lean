module

public import Mirror.Code
public import Mathlib.LinearAlgebra.Transvection.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.SimpRw

@[expose] public section

/-!
# Exact incidence probability for each nonzero even word

A transvection in an even direction preserves the dot product. Between
two nonzero even words one can use at most two such transvections.
Double counting then gives the exact incidence probability without a
formula for the number of codes.
-/

open Finset
open scoped Classical
noncomputable section

namespace Lubell.Mirror

variable {m d : ℕ}

private def shear (v : Vec m) : Vec m →ₗ[K] Vec m :=
  LinearMap.transvection (dotProductEquiv K (Fin m) v) v

private theorem shear_apply (v x : Vec m) :
    shear v x = x + (v ⬝ᵥ x) • v := rfl

private theorem shear_twice {v : Vec m} (hv : v ⬝ᵥ 1 = 0) (x : Vec m) :
    shear v (shear v x) = x := by
  rw [shear_apply, shear_apply, dotProduct_add, dotProduct_smul, self_dot v,
    hv, smul_zero, add_zero, add_assoc, twice, add_zero]

private theorem shear_dot {v : Vec m} (hv : v ⬝ᵥ 1 = 0) (x y : Vec m) :
    shear v x ⬝ᵥ shear v y = x ⬝ᵥ y := by
  rw [shear_apply, shear_apply, add_dotProduct, dotProduct_add, dotProduct_add,
    dotProduct_smul, smul_dotProduct, smul_dotProduct, dotProduct_smul, self_dot v,
    hv, smul_zero, smul_zero, add_zero, dotProduct_comm x v, smul_eq_mul,
    smul_eq_mul, mul_comm (v ⬝ᵥ y), add_assoc, CharTwo.add_self_eq_zero, add_zero]

private def pull {v : Vec m} (hv : v ⬝ᵥ 1 = 0) (D : Code m) : Code m :=
  ⟨D.val.comap (shear v), by
    intro x
    rw [Submodule.mem_comap, D.property, shear_dot hv]
    constructor
    · rintro ⟨hx, h⟩
      refine ⟨hx, fun y hy => ?_⟩
      rw [← shear_dot hv x y]
      exact h _ hy
    · rintro ⟨hx, h⟩
      refine ⟨hx, fun y hy => ?_⟩
      have he : shear v y ∈ D.val.comap (shear v) := by
        rw [Submodule.mem_comap, shear_twice hv]
        exact hy
      have h' := h _ he
      rw [← shear_dot hv x (shear v y), shear_twice hv] at h'
      exact h'⟩

private theorem pull_twice {v : Vec m} (hv : v ⬝ᵥ 1 = 0) :
    Function.Involutive (pull hv) := by
  intro D
  apply Subtype.ext
  apply Submodule.ext
  intro x
  change shear v (shear v x) ∈ D.val ↔ x ∈ D.val
  rw [shear_twice hv]

def hits (x : Vec m) : ℝ :=
  ∑ D : Code m, if x ∈ D.val then (1 : ℝ) else 0

private theorem hits_shear {v : Vec m} (hv : v ⬝ᵥ 1 = 0) (x : Vec m) :
    hits (shear v x) = hits x := by
  unfold hits
  let e : Equiv.Perm (Code m) := ⟨pull hv, pull hv, pull_twice hv, pull_twice hv⟩
  refine Fintype.sum_equiv e _ _ ?_
  intro D
  have h : x ∈ (e D).val ↔ shear v x ∈ D.val := Iff.rfl
  simp only [h]

private theorem hits_step {x y : Vec m} (hx : x ⬝ᵥ 1 = 0)
    (hy : y ⬝ᵥ 1 = 0) (hxy : x ⬝ᵥ y = 1) : hits x = hits y := by
  have h : (x + y) ⬝ᵥ 1 = 0 := by rw [add_dotProduct, hx, hy, zero_add]
  have hsend : shear (x + y) x = y := by
    rw [shear_apply, add_dotProduct, self_dot x, hx, zero_add, dotProduct_comm y x,
      hxy, one_smul, ← add_assoc, twice, zero_add]
  exact (hits_shear h x).symm.trans (congrArg hits hsend)

private theorem find_partner (hm : Odd m) {x : Vec m}
    (hx : x ⬝ᵥ 1 = 0) (hx0 : x ≠ 0) :
    ∃ y : Vec m, y ⬝ᵥ 1 = 0 ∧ x ⬝ᵥ y = 1 := by
  obtain ⟨i, hi⟩ : ∃ i, x i ≠ 0 := by
    by_contra! h
    exact hx0 (funext h)
  refine ⟨Pi.single i 1 + 1, ?_, ?_⟩
  · rw [add_dotProduct, single_one_dotProduct, Pi.one_apply,
      ones_dot hm, CharTwo.add_self_eq_zero]
  · rw [dotProduct_add, hx, add_zero, dotProduct_single_one]
    exact (bit (x i)).resolve_left hi

private theorem hits_eq (hm : Odd m) {x y : Vec m}
    (hx : x ⬝ᵥ 1 = 0) (hx0 : x ≠ 0) (hy : y ⬝ᵥ 1 = 0) (hy0 : y ≠ 0) :
    hits x = hits y := by
  obtain ⟨a, ha, hxa⟩ := find_partner hm hx hx0
  obtain ⟨b, hb, hyb⟩ := find_partner hm hy hy0
  rcases bit (y ⬝ᵥ a) with hya | hya
  · rcases bit (x ⬝ᵥ b) with hxb | hxb
    · have he : (a + b) ⬝ᵥ 1 = 0 := by rw [add_dotProduct, ha, hb, zero_add]
      have ex : x ⬝ᵥ (a + b) = 1 := by rw [dotProduct_add, hxa, hxb, add_zero]
      have ey : y ⬝ᵥ (a + b) = 1 := by rw [dotProduct_add, hya, hyb, zero_add]
      exact (hits_step hx he ex).trans (hits_step hy he ey).symm
    · exact (hits_step hx hb hxb).trans (hits_step hy hb hyb).symm
  · exact (hits_step hx ha hxa).trans (hits_step hy ha hya).symm

private def evenWords (m : ℕ) : Finset (Vec m) :=
  univ.filter (fun x => x ⬝ᵥ 1 = 0)

private theorem even_card (hm : m = 2 * d + 1) :
    (evenWords m).card = 2 ^ (2 * d) := by
  let f : Dual m := dotProductEquiv K (Fin m) 1
  have hne : f ≠ 0 := by
    intro h
    have h1 : f 1 = 1 := ones_dot (odd_length hm)
    rw [h, LinearMap.zero_apply] at h1
    exact zero_ne_one h1
  have hr := Module.Dual.finrank_ker_add_one_of_ne_zero hne
  rw [Module.finrank_pi, Fintype.card_fin] at hr
  have hdim : Module.finrank K (LinearMap.ker f) = 2 * d :=
    Nat.add_right_cancel (hr.trans hm)
  have hc : Fintype.card (LinearMap.ker f) = (evenWords m).card := by
    apply Fintype.card_of_subtype
    intro x
    rw [evenWords, mem_filter, and_iff_right (mem_univ x), LinearMap.mem_ker,
      dotProduct_comm]
    rfl
  rw [← hc, Module.card_eq_pow_finrank (K := K), hdim, ZMod.card]

private theorem row_sum (hm : m = 2 * d + 1) (D : Code m) :
    (∑ x ∈ (evenWords m).erase 0, if x ∈ D.val then (1 : ℝ) else 0) =
      2 ^ d - 1 := by
  let S : Finset (Vec m) := univ.filter (· ∈ D.val)
  have hS : (S.card : ℝ) = 2 ^ d := by
    have hc : Fintype.card D.val = S.card :=
      Fintype.card_of_subtype S (by intro x; simp [S])
    exact_mod_cast hc.symm.trans (code_card hm D)
  have hz : (0 : Vec m) ∈ S := by simp [S]
  have hi : ((evenWords m).erase 0).filter (· ∈ D.val) = S.erase 0 := by
    ext x
    simp only [mem_filter, mem_erase, evenWords, mem_univ, true_and, S]
    exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, even_code D h.2⟩, h.2⟩⟩
  have he : ((S.erase 0).card : ℝ) + 1 = S.card := by
    exact_mod_cast card_erase_add_one hz
  rw [sum_boole, hi]
  linarith only [he, hS]

/-- The proof counts incidences in both orders. The all-zero word is
removed from each code as well as from the even subspace. -/
theorem hits_exact (hm : m = 2 * d + 1) (hd : 1 ≤ d) {x : Vec m}
    (hx : x ⬝ᵥ 1 = 0) (hx0 : x ≠ 0) :
    hits x = (Fintype.card (Code m) : ℝ) / (2 ^ d + 1) := by
  have hz : (0 : Vec m) ∈ evenWords m := by simp [evenWords]
  have hc : (((evenWords m).erase 0).card : ℝ) + 1 = (2 : ℝ) ^ (2 * d) := by
    exact_mod_cast (card_erase_add_one hz).trans (even_card hm)
  have ht :
      (((evenWords m).erase 0).card : ℝ) * hits x =
      (Fintype.card (Code m) : ℝ) * (2 ^ d - 1) := by
    calc
      _ = ∑ _y ∈ (evenWords m).erase 0, hits x := by rw [sum_const, nsmul_eq_mul]
      _ = ∑ y ∈ (evenWords m).erase 0, hits y := by
        refine sum_congr rfl fun y hy => ?_
        obtain ⟨hy0, hy'⟩ := mem_erase.mp hy
        exact hits_eq (odd_length hm) hx hx0 (mem_filter.mp hy').2 hy0
      _ = _ := by
        unfold hits
        rw [sum_comm]
        simp_rw [row_sum hm]
        rw [sum_const, card_univ, nsmul_eq_mul]
  rw [mul_comm 2 d, pow_mul] at hc
  have hpos : 0 < (2 : ℝ) ^ d - 1 :=
    sub_pos.mpr (one_lt_pow₀ (by norm_num) (by omega))
  apply (eq_div_iff (by positivity : (2 : ℝ) ^ d + 1 ≠ 0)).mpr
  apply mul_right_cancel₀ hpos.ne'
  rw [← ht, eq_sub_of_add_eq hc]
  ring

end Lubell.Mirror
