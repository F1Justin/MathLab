module

import FormalConjectures.ErdosProblems.«66»

open Filter Finset
open scoped Topology Classical

example : (∀ c : ℝ, 0 < c → ∃ A : Set ℕ, (∀ a ∈ A, 0 < a) ∧
  Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
    (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A)).card : ℝ) / Real.log n) atTop (𝓝 c)) := Erdos66.prescribed_ordered

example : (∀ c : ℝ, 0 < c → ∃ A : Set ℕ, (∀ a ∈ A, 0 < a) ∧
  Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
    (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 ≤ p.2)).card : ℝ) / Real.log n) atTop (𝓝 c)) := Erdos66.prescribed_unordered

example : (∃ A : Set ℕ, ∃ c : ℝ, 0 < c ∧ (∀ a ∈ A, 0 < a) ∧
  Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
    (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A)).card : ℝ) / Real.log n) atTop (𝓝 c)) := Erdos66.erdos_66_positive

example : (∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧
  Tendsto (fun n : ℕ ↦ (((antidiagonal n).filter
    (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A)).card : ℝ) / Real.log n) atTop (𝓝 c)) := Erdos66.erdos_66_expanded

example : ∀ c : ℝ, 0 < c → ∃ A : Set ℕ, Set.Infinite A ∧ (∀ a ∈ A, 0 < a) ∧
    Filter.Tendsto (fun n : ℕ ↦
      (Set.ncard {p : ℕ × ℕ | p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 + p.2 = n} : ℝ) / Real.log n)
      Filter.atTop (nhds c) := Erdos66.prescribed_ncard

example : ∀ c : ℝ, 0 < c → ∃ A : Set ℕ, (∀ a ∈ A, 0 < a) ∧
    Filter.Tendsto (fun n : ℕ ↦
      (Finset.card ((Finset.antidiagonal n).filter
        (fun p ↦ p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 < p.2)) : ℝ) / Real.log n)
      Filter.atTop (nhds c) := Erdos66.prescribed_strict

example : ∀ A : Set ℕ, ∀ n : ℕ, AdditiveCombinatorics.sumRep A n =
    Set.ncard {p : ℕ × ℕ | p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 + p.2 = n} := Erdos66.sumRep_eq_ncard

example : ∀ c : ℝ, 0 < c → ∃ A : Set ℕ, Set.Infinite A ∧ (∀ a ∈ A, 0 < a) ∧
    Filter.Tendsto (fun n : ℕ ↦
      (AdditiveCombinatorics.sumRep A n : ℝ) / Real.log n)
      Filter.atTop (nhds c) := Erdos66.prescribed_sumRep

example : ∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧
    Filter.Tendsto (fun n : ℕ ↦ (AdditiveCombinatorics.sumRep A n : ℝ) / Real.log n)
      Filter.atTop (nhds c) := Erdos66.erdos_66

#check Erdos66.sumRep_eq_ncard
#check Erdos66.prescribed_sumRep
#check Erdos66.erdos_66
#check Erdos66.prescribed_ordered
#check Erdos66.prescribed_ncard
#check Erdos66.prescribed_unordered
#check Erdos66.prescribed_strict
#check Erdos66.erdos_66_positive
#check Erdos66.erdos_66_expanded

#print axioms Erdos66.erdos_66
#print axioms Erdos66.prescribed_sumRep
#print axioms Erdos66.sumRep_eq_ncard
#print axioms AdditiveCombinatorics.sumRep_def
#print axioms Erdos66.prescribed_ordered
#print axioms Erdos66.prescribed_ncard
#print axioms Erdos66.prescribed_unordered
#print axioms Erdos66.prescribed_strict
#print axioms Erdos66.erdos_66_positive
#print axioms Erdos66.erdos_66_expanded
#print axioms Erdos66.symmetric_coloring
#print axioms Erdos66.Remote.projection_estimate
#print axioms Erdos66.Digit.wordInput
#print axioms Erdos66.finite_digit
#print axioms Erdos66.grids
#print axioms Erdos66.Experiment.near
#print axioms Erdos66.Experiment.far
#print axioms Erdos66.Experiment.limit
