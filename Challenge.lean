/-
Copyright 2025 The Formal Conjectures Authors.
Modified 2026 by MathLab for a standalone statement comparison.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
module

public import Mathlib.Algebra.Group.Indicator
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Data.Finset.NatAntidiagonal
public import Mathlib.Data.Set.Card
public import Mathlib.RingTheory.PowerSeries.Basic

/-!
# Prescribed logarithmic limits for additive representations

This specification imports only Mathlib. It reproduces the indicator and
convolution definitions of google-deepmind/formal-conjectures at
a370ac7b70407eff0cef2472ba36997aeba5a45f. The solution imports none of this file.

For each positive real c, a single infinite set of positive integers realizes c as
the limit of the ordered representation count divided by the natural logarithm.
The filter is the entire tail of the natural numbers. See Theorem 1 and Appendix A
of https://doi.org/10.5281/zenodo.25121854 and https://www.erdosproblems.com/66.
-/

@[expose] public section

namespace Set

variable {α R : Type*} [One R] [Zero R] (A : Set α)

/-- A polymorphic indicator function `𝟙_A` which is `1` on `A` and `0` outside. -/
noncomputable def indicatorOne : α → R := indicator A (fun _ ↦ 1)

scoped notation "𝟙_" A:max => indicatorOne A

end Set

namespace AdditiveCombinatorics

open Finset Set

variable {R : Type*} [Semiring R]

/-- The sum convolution of two functions `f, g : ℕ → R`, also known as the Cauchy product.
`(f ∗ g) n = ∑_{a+b=n} f(a)g(b)`. -/
def sumConv (f g : ℕ → R) (n : ℕ) : R := ∑ p ∈ antidiagonal n, f p.1 * g p.2

infixl:70 " ∗ " => sumConv

/-- The number of sum representations is the sum convolution of `A`'s indicator
function with itself: $1_A\ast 1_A(n)$. -/
noncomputable def sumRep (A : Set ℕ) : ℕ → ℕ := (𝟙_A ∗ 𝟙_A)

end AdditiveCombinatorics

namespace Erdos66

open Filter Finset AdditiveCombinatorics
open scoped Topology Classical

/-- The same count as a cardinality in the full product, with infinitude explicit. -/
theorem prescribed_ncard (c : ℝ) (hc : 0 < c) :
    ∃ A : Set ℕ, A.Infinite ∧ (∀ a ∈ A, 0 < a) ∧
      Tendsto (fun n : ℕ ↦
        ({p : ℕ × ℕ | p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 + p.2 = n}.ncard : ℝ) / Real.log n)
        atTop (𝓝 c) := by
  sorry

/-- The upstream indicator convolution counts ordered pairs, including the diagonal. -/
theorem sumRep_eq_ncard (A : Set ℕ) (n : ℕ) :
    sumRep A n = {p : ℕ × ℕ | p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 + p.2 = n}.ncard := by
  sorry

/-- The prescribed-limit result in the upstream convention. -/
theorem prescribed_sumRep (c : ℝ) (hc : 0 < c) :
    ∃ A : Set ℕ, A.Infinite ∧ (∀ a ∈ A, 0 < a) ∧
      Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c) := by
  sorry

/-- The original nonzero-limit question, with the upstream statement verbatim. -/
theorem erdos_66 : ∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧
    Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c) := by
  sorry

/-- Unordered pairs, retaining the diagonal. -/
theorem prescribed_unordered (c : ℝ) (hc : 0 < c) :
    ∃ A : Set ℕ, (∀ a ∈ A, 0 < a) ∧
      Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
        (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 ≤ p.2)).card : ℝ) / Real.log n) atTop (𝓝 c) := by
  sorry

/-- Unordered pairs of distinct summands. -/
theorem prescribed_strict (c : ℝ) (hc : 0 < c) :
    ∃ A : Set ℕ, (∀ a ∈ A, 0 < a) ∧
      Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
        (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 < p.2)).card : ℝ) / Real.log n) atTop (𝓝 c) := by
  sorry

end Erdos66
