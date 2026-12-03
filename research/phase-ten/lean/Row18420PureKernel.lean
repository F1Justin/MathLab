import ActualRowEnclosure
import ActualEndpoints
import ActualJetCaps

namespace MathLab.PhaseTen.Counterexample
open Polynomial PartitionCounterexample MathLab.PhaseTen
open Actual Packets Scalar Square

private theorem actual_bands :
    ((scale:ℝ)*conv Input.exactU trueX 18420)^2 <
    ((scale:ℝ)^2*trueX 18420)*conv Input.exactU (conv Input.exactU trueX) 18420 := by
  have ht : 0≤(scale:ℝ) := by rw [scale_real]; exact Nat.cast_nonneg _
  have b := jet_bounds 18420 scale capM capR capP ht Input.exactU trueX u p
    finalP finalD finalH value_exact first_exact second_exact
    (fun i _ => cap_exact i) (fun i _ => cap_u i) (fun i _ => (rounded i).2)
    (fun i hi => (true_row_enclosed i hi).trans (cap_radius i)) (fun i _ => cap_center i)
  exact terminal_sound finalP finalD finalH terminal18420 b.1 b.2.1 b.2.2

private theorem cancel_scale {v d h S a b c : ℝ}
    (hv : v=S*a) (hd : d=S*b) (hh : h=S*c) (bad : d^2<v*h) : b^2<a*c := by
  by_contra! oppose
  have compare := mul_le_mul_of_nonneg_left oppose (sq_nonneg S)
  rw [hv,hd,hh,mul_pow] at bad
  nlinarith only [bad,compare]

/-- The original unordered partition polynomial violates the Laguerre
inequality at the exact rational mark -60293/125000. -/
theorem row18420_laguerre :
    let f := polynomial (coefficients 18420)
    f.derivative.eval rowMark ^ 2 < f.eval rowMark * f.derivative.derivative.eval rowMark := by
  have j := actual_three 18420 18420 (by decide) rowMark 9 (Qnat:ℝ) (scale:ℝ)
  dsimp only at j
  have ueq := funext exact_mark
  have xeq := funext trueX_jet
  have bad := actual_bands
  rw [ueq,xeq] at bad
  exact cancel_scale j.1 j.2.1 j.2.2 bad

/-- Row 18420 at marking threshold nine does not split over the reals. -/
theorem row18420_not_splits : ¬ (polynomial (coefficients 18420)).Splits := by
  intro splits
  have valid := RealZeroTests.laguerre_nonneg _ splits rowMark
  exact (not_lt_of_ge (sub_nonneg.mp valid)) row18420_laguerre

#print axioms row18420_laguerre
#print axioms row18420_not_splits
end MathLab.PhaseTen.Counterexample
