import ScalarResidual

namespace MathLab.PhaseTen.Scalar
open Finset

noncomputable def conv (a x : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ h ∈ range (n+1), a h * x (n-h)

private theorem sumAbs (m : ℕ) (f : ℕ → ℝ) :
    |∑ h ∈ range m, f h| ≤ ∑ h ∈ range m, |f h| := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, sum_range_succ]
    exact (abs_add_le _ _).trans (add_le_add ih le_rfl)

private theorem sumCap (m : ℕ) (f : ℕ → ℝ) (C : ℝ)
    (hc : ∀ h < m, |f h| ≤ C) : |∑ h ∈ range m, f h| ≤ m*C := by
  refine (sumAbs m f).trans ?_
  calc
    ∑ h ∈ range m, |f h| ≤ ∑ _h ∈ range m, C :=
      sum_le_sum fun h hh => hc h (mem_range.mp hh)
    _ = _ := by simp

theorem conv_norm {N : ℕ} {a x : ℕ → ℝ} {M P : ℝ}
    (ha : ∀ i ≤ N, |a i| ≤ M) (hx : ∀ i ≤ N, |x i| ≤ P) :
    |conv a x N| ≤ (N+1:ℝ)*(M*P) := by
  unfold conv
  have bound := sumCap (N+1) (fun h => a h*x (N-h)) (M*P) (by
    intro h hh
    rw [abs_mul]
    exact mul_le_mul (ha h (by omega)) (hx (N-h) (by omega))
      (abs_nonneg _) ((abs_nonneg _).trans (ha h (by omega))))
  simpa only [Nat.cast_add, Nat.cast_one] using bound

theorem conv_perturb {N : ℕ} {a k x p : ℕ → ℝ} {M R P : ℝ}
    (ha : ∀ i ≤ N, |a i| ≤ M) (hk : ∀ i ≤ N, |a i-k i| ≤ 1)
    (hx : ∀ i ≤ N, |x i-p i| ≤ R) (hp : ∀ i ≤ N, |p i| ≤ P) :
    |conv a x N-conv k p N| ≤ (N+1:ℝ)*(M*R+P) := by
  unfold conv
  rw [← sum_sub_distrib]
  have bound := sumCap (N+1) (fun h => a h*x (N-h)-k h*p (N-h)) (M*R+P) (by
    intro h hh
    have h₀ : h ≤ N := by omega
    have h₁ : N-h ≤ N := by omega
    rw [show a h*x (N-h)-k h*p (N-h) =
      a h*(x (N-h)-p (N-h)) + (a h-k h)*p (N-h) by ring]
    apply (abs_add_le _ _).trans
    rw [abs_mul, abs_mul]
    calc
      _ ≤ M*R+1*P := add_le_add
        (mul_le_mul (ha h h₀) (hx _ h₁) (abs_nonneg _) ((abs_nonneg _).trans (ha h h₀)))
        (mul_le_mul (hk h h₀) (hp _ h₁) (abs_nonneg _) zero_le_one)
      _ = _ := by ring)
  simpa only [Nat.cast_add, Nat.cast_one] using bound

/-- One bound for the actual second derivative and its finite integer convolution. -/
theorem conv_twice {N : ℕ} {a k x p : ℕ → ℝ} {M R P : ℝ}
    (ha : ∀ i ≤ N, |a i| ≤ M) (hk' : ∀ i ≤ N, |k i| ≤ M)
    (hk : ∀ i ≤ N, |a i-k i| ≤ 1)
    (hx : ∀ i ≤ N, |x i-p i| ≤ R) (hp : ∀ i ≤ N, |p i| ≤ P) :
    |conv a (conv a x) N - conv k (conv k p) N| ≤
      (N+1:ℝ)^2*(M^2*R+2*M*P) := by
  have hM := (abs_nonneg _).trans (ha 0 (Nat.zero_le _))
  have hP := (abs_nonneg _).trans (hp 0 (Nat.zero_le _))
  have hR := (abs_nonneg _).trans (hx 0 (Nat.zero_le _))
  have small (i : ℕ) (hi : i≤N) : (i+1:ℝ) ≤ (N+1:ℝ) := by exact_mod_cast Nat.succ_le_succ hi
  have h₁ (i : ℕ) (hi : i≤N) : |conv a x i-conv k p i| ≤ (N+1:ℝ)*(M*R+P) :=
    (conv_perturb (fun h hh => ha h (hh.trans hi)) (fun h hh => hk h (hh.trans hi))
      (fun h hh => hx h (hh.trans hi)) (fun h hh => hp h (hh.trans hi))).trans
      (mul_le_mul_of_nonneg_right (small i hi) (by positivity))
  have h₂ (i : ℕ) (hi : i≤N) : |conv k p i| ≤ (N+1:ℝ)*(M*P) :=
    (conv_norm (fun h hh => hk' h (hh.trans hi)) (fun h hh => hp h (hh.trans hi))).trans
      (mul_le_mul_of_nonneg_right (small i hi) (by positivity))
  exact (conv_perturb ha hk h₁ h₂).trans_eq (by ring)

/-- Accept coefficientwise integer enclosures by induction. The kernel
b in this statement already includes the input denominator T. -/
theorem residual_enclosure (N : ℕ) (b k x p r : ℕ → ℝ) (T D R P : ℝ)
    (ht : 0 < T) (start : |x 0-p 0| ≤ r 0)
    (row : ∀ m < N, T*(m+1:ℝ)*x (m+1) = ∑ h ∈ range (m+1), b h*x (m-h))
    (kernelError : ∀ h < N, |b h-k h| ≤ 1)
    (pCap : ∀ i ≤ N, |p i| ≤ P) (rCap : ∀ i ≤ N, r i ≤ R)
    (budget : (N:ℝ)*(R+P) ≤ D)
    (defect : ∀ m < N, |T*(m+1:ℝ)*p (m+1) - ∑ h ∈ range (m+1), k h*p (m-h)| ≤ D)
    (slack : ∀ m < N, (∑ h ∈ range (m+1), |k h| * r (m-h)) + 2*D ≤ T*(m+1:ℝ)*r (m+1)) :
    ∀ i ≤ N, |x i-p i| ≤ r i := by
  have hP : 0 ≤ P := (abs_nonneg _).trans (pCap 0 (Nat.zero_le _))
  have hR : 0 ≤ R := (abs_nonneg _).trans (start.trans (rCap 0 (Nat.zero_le _)))
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    cases i with
    | zero => exact start
    | succ m =>
      have hm : m<N := by omega
      have hsum : |∑ h ∈ range (m+1), (b h*x (m-h) - k h*p (m-h))| ≤
          (∑ h ∈ range (m+1), |k h| * r (m-h)) + D := by
        refine (sumAbs _ _).trans ?_
        calc
          _ ≤ ∑ h ∈ range (m+1), (|k h| * r (m-h) + (R+P)) := by
            apply sum_le_sum
            intro h hh
            have idx : m-h ≤ N := by omega
            have prior := ih (m-h) (by omega) idx
            have hX : |x (m-h)| ≤ R+P := by
              calc
                _ = |(x (m-h)-p (m-h))+p (m-h)| := by ring_nf
                _ ≤ _ := (abs_add_le _ _).trans (add_le_add (prior.trans (rCap _ idx)) (pCap _ idx))
            rw [show b h*x (m-h) - k h*p (m-h) =
                k h*(x (m-h)-p (m-h))+(b h-k h)*x (m-h) by ring]
            apply (abs_add_le _ _).trans
            rw [abs_mul,abs_mul]
            apply add_le_add (mul_le_mul_of_nonneg_left prior (abs_nonneg _))
            calc
              _ ≤ 1*(R+P) := mul_le_mul (kernelError h (by have := mem_range.mp hh; omega)) hX (abs_nonneg _) zero_le_one
              _ = _ := one_mul _
          _ ≤ _ := by
            rw [sum_add_distrib]
            simp only [sum_const, card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]
            exact add_le_add le_rfl ((mul_le_mul_of_nonneg_right
              (show (m+1:ℝ) ≤ N by exact_mod_cast hi) (add_nonneg hR hP)).trans budget)
      rw [sum_sub_distrib, ← row m hm] at hsum
      have tri := abs_sub (T*(m+1:ℝ)*x (m+1) - ∑ h ∈ range (m+1), k h*p (m-h))
          (T*(m+1:ℝ)*p (m+1) - ∑ h ∈ range (m+1), k h*p (m-h))
      rw [show (T*(m+1:ℝ)*x (m+1) - ∑ h ∈ range (m+1), k h*p (m-h)) -
          (T*(m+1:ℝ)*p (m+1) - ∑ h ∈ range (m+1), k h*p (m-h)) =
          (T*(m+1:ℝ))*(x (m+1)-p (m+1)) by ring, abs_mul,
          abs_of_pos (show 0 < T*(m+1:ℝ) by positivity)] at tri
      exact le_of_mul_le_mul_left
        ((tri.trans (add_le_add hsum (defect m hm))).trans (by linarith only [slack m hm]))
        (by positivity : 0 < T*(m+1:ℝ))

#print axioms conv_perturb
#print axioms conv_twice
#print axioms residual_enclosure
end MathLab.PhaseTen.Scalar
