module

public import SchubertPaths

@[expose] public section

/-! A ballot count with horizontal steps by induction on the word length.
We clear the entire factorial denominator before using the recursion. -/

noncomputable section
namespace Schubert.Excursion

def fact (n : ℕ) : ℝ := n.factorial

theorem fact_step (n : ℕ) : fact (n + 1) = ((n : ℝ) + 1) * fact n := by
  simp [fact, Nat.factorial_succ]

theorem fact_pos (n : ℕ) : 0 < fact n := by
  unfold fact
  exact_mod_cast Nat.factorial_pos n

def denom (n k b : ℕ) : ℝ := fact b * fact (b + k + 1) * fact (n - (2 * b + k))

def Ballot (n : ℕ) : Prop :=
  ∀ k b, 2 * b + k ≤ n → denom n k b * ways n k b = ((k : ℝ) + 1) * fact n

theorem level_part {n : ℕ} (ih : Ballot n) (k b : ℕ) (valid : 2 * b + k ≤ n + 1) :
    denom (n + 1) k b * ways n k b =
      ((n : ℝ) + 1 - 2 * b - k) * (k + 1 : ℝ) * fact n := by
  by_cases ok : 2 * b + k ≤ n
  · have e : denom (n + 1) k b = ((n : ℝ) + 1 - 2 * b - k) * denom n k b := by
      unfold denom
      rw [show n + 1 - (2 * b + k) = n - (2 * b + k) + 1 by omega,
        fact_step (n - (2 * b + k)), Nat.cast_sub ok]
      push_cast
      ring
    rw [e, mul_assoc, ih k b ok]
    ring
  · have e : 2 * (b : ℝ) + k = (n : ℝ) + 1 := by
      exact_mod_cast (show 2 * b + k = n + 1 by omega)
    rw [impossible n k b (by omega), mul_zero, ← e]
    ring

theorem up_part {n : ℕ} (ih : Ballot n) (k b : ℕ) (valid : 2 * b + k ≤ n + 1) :
    denom (n + 1) k b * (if b = 0 then 0 else ways n (k + 1) (b - 1)) =
      (b : ℝ) * (k + 2 : ℝ) * fact n := by
  cases b with
  | zero => simp
  | succ b =>
    have e : denom (n + 1) k (b + 1) = ((b : ℝ) + 1) * denom n (k + 1) b := by
      unfold denom
      rw [show b + 1 + k = b + (k + 1) by omega,
        show n + 1 - (2 * (b + 1) + k) = n - (2 * b + (k + 1)) by omega, fact_step b]
      ring
    rw [ite_eq_right (Nat.succ_ne_zero b), Nat.add_sub_cancel, e, mul_assoc, ih (k + 1) b (by omega)]
    push_cast
    ring

theorem down_part {n : ℕ} (ih : Ballot n) (k b : ℕ) (valid : 2 * b + k ≤ n + 1) :
    denom (n + 1) k b * (if k = 0 then 0 else ways n (k - 1) b) =
      ((b : ℝ) + k + 1) * k * fact n := by
  cases k with
  | zero => simp
  | succ k =>
    have e : denom (n + 1) (k + 1) b =
        ((b : ℝ) + (k + 1) + 1) * denom n k b := by
      unfold denom
      rw [show b + (k + 1) = b + k + 1 by omega,
        show n + 1 - (2 * b + (k + 1)) = n - (2 * b + k) by omega, fact_step (b + k + 1)]
      push_cast
      ring
    rw [ite_eq_right (Nat.succ_ne_zero k), Nat.add_sub_cancel, e, mul_assoc, ih k b (by omega)]
    push_cast
    ring

theorem ballot (n : ℕ) : Ballot n := by
  induction n with
  | zero =>
    intro k b valid
    have hk : k = 0 := by omega
    have hb : b = 0 := by omega
    simp [hk, hb, denom, ways, paths, fact]
  | succ n ih =>
    intro k b valid
    rw [ways_step, mul_add, mul_add, level_part ih k b valid, up_part ih k b valid,
      down_part ih k b valid, fact_step n]
    ring

theorem paths_count (n b : ℕ) : ways n 0 b = catCount n b := by
  by_cases ok : 2 * b ≤ n
  · have id := ballot n 0 b (by omega)
    have he : ways n 0 b = fact n / denom n 0 b := by
      have pos : 0 < denom n 0 b :=
        mul_pos (mul_pos (fact_pos _) (fact_pos _)) (fact_pos _)
      rw [eq_div_iff pos.ne', mul_comm]
      simpa using id
    simpa [catCount, ok, fact, denom] using he
  · exact (impossible n 0 b (by omega)).trans (cat_high (by omega : n < 2 * b)).symm

def pathFree (n : ℕ) : ℝ → ℝ := motzkin n (ways n 0)

theorem path_free (n : ℕ) : pathFree n = A n := by
  unfold pathFree
  rw [funext (paths_count n)]
  rfl

theorem path_recurrence (n : ℕ) (x : ℝ) :
    ((n : ℝ) + 4) * pathFree (n + 2) x =
      (2 * (n : ℝ) + 5) * x * pathFree (n + 1) x - (n + 1) * pathFree n x := by
  rw [path_free, path_free, path_free]
  exact jacobi_step n x

end Schubert.Excursion
