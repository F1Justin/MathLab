module

public import SchubertCatalan
public import Mathlib.Tactic.IntervalCases

@[expose] public section

/-!
A rational zero-exclusion test. The test only needs two natural numbers and
truncated subtraction. A positive final denominator certifies all earlier steps.
-/

noncomputable section
namespace Schubert.Guard

def E (i : ℕ) (x : ℝ) : ℝ := (-1 : ℝ) ^ i * free catCount (2 * i) x

def O (i : ℕ) (x : ℝ) : ℝ := (-1 : ℝ) ^ i * x * free catCount (2 * i + 1) x

theorem even_step (i : ℕ) (x : ℝ) :
    (2 * (i : ℝ) + 4) * E (i + 1) x =
      (2 * (i : ℝ) + 1) * E i x - (4 * i + 5) * O i x := by
  have h := jacobi_step (2 * i) x
  push_cast at h
  unfold E O
  rw [show 2 * (i + 1) = 2 * i + 2 by omega, pow_succ]
  linear_combination -(-1 : ℝ) ^ i * h

theorem odd_step (i : ℕ) (x : ℝ) :
    (2 * (i : ℝ) + 5) * O (i + 1) x =
      (4 * (i : ℝ) + 7) * x ^ 2 * E (i + 1) x + (2 * i + 2) * O i x := by
  have h := jacobi_step (2 * i + 1) x
  push_cast at h
  unfold E O
  rw [show 2 * (i + 1) = 2 * i + 2 by omega, pow_succ]
  linear_combination -((-1 : ℝ) ^ i * x) * h

def debit (i u v : ℕ) : ℕ := (2 * i + 1) * u - (4 * i + 5) * v

def update (a b i : ℕ) (p : ℕ × ℕ) : ℕ × ℕ :=
  let s := debit i p.1 p.2
  ((2 * i + 5) * b * s, (4 * i + 7) * a * s + (2 * i + 2) * (2 * i + 4) * b * p.2)

def test (a b : ℕ) : ℕ → ℕ × ℕ
  | 0 => (b, a)
  | i + 1 => update a b i (test a b i)

def Good (i : ℕ) (x : ℝ) (p : ℕ × ℕ) : Prop :=
  0 < E i x ∧ 0 < O i x ∧ 0 ≤ p.2 * E i x - p.1 * O i x

theorem debit_le {i u v : ℕ} (hs : 0 < debit i u v) :
    ((debit i u v : ℕ) : ℝ) =
      (2 * (i : ℝ) + 1) * u - (4 * (i : ℝ) + 5) * v := by
  unfold debit at hs ⊢
  rw [Nat.cast_sub (Nat.le_of_lt (Nat.sub_pos_iff_lt.mp hs))]
  push_cast
  rfl

theorem propagate {a b i : ℕ} {x : ℝ} {p : ℕ × ℕ}
    (hx : (b : ℝ) * x ^ 2 ≤ a) (prev : Good i x p)
    (hu : 0 < p.1) (hs : 0 < debit i p.1 p.2) : Good (i + 1) x (update a b i p) := by
  obtain ⟨he, ho, det⟩ := prev
  let s := debit i p.1 p.2
  have hs' : 0 < (s : ℝ) := by exact_mod_cast hs
  have hu' : 0 < (p.1 : ℝ) := by exact_mod_cast hu
  have id1 : (2 * (i : ℝ) + 4) * p.1 * E (i + 1) x =
      s * E i x + (4 * i + 5) * (p.2 * E i x - p.1 * O i x) := by
    unfold s
    rw [debit_le hs]
    linear_combination (p.1 : ℝ) * even_step i x
  have he' : 0 < E (i + 1) x := by
    apply pos_of_mul_pos_right _ (show 0 ≤ (2 * (i : ℝ) + 4) * p.1 by positivity)
    rw [id1]
    exact add_pos_of_pos_of_nonneg (mul_pos hs' he) (mul_nonneg (by positivity) det)
  have ho' : 0 < O (i + 1) x := by
    apply pos_of_mul_pos_right _ (show 0 ≤ 2 * (i : ℝ) + 5 by positivity)
    rw [odd_step]
    positivity
  refine ⟨he', ho', ?_⟩
  have id2 :
      ((update a b i p).2 : ℝ) * E (i + 1) x - (update a b i p).1 * O (i + 1) x =
        (4 * (i : ℝ) + 7) * s * E (i + 1) x * (a - (b : ℝ) * x ^ 2) +
          b * (2 * (i : ℝ) + 2) * (2 * i + 1) * (p.2 * E i x - p.1 * O i x) := by
    simp only [update, s, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, debit_le hs]
    linear_combination
      ((b : ℝ) * (2 * i + 2) * p.2) * even_step i x -
      ((b : ℝ) * ((2 * (i : ℝ) + 1) * p.1 - (4 * i + 5) * p.2)) * odd_step i x
  rw [id2]
  exact add_nonneg (mul_nonneg (by positivity) (sub_nonneg.mpr hx))
    (mul_nonneg (by positivity) det)

theorem pass {a b : ℕ} {x : ℝ} (hpos : 0 < x) (hx : (b : ℝ) * x ^ 2 ≤ a)
    (i : ℕ) (h : 0 < (test a b i).1) : Good i x (test a b i) := by
  induction i with
  | zero =>
    have h0 : E 0 x = 1 := by simp [E, jacobi_recurrence.rank_zero]
    have h1 : O 0 x = x ^ 2 := by
      simp [O, free, motzkin, cat_zero, sq]
    rw [Good, h0, h1, test]
    exact ⟨zero_lt_one, sq_pos_of_pos hpos, by simpa using sub_nonneg.mpr hx⟩
  | succ i ih =>
    rw [test] at h ⊢
    change 0 < (2 * i + 5) * b * debit i (test a b i).1 (test a b i).2 at h
    have hs := Nat.pos_of_mul_pos_left h
    have hu : 0 < (test a b i).1 := by
      by_contra! hn
      rw [Nat.eq_zero_of_le_zero hn] at hs
      simp [debit] at hs
    exact propagate hx (ih hu) hu hs

theorem no_root {a b n : ℕ} {x : ℝ} (hpos : 0 < x) (hx : (b : ℝ) * x ^ 2 ≤ a)
    (h : 0 < (test a b (n / 2)).1) : free catCount n x ≠ 0 := by
  obtain ⟨he, ho, _⟩ := pass hpos hx _ h
  intro hz
  rcases (show 2 * (n / 2) = n ∨ 2 * (n / 2) + 1 = n by omega) with e | e
  · unfold E at he
    rw [e, hz, mul_zero] at he
    exact lt_irrefl _ he
  · unfold O at ho
    rw [e, hz, mul_zero] at ho
    exact lt_irrefl _ ho

/-- The separator 331/625 gives x² = (1949-74n)/(3125(2n+1)).
All ranks in the finite range except twelve pass the test. -/
theorem certified (n : ℕ) (lo : 3 ≤ n) (hi : n ≤ 26) (skip : n ≠ 12) :
    0 < (test (1949 - 74 * n) (3125 * (2 * n + 1)) (n / 2)).1 := by
  interval_cases n <;> first | contradiction | decide +kernel

end Schubert.Guard
