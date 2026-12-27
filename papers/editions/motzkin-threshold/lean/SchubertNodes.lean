module

public import SchubertGap
public import Mathlib.Tactic.Choose

@[expose] public section

/-!
Construct the entire positive mesh directly from a positive three-term
recurrence at zeros. Each node has a certified sign for the preceding rank.
-/

noncomputable section
namespace Schubert

def free (a : ℕ → ℕ → ℝ) (n : ℕ) : ℝ → ℝ := motzkin n (a n)

structure PositiveRecurrence (a : ℕ → ℕ → ℝ) : Prop where
  normalized : ∀ n, a n 0 = 1
  step : ∀ n, 0 < n → ∀ y, free a n y = 0 →
    ∃ c : ℝ, 0 < c ∧ free a (n + 1) y = -c * free a (n - 1) y

structure Nodes (a : ℕ → ℕ → ℝ) (n : ℕ) (x : ℕ → ℝ) : Prop where
  frame : Ladder x (n / 2)
  zeros : ∀ i < n / 2, free a n (x (i + 1)) = 0
  prev : ∀ i < n / 2, 0 < (-1 : ℝ) ^ i * free a (n - 1) (x (i + 1))
  gaps : ∀ i ≤ n / 2, ∀ y, x (i + 1) < y → y < x i →
    0 < (-1 : ℝ) ^ i * free a n y

variable {a : ℕ → ℕ → ℝ}

theorem free_cont (a : ℕ → ℕ → ℝ) (n : ℕ) : Continuous (free a n) :=
  motzkin_continuous n (a n)

theorem PositiveRecurrence.rank_zero (h : PositiveRecurrence a) (y : ℝ) :
    free a 0 y = 1 := by simp [free, motzkin, h.normalized]

theorem free_odd (a : ℕ → ℕ → ℝ) (i : ℕ) : free a (2 * i + 1) 0 = 0 := by
  have hp := motzkin_parity (2 * i + 1) (a (2 * i + 1)) 0
  have odd : Odd (2 * i + 1) := ⟨i, by omega⟩
  rw [neg_zero, odd.neg_one_pow] at hp
  unfold free
  linarith only [hp]

theorem PositiveRecurrence.center (h : PositiveRecurrence a) (i : ℕ) :
    0 < (-1 : ℝ) ^ i * free a (2 * i) 0 := by
  induction i with
  | zero => simp [h.rank_zero]
  | succ i ih =>
    obtain ⟨c, hc, eq⟩ := h.step (2 * i + 1) (by omega) 0 (free_odd a i)
    rw [show 2 * i + 1 - 1 = 2 * i by omega] at eq
    rw [show 2 * (i + 1) = 2 * i + 1 + 1 by omega, eq, pow_succ]
    linarith only [mul_pos hc ih]

theorem Nodes.next_sign {n : ℕ} {x : ℕ → ℝ} (hx : Nodes a n x) (h : PositiveRecurrence a)
    (i : ℕ) (hi : i ≤ (n + 1) / 2) : 0 < (-1 : ℝ) ^ i * free a (n + 1) (x i) := by
  cases i with
  | zero => simp [hx.frame.top, free, motzkin_one, h.normalized]
  | succ i =>
    have hn : 0 < n := by omega
    have hpair : free a n (x (i + 1)) = 0 ∧
        0 < (-1 : ℝ) ^ i * free a (n - 1) (x (i + 1)) := by
      by_cases inner : i < n / 2
      · exact ⟨hx.zeros i inner, hx.prev i inner⟩
      · have he : i = n / 2 := by omega
        have hb : x (i + 1) = 0 := by rw [he, hx.frame.bottom]
        rw [hb, show n = 2 * i + 1 by omega, show 2 * i + 1 - 1 = 2 * i by omega]
        exact ⟨free_odd a i, h.center i⟩
    obtain ⟨c, hc, eq⟩ := h.step n hn _ hpair.1
    rw [eq, pow_succ]
    linarith only [mul_pos hc hpair.2]

theorem Nodes.refine_mesh {n : ℕ} {x : ℕ → ℝ} (hx : Nodes a n x)
    (h : PositiveRecurrence a) : ∃ y, Nodes a (n + 1) y := by
  let m := (n + 1) / 2
  have bracket (i : ℕ) (hi : i < m) :
      ∃ t : ℝ, x (i + 1) < t ∧ t < x i ∧ free a (n + 1) t = 0 := by
    have width := hx.frame.step i (by omega)
    have hr := hx.next_sign h i hi.le
    have hl := hx.next_sign h (i + 1) hi
    rw [pow_succ] at hl
    have hneg : (-1 : ℝ) ^ i * free a (n + 1) (x (i + 1)) < 0 := by linarith only [hl]
    have cont := (continuous_const (y := (-1 : ℝ) ^ i)).mul (free_cont a (n + 1))
    obtain ⟨t, ht, hz⟩ := intermediate_value_Ioo width.le cont.continuousOn
      (show (0 : ℝ) ∈ Set.Ioo ((-1 : ℝ) ^ i * free a (n + 1) (x (i + 1)))
        ((-1 : ℝ) ^ i * free a (n + 1) (x i)) from ⟨hneg, hr⟩)
    change (-1 : ℝ) ^ i * free a (n + 1) t = 0 at hz
    exact ⟨t, ht.1, ht.2, (mul_eq_zero.mp hz).resolve_left (by simp)⟩
  choose! z hz using bracket
  let y (i : ℕ) := if i = 0 then (1 : ℝ) else if i ≤ m then z (i - 1) else 0
  have hy (i : ℕ) (hi : i < m) :
      x (i + 1) < y (i + 1) ∧ y (i + 1) < x i ∧ free a (n + 1) (y (i + 1)) = 0 := by
    have hle : i + 1 ≤ m := hi
    simpa [y, hle] using hz i hi
  have top : y 0 = 1 := by simp [y]
  have bottom : y (m + 1) = 0 := by simp [y]
  have above (i : ℕ) (hi : i ≤ m) : x i ≤ y i := by
    cases i with
    | zero => rw [top, hx.frame.top]
    | succ i => exact (hy i hi).1.le
  have below (i : ℕ) (hi : i ≤ m) : y (i + 1) ≤ x i := by
    rcases hi.eq_or_lt with e | e
    · rw [e, bottom]
      exact hx.frame.nonneg (by omega)
    · exact (hy i e).2.1.le
  have frame : Ladder y m := by
    refine ⟨top, bottom, ?_⟩
    intro i hi
    rcases hi.eq_or_lt with e | e
    · rw [e, bottom]
      by_cases hm : m = 0
      · rw [hm, top]
        exact zero_lt_one
      · have hh := hy (m - 1) (by omega)
        rw [show m - 1 + 1 = m by omega] at hh
        exact (hx.frame.nonneg (by omega)).trans_lt hh.1
    · exact (hy i e).2.1.trans_le (above i hi)
  have zeros (i : ℕ) (hi : i < m) := (hy i hi).2.2
  refine ⟨y, frame, zeros, ?_, ?_⟩
  · intro i hi
    rw [Nat.add_sub_cancel]
    exact hx.gaps i (by omega) _ (hy i hi).1 (hy i hi).2.1
  · intro i hi t hl hu
    have cont := (continuous_const (y := (-1 : ℝ) ^ i)).mul (free_cont a (n + 1))
    refine transfer_sign (f := fun u => (-1 : ℝ) ^ i * free a (n + 1) u)
      cont ?_ (below i hi) (above i hi) (hx.next_sign h i hi) hl hu
    intro u h1 h2
    exact mul_ne_zero (by simp) (frame.gap_ne (h.normalized (n + 1)) zeros hi h1 h2)

theorem PositiveRecurrence.nodes (h : PositiveRecurrence a) (n : ℕ) : ∃ x, Nodes a n x := by
  induction n with
  | zero =>
    let x (i : ℕ) : ℝ := if i = 0 then 1 else 0
    refine ⟨x, ⟨by simp [x], by simp [x], ?_⟩, ?_, ?_, ?_⟩
    · intro i hi
      have he : i = 0 := by omega
      simp [x, he]
    · intro i hi
      omega
    · intro i hi
      omega
    · intro i hi y _ _
      have he : i = 0 := by omega
      simp [he, h.rank_zero]
  | succ n ih =>
    obtain ⟨x, hx⟩ := ih
    exact hx.refine_mesh h

end Schubert
