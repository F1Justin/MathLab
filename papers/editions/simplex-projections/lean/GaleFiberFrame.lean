module

public import GaleFiberDefs
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

@[expose] public section

/-! Row orthogonality and the kernel of the barycentric projection. -/

namespace Gale
variable {ι : Type*} [Fintype ι] {d : ℕ}

structure FiberFrame (p : ι → Fin d → ℝ) (a b : ι → ℝ) : Prop where
  card : Fintype.card ι = d + 3
  sum_a : ∑ i, a i = 0
  sum_b : ∑ i, b i = 0
  sum_p : ∀ k, ∑ i, p i k = 0
  aa : ∑ i, a i * a i = 1
  ab : ∑ i, a i * b i = 0
  bb : ∑ i, b i * b i = 1
  ap : ∀ k, ∑ i, a i * p i k = 0
  bp : ∀ k, ∑ i, b i * p i k = 0
  pp : ∀ k l, ∑ i, p i k * p i l = if k = l then 1 else 0

def FiberKernel (p : ι → Fin d → ℝ) (a b : ι → ℝ) : Prop :=
  ∀ z : ι → ℝ, (∑ i, z i) = 0 → (∀ k, ∑ i, z i * p i k = 0) →
    ∃ s t : ℝ, ∀ i, z i = a i * s + b i * t

end Gale
