module

public import SchubertEven
public import SchubertProbes

@[expose] public section

/-! The simultaneous bonus leaves exactly five candidate ranks. -/

noncomputable section
namespace Schubert.Joint

theorem scale_lt {m n : ℕ} (hm : 3 ≤ m) (hlt : m < n) : scale n < scale m := by
  have lo : (3 : ℝ) ≤ m := by exact_mod_cast hm
  have hi : (m : ℝ) < n := by exact_mod_cast hlt
  unfold scale
  rw [div_lt_div_iff₀ (by linarith only [lo, hi]) (by linarith only [lo])]
  linarith only [hi]

theorem cut_lt {m n : ℕ} (hm : 3 ≤ m) (hlt : m < n)
    (hd : penalty n (r n) < penalty m (r m)) {q h : ℝ}
    (hq : 0 ≤ q) (hh : 0 ≤ h) (nz : 0 < q + h) : cut n q h < cut m q h := by
  have a := mul_lt_mul_of_pos_left hd (show 0 < q + h / 5 by linarith only [hq, nz])
  have b := mul_le_mul_of_nonneg_left (scale_lt hm hlt).le hh
  unfold cut barrier
  linarith only [a, b]

theorem tail {n : ℕ} (hn : 12 < n) {q h : ℝ} (hq : 0 ≤ q) (hh : 0 ≤ h)
    (nz : 0 < q + h) : cut n q h < cut 12 q h := by
  have high : 3 ≤ n := by omega
  apply cut_lt (by decide : 3 ≤ 12) hn _ hq hh nz
  have sep := rank_separation high (by omega) (first high).1 (first high).2.2.1
  exact sep.trans (threshold_bounds (first_of_nodes (nodes 12))).1

theorem even_odd_nodes {n : ℕ} (_hn : 3 ≤ n) (he : 2 * (n / 2) = n) :
    r n ≤ r (n + 1) := by
  obtain ⟨hr, _, _, prev⟩ := first (n := n + 1) (by omega)
  by_contra! lt
  have gap := (nodes n).gaps (n / 2) le_rfl (r (n + 1))
    (by rw [(nodes n).frame.bottom]; exact hr) lt
  rw [show (n + 1) / 2 = n / 2 by omega, Nat.add_sub_cancel, mul_neg] at prev
  change 0 < _ * A n (r (n + 1)) at gap
  exact (not_lt_of_ge gap.le) (neg_pos.mp prev)

theorem odd_cut {n : ℕ} (ha : Active n) {q h : ℝ} (hq : 0 ≤ q) (hh : 0 ≤ h)
    (nz : 0 < q + h) : cut (n + 1) q h < cut n q h := by
  obtain ⟨hn, he⟩ := active_info ha
  have comp := penalty_anti (n := n + 1) (by omega) (first hn).1.le (even_odd_nodes hn he)
  apply cut_lt hn (Nat.lt_succ_self n) _ hq hh nz
  apply comp.trans_lt
  have eq (k : ℕ) : penalty k (r n) = scale k * ((1 - 5 * r n ^ 2) / 4) := by
    unfold penalty scale
    simp only [div_eq_mul_inv, mul_inv_rev]
    ring
  have pos := positive_penalty ha
  rw [eq] at pos
  have hn' : (3 : ℝ) ≤ n := by exact_mod_cast hn
  have ha' : 0 ≤ scale n :=
    div_nonneg (by positivity) (by linarith only [hn'])
  rw [eq, eq]
  exact mul_lt_mul_of_pos_right (scale_lt hn (Nat.lt_succ_self n))
    (pos_of_mul_pos_right pos ha')

theorem three (q h : ℝ) : cut 3 q h = -q - h / 2 := by
  obtain ⟨hr, _, hz, _⟩ := first (n := 3) (by decide)
  have eq : r 3 * (7 * r 3 ^ 2 - 3) = 0 := by
    norm_num [A, free, motzkin, Finset.sum_range_succ, catCount, Nat.factorial] at hz
    linarith only [hz]
  have h2 := (mul_eq_zero.mp eq).resolve_left hr.ne'
  have hd : penalty 3 (r 3) = -1 := by
    norm_num [penalty]
    linarith only [h2]
  unfold cut barrier
  rw [hd]
  norm_num [scale]
  ring

def Five (p q h : ℝ) : Prop := ∀ n, Active n → cut n q h < p

theorem inactive {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h)
    (nz : 0 < q + h) (weak : ∀ m, Active m → cut m q h ≤ p)
    {n : ℕ} (hn : 3 ≤ n) (skip : ¬Active n) : cut n q h < p := by
  by_cases ht : 12 < n
  · exact (tail ht hq hh nz).trans_le (weak 12 (by unfold Active; omega))
  by_cases he : n = 3
  · rw [he, three]
    linarith only [hp, hq, nz]
  have ha : Active (n - 1) := by unfold Active at skip ⊢; omega
  have yes := (odd_cut ha hq hh nz).trans_le (weak _ ha)
  rwa [show n - 1 + 1 = n by omega] at yes

theorem all_cuts {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h)
    (tests : Five p q h) {n : ℕ} (hn : 3 ≤ n) : cut n q h < p := by
  by_cases ha : Active n
  · exact tests n ha
  rcases (add_nonneg hq hh).eq_or_lt with he | nz
  · have q0 : q = 0 := by linarith only [he, hq, hh]
    have h0 : h = 0 := by linarith only [he, hq, hh]
    simpa [q0, h0, cut, barrier] using tests 4 (Or.inl rfl)
  · exact inactive hp hq hh nz (fun m hm => (tests m hm).le) hn ha

theorem five_ranks {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h) :
    (∀ n, Active n → MovesRight n (coeff n p q h)) ↔ Five p q h := by
  exact forall_congr' fun n => forall_congr' fun ha =>
    even_iff (active_info ha).1 (active_info ha).2 hp hq hh

theorem five_iff {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h) :
    (∀ n, 3 ≤ n → MovesRight n (coeff n p q h)) ↔ Five p q h := by
  constructor
  · intro all
    exact (five_ranks hp hq hh).mp fun n ha => all n (active_info ha).1
  · exact fun tests _ hn => (forward hn hq hh (all_cuts hp hq hh tests hn)).1

theorem five_negative {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h)
    (tests : Five p q h) (n : ℕ) (hn : 3 ≤ n) :
    SimpleNegative (zPoly n (coeff n p q h)) n :=
  (forward hn hq hh (all_cuts hp hq hh tests hn)).2

end Schubert.Joint
