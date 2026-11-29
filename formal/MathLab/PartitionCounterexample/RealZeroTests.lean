module
public import Mathlib.Algebra.Polynomial.Splits
public import Mathlib.Algebra.Polynomial.Derivative
public import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Two necessary tests for real-rootedness. The vertical comparison allows
an exact certificate using only two evaluations of the original polynomial. -/
@[expose] public section
namespace RealZeroTests
open Polynomial
noncomputable section

/-- The square modulus can only increase on moving vertically away from the real axis. -/
theorem vertical (f : ℝ[X]) (hf : f.Splits) (x y : ℝ) :
    (f.eval x)^2 ≤ Complex.normSq ((f.map Complex.ofRealHom).eval ⟨x,y⟩) := by
  refine Submonoid.closure_induction (motive := fun p _ =>
    (p.eval x)^2 ≤ Complex.normSq ((p.map Complex.ofRealHom).eval ⟨x,y⟩)) ?_ ?_ ?_ hf
  · rintro _ (⟨c,rfl⟩ | ⟨c,rfl⟩)
    · simp [Complex.normSq_apply, pow_two]
    · simp [Complex.normSq_apply, pow_two, add_mul, mul_add]
      nlinarith [sq_nonneg y]
  · simp
  · intro p q _ _ hp hq
    simp only [eval_mul, Polynomial.map_mul, map_mul, mul_pow]
    exact mul_le_mul hp hq (sq_nonneg _) (Complex.normSq_nonneg _)

def laguerre (f : ℝ[X]) (x : ℝ) : ℝ :=
  (f.derivative.eval x)^2 - f.eval x * f.derivative.derivative.eval x

theorem laguerre_mul (f g : ℝ[X]) (x : ℝ) :
    laguerre (f*g) x = (f.eval x)^2 * laguerre g x + (g.eval x)^2 * laguerre f x := by
  simp only [laguerre, derivative_mul, derivative_add, eval_add, eval_mul]
  ring

theorem laguerre_nonneg (f : ℝ[X]) (hf : f.Splits) (x : ℝ) : 0 ≤ laguerre f x := by
  refine Submonoid.closure_induction (motive := fun p _ => 0 ≤ laguerre p x) ?_ ?_ ?_ hf
  · rintro _ (⟨c,rfl⟩ | ⟨c,rfl⟩) <;> simp [laguerre]
  · simp [laguerre]
  · intro f g _ _ h₁ h₂
    rw [laguerre_mul]
    exact add_nonneg (mul_nonneg (sq_nonneg _) h₂) (mul_nonneg (sq_nonneg _) h₁)

/-- The strict integer comparison used by the two large-block rows. -/
theorem not_splits_of_row_test (f : ℝ[X]) (x : ℝ)
    (bad : 5 * (f.derivative.eval x)^2 < f.eval x * f.derivative.derivative.eval x) :
    ¬ f.Splits := by
  intro hf
  have h := laguerre_nonneg f hf x
  unfold laguerre at h
  nlinarith [sq_nonneg (f.derivative.eval x)]

theorem not_splits_of_vertical_drop (f : ℝ[X]) (x y : ℝ)
    (bad : Complex.normSq ((f.map Complex.ofRealHom).eval ⟨x,y⟩) < (f.eval x)^2) :
    ¬ f.Splits := fun hf => not_lt_of_ge (vertical f hf x y) bad

#print axioms vertical
#print axioms laguerre_nonneg
#print axioms not_splits_of_row_test
#print axioms not_splits_of_vertical_drop
end
end RealZeroTests
