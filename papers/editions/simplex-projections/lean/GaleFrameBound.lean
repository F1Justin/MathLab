module

public import GaleEquality
public import GaleMeasureProjection

@[expose] public section

/-!
# The projection theorem in orthonormal product coordinates
-/

namespace Gale
open MeasureTheory

variable {N d : ℕ} {p : Fin N → Fin d → ℝ} {a b : Fin N → ℝ}

theorem FiberFrame.volume_bound (hf : FiberFrame p a b) (hc : ∀ i, b i = 0 → a i = 0) :
    (d.factorial : ℝ) * volume.real (convexHull ℝ (Set.range p)) ≤ Real.sqrt (best N) ∧
    ((d.factorial : ℝ) * volume.real (convexHull ℝ (Set.range p)) = Real.sqrt (best N) ↔
      BalancedKernel a b) := by
  obtain ⟨h₁,h₂⟩ := hf.cut_characterization hc
  have hn : N = d+3 := by simpa using hf.card
  have hN : 0 < (N:ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hn' : (N:ℝ) = (d:ℝ)+3 := by exact_mod_cast hn
  have he : Real.sqrt (N:ℝ) * Real.sqrt ((best N:ℝ) / N) = Real.sqrt (best N) := by
    rw [← Real.sqrt_mul hN.le, mul_div_cancel₀ _ hN.ne']
  rw [hf.volume_eq hc, ← hn', ← he]
  have hp := Real.sqrt_pos.mpr hN
  exact ⟨mul_le_mul_of_nonneg_left h₁ hp.le,
    fun eq => h₂.mp (mul_left_cancel₀ hp.ne' eq),
    fun hk => congrArg (Real.sqrt (N:ℝ) * ·) (h₂.mpr hk)⟩

end Gale
