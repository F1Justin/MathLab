module

public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Combinatorics.SimpleGraph.Basic
public import Mathlib.Data.Fintype.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Paths, switches and coefficient vectors

Paths use vertices numbered 0 through n. There is no condition on the
extension of the indexing function beyond n. All four tests are invariant
under a simultaneous shift of the indexing convention by one.
-/

noncomputable section

namespace InducedPaths

variable {V ι : Type*}

/-- A path with n edges whose vertices induce exactly those edges. -/
def Induced (G : SimpleGraph V) (p : ℕ → V) (n : ℕ) : Prop :=
  (∀ i j, i ≤ n → j ≤ n → p i = p j → i = j) ∧
  (∀ i j, i ≤ n → j ≤ n → (G.Adj (p i) (p j) ↔ i + 1 = j ∨ j + 1 = i))

/-- No vertex has three pairwise nonadjacent distinct neighbours. -/
def ClawFree (G : SimpleGraph V) : Prop :=
  ∀ o x y z, G.Adj o x → G.Adj o y → G.Adj o z →
    x ≠ y → x ≠ z → y ≠ z → G.Adj x y ∨ G.Adj x z ∨ G.Adj y z

/-- The threshold is strictly between the two values in either order. -/
def Cross (t x y : ℝ) : Prop := (x < t ∧ t < y) ∨ (y < t ∧ t < x)

theorem Cross.symm {t x y : ℝ} (h : Cross t x y) : Cross t y x := Or.symm h

theorem Cross.ne {t x y : ℝ} (h : Cross t x y) : x ≠ y := by
  rcases h with h | h
  · exact (h.1.trans h.2).ne
  · exact (h.1.trans h.2).ne'

theorem cross_shift (t x y : ℝ) :
    Cross 0 (x - t) (y - t) ↔ Cross t x y := by
  simp only [Cross, sub_neg, sub_pos]

/-- Every two sign changes on an induced path have the same parity. -/
def PathParity (G : SimpleGraph V) (w : V → ℝ) : Prop :=
  ∀ (p : ℕ → V) (n : ℕ), Induced G p n →
    ∀ i j, i < n → j < n →
      Cross 0 (w (p i)) (w (p (i + 1))) →
      Cross 0 (w (p j)) (w (p (j + 1))) → i % 2 = j % 2

variable [Fintype ι]

/-- Evaluate the row of coefficients p on a real test vector t. -/
def value (p t : ι → ℝ) : ℝ := ∑ i, p i * t i

def UnitSum (p : ι → ℝ) : Prop := ∑ i, p i = 1

def NonnegativeForm (p : ι → ℝ) : Prop := (∀ i, 0 ≤ p i) ∧ p ≠ 0

def normalized (p : ι → ℝ) : ι → ℝ := fun i => p i / ∑ j, p j

def SignTest (G : SimpleGraph V) (L : V → ι → ℝ) : Prop :=
  ∀ t, (∀ v, value (L v) t ≠ 0) → PathParity G (fun v => value (L v) t)

theorem NonnegativeForm.total_pos {p : ι → ℝ} (h : NonnegativeForm p) :
    0 < ∑ i, p i := by
  apply Finset.sum_pos' (fun i _ => h.1 i)
  by_contra hnone
  apply h.2
  funext i
  exact le_antisymm (le_of_not_gt (fun hi => hnone ⟨i, Finset.mem_univ i, hi⟩)) (h.1 i)

theorem normalized_unit {p : ι → ℝ} (hp : NonnegativeForm p) :
    UnitSum (normalized p) := by
  unfold UnitSum normalized
  rw [← Finset.sum_div, div_self hp.total_pos.ne']

theorem value_normalized (p t : ι → ℝ) :
    value (normalized p) t = value p t / ∑ i, p i := by
  unfold value normalized
  simp only [div_mul_eq_mul_div, Finset.sum_div]

theorem value_add (p t s : ι → ℝ) :
    value p (fun i => t i + s i) = value p t + value p s := by
  simp only [value, mul_add, Finset.sum_add_distrib]

theorem value_scale (p t : ι → ℝ) (c : ℝ) :
    value p (fun i => c * t i) = c * value p t := by
  simp only [value, Finset.mul_sum]
  exact Finset.sum_congr rfl (fun i _ => mul_left_comm _ _ _)

theorem value_shift {p : ι → ℝ} (hp : UnitSum p) (t : ι → ℝ) (c : ℝ) :
    value p (fun i => t i - c) = value p t - c := by
  unfold UnitSum at hp
  simp only [value, mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hp, one_mul]

theorem value_mix (p q t : ι → ℝ) (a b : ℝ) :
    value (fun i => a * p i + b * q i) t = a * value p t + b * value q t := by
  simp only [value, add_mul, mul_assoc, Finset.sum_add_distrib, Finset.mul_sum]

theorem cross_normalized {p q : ι → ℝ} (hp : NonnegativeForm p)
    (hq : NonnegativeForm q) (t : ι → ℝ) :
    Cross 0 (value (normalized p) t) (value (normalized q) t) ↔
      Cross 0 (value p t) (value q t) := by
  simp only [Cross, value_normalized, div_lt_iff₀ hp.total_pos, div_lt_iff₀ hq.total_pos,
    lt_div_iff₀ hp.total_pos, lt_div_iff₀ hq.total_pos, zero_mul]

/-- Normalization changes neither genericity nor the possible switches. -/
theorem normalize_sign_test (G : SimpleGraph V) (L : V → ι → ℝ)
    (hL : ∀ v, NonnegativeForm (L v)) :
    SignTest G L ↔ SignTest G (fun v => normalized (L v)) := by
  constructor
  · intro h t ht p n hp i j hi hj ci cj
    have hne : ∀ v, value (L v) t ≠ 0 := by
      intro v hv
      apply ht v
      rw [value_normalized, hv, zero_div]
    exact h t hne p n hp i j hi hj
      ((cross_normalized (hL _) (hL _) t).mp ci)
      ((cross_normalized (hL _) (hL _) t).mp cj)
  · intro h t ht p n hp i j hi hj ci cj
    have hne : ∀ v, value (normalized (L v)) t ≠ 0 := by
      intro v
      rw [value_normalized]
      exact div_ne_zero (ht v) (hL v).total_pos.ne'
    exact h t hne p n hp i j hi hj
      ((cross_normalized (hL _) (hL _) t).mpr ci)
      ((cross_normalized (hL _) (hL _) t).mpr cj)

end InducedPaths
