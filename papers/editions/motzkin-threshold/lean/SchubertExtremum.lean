module

public import SchubertMotion

@[expose] public section

/-!
An exact interlacing threshold for a height-two column with independent row weights.
If the first weight is too small, the rank-twelve test detects an actual zero
at or to the left of the smallest positive free node.
-/

noncomputable section
namespace Schubert

theorem prev_at_first {r : ℝ} (hr : FirstTwelve r) : 0 < -A 11 r := by
  obtain ⟨x, hx⟩ := jacobi_nodes 12
  rw [first_unique hr (first_of_nodes hx)]
  have h := hx.prev 5 (by decide)
  norm_num at h
  exact neg_pos.mpr h

theorem contact {r p q : ℝ} (hr : FirstTwelve r) (hp : p = q * penalty 12 r) :
    motzkin 12 (blend 12 p q) r = 0 := by
  rw [blend_eval (by decide : 3 ≤ 12), hr.2.2.1, zero_add]
  have eq := nodal_identity (by decide : 3 ≤ 12) hr.2.2.1 p q
  rw [hp, sub_self, mul_zero] at eq
  rw [hp]
  exact (mul_eq_zero.mp eq).resolve_left (prev_at_first hr).ne'

theorem rank_twelve_center (p q : ℝ) :
    motzkin 12 (blend 12 p q) 0 = (33 / 1024 : ℝ) * (1 + p + (15 / 22) * q) := by
  rw [blend_eval (by decide : 3 ≤ 12)]
  norm_num [twoTimes, A, free, motzkin, Finset.sum_range_succ, catCount, Nat.factorial]
  ring

theorem backward {r p q : ℝ} (hr : FirstTwelve r) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (low : p < q * penalty 12 r) :
    ∃ y, 0 < y ∧ y < r ∧ motzkin 12 (blend 12 p q) y = 0 := by
  have left : 0 < motzkin 12 (blend 12 p q) 0 := by
    rw [rank_twelve_center]
    positivity
  have right : motzkin 12 (blend 12 p q) r < 0 := by
    rw [blend_eval (by decide : 3 ≤ 12), hr.2.2.1, zero_add]
    apply neg_of_mul_neg_right _ (prev_at_first hr).le
    rw [nodal_identity (by decide : 3 ≤ 12) hr.2.2.1]
    exact mul_neg_of_pos_of_neg
      (mul_pos hr.1 (sq_pos_of_ne_zero (no_common_zero 12 r hr.2.2.1))) (sub_neg.mpr low)
  have hit : ∃ y ∈ Set.Ioo 0 r, motzkin 12 (blend 12 p q) y = 0 :=
    intermediate_value_Ioo' hr.1.le (motzkin_continuous _ _).continuousOn ⟨right, left⟩
  obtain ⟨y, hy, hz⟩ := hit
  exact ⟨y, hy.1, hy.2, hz⟩

theorem rank_twelve_obstruction {r p q : ℝ} (hr : FirstTwelve r) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (h : MovesRight 12 (blend 12 p q)) : q * penalty 12 r < p := by
  obtain ⟨x, hx⟩ := jacobi_nodes 12
  have he : r = x (12 / 2) := first_unique hr (first_of_nodes hx)
  by_contra! hle
  rcases hle.eq_or_lt with eq | lt
  · exact moves_right_excludes (blend_zero _ _ _) h hx hr.1 he.le (contact hr eq)
  · obtain ⟨y, hy, hu, hz⟩ := backward hr hp hq lt
    exact moves_right_excludes (blend_zero _ _ _) h hx hy (hu.le.trans he.le) hz

theorem forward_of_threshold {r p q : ℝ} (hr : FirstTwelve r) (hq : 0 ≤ q)
    (high : q * penalty 12 r < p) (n : ℕ) (hn : 3 ≤ n) :
    MovesRight n (blend n p q) ∧ SimpleNegative (zPoly n (blend n p q)) n := by
  apply moves_of_sign _ (blend_zero n p q)
  intro y hy hu hz
  rw [blend_eval hn, hz, zero_add]
  exact (sharp_two_times hr p q hq).mpr high n hn y hy hu hz

/-- Strict outward interlacing in every rank is equivalent to the single
rank-twelve test, and to a sharp linear inequality on the weights. -/
theorem sharp_motion {r : ℝ} (hr : FirstTwelve r) (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    (∀ n : ℕ, 3 ≤ n → MovesRight n (blend n p q)) ↔ q * penalty 12 r < p := by
  refine ⟨fun h => rank_twelve_obstruction hr hp hq (h 12 (by decide)), ?_⟩
  exact fun high n hn => (forward_of_threshold hr hq high n hn).1

theorem rank_twelve_iff {r : ℝ} (hr : FirstTwelve r) (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    MovesRight 12 (blend 12 p q) ↔ q * penalty 12 r < p :=
  ⟨rank_twelve_obstruction hr hp hq, fun high =>
    (forward_of_threshold hr hq high 12 (by decide)).1⟩

theorem forward_except_twelve {r q : ℝ} (hr : FirstTwelve r) (hq : 0 < q)
    (n : ℕ) (hn : 3 ≤ n) (skip : n ≠ 12) :
    MovesRight n (blend n (q * penalty 12 r) q) ∧
      SimpleNegative (zPoly n (blend n (q * penalty 12 r) q)) n := by
  apply moves_of_sign _ (blend_zero n _ q)
  intro y hy _ hz
  rw [blend_eval hn, hz, zero_add]
  exact (outward_iff hn hy hz _ _).mpr (mul_lt_mul_of_pos_left
    ((rank_separation hn skip hy hz).trans (threshold_bounds hr).1) hq)

/-- Closed statement, with the extremal root and its numerical separation
constructed internally. -/
theorem exact_threshold :
    ∃ r, FirstTwelve r ∧ 331 / 625 < penalty 12 r ∧ penalty 12 r < 53 / 100 ∧
      ∀ p q : ℝ, 0 ≤ p → 0 ≤ q →
        ((∀ n : ℕ, 3 ≤ n → MovesRight n (blend n p q)) ↔ q * penalty 12 r < p) ∧
        (q * penalty 12 r < p → ∀ n : ℕ, 3 ≤ n →
          SimpleNegative (zPoly n (blend n p q)) n) ∧
        (p = q * penalty 12 r → motzkin 12 (blend 12 p q) r = 0) ∧
        (p < q * penalty 12 r → ∃ y, 0 < y ∧ y < r ∧ motzkin 12 (blend 12 p q) y = 0) := by
  obtain ⟨r, hr⟩ := exists_first_twelve
  obtain ⟨lo, hi⟩ := threshold_bounds hr
  exact ⟨r, hr, lo, hi, fun p q hp hq =>
    ⟨sharp_motion hr p q hp hq, fun h n hn => (forward_of_threshold hr hq h n hn).2,
      contact hr, backward hr hp hq⟩⟩

end Schubert
