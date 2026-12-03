import OriginalDisproof
import MultiplierMeaning
import ConvolutionPackets

namespace MathLab.PhaseTen.Actual
open Finset MathLab.PhaseNine.Partitions Packets

noncomputable def rowMark : ℝ := (-60293:ℝ)/125000
def Qnat : ℕ := 1 <<< 3750
noncomputable def trueX (n : ℕ) : ℝ :=
  (Qnat:ℝ)*scaledValue 18420 n 9 rowMark 9

theorem trueX_jet (n : ℕ) :
    trueX n = (Qnat:ℝ)*Scalar.jet 18420 n 0 rowMark 9 := rfl

private theorem weight_ratio (s : ℕ) :
    ((if s<9 then (125000:ℤ) else -60293 : ℤ):ℝ)/125000 =
      (if 9≤s then rowMark else 1) := by
  by_cases h : s<9
  · rw [if_pos h, if_neg (by omega)]
    norm_num
  · rw [if_neg h, if_pos (by omega)]
    norm_num [rowMark]

theorem nat_int_real (n : ℕ) : ((Int.ofNat n : ℤ):ℝ)=(n:ℝ) := by simp

private theorem kernel_fraction (N h : ℕ) (w : ℤ) :
    ((Int.ofNat (h+1)*w*Int.ofNat (N*9^(h+1)) : ℤ):ℝ) /
      ((125000*(h+1).factorial : ℕ):ℝ) =
    (N:ℝ)*((9:ℝ)^(h+1)/h.factorial*((w:ℝ)/125000)) := by
  simp only [Int.cast_mul, nat_int_real]
  rw [Nat.factorial_succ]
  push_cast
  have h₁ : (h.factorial:ℝ)≠0 := by positivity
  have h₂ : (h:ℝ)+1≠0 := by positivity
  field_simp
  <;> ring

theorem scale_real : (scale:ℝ) = (Input.T:ℝ) := nat_int_real Input.T

theorem kernel_formula (h : ℕ) :
    Input.exactK (h+1) = (scale:ℝ)*
      ((9:ℝ)^(h+1)/h.factorial*(if 9≤h+1 then rowMark else 1)) := by
  rw [Input.exactK, Input.knum, Input.factorial_true, kernel_fraction,
    weight_ratio, scale_real]

#print axioms kernel_formula

private theorem scale_row (m : ℕ) (g x : ℕ → ℝ) (s q : ℝ)
    (row : (m+1:ℝ)*x (m+1) = ∑ h ∈ range (m+1), g h*x (m-h)) :
    s*(m+1:ℝ)*(q*x (m+1)) =
      ∑ h ∈ range (m+1), (s*g h)*(q*x (m-h)) := by
  calc
    _ = (s*q)*((m+1:ℝ)*x (m+1)) := by ring
    _ = ∑ h ∈ range (m+1), (s*q)*(g h*x (m-h)) := by rw [row, mul_sum]
    _ = _ := sum_congr rfl (fun _ _ => by ring)

private theorem scale_marked (L m j : ℕ) (hm : m<L) (hj : 0<j) (t a s q : ℝ) :
    s*(m+1:ℝ)*(q*scaledValue L (m+1) j t a) =
      ∑ h ∈ range (m+1),
        (s*(a^(h+1)/h.factorial*(if j≤h+1 then t else 1))) *
          (q*scaledValue L (m-h) j t a) :=
  scale_row m (fun h => a^(h+1)/h.factorial*(if j≤h+1 then t else 1))
    (fun n => scaledValue L n j t a) s q (scaled_marked_recurrence L m j hm hj t a)

theorem trueX_step (m : ℕ) (hm : m<18420) :
    (scale:ℝ)*(m+1:ℝ)*trueX (m+1) =
      ∑ h ∈ range (m+1), Input.exactK (h+1)*trueX (m-h) := by
  unfold trueX
  simp_rw [kernel_formula]
  exact scale_marked 18420 m 9 hm (by decide) rowMark 9 (scale:ℝ) (Qnat:ℝ)

private theorem scaled_zero (L : ℕ) (t a : ℝ) :
    scaledValue L 0 9 t a=1 := by
  have vanish (k : ℕ) : coefficient 0 9 (k+1)=0 := coefficient_vanish _ _ _ (by omega)
  rw [scaledValue, markedValue, sum_range_succ']
  simp [vanish, coefficient_initial]

theorem trueX_zero : trueX 0=(Qnat:ℝ) := by
  rw [trueX, scaled_zero, mul_one]

#print axioms trueX_step
#print axioms trueX_zero

end MathLab.PhaseTen.Actual
