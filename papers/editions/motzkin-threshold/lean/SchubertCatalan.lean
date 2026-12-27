module

public import SchubertNodes
public import Mathlib.Data.Nat.Factorial.Basic
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
The free Motzkin coefficients and their normalized Jacobi recurrence.
The factorial formula is binom(n,2b) times the b-th Catalan number.
-/

open Finset
noncomputable section
namespace Schubert

def catCount (n b : ℕ) : ℝ :=
  if 2 * b ≤ n then (n.factorial : ℝ) /
    (b.factorial * (b + 1).factorial * ((n - 2 * b).factorial : ℝ)) else 0

abbrev A := free catCount

theorem cat_zero (n : ℕ) : catCount n 0 = 1 := by
  have h : (n.factorial : ℝ) ≠ 0 := by exact_mod_cast (Nat.factorial_pos n).ne'
  simp [catCount, h]

theorem cat_high {n b : ℕ} (h : n < 2 * b) : catCount n b = 0 :=
  ite_eq_right h.not_ge

theorem cat_step (n b : ℕ) :
    ((n : ℝ) + 1 - 2 * b) * catCount (n + 1) b = (n + 1 : ℝ) * catCount n b := by
  by_cases h : 2 * b ≤ n
  · have hh : 2 * b ≤ n + 1 := by omega
    have he : n + 1 - 2 * b = n - 2 * b + 1 := by omega
    have hd : ((n - 2 * b : ℕ) : ℝ) = n - 2 * (b : ℝ) := by
      rw [Nat.cast_sub h, Nat.cast_mul, Nat.cast_ofNat]
    have hp : 0 < (n : ℝ) - 2 * b + 1 := by rw [← hd]; positivity
    rw [catCount, ite_eq_left hh, catCount, ite_eq_left h, he,
      Nat.factorial_succ n, Nat.factorial_succ (n - 2 * b)]
    push_cast
    rw [hd]
    field_simp
    ring
  · rw [cat_high (by omega : n < 2 * b), mul_zero]
    by_cases he : n + 1 = 2 * b
    · have hc : (n : ℝ) + 1 = 2 * b := by exact_mod_cast he
      rw [hc, sub_self, zero_mul]
    · rw [cat_high (by omega : n + 1 < 2 * b), mul_zero]

theorem cat_shift (n b : ℕ) :
    (b : ℝ) * (b + 1) * catCount (n + 2) b =
      ((n : ℝ) + 1) * (n + 2) * (if b = 0 then 0 else catCount n (b - 1)) := by
  cases b with
  | zero => simp
  | succ b =>
    simp only [Nat.succ_ne_zero, ite_false, Nat.add_sub_cancel, Nat.cast_succ]
    by_cases h : 2 * b ≤ n
    · have hh : 2 * (b + 1) ≤ n + 2 := by omega
      rw [catCount, ite_eq_left hh, catCount, ite_eq_left h,
        show n + 2 - 2 * (b + 1) = n - 2 * b by omega,
        Nat.factorial_succ (n + 1), Nat.factorial_succ n, Nat.factorial_succ (b + 1),
        Nat.factorial_succ b]
      push_cast
      field_simp
      ring
    · rw [cat_high (by omega : n + 2 < 2 * (b + 1)), cat_high (by omega : n < 2 * b)]
      ring

theorem cat_recurrence (n b : ℕ) :
    ((n : ℝ) + 4) * catCount (n + 2) b =
      (2 * (n : ℝ) + 5) * catCount (n + 1) b - (n + 1) * catCount n b +
        4 * (n + 1) * (if b = 0 then 0 else catCount n (b - 1)) := by
  have h := cat_step (n + 1) b
  rw [Nat.cast_add, Nat.cast_one] at h
  apply mul_left_cancel₀ (show (n : ℝ) + 2 ≠ 0 by positivity)
  linear_combination ((n : ℝ) + 2 * b + 4) * h - ((n : ℝ) + 2) * cat_step n b +
    4 * cat_shift n b

def term (n b : ℕ) (y : ℝ) : ℝ :=
  catCount n b * (y ^ (n - 2 * b) * ((y ^ 2 - 1) / 4) ^ b)

theorem term_sum (n M : ℕ) (y : ℝ) (hm : n / 2 < M) :
    (∑ b ∈ range M, term n b y) = free catCount n y := by
  symm
  apply sum_subset (range_mono (show n / 2 + 1 ≤ M by omega))
  intro i _ hi
  rw [mem_range] at hi
  change term n i y = 0
  rw [term, cat_high (by omega : n < 2 * i), zero_mul]

theorem lift_term (n b : ℕ) (y : ℝ) :
    catCount n b * (y ^ (n + 1 - 2 * b) * ((y ^ 2 - 1) / 4) ^ b) =
      y * term n b y := by
  unfold term
  by_cases h : 2 * b ≤ n
  · rw [show n + 1 - 2 * b = n - 2 * b + 1 by omega, pow_succ]
    ring
  · rw [cat_high (by omega : n < 2 * b)]
    ring

theorem lift_two (n b : ℕ) (y : ℝ) :
    catCount n b * (y ^ (n + 2 - 2 * b) * ((y ^ 2 - 1) / 4) ^ b) =
      y ^ 2 * term n b y := by
  unfold term
  by_cases h : 2 * b ≤ n
  · rw [show n + 2 - 2 * b = n - 2 * b + 2 by omega, pow_add]
    ring
  · rw [cat_high (by omega : n < 2 * b)]
    ring

theorem lift_shift (n b : ℕ) (y : ℝ) :
    (if b = 0 then 0 else catCount n (b - 1)) *
      (y ^ (n + 2 - 2 * b) * ((y ^ 2 - 1) / 4) ^ b) =
      (y ^ 2 - 1) / 4 * (if b = 0 then 0 else term n (b - 1) y) := by
  cases b with
  | zero => simp
  | succ b =>
    simp only [Nat.succ_ne_zero, ite_false, Nat.add_sub_cancel, term,
      show n + 2 - 2 * (b + 1) = n - 2 * b by omega, pow_succ]
    ring

theorem term_step (n b : ℕ) (y : ℝ) :
    ((n : ℝ) + 4) * term (n + 2) b y =
      (2 * (n : ℝ) + 5) * y * term (n + 1) b y - (n + 1) * y ^ 2 * term n b y +
        (n + 1) * (y ^ 2 - 1) * (if b = 0 then 0 else term n (b - 1) y) := by
  have h := congrArg (fun z => z * (y ^ (n + 2 - 2 * b) * ((y ^ 2 - 1) / 4) ^ b))
    (cat_recurrence n b)
  rw [term]
  linear_combination h + (2 * (n : ℝ) + 5) * lift_term (n + 1) b y -
    ((n : ℝ) + 1) * lift_two n b y + 4 * ((n : ℝ) + 1) * lift_shift n b y

theorem jacobi_step (n : ℕ) (y : ℝ) :
    ((n : ℝ) + 4) * free catCount (n + 2) y =
      (2 * (n : ℝ) + 5) * y * free catCount (n + 1) y - (n + 1) * free catCount n y := by
  have h := sum_congr (s₁ := range (n + 1 + 1)) rfl (fun b _ => term_step n b y)
  have hs : (∑ b ∈ range (n + 1 + 1), if b = 0 then 0 else term n (b - 1) y) =
      free catCount n y := by
    rw [sum_range_succ']
    simp only [Nat.succ_ne_zero, ite_false, Nat.add_sub_cancel, ite_true, add_zero]
    exact term_sum n (n + 1) y (by omega)
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum] at h
  rw [hs, term_sum (n + 2) _ _ (by omega), term_sum (n + 1) _ _ (by omega),
    term_sum n _ _ (by omega)] at h
  linarith only [h]

theorem jacobi_recurrence : PositiveRecurrence catCount := by
  refine ⟨cat_zero, ?_⟩
  intro n hn y hy
  cases n with
  | zero => omega
  | succ n =>
    have h := jacobi_step n y
    rw [hy, mul_zero, zero_sub] at h
    refine ⟨((n : ℝ) + 1) / (n + 4), by positivity, ?_⟩
    rw [Nat.add_sub_cancel]
    field_simp
    linarith only [h]

theorem jacobi_nodes (n : ℕ) : ∃ x, Nodes catCount n x := jacobi_recurrence.nodes n

end Schubert
