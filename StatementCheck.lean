module

import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Finset.NatAntidiagonal

open Filter Finset
open scoped Topology Classical

#check (∀ c : ℝ, 0 < c → ∃ A : Set ℕ, (∀ a ∈ A, 0 < a) ∧
  Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
    (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A)).card : ℝ) / Real.log n) atTop (𝓝 c))

#check (∀ c : ℝ, 0 < c → ∃ A : Set ℕ, (∀ a ∈ A, 0 < a) ∧
  Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
    (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 ≤ p.2)).card : ℝ) / Real.log n) atTop (𝓝 c))

#check (∃ A : Set ℕ, ∃ c : ℝ, 0 < c ∧ (∀ a ∈ A, 0 < a) ∧
  Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
    (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A)).card : ℝ) / Real.log n) atTop (𝓝 c))

#check (∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧
  Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
    (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A)).card : ℝ) / Real.log n) atTop (𝓝 c))
