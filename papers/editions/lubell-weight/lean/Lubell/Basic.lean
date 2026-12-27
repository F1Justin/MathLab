module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Order.Antichain
public import Mathlib.Data.Nat.Choose.Basic
public import Mathlib.Algebra.Module.Pi
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

@[expose] public section

/-! The Boolean lattice, its maximal antichains, and the Lubell function. -/

namespace Lubell

abbrev Family (n : ℕ) := Finset (Finset (Fin n))
abbrev Vec (r : ℕ) := Fin r → ZMod 2
abbrev Dual (r : ℕ) := Vec r →ₗ[ZMod 2] ZMod 2

/-- In a finite Boolean lattice, a family is a maximal antichain precisely
when it is an antichain and every set is comparable with a member. -/
def IsMaxAC {n : ℕ} (A : Family n) : Prop :=
  IsAntichain (· ≤ ·) (↑A : Set (Finset (Fin n))) ∧
  ∀ s : Finset (Fin n), ∃ t ∈ A, s ⊆ t ∨ t ⊆ s

noncomputable def lubell {n : ℕ} (A : Family n) : ℝ :=
  ∑ s ∈ A, (Nat.choose n s.card : ℝ)⁻¹

noncomputable def minWeight (n : ℕ) : ℝ :=
  sInf {x : ℝ | ∃ A : Family n, IsMaxAC A ∧ lubell A = x}

end Lubell
