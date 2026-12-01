import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Finite scalar residual bounds for a triangular recurrence.
The index h represents an EGF block of size h+1. -/
namespace MathLab.PhaseNine.Scalar
open Finset

private theorem abs_sum_le' {n : ℕ} (a : ℕ → ℝ) :
    |∑ h ∈ range n, a h| ≤ ∑ h ∈ range n, |a h| := by
  induction n with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, sum_range_succ]
    exact (abs_add_le _ _).trans (add_le_add ih (le_refl _))

theorem residual_sound (N : ℕ) (v w b envelope : ℕ → ℝ) (res : ℝ)
    (initial : |v 0-w 0| ≤ envelope 0)
    (row : ∀ m < N, (m+1:ℝ)*v (m+1) = ∑ h ∈ range (m+1), b h*v (m-h))
    (defect : ∀ m < N, |(m+1:ℝ)*w (m+1) - ∑ h ∈ range (m+1), b h*w (m-h)| ≤ res)
    (gain : ∀ m < N, (∑ h ∈ range (m+1), |b h| * envelope (m-h)) + res ≤
      (m+1:ℝ)*envelope (m+1)) :
    ∀ i ≤ N, |v i-w i| ≤ envelope i := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    cases i with
    | zero => exact initial
    | succ m =>
      have hm : m < N := by omega
      have hpos : 0 < (m+1:ℝ) := by positivity
      let f := fun h => b h*(v (m-h)-w (m-h))
      have hsum : (∑ h ∈ range (m+1), f h) =
          (∑ h ∈ range (m+1), b h*v (m-h)) -(∑ h ∈ range (m+1), b h*w (m-h)) := by
        simp [f,mul_sub,Finset.sum_sub_distrib]
      have htri := abs_sub (∑ h ∈ range (m+1), f h)
          ((m+1:ℝ)*w (m+1) - ∑ h ∈ range (m+1), b h*w (m-h))
      have id : (∑ h ∈ range (m+1), f h) -
          ((m+1:ℝ)*w (m+1) - ∑ h ∈ range (m+1), b h*w (m-h)) =
          (m+1:ℝ)*(v (m+1)-w (m+1)) := by
        rw [hsum, ← row m hm]
        ring
      rw [id,abs_mul,abs_of_pos hpos] at htri
      have hle : |∑ h ∈ range (m+1), f h| ≤
          ∑ h ∈ range (m+1), |b h| * envelope (m-h) := by
        refine (abs_sum_le' f).trans (Finset.sum_le_sum ?_)
        intro h _
        rw [show f h = b h*(v (m-h)-w (m-h)) from rfl,abs_mul]
        exact mul_le_mul_of_nonneg_left (ih (m-h) (by omega) (by omega)) (abs_nonneg _)
      exact le_of_mul_le_mul_left (htri.trans ((add_le_add hle (defect m hm)).trans (gain m hm))) hpos

#print axioms residual_sound
end MathLab.PhaseNine.Scalar
