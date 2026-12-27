module

public import SchubertGuard

@[expose] public section

/-!
The optimal uniform ratio of the two single-time weights for the strict
outward test. No sign theorem for a long column and no external interval
certificate are used. The extremal node is the smallest positive zero at rank 12.
-/

noncomputable section
namespace Schubert

def penalty (n : ℕ) (x : ℝ) : ℝ :=
  (2 * (n : ℝ) + 1) * (1 - 5 * x ^ 2) / (4 * (n - 1))

def FirstTwelve (r : ℝ) : Prop :=
  0 < r ∧ r < 1 ∧ A 12 r = 0 ∧ ∀ y, 0 < y → A 12 y = 0 → r ≤ y

theorem rank_separation {n : ℕ} (hn : 3 ≤ n) (skip : n ≠ 12)
    {y : ℝ} (hy : 0 < y) (hz : A n y = 0) : penalty n y < 331 / 625 := by
  have hn' : (3 : ℝ) ≤ n := by exact_mod_cast hn
  have den : 0 < 4 * ((n : ℝ) - 1) := by linarith only [hn']
  rw [penalty, div_lt_iff₀ den]
  by_contra! fail
  have hcut : 3125 * (2 * (n : ℝ) + 1) * y ^ 2 ≤ 1949 - 74 * (n : ℝ) := by
    linarith only [fail]
  have hi : n ≤ 26 := by
    by_contra! h
    have h27 : (27 : ℝ) ≤ n := by exact_mod_cast h
    have hp : 0 ≤ 3125 * (2 * (n : ℝ) + 1) * y ^ 2 := by positivity
    linarith only [h27, hcut, hp]
  have hb : ((3125 * (2 * n + 1) : ℕ) : ℝ) * y ^ 2 ≤ ((1949 - 74 * n : ℕ) : ℝ) := by
    rw [Nat.cast_sub (by omega : 74 * n ≤ 1949)]
    push_cast
    exact hcut
  exact Guard.no_root hy hb (Guard.certified n hn hi skip) hz

theorem first_of_nodes {x : ℕ → ℝ} (hx : Nodes catCount 12 x) : FirstTwelve (x 6) := by
  obtain ⟨hp, hu⟩ := hx.frame.inside (i := 5) (by decide)
  refine ⟨hp, hu, hx.zeros 5 (by decide), ?_⟩
  intro y hy hz
  by_contra! h
  have bot : x (6 + 1) = 0 := hx.frame.bottom
  have hg := hx.gaps 6 (by decide) y (by rw [bot]; exact hy) h
  change 0 < _ * A 12 y at hg
  rw [hz, mul_zero] at hg
  exact lt_irrefl _ hg

theorem exists_first_twelve : ∃ r, FirstTwelve r := by
  obtain ⟨x, hx⟩ := jacobi_nodes 12
  exact ⟨x 6, first_of_nodes hx⟩

theorem first_unique {r t : ℝ} (hr : FirstTwelve r) (ht : FirstTwelve t) : r = t :=
  le_antisymm (hr.2.2.2 t ht.1 ht.2.2.1) (ht.2.2.2 r hr.1 hr.2.2.1)

theorem rank_twelve_probe : A 12 (233 / 2000) < 0 := by
  norm_num [A, free, motzkin, Finset.sum_range_succ, catCount, Nat.factorial]

theorem threshold_bounds {r : ℝ} (hr : FirstTwelve r) :
    331 / 625 < penalty 12 r ∧ penalty 12 r < 53 / 100 := by
  have h0 : 0 < A 12 0 := by
    have h := jacobi_recurrence.center 6
    norm_num at h
    exact h
  have hv : ∃ x ∈ Set.Ioo (0 : ℝ) (233 / 2000), A 12 x = 0 :=
    intermediate_value_Ioo' (by norm_num) (free_cont catCount 12).continuousOn
      ⟨rank_twelve_probe, h0⟩
  obtain ⟨x, hx, hz⟩ := hv
  have upper : r < 233 / 2000 := (hr.2.2.2 x hx.1 hz).trans_lt hx.2
  have low : (841 : ℝ) / 62500 < r ^ 2 := by
    by_contra! h
    have hb : ((62500 : ℕ) : ℝ) * r ^ 2 ≤ ((841 : ℕ) : ℝ) := by
      push_cast
      linarith only [h]
    exact Guard.no_root (n := 12) hr.1 hb (by decide +kernel) hr.2.2.1
  have high := pow_lt_pow_left₀ upper hr.1.le (show (2 : ℕ) ≠ 0 by decide)
  norm_num [penalty]
  constructor <;> linarith only [low, high]

/-- Strict uniqueness of the extremal rank and positive node. -/
theorem unique_maximum {r y : ℝ} (hr : FirstTwelve r) {n : ℕ} (hn : 3 ≤ n)
    (hy : 0 < y) (hz : A n y = 0) :
    (n = 12 ∧ y = r) ∨ penalty n y < penalty 12 r := by
  by_cases e : n = 12
  · subst n
    rcases (hr.2.2.2 y hy hz).eq_or_lt with h | h
    · exact Or.inl ⟨rfl, h.symm⟩
    · right
      have hh := pow_lt_pow_left₀ h hr.1.le (show (2 : ℕ) ≠ 0 by decide)
      norm_num [penalty]
      linarith only [hh]
  · exact Or.inr ((rank_separation hn e hy hz).trans (threshold_bounds hr).1)

theorem no_common_zero (n : ℕ) (y : ℝ) (hz : A n y = 0) : A (n - 1) y ≠ 0 := by
  induction n with
  | zero =>
    change free catCount 0 y = 0 at hz
    rw [jacobi_recurrence.rank_zero] at hz
    exact False.elim (one_ne_zero hz)
  | succ n ih =>
    rw [Nat.add_sub_cancel]
    intro hp
    by_cases hn : 0 < n
    · obtain ⟨c, hc, he⟩ := jacobi_recurrence.step n hn y hp
      exact (mul_ne_zero (neg_ne_zero.mpr hc.ne') (ih hp)) (he.symm.trans hz)
    · have he : n = 0 := by omega
      subst n
      exact one_ne_zero ((jacobi_recurrence.rank_zero y).symm.trans hp)

def twoTimes (n : ℕ) (p q y : ℝ) : ℝ :=
  p * (A n y - y * A (n - 1) y) +
    q * (A n y - ((5 * y ^ 2 - 1) / 4) * A (n - 2) y)

theorem nodal_identity {n : ℕ} (hn : 3 ≤ n) {y : ℝ} (hz : A n y = 0) (p q : ℝ) :
    -A (n - 1) y * twoTimes n p q y =
      y * A (n - 1) y ^ 2 * (p - q * penalty n y) := by
  obtain ⟨m, rfl⟩ : ∃ m : ℕ, n = m + 2 := ⟨n - 2, by omega⟩
  have h := jacobi_step m y
  change free catCount (m + 2) y = 0 at hz
  rw [hz, mul_zero] at h
  unfold twoTimes penalty A
  rw [hz, show m + 2 - 1 = m + 1 by omega, Nat.add_sub_cancel]
  push_cast
  rw [show (m : ℝ) + 2 - 1 = m + 1 by ring]
  have den : (m : ℝ) + 1 ≠ 0 := by positivity
  have link : free catCount m y =
      (2 * (m : ℝ) + 5) * y * free catCount (m + 1) y / (m + 1) := by
    rw [eq_div_iff den]
    linarith only [h]
  rw [link]
  field_simp
  ring

theorem outward_iff {n : ℕ} (hn : 3 ≤ n) {y : ℝ} (hy : 0 < y)
    (hz : A n y = 0) (p q : ℝ) :
    0 < -A (n - 1) y * twoTimes n p q y ↔ q * penalty n y < p := by
  rw [nodal_identity hn hz, mul_pos_iff_of_pos_left
    (mul_pos hy (sq_pos_of_ne_zero (no_common_zero n y hz))), sub_pos]

/-- Exact uniform strict test, including the equality obstruction. -/
theorem sharp_two_times {r : ℝ} (hr : FirstTwelve r) (p q : ℝ) (hq : 0 ≤ q) :
    (∀ n : ℕ, 3 ≤ n → ∀ y, 0 < y → y < 1 → A n y = 0 →
      0 < -A (n - 1) y * twoTimes n p q y) ↔ q * penalty 12 r < p := by
  constructor
  · intro all
    exact (outward_iff (by decide : 3 ≤ 12) hr.1 hr.2.2.1 p q).mp
      (all 12 (by decide) r hr.1 hr.2.1 hr.2.2.1)
  · intro h n hn y hy _ hz
    apply (outward_iff hn hy hz p q).mpr
    have hle : penalty n y ≤ penalty 12 r := by
      rcases unique_maximum hr hn hy hz with ⟨rfl, rfl⟩ | hlt
      · exact le_rfl
      · exact hlt.le
    exact (mul_le_mul_of_nonneg_left hle hq).trans_lt h

end Schubert
