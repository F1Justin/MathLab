module

public import Lubell

@[expose] public section

/-! Restate the target with Mathlib's inclusion-maximal antichains. -/

open Filter
open scoped Topology

namespace CheckHPW

noncomputable def L (n : ℕ) : ℝ :=
  sInf {x : ℝ | ∃ A : Finset (Finset (Fin n)),
    IsMaxAntichain (· ≤ ·) (↑A : Set (Finset (Fin n))) ∧
      (∑ s ∈ A, (Nat.choose n s.card : ℝ)⁻¹) = x}

theorem agree (n : ℕ) : L n = Lubell.minWeight n := by
  unfold L Lubell.minWeight
  simp_rw [Lubell.isMaxAC_iff, Lubell.lubell]

theorem q1 :
    ∃ (A : ∀ n : ℕ, Finset (Finset (Fin n))) (e : ℕ → ℝ),
      (∀ n : ℕ, IsMaxAntichain (· ≤ ·) (↑(A n) : Set (Finset (Fin n))) ∧
        (∑ s ∈ A n, (Nat.choose n s.card : ℝ)⁻¹) =
          (2 : ℝ) ^ (-(n : ℝ) / 2 + e n)) ∧
      e =o[atTop] (fun n : ℕ => (n : ℝ)) := by
  obtain ⟨A, e, h, _, he⟩ := Lubell.hpw_one
  exact ⟨A, e, fun n => ⟨(h n).1, (h n).2.1.trans (h n).2.2⟩, he⟩

theorem q2 :
    Tendsto (fun n : ℕ => L n ^ ((1 : ℝ) / n)) atTop (𝓝 (1 / Real.sqrt 2)) := by
  simp_rw [agree]
  exact Lubell.hpw_two

end CheckHPW

#print axioms Lubell.isMaxAC_iff
#print axioms Lubell.minimum_attained
#print axioms Lubell.lower_middle
#print axioms Lubell.boundary
#print axioms Lubell.refined_boundary
#print axioms Lubell.positive_bound
#print axioms Lubell.negative_bound
#print axioms Lubell.upper
#print axioms Lubell.finite_bounds
#print axioms Lubell.hpw_one
#print axioms Lubell.hpw_two
#print axioms CheckHPW.q1
#print axioms CheckHPW.q2
