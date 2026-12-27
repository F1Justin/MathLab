module

public import SchubertFive

@[expose] public section

/-! Each of the five ranks is independently necessary even if every
other rank is tested. We give one nonnegative ray for each omitted rank. -/

noncomputable section
namespace Schubert.Joint

def bonus : ℕ → ℝ
  | 4 => 1
  | 6 => 7 / 10
  | 8 => 2 / 5
  | 10 => 3 / 20
  | _ => 0

theorem bonus_nonneg {n : ℕ} (ha : Active n) : 0 ≤ bonus n := by
  rcases ha with rfl | rfl | rfl | rfl | rfl <;> norm_num [bonus]

theorem ray_pos {n : ℕ} (ha : Active n) : 0 < barrier n (upper n) 1 (bonus n) := by
  rcases ha with rfl | rfl | rfl | rfl | rfl <;>
    norm_num [barrier, penalty, scale, upper, leftDigit, bonus]

set_option maxHeartbeats 1200000 in
theorem separated {m n : ℕ} (ha : Active n) (hb : Active m) (diff : m ≠ n) :
    barrier m (lower m) 1 (bonus n) < barrier n (upper n) 1 (bonus n) := by
  rcases ha with rfl | rfl | rfl | rfl | rfl <;>
    rcases hb with rfl | rfl | rfl | rfl | rfl <;>
      first | contradiction | norm_num [barrier, penalty, scale, lower, upper, leftDigit, bonus]

theorem enclose {n : ℕ} (ha : Active n) {h : ℝ} (hh : 0 ≤ h) :
    barrier n (upper n) 1 h ≤ cut n 1 h ∧ cut n 1 h ≤ barrier n (lower n) 1 h := by
  obtain ⟨lo, hi⟩ := brackets ha
  have hn := (active_info ha).1
  have a : 0 ≤ 1 + h / 5 := by positivity
  have b : 0 ≤ lower n := by unfold lower; positivity
  have l := mul_le_mul_of_nonneg_left (penalty_anti hn (first hn).1.le hi.le) a
  have u := mul_le_mul_of_nonneg_left (penalty_anti hn b lo.le) a
  unfold cut barrier
  constructor <;> linarith only [l, u]

theorem expose {n : ℕ} (ha : Active n) :
    0 < cut n 1 (bonus n) ∧ ∀ m, 3 ≤ m → m ≠ n → cut m 1 (bonus n) < cut n 1 (bonus n) := by
  have hh := bonus_nonneg ha
  have hi := (enclose ha hh).1
  have pos := (ray_pos ha).trans_le hi
  have lt (m : ℕ) (hb : Active m) (diff : m ≠ n) :
      cut m 1 (bonus n) < cut n 1 (bonus n) :=
    (enclose hb hh).2.trans_lt ((separated ha hb diff).trans_le hi)
  refine ⟨pos, fun m hm diff => ?_⟩
  by_cases hb : Active m
  · exact lt m hb diff
  apply inactive pos.le zero_le_one hh (by positivity) _ hm hb
  intro k hk
  by_cases e : k = n
  · rw [e]
  · exact (lt k hk e).le

theorem indispensable {n : ℕ} (ha : Active n) :
    ∃ p h : ℝ, 0 < p ∧ 0 ≤ h ∧
      motzkin n (coeff n p 1 h) (r n) = 0 ∧ ¬MovesRight n (coeff n p 1 h) ∧
      ∀ m, 3 ≤ m → m ≠ n → MovesRight m (coeff m p 1 h) := by
  obtain ⟨hn, he⟩ := active_info ha
  obtain ⟨hp, only⟩ := expose ha
  have hh := bonus_nonneg ha
  refine ⟨cut n 1 (bonus n), bonus n, hp, hh, contact hn rfl, ?_,
    fun m hm diff => (forward hm zero_le_one hh (only m hm diff)).1⟩
  rw [even_iff hn he hp.le zero_le_one hh]
  exact lt_irrefl _

end Schubert.Joint
