module

public import SchubertJoint

@[expose] public section

/-! In each even rank a failed strict inequality gives an actual zero
between the origin and the smallest free node, including the node at equality. -/

noncomputable section
namespace Schubert.Joint

theorem at_origin {n : ℕ} (hn : 3 ≤ n) (p q h : ℝ) :
    motzkin n (coeff n p q h) 0 =
      A n 0 * (1 + p + (q + h) * (3 * ((n : ℝ) - 2) / (4 * (n - 1)))) := by
  rw [eval hn]
  obtain ⟨m, rfl⟩ : ∃ m : ℕ, n = m + 2 := ⟨n - 2, by omega⟩
  have recu := jacobi_step m 0
  have den : (m : ℝ) + 1 ≠ 0 := by positivity
  have link : free catCount m 0 =
      -((m : ℝ) + 4) * free catCount (m + 2) 0 / (m + 1) := by
    rw [eq_div_iff den]
    linarith only [recu]
  unfold twoTimes A
  rw [Nat.add_sub_cancel, link]
  push_cast
  rw [show (m : ℝ) + 2 - 1 = m + 1 by ring]
  field_simp
  ring

theorem backward {n : ℕ} (hn : 3 ≤ n) (he : 2 * (n / 2) = n)
    {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h) (low : p < cut n q h) :
    ∃ x, 0 < x ∧ x < r n ∧ motzkin n (coeff n p q h) x = 0 := by
  let f (x : ℝ) := (-1 : ℝ) ^ (n / 2) * motzkin n (coeff n p q h) x
  have left : 0 < f 0 := by
    unfold f
    rw [at_origin hn, ← mul_assoc]
    have a := jacobi_recurrence.center (n / 2)
    rw [he] at a
    apply mul_pos a
    have hn' : (3 : ℝ) ≤ n := by exact_mod_cast hn
    have h1 : 0 < (n : ℝ) - 1 := by linarith only [hn']
    have h2 : 0 < (n : ℝ) - 2 := by linarith only [hn']
    positivity
  obtain ⟨hr, _, hz, prev⟩ := first hn
  have right : f (r n) < 0 := by
    have bad : -A (n - 1) (r n) * motzkin n (coeff n p q h) (r n) < 0 := by
      rw [nodal hn hz]
      exact mul_neg_of_pos_of_neg
        (mul_pos hr (sq_pos_of_ne_zero (no_common_zero n _ hz))) (sub_neg.mpr low)
    have e : (-1 : ℝ) ^ (n / 2) * (-1 : ℝ) ^ (n / 2) = 1 := by
      rw [← pow_add]
      exact (show Even (n / 2 + n / 2) from ⟨n / 2, rfl⟩).neg_one_pow
    apply neg_of_mul_neg_right _ prev.le
    unfold f
    rw [mul_mul_mul_comm, e, one_mul]
    exact bad
  have hc : Continuous f := continuous_const.mul (motzkin_continuous _ _)
  obtain ⟨x, hx, hz'⟩ := intermediate_value_Ioo' hr.le hc.continuousOn
    (show (0 : ℝ) ∈ Set.Ioo (f (r n)) (f 0) from ⟨right, left⟩)
  exact ⟨x, hx.1, hx.2, (mul_eq_zero.mp hz').resolve_left (by simp)⟩

theorem even_iff {n : ℕ} (hn : 3 ≤ n) (he : 2 * (n / 2) = n)
    {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h) :
    MovesRight n (coeff n p q h) ↔ cut n q h < p := by
  refine ⟨fun move => ?_, fun high => (forward hn hq hh high).1⟩
  by_contra! low
  rcases low.eq_or_lt with eq | lt
  · exact moves_right_excludes (coeff_zero _ _ _ _) move (nodes n)
      (first hn).1 le_rfl (contact hn eq)
  · obtain ⟨x, hx, hu, hz⟩ := backward hn he hp hq hh lt
    exact moves_right_excludes (coeff_zero _ _ _ _) move (nodes n) hx hu.le hz

end Schubert.Joint
