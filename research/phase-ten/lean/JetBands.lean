import TerminalSound
import BlockConvolution

namespace MathLab.PhaseTen.Scalar
open Finset BlockConvolution

theorem cast_convolution (a b : ℕ → ℤ) (n : ℕ) :
    ((convolution a b n : ℤ):ℝ) = conv (fun i => (a i:ℝ)) (fun i => (b i:ℝ)) n := by
  simp only [convolution,conv,Int.cast_sum,Int.cast_mul]

theorem cast_two_convolutions (a b : ℕ → ℤ) (n : ℕ) :
    ((convolution a (convolution a b) n : ℤ):ℝ) =
      conv (fun i => (a i:ℝ)) (conv (fun i => (a i:ℝ)) (fun i => (b i:ℝ))) n := by
  rw [cast_convolution]
  exact congrArg (fun f => conv (fun i => (a i:ℝ)) f n) (funext (cast_convolution a b))

theorem abs_cast_int (z : ℤ) : |(z:ℝ)|=(z.natAbs:ℝ) := by
  cases z <;> simp [Int.negSucc_eq]

theorem up_from_error {a b e : ℝ} (h : |a-b|≤e) : a≤b+e := by
  linarith only [(le_abs_self _).trans h]

private theorem abs_from_error {a b e : ℝ} (h : |a-b|≤e) : |a|≤|b|+e := by
  calc
    |a| = |(a-b)+b| := by rw [sub_add_cancel]
    _ ≤ _ := (abs_add_le _ _).trans ((add_le_add h le_rfl).trans_eq (add_comm _ _))

/-- Cast the three integer centers into enclosures for the value, its first
marking convolution and its iterated marking convolution. All coefficients
and scales remain variables, so this proof is independent of tape size. -/
theorem jet_bounds (N : ℕ) (T M R P : ℤ) (ht : 0≤(T:ℝ))
    (a x : ℕ → ℝ) (k p : ℕ → ℤ) (v d h : ℤ)
    (hv : v=p N) (hd : d=convolution k p N) (hh : h=convolution k (convolution k p) N)
    (ha : ∀ i≤N, |a i|≤(M:ℝ)) (hk : ∀ i≤N, |(k i:ℝ)|≤(M:ℝ))
    (round : ∀ i≤N, |a i-(k i:ℝ)|≤1)
    (hx : ∀ i≤N, |x i-(p i:ℝ)|≤(R:ℝ)) (hp : ∀ i≤N, |(p i:ℝ)|≤(P:ℝ)) :
    (T:ℝ)^2*x N ≤ ((v*T*T+T*T*R:ℤ):ℝ) ∧
    |(T:ℝ)*conv a x N| ≤ ((Int.ofNat (T*d).natAbs + T*(N+1:ℕ)*(M*R+P):ℤ):ℝ) ∧
    conv a (conv a x) N ≤ ((h+((N+1:ℕ):ℤ)^2*(M^2*R+2*M*P):ℤ):ℝ) := by
  have xbound := up_from_error (hx N le_rfl)
  have dbound := conv_perturb ha round hx hp
  have hbound := conv_twice ha hk round hx hp
  rw [← cast_convolution, ← hd] at dbound
  rw [← cast_two_convolutions, ← hh] at hbound
  constructor
  · rw [hv]
    push_cast
    exact (mul_le_mul_of_nonneg_left xbound (sq_nonneg (T:ℝ))).trans_eq (by ring)
  constructor
  · have dn := mul_le_mul_of_nonneg_left (abs_from_error dbound) ht
    rw [abs_mul,abs_of_nonneg ht]
    have ab : ((Int.ofNat (T*d).natAbs:ℤ):ℝ)=|(T:ℝ)| * |(d:ℝ)| := by
      have natcast (z : ℕ) : ((Int.ofNat z:ℤ):ℝ)=(z:ℝ) := by simp
      rw [natcast, ← abs_cast_int, Int.cast_mul, abs_mul]
    rw [Int.cast_add,ab,abs_of_nonneg ht]
    push_cast
    exact dn.trans_eq (by ring)
  · push_cast
    exact up_from_error hbound

#print axioms jet_bounds
end MathLab.PhaseTen.Scalar
