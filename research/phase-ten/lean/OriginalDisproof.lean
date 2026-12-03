import OriginalJet
import ScalarAssembly
import MathLab.PartitionCounterexample.RealZeroTests

namespace MathLab.PhaseTen.Scalar
open Finset Polynomial MathLab.PhaseNine.Partitions PartitionCounterexample

noncomputable def jet (L n d : ℕ) (t a : ℝ) :=
  a^n / n.factorial * jetValue L n 9 d t

noncomputable def markSeries (a : ℝ) (s : ℕ) : ℝ :=
  if 9 ≤ s then a^s / s.factorial else 0

private theorem splitWeight (n h : ℕ) (hh : h ≤ n) (a : ℝ) :
    (a^n / n.factorial) * n.choose h =
      (a^h / h.factorial) * (a^(n-h) / (n-h).factorial) := by
  have hfac : (n.choose h : ℝ)*h.factorial*(n-h).factorial = n.factorial := by
    exact_mod_cast Nat.choose_mul_factorial_mul_factorial hh
  have hpow : a^h * a^(n-h) = a^n := by rw [← pow_add, Nat.add_sub_of_le hh]
  have h0 : (n.factorial : ℝ) ≠ 0 := by positivity
  have h1 : (h.factorial : ℝ) ≠ 0 := by positivity
  have h2 : ((n-h).factorial : ℝ) ≠ 0 := by positivity
  field_simp
  calc
    _ = a^n * ((n.choose h : ℝ)*h.factorial*(n-h).factorial) := by ring
    _ = (n.factorial : ℝ) * (a^h*a^(n-h)) := by rw [hfac,hpow,mul_comm]
    _ = _ := by ring

/-- These are derivatives of the labelled partition polynomial at its actual mark. -/
theorem jet_step (L n d : ℕ) (t a : ℝ) :
    jet L n (d+1) t a = conv (markSeries a) (fun i => jet L i d t a) n := by
  unfold conv jet
  rw [pointed_value L n 9 d (by decide), mul_sum]
  apply sum_congr rfl
  intro h hh
  by_cases large : 9 ≤ h
  · simp only [if_pos large, markSeries, ← mul_assoc]
    rw [splitWeight n h (Nat.lt_succ_iff.mp (mem_range.mp hh))]
  · simp [markSeries,large]

theorem actual_jet (N n d : ℕ) (hn : n/9 ≤ N) (t a : ℝ) :
    jet N n d t a = a^n / n.factorial *
       (((Polynomial.derivative^[d]) (polynomial (coefficients n))).eval t) := by
  unfold jet
  rw [original_jet_value n N d hn]

private theorem scaleConv (a x : ℕ → ℝ) (s t : ℝ) (n : ℕ) :
    conv (fun i => s*a i) (fun i => t*x i) n = (s*t)*conv a x n := by
  unfold conv
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  ring

/-- Passing a single common positive scale through the two marking
convolutions gives precisely the three derivatives in the Laguerre test. -/
theorem actual_three (N n : ℕ) (hn : n/9 ≤ N) (t a Q T : ℝ) :
    let f := fun i => jet N i 0 t a
    let l := markSeries a
    let u := fun i => T*l i
    let x := fun i => Q*f i
    let P := polynomial (coefficients n)
    let S := Q*T^2*(a^n/n.factorial)
    (T^2*x n = S*P.eval t) ∧ (T*conv u x n = S*P.derivative.eval t) ∧
      (conv u (conv u x) n = S*P.derivative.derivative.eval t) := by
  dsimp only
  have first (i : ℕ) : conv (markSeries a) (fun j => jet N j 0 t a) i = jet N i 1 t a :=
    (jet_step N i 0 t a).symm
  have second : conv (markSeries a) (fun j => jet N j 1 t a) n = jet N n 2 t a :=
    (jet_step N n 1 t a).symm
  constructor
  · rw [actual_jet N n 0 hn]
    simp only [Function.iterate_zero_apply]
    ring
  constructor
  · rw [scaleConv,first,actual_jet N n 1 hn]
    simp only [Function.iterate_one]
    ring
  · have inside (i : ℕ) : conv (fun j => T*markSeries a j) (fun j => Q*jet N j 0 t a) i =
        (T*Q)*jet N i 1 t a := by rw [scaleConv,first]
    rw [show conv (fun j => T*markSeries a j) (fun j => Q*jet N j 0 t a) =
        (fun i => (T*Q)*jet N i 1 t a) from funext inside, scaleConv,second,
        actual_jet N n 2 hn]
    change _ * (_ * ((polynomial (coefficients n)).derivative.derivative.eval t)) = _
    ring

theorem scaled_witness {P : ℝ[X]} {t S v d h : ℝ}
    (hv : v = S*P.eval t) (hd : d = S*P.derivative.eval t)
    (hh : h = S*P.derivative.derivative.eval t) (bad : d^2 < v*h) : ¬P.Splits := by
  intro hs
  have necessary := RealZeroTests.laguerre_nonneg P hs t
  unfold RealZeroTests.laguerre at necessary
  rw [hv,hd,hh,mul_pow] at bad
  have hscale := mul_le_mul_of_nonneg_left (sub_nonneg.mp necessary) (sq_nonneg S)
  nlinarith only [bad,hscale]

#print axioms jet_step
#print axioms actual_three
#print axioms scaled_witness
end MathLab.PhaseTen.Scalar
