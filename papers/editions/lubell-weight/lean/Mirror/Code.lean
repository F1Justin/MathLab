module

public import Lubell.Basic
public import Mathlib.Algebra.CharP.Two
public import Mathlib.Data.SetLike.Fintype
public import Mathlib.FieldTheory.Finiteness
public import Mathlib.LinearAlgebra.Matrix.Dual
public import Mathlib.LinearAlgebra.Dual.Lemmas
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Order.Preorder.Finite

@[expose] public section

/-!
# Maximal self-orthogonal binary codes of odd length

We use a saturated description of the sample space. An even word orthogonal
to the code already belongs to it. In odd length the remaining orthogonal
words are exactly the translate by the all-ones word.
-/

open scoped Classical
noncomputable section

namespace Lubell.Mirror

abbrev K := ZMod 2
abbrev Space (m : ℕ) := Submodule K (Vec m)

variable {m d : ℕ}

theorem bit : ∀ a : K, a = 0 ∨ a = 1 := by decide

theorem bit_sq : ∀ a : K, a * a = a := by decide

theorem twice (x : Vec m) : x + x = 0 := by
  funext i
  exact CharTwo.add_self_eq_zero (x i)

theorem self_dot (x : Vec m) : x ⬝ᵥ x = x ⬝ᵥ 1 := by
  unfold dotProduct
  exact Finset.sum_congr rfl fun i _ => by rw [Pi.one_apply, mul_one, bit_sq]

theorem ones_dot (hm : Odd m) : (1 : Vec m) ⬝ᵥ 1 = 1 := by
  rw [one_dotProduct_one, Fintype.card_fin]
  exact hm.natCast_zmod_two

def IsCode (D : Space m) : Prop :=
  ∀ x : Vec m, x ∈ D ↔ x ⬝ᵥ x = 0 ∧ ∀ y ∈ D, x ⬝ᵥ y = 0

abbrev Code (m : ℕ) := {D : Space m // IsCode D}

private def isotropic (D : Space m) : Prop :=
  ∀ x ∈ D, ∀ y ∈ D, x ⬝ᵥ y = 0

private theorem extend_zero {D : Space m} (hD : isotropic D) {v : Vec m}
    (hv : v ⬝ᵥ v = 0) (h : ∀ y ∈ D, v ⬝ᵥ y = 0) :
    isotropic (D ⊔ Submodule.span K {v}) := by
  intro x hx y hy
  obtain ⟨a, ha, b, hb, rfl⟩ := Submodule.mem_sup.mp hx
  obtain ⟨c, hc, e, he, rfl⟩ := Submodule.mem_sup.mp hy
  obtain ⟨s, rfl⟩ := Submodule.mem_span_singleton.mp hb
  obtain ⟨t, rfl⟩ := Submodule.mem_span_singleton.mp he
  rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct,
    dotProduct_smul, smul_dotProduct, dotProduct_smul, hD _ ha _ hc,
    dotProduct_comm a v, h a ha, h c hc, hv]
  simp

theorem code_exists (m : ℕ) : Nonempty (Code m) := by
  have h0 : isotropic (⊥ : Space m) := by
    intro x hx y _
    have hx0 : x = 0 := by simpa using hx
    rw [hx0, zero_dotProduct]
  obtain ⟨D, _, hD⟩ := Finite.exists_le_maximal (p := isotropic) (a := ⊥) h0
  refine ⟨⟨D, ?_⟩⟩
  intro x
  constructor
  · exact fun hx => ⟨hD.1 x hx x hx, hD.1 x hx⟩
  · rintro ⟨hx, h⟩
    have hle : D ⊔ Submodule.span K {x} ≤ D :=
      hD.2 (extend_zero hD.1 hx h) le_sup_left
    exact hle (Submodule.mem_sup_right (Submodule.mem_span_singleton_self x))

theorem even_code (D : Code m) {x : Vec m} (hx : x ∈ D.val) :
    x ⬝ᵥ 1 = 0 := by
  rw [← self_dot]
  exact ((D.property x).mp hx).1

theorem orth_code (D : Code m) {x y : Vec m} (hx : x ∈ D.val) (hy : y ∈ D.val) :
    x ⬝ᵥ y = 0 :=
  ((D.property x).mp hx).2 y hy

/-- If an orthogonal word has odd weight, translating it by the ones
word puts it in the code. -/
theorem translate_mem (hm : Odd m) (D : Code m) {x : Vec m}
    (hx : x ⬝ᵥ 1 = 1) (h : ∀ y ∈ D.val, x ⬝ᵥ y = 0) :
    x + 1 ∈ D.val := by
  refine (D.property _).mpr ⟨?_, ?_⟩
  · rw [self_dot, add_dotProduct, hx, ones_dot hm, CharTwo.add_self_eq_zero]
  · intro y hy
    rw [add_dotProduct, h y hy, dotProduct_comm 1 y, even_code D hy, zero_add]

private theorem annihilator (hm : Odd m) (D : Code m) :
    D.val.dualAnnihilator =
      (D.val ⊔ Submodule.span K {1}).map (dotProductEquiv K (Fin m)).toLinearMap := by
  apply Submodule.ext
  intro f
  obtain ⟨x, rfl⟩ := (dotProductEquiv K (Fin m)).surjective f
  rw [Submodule.mem_dualAnnihilator, Submodule.mem_map_equiv,
    LinearEquiv.symm_apply_apply]
  change (∀ y ∈ D.val, x ⬝ᵥ y = 0) ↔ _
  constructor
  · intro h
    rcases bit (x ⬝ᵥ 1) with hx | hx
    · exact Submodule.mem_sup_left ((D.property x).mpr ⟨(self_dot x).trans hx, h⟩)
    · exact Submodule.mem_sup.mpr ⟨x + 1, translate_mem hm D hx h, 1,
        Submodule.mem_span_singleton_self _, by rw [add_assoc, twice, add_zero]⟩
  · intro hx y hy
    obtain ⟨a, ha, b, hb, rfl⟩ := Submodule.mem_sup.mp hx
    obtain ⟨t, rfl⟩ := Submodule.mem_span_singleton.mp hb
    rw [add_dotProduct, orth_code D ha hy, smul_dotProduct,
      dotProduct_comm 1 y, even_code D hy, smul_zero, zero_add]

theorem odd_length (hm : m = 2 * d + 1) : Odd m :=
  ⟨d, hm⟩

theorem code_dim (hm : m = 2 * d + 1) (D : Code m) :
    Module.finrank K D.val = d := by
  have h1 : (1 : Vec m) ∉ D.val := by
    intro h
    exact one_ne_zero ((ones_dot (odd_length hm)).symm.trans (even_code D h))
  have hr := Subspace.finrank_add_finrank_dualAnnihilator_eq D.val
  rw [annihilator (odd_length hm) D, LinearEquiv.finrank_map_eq,
    Submodule.finrank_sup_span_singleton h1, Module.finrank_pi, Fintype.card_fin] at hr
  omega

theorem code_card (hm : m = 2 * d + 1) (D : Code m) :
    Fintype.card D.val = 2 ^ d := by
  rw [Module.card_eq_pow_finrank (K := K), code_dim hm D, ZMod.card]

end Lubell.Mirror
