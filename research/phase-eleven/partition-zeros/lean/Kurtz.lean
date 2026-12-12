module
public import Mathlib.Algebra.Polynomial.Eval.Degree
public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A rational choice of test points for the strict Kurtz criterion.
At radius 2 cₖ / cₖ₊₁, the left neighbour is exactly half the central
term, the right neighbour is smaller, and both tails alternate. -/
@[expose] public section
namespace Kurtz
open Polynomial
noncomputable section

def alt (a : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ j ∈ Finset.range n, (-1 : ℝ)^j * a j

def before (a : ℕ → ℝ) (i : ℕ) : ℝ := (-1 : ℝ)^i * alt a i

def tail (a : ℕ → ℝ) (d i : ℕ) : ℝ :=
  (-1 : ℝ)^i * (alt a (d + 1) - alt a i)

theorem alt_succ (a : ℕ → ℝ) (i : ℕ) :
    alt a (i+1) = alt a i + (-1 : ℝ)^i * a i := by
  unfold alt
  rw [Finset.sum_range_succ]

theorem sign_cancel (i : ℕ) (r : ℝ) : (-1 : ℝ)^i * ((-1 : ℝ)^i * r) = r := by
  rw [← mul_assoc, ← mul_pow]
  simp

theorem before_succ (a : ℕ → ℝ) (i : ℕ) :
    before a (i+1) = -a i - before a i := by
  unfold before
  rw [alt_succ, pow_succ]
  calc
    _ = -((-1 : ℝ)^i * ((-1 : ℝ)^i * a i)) - (-1 : ℝ)^i * alt a i := by ring
    _ = _ := by rw [sign_cancel]

theorem tail_succ (a : ℕ → ℝ) (d i : ℕ) :
    tail a d i = a i - tail a d (i+1) := by
  unfold tail
  rw [alt_succ a i, pow_succ]
  calc
    _ = (-1 : ℝ)^i * ((-1 : ℝ)^i * a i) -
        (-1 : ℝ)^i * (-1) * (alt a (d+1) - (alt a i + (-1 : ℝ)^i * a i)) := by ring
    _ = _ := by rw [sign_cancel]

theorem before_bounds (a : ℕ → ℝ) (k : ℕ) (h0 : 0 ≤ a 0)
    (hinc : ∀ i < k, a i ≤ a (i+1)) :
    -a k ≤ before a (k+1) ∧ before a (k+1) ≤ 0 := by
  induction k with
  | zero => simp [before, alt, h0]
  | succ k ih =>
    obtain ⟨hl, hu⟩ := ih (fun i hi => hinc i (Nat.lt_succ_of_lt hi))
    rw [before_succ a (k+1)]
    exact ⟨by linarith only [hu],
      sub_nonpos.mpr ((neg_le_neg (hinc k (Nat.lt_succ_self k))).trans hl)⟩

theorem tail_bounds (a : ℕ → ℝ) (d i : ℕ) (hi : i ≤ d) (hd : 0 ≤ a d)
    (hdec : ∀ j, i ≤ j → j < d → a (j+1) ≤ a j) :
    0 ≤ tail a d i ∧ tail a d i ≤ a i := by
  induction hi using Nat.decreasingInduction with
  | self =>
    rw [tail_succ]
    simp [tail, hd]
  | of_succ j hj ih =>
    obtain ⟨hl, hu⟩ := ih (fun k hk => hdec k (Nat.le_of_succ_le hk))
    rw [tail_succ a d j]
    exact ⟨sub_nonneg.mpr (hu.trans (hdec j le_rfl hj)), sub_le_self _ hl⟩

theorem peak_sign (a : ℕ → ℝ) (d k : ℕ) (hk : k < d)
    (hpos : ∀ j ≤ d, 0 < a j)
    (hinc : ∀ i < k, a i ≤ a (i+1))
    (hpeak : a (k+1) = 2 * a k)
    (hdec : ∀ i, k < i → i < d → 2 * a (i+1) < a i) :
    0 < (-1 : ℝ)^(k+1) * alt a (d+1) := by
  have hl := (before_bounds a k (hpos 0 (Nat.zero_le _)).le hinc).1
  have hr : tail a d (k+2) < a k := by
    rcases Nat.eq_or_lt_of_le (show k+1 ≤ d from hk) with he | ht
    · rw [show k + 2 = d + 1 by omega, tail, sub_self, mul_zero]
      exact hpos k hk.le
    · have hbound := tail_bounds a d (k+2) ht (hpos d le_rfl).le (by
        intro j hj hjd
        linarith only [hdec j (by omega) hjd, hpos (j+1) hjd])
      linarith only [hbound.2, hdec (k+1) (Nat.lt_succ_self k) ht, hpeak]
  have he : (-1 : ℝ)^(k+1) * alt a (d+1) =
      before a (k+1) + tail a d (k+1) := by unfold before tail; ring
  rw [he, tail_succ a d (k+1)]
  linarith only [hl, hr, hpeak]

structure Strict (c : ℕ → ℝ) (d : ℕ) : Prop where
  pos : ∀ i ≤ d, 0 < c i
  gap : ∀ i, i + 2 ≤ d → 4 * c i * c (i + 2) < c (i + 1)^2

def ratio (c : ℕ → ℝ) (i : ℕ) : ℝ := c i / c (i+1)

def radius (c : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | i+1 => 2 * ratio c i

variable {c : ℕ → ℝ} {d : ℕ}

theorem ratio_pos (h : Strict c d) (i : ℕ) (hi : i < d) : 0 < ratio c i :=
  div_pos (h.pos i hi.le) (h.pos (i+1) hi)

theorem ratio_gap (h : Strict c d) (i : ℕ) (hi : i + 2 ≤ d) :
    4 * ratio c i < ratio c (i+1) := by
  unfold ratio
  rw [← mul_div_assoc, div_lt_div_iff₀ (h.pos (i+1) (by omega)) (h.pos (i+2) hi)]
  simpa only [pow_two] using h.gap i hi

theorem ratio_mono (h : Strict c d) (i j : ℕ) (hij : i ≤ j) (hj : j < d) :
    ratio c i ≤ ratio c j := by
  induction j, hij using Nat.le_induction with
  | base => exact le_rfl
  | succ j _ ih =>
    have h' : j < d := by omega
    linarith only [ih h', ratio_gap h j hj, ratio_pos h j h']

theorem radius_step (h : Strict c d) (i : ℕ) (hi : i < d) : radius c i < radius c (i+1) := by
  cases i with
  | zero =>
    simp only [radius]
    exact mul_pos zero_lt_two (ratio_pos h 0 hi)
  | succ i =>
    simp only [radius]
    linarith only [ratio_gap h i hi, ratio_pos h i (by omega)]

theorem sign_succ (h : Strict c d) (k : ℕ) (hk : k < d) :
    0 < (-1 : ℝ)^(k+1) * alt (fun j => c j * radius c (k+1)^j) (d+1) := by
  let t := radius c (k+1)
  have ht : 0 < t := mul_pos zero_lt_two (ratio_pos h k hk)
  have htdef : t = 2 * ratio c k := rfl
  change 0 < (-1 : ℝ)^(k+1) * alt (fun j => c j * t^j) (d+1)
  refine peak_sign _ d k hk (fun j hj => mul_pos (h.pos j hj) (pow_pos ht j)) ?_ ?_ ?_
  · intro i hi
    have hir : ratio c i ≤ t := by
      linarith only [htdef, ratio_mono h i k hi.le hk, ratio_pos h k hk]
    have hmul := (div_le_iff₀ (h.pos (i+1) (by omega))).mp hir
    calc
      _ ≤ t * c (i+1) * t^i := mul_le_mul_of_nonneg_right hmul (pow_nonneg ht.le i)
      _ = _ := by rw [pow_succ]; ring
  · have hmul : t * c (k+1) = 2 * c k := by
      rw [htdef, ratio, mul_assoc, div_mul_cancel₀ _ (h.pos (k+1) hk).ne']
    calc
      _ = t * c (k+1) * t^k := by rw [pow_succ]; ring
      _ = _ := by rw [hmul]; ring
  · intro i hi hid
    have hir : 2 * t < ratio c i := by
      linarith only [htdef, ratio_gap h k (by omega), ratio_mono h (k+1) i hi hid]
    have hmul := (lt_div_iff₀ (h.pos (i+1) hid)).mp hir
    calc
      _ = 2 * t * c (i+1) * t^i := by rw [pow_succ]; ring
      _ < _ := mul_lt_mul_of_pos_right hmul (pow_pos ht i)

/-- The d+1 probes begin at zero. Consecutive probes give opposite signs. -/
theorem eval_sign (p : ℝ[X]) (h : Strict p.coeff p.natDegree) (i : ℕ) (hi : i ≤ p.natDegree) :
    0 < (-1 : ℝ)^i * p.eval (-radius p.coeff i) := by
  cases i with
  | zero => simpa [radius, coeff_zero_eq_eval_zero] using h.pos 0 (Nat.zero_le _)
  | succ k =>
    have he : p.eval (-radius p.coeff (k+1)) =
        alt (fun j => p.coeff j * radius p.coeff (k+1)^j) (p.natDegree+1) := by
      rw [eval_eq_sum_range, alt]
      refine Finset.sum_congr rfl ?_
      intro j _
      rw [show -radius p.coeff (k+1) = (-1 : ℝ) * radius p.coeff (k+1) by ring, mul_pow]
      ring
    rw [he]
    exact sign_succ h k hi

#print axioms alt_succ
#print axioms sign_cancel
#print axioms before_succ
#print axioms tail_succ
#print axioms before_bounds
#print axioms tail_bounds
#print axioms peak_sign
#print axioms ratio_pos
#print axioms ratio_gap
#print axioms ratio_mono
#print axioms radius_step
#print axioms sign_succ
#print axioms eval_sign
end
end Kurtz
