module

public import SchubertJoint

@[expose] public section

/-! Short rational brackets for the five relevant nodes. The lower
bound uses a uniform interval exclusion, the upper bound one sign probe. -/

noncomputable section
namespace Schubert.Joint

def Active (n : ℕ) : Prop := n = 4 ∨ n = 6 ∨ n = 8 ∨ n = 10 ∨ n = 12

theorem active_info {n : ℕ} (ha : Active n) : 3 ≤ n ∧ 2 * (n / 2) = n := by
  unfold Active at ha
  omega

def leftDigit : ℕ → ℕ
  | 4 => 2852
  | 6 => 2092
  | 8 => 1652
  | 10 => 1365
  | _ => 1163

def lower (n : ℕ) : ℝ := (leftDigit n : ℝ) / 10000
def upper (n : ℕ) : ℝ := ((leftDigit n : ℝ) + 1) / 10000

theorem probes {n : ℕ} (ha : Active n) :
    (-1 : ℝ) ^ (n / 2) * A n (upper n) < 0 := by
  rcases ha with rfl | rfl | rfl | rfl | rfl <;>
    norm_num [upper, leftDigit, A, free, motzkin, Finset.sum_range_succ, catCount, Nat.factorial]

theorem brackets {n : ℕ} (ha : Active n) : lower n < r n ∧ r n < upper n := by
  obtain ⟨hn, he⟩ := active_info ha
  obtain ⟨hr, _, hz, _⟩ := first hn
  constructor
  · by_contra! h
    have guard : 0 < (Guard.test (leftDigit n ^ 2) 100000000 (n / 2)).1 := by
      rcases ha with rfl | rfl | rfl | rfl | rfl <;> decide +kernel
    have h2 := pow_le_pow_left₀ hr.le h 2
    unfold lower at h2
    have le : ((100000000 : ℕ) : ℝ) * r n ^ 2 ≤ ((leftDigit n ^ 2 : ℕ) : ℝ) := by
      push_cast
      linarith only [h2]
    exact Guard.no_root hr le guard hz
  · have left := jacobi_recurrence.center (n / 2)
    rw [he] at left
    have hi : 0 < upper n := by unfold upper; positivity
    have hc := (continuous_const (y := (-1 : ℝ) ^ (n / 2))).mul (free_cont catCount n)
    obtain ⟨x, hx, hzero⟩ := intermediate_value_Ioo' hi.le hc.continuousOn
      (show (0 : ℝ) ∈ Set.Ioo ((-1 : ℝ) ^ (n / 2) * A n (upper n))
        ((-1 : ℝ) ^ (n / 2) * A n 0) from ⟨probes ha, left⟩)
    change (-1 : ℝ) ^ (n / 2) * A n x = 0 at hzero
    have hax : A n x = 0 := (mul_eq_zero.mp hzero).resolve_left
      (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero))
    exact (least hx.1 hax).trans_lt hx.2

theorem positive_penalty {n : ℕ} (ha : Active n) : 0 < penalty n (r n) := by
  have hn := (active_info ha).1
  have hu : 0 < penalty n (upper n) := by
    rcases ha with rfl | rfl | rfl | rfl | rfl <;> norm_num [penalty, upper, leftDigit]
  exact hu.trans_le (penalty_anti hn (first hn).1.le (brackets ha).2.le)

end Schubert.Joint
