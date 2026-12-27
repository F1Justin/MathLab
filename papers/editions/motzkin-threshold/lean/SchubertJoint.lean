module

public import SchubertExtremum

@[expose] public section

/-!
Simultaneous positivity at times one and two. At a free node the three
normalized contributions are the first three rows of Fang (2026), table (5),
with the second row reduced by the first. We work from the factorial sums.
-/

open Finset
noncomputable section
namespace Schubert.Joint

def coeff (n : ℕ) (p q h : ℝ) (b : ℕ) : ℝ :=
  blend n p q b + h * (catCount n b - catCount (n - 1) b -
    (if b = 0 then 0 else catCount (n - 2) (b - 1)))

theorem coeff_zero (n : ℕ) (p q h : ℝ) : coeff n p q h 0 = 1 := by
  simp [coeff, blend_zero, cat_zero]

theorem eval {n : ℕ} (hn : 3 ≤ n) (p q h y : ℝ) :
    motzkin n (coeff n p q h) y = A n y + twoTimes n p q y +
      h * (A n y - y * A (n - 1) y - (y ^ 2 - 1) / 4 * A (n - 2) y) := by
  obtain ⟨m, rfl⟩ : ∃ m : ℕ, n = m + 2 := ⟨n - 2, by omega⟩
  let M := (m + 2) / 2
  have hs : (∑ b ∈ range (M + 1), if b = 0 then 0 else term m (b - 1) y) =
      free catCount m y := by
    rw [sum_range_succ']
    simp only [Nat.succ_ne_zero, ite_false, Nat.add_sub_cancel, ite_true, add_zero]
    exact term_sum m M y (by omega)
  rw [← blend_eval hn]
  let row (b : ℕ) := term (m + 2) b y - y * term (m + 1) b y -
    (y ^ 2 - 1) / 4 * (if b = 0 then 0 else term m (b - 1) y)
  have hsum : motzkin (m + 2) (coeff (m + 2) p q h) y =
      motzkin (m + 2) (blend (m + 2) p q) y + h * ∑ b ∈ range (M + 1), row b := by
    unfold motzkin
    rw [mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro b _
    unfold row coeff
    rw [show m + 2 - 1 = m + 1 by omega, Nat.add_sub_cancel,
      ← lift_term (m + 1), ← lift_shift, term]
    ring
  rw [hsum]
  unfold row A
  simp only [sum_sub_distrib, ← mul_sum]
  rw [hs, term_sum (m + 2) _ _ (by omega), term_sum (m + 1) _ _ (by omega),
    show m + 2 - 1 = m + 1 by omega, Nat.add_sub_cancel]

def scale (n : ℕ) : ℝ := (2 * (n : ℝ) + 1) / (n - 1)

def barrier (n : ℕ) (y q h : ℝ) : ℝ :=
  (q + h / 5) * penalty n y + h * scale n / 5 - h

theorem nodal {n : ℕ} (hn : 3 ≤ n) {y : ℝ} (hz : A n y = 0) (p q h : ℝ) :
    -A (n - 1) y * motzkin n (coeff n p q h) y =
      y * A (n - 1) y ^ 2 * (p - barrier n y q h) := by
  rw [eval hn, hz, zero_add, mul_add, nodal_identity hn hz]
  obtain ⟨m, rfl⟩ : ∃ m : ℕ, n = m + 2 := ⟨n - 2, by omega⟩
  have recu := jacobi_step m y
  change free catCount (m + 2) y = 0 at hz
  rw [hz, mul_zero] at recu
  have den : (m : ℝ) + 1 ≠ 0 := by positivity
  have link : free catCount m y =
      (2 * (m : ℝ) + 5) * y * free catCount (m + 1) y / (m + 1) := by
    rw [eq_div_iff den]
    linarith only [recu]
  unfold barrier penalty scale A
  rw [show m + 2 - 1 = m + 1 by omega, Nat.add_sub_cancel, link]
  push_cast
  rw [show (m : ℝ) + 2 - 1 = m + 1 by ring]
  field_simp
  ring

def mesh (n : ℕ) : ℕ → ℝ := Classical.choose (jacobi_nodes n)

theorem nodes (n : ℕ) : Nodes catCount n (mesh n) := Classical.choose_spec (jacobi_nodes n)

def r (n : ℕ) : ℝ := mesh n (n / 2)

theorem first {n : ℕ} (hn : 3 ≤ n) :
    0 < r n ∧ r n < 1 ∧ A n (r n) = 0 ∧ 0 < (-1 : ℝ) ^ (n / 2) * -A (n - 1) (r n) := by
  have hm : n / 2 - 1 < n / 2 := by omega
  have e : n / 2 = n / 2 - 1 + 1 := by omega
  have hi := (nodes n).frame.inside (i := n / 2 - 1) hm
  unfold r A
  rw [e]
  refine ⟨hi.1, hi.2, (nodes n).zeros _ hm, ?_⟩
  rw [pow_succ, mul_neg_one, neg_mul_neg]
  exact (nodes n).prev _ hm

theorem least {n : ℕ} {y : ℝ} (hy : 0 < y) (hz : A n y = 0) : r n ≤ y := by
  by_contra! lt
  have bad := (nodes n).gaps (n / 2) le_rfl y (by rw [(nodes n).frame.bottom]; exact hy) lt
  change 0 < _ * A n y at bad
  rw [hz, mul_zero] at bad
  exact lt_irrefl _ bad

def cut (n : ℕ) (q h : ℝ) : ℝ := barrier n (r n) q h

theorem penalty_anti {n : ℕ} (hn : 3 ≤ n) {x y : ℝ} (hx : 0 ≤ x) (xy : x ≤ y) :
    penalty n y ≤ penalty n x := by
  have hn' : (3 : ℝ) ≤ n := by exact_mod_cast hn
  unfold penalty
  apply div_le_div_of_nonneg_right _ (by linarith only [hn'])
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  linarith only [pow_le_pow_left₀ hx xy 2]

theorem forward {n : ℕ} (hn : 3 ≤ n) {p q h : ℝ} (hq : 0 ≤ q) (hh : 0 ≤ h)
    (high : cut n q h < p) :
    MovesRight n (coeff n p q h) ∧ SimpleNegative (zPoly n (coeff n p q h)) n := by
  apply moves_of_sign _ (coeff_zero n p q h)
  intro y hy _ hz
  rw [nodal hn hz]
  apply mul_pos (mul_pos hy (sq_pos_of_ne_zero (no_common_zero n y hz)))
  apply sub_pos.mpr
  have le := mul_le_mul_of_nonneg_left (penalty_anti hn (first hn).1.le (least hy hz))
    (show 0 ≤ q + h / 5 by positivity)
  unfold cut barrier at high
  unfold barrier
  linarith only [le, high]

theorem contact {n : ℕ} (hn : 3 ≤ n) {p q h : ℝ} (eq : p = cut n q h) :
    motzkin n (coeff n p q h) (r n) = 0 := by
  have hz := (first hn).2.2.1
  have value := nodal hn hz p q h
  unfold cut at eq
  rw [sub_eq_zero.mpr eq, mul_zero] at value
  exact (mul_eq_zero.mp value).resolve_left (neg_ne_zero.mpr (no_common_zero n (r n) hz))

end Schubert.Joint
