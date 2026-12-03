import OriginalDisproof
import EndpointPackets

namespace MathLab.PhaseTen.Scalar
open MathLab.PhaseTen.Packets

structure Bands where
  upperValue : ℤ
  derivativeAbs : ℤ
  upperCurvature : ℤ

def bands (p d h : ℤ) : Bands :=
  let t := scale
  let m := t * Int.ofNat (1 <<< 12)
  let r : ℤ := Int.ofNat (1 <<< 6900)
  let cap : ℤ := Int.ofNat (1 <<< 7050)
  ⟨p*t*t+t*t*r, (Int.ofNat (t*d).natAbs)+t*18421*(m*r+cap),
   h+(18421:ℤ)^2*(m^2*r+2*m*cap)⟩

private theorem interval_laguerre {v d h : ℝ} {V D H : ℤ}
    (vNeg : V < 0) (hNeg : H < 0)
    (sep : 1000000*D^2 < 38162*V*H)
    (vLe : v ≤ (V:ℝ)) (dLe : |d| ≤ (D:ℝ)) (hLe : h ≤ (H:ℝ)) :
    d^2 < v*h := by
  have vneg : (V:ℝ) < 0 := by exact_mod_cast vNeg
  have hneg : (H:ℝ) < 0 := by exact_mod_cast hNeg
  have pos : 0 < (V:ℝ)*H := mul_pos_of_neg_of_neg vneg hneg
  have sep' : (1000000:ℝ)*(D:ℝ)^2 < 38162*(V:ℝ)*H := by exact_mod_cast sep
  have dd := mul_self_le_mul_self (abs_nonneg d) dLe
  have d2 : d^2 ≤ (D:ℝ)^2 := by simpa [← sq, sq_abs] using dd
  have product : (V:ℝ)*H ≤ v*h :=
    (mul_le_mul_of_nonpos_right vLe hneg.le).trans
      (mul_le_mul_of_nonpos_left hLe (vLe.trans vneg.le))
  calc
    d^2 ≤ (D:ℝ)^2 := d2
    _ < (V:ℝ)*H := by nlinarith only [sep',pos]
    _ ≤ _ := product

/-- The final integer Boolean controls every real triple in the three
enclosures, including their endpoints. -/
theorem terminal_sound (p d h : ℤ) (ok : terminal p d h = true)
    {v e z : ℝ} (hv : v ≤ ((bands p d h).upperValue:ℝ))
    (he : |e| ≤ ((bands p d h).derivativeAbs:ℝ))
    (hz : z ≤ ((bands p d h).upperCurvature:ℝ)) : e^2 < v*z := by
  let b := bands p d h
  change (decide (b.upperValue < 0) && decide (b.upperCurvature < 0) &&
    decide (1000000*b.derivativeAbs^2 < 38162*b.upperValue*b.upperCurvature)) = true at ok
  simp only [Bool.and_eq_true, decide_eq_true_eq] at ok
  apply interval_laguerre (V:=b.upperValue) (D:=b.derivativeAbs) (H:=b.upperCurvature)
    _ _ _ hv he hz <;> omega

#print axioms terminal_sound
end MathLab.PhaseTen.Scalar
