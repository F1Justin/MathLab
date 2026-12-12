/-
Copyright 2025 The Formal Conjectures Authors.
Modified 2026 by MathLab. The minimal imports, two bridge lemmas and
proof below replace the problem catalogue machinery and open proof.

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

public import FormalConjecturesForMathlib.Combinatorics.Additive.Convolution
public import Erdos66

/-!
# Erdős Problem 66

The statement, name and namespace of the last theorem are from
google-deepmind/formal-conjectures at a370ac7b70407eff0cef2472ba36997aeba5a45f.
The two upstream definition modules are unmodified.
-/

@[expose] public section

namespace Erdos66

open Filter AdditiveCombinatorics
open scoped Topology

/-- The upstream indicator convolution counts ordered pairs, including the diagonal. -/
theorem sumRep_eq_ncard (A : Set ℕ) (n : ℕ) :
    sumRep A n = {p : ℕ × ℕ | p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 + p.2 = n}.ncard := by
  rw [sumRep_def, ordered_eq_ncard]

/-- The prescribed-limit result in the upstream convention. -/
theorem prescribed_sumRep (c : ℝ) (hc : 0 < c) :
    ∃ A : Set ℕ, A.Infinite ∧ (∀ a ∈ A, 0 < a) ∧
      Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c) := by
  obtain ⟨A, hi, hp, ht⟩ := prescribed_ncard c hc
  refine ⟨A, hi, hp, ?_⟩
  simpa only [sumRep_eq_ncard] using ht

/-- The original nonzero-limit question, with the upstream statement verbatim. -/
theorem erdos_66 : ∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧
    Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c) := by
  obtain ⟨A, _, _, ht⟩ := prescribed_sumRep 1 one_pos
  exact ⟨A, 1, one_ne_zero, ht⟩

end Erdos66
