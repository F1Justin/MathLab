module

public import SchubertSharp
public import Mathlib.Tactic.Choose

@[expose] public section

/-!
The same constant is sharp for strict motion into the next interval between
free nodes. This is a statement about a family of actual polynomials.
-/

open Finset
noncomputable section
namespace Schubert

def blend (n : ℕ) (p q : ℝ) (b : ℕ) : ℝ :=
  catCount n b + p * (catCount n b - catCount (n - 1) b) +
    q * (catCount n b - catCount (n - 2) b -
      (if b = 0 then 0 else catCount (n - 2) (b - 1)))

theorem blend_zero (n : ℕ) (p q : ℝ) : blend n p q 0 = 1 := by
  simp [blend, cat_zero]

theorem blend_eval {n : ℕ} (hn : 3 ≤ n) (p q y : ℝ) :
    motzkin n (blend n p q) y = A n y + twoTimes n p q y := by
  obtain ⟨m, rfl⟩ : ∃ m : ℕ, n = m + 2 := ⟨n - 2, by omega⟩
  let M := (m + 2) / 2
  have hs : (∑ b ∈ range (M + 1), if b = 0 then 0 else term m (b - 1) y) =
      free catCount m y := by
    rw [sum_range_succ']
    simp only [Nat.succ_ne_zero, ite_false, Nat.add_sub_cancel, ite_true, add_zero]
    exact term_sum m M y (by omega)
  let row (b : ℕ) := term (m + 2) b y +
    p * (term (m + 2) b y - y * term (m + 1) b y) +
    q * (term (m + 2) b y - y ^ 2 * term m b y -
      (y ^ 2 - 1) / 4 * (if b = 0 then 0 else term m (b - 1) y))
  have hsum : motzkin (m + 2) (blend (m + 2) p q) y = ∑ b ∈ range (M + 1), row b := by
    apply sum_congr rfl
    intro b _
    unfold row blend
    rw [show m + 2 - 1 = m + 1 by omega, Nat.add_sub_cancel,
      ← lift_term (m + 1), ← lift_two, ← lift_shift, term]
    ring
  rw [hsum]
  unfold row twoTimes A
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum]
  rw [hs, term_sum (m + 2) _ _ (by omega), term_sum (m + 1) _ _ (by omega),
    term_sum m _ _ (by omega), show m + 2 - 1 = m + 1 by omega, Nat.add_sub_cancel]
  ring

/-- The intervals are open. Endpoints include the largest test point 1. -/
def MovesRight (n : ℕ) (a : ℕ → ℝ) : Prop :=
  ∀ x, Nodes catCount n x → ∀ i < n / 2,
    ∃ y, x (i + 1) < y ∧ y < x i ∧ motzkin n a y = 0

theorem moves_right_excludes {n : ℕ} {a : ℕ → ℝ} (h0 : a 0 = 1) (h : MovesRight n a)
    {x : ℕ → ℝ} (hx : Nodes catCount n x) {z : ℝ} (hz : 0 < z)
    (hu : z ≤ x (n / 2)) (hv : motzkin n a z = 0) : False := by
  let m := n / 2
  choose! t ht using h x hx
  have gt (i : ℕ) (hi : i < m) : x m < t i := by
    rcases (show i + 1 ≤ m from hi).eq_or_lt with he | he
    · rw [← he]
      exact (ht i hi).1
    · exact (hx.frame.strict he (by omega)).trans (ht i hi).1
  have ordered (i j : ℕ) (hij : i < j) (hj : j < m) : t j < t i := by
    have hi : i < m := hij.trans hj
    apply (ht j hj).2.1.trans_le
    rcases (show i + 1 ≤ j from hij).eq_or_lt with he | he
    · rw [← he]
      exact (ht i hi).1.le
    · exact ((hx.frame.strict he (by omega)).trans (ht i hi).1).le
  have inj : Set.InjOn t (↑(range m) : Set ℕ) := by
    intro i hi j hj e
    rcases lt_trichotomy i j with hij | hij | hij
    · exact False.elim ((ordered i j hij (mem_range.mp hj)).ne e.symm)
    · exact hij
    · exact False.elim ((ordered j i hij (mem_range.mp hi)).ne e)
  let s := (range m).image t
  have fresh : z ∉ s := by
    intro hs
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hs
    exact (gt i (mem_range.mp hi)).not_ge hu
  have bound : (insert z s).card ≤ m := by
    apply at_most_half n a h0
    intro y hy
    rcases mem_insert.mp hy with rfl | hy
    · have hm : 0 < m := by
        by_contra! bad
        have he : n / 2 = 0 := Nat.eq_zero_of_le_zero bad
        rw [he, hx.frame.top] at hu
        have ha : motzkin n a y = y ^ n := by
          simp [motzkin, he, h0]
        rw [ha] at hv
        exact (pow_ne_zero n hz.ne') hv
      have htop := hx.frame.strict (i := 0) hm (by omega)
      rw [hx.frame.top] at htop
      exact ⟨hz, hu.trans_lt htop, hv⟩
    · obtain ⟨i, hi, rfl⟩ := mem_image.mp hy
      have h' := mem_range.mp hi
      exact ⟨(hz.trans_le hu).trans (gt i h'),
        (ht i h').2.1.trans_le (hx.frame.le_one (by omega)), (ht i h').2.2⟩
  rw [card_insert_of_notMem fresh] at bound
  unfold s at bound
  rw [card_image_of_injOn inj, card_range] at bound
  omega

theorem moves_of_sign {n : ℕ} (a : ℕ → ℝ) (h0 : a 0 = 1)
    (hs : ∀ y, 0 < y → y < 1 → A n y = 0 → 0 < -A (n - 1) y * motzkin n a y) :
    MovesRight n a ∧ SimpleNegative (zPoly n a) n := by
  have signs (x : ℕ → ℝ) (hx : Nodes catCount n x) (i : ℕ) (hi : i ≤ n / 2) :
      0 < (-1 : ℝ) ^ i * motzkin n a (x i) := by
    cases i with
    | zero => simp [hx.frame.top, motzkin_one, h0]
    | succ i =>
      obtain ⟨hl, hu⟩ := hx.frame.inside (i := i) hi
      have pos := hs _ hl hu (hx.zeros i hi)
      have prev := hx.prev i hi
      change 0 < _ * A (n - 1) (x (i + 1)) at prev
      rw [pow_succ, mul_neg_one]
      have hsq := sq_pos_of_ne_zero (no_common_zero n _ (hx.zeros i hi))
      apply pos_of_mul_pos_right _ hsq.le
      linarith only [mul_pos pos prev]
  have pair (x : ℕ → ℝ) (hx : Nodes catCount n x) (i : ℕ) (hi : i < n / 2) :
      motzkin n a (x (i + 1)) * motzkin n a (x i) < 0 := by
    have h := mul_pos (signs x hx (i + 1) hi) (signs x hx i hi.le)
    rw [mul_mul_mul_comm, pow_succ, mul_right_comm ((-1 : ℝ) ^ i) (-1), ← pow_add] at h
    have e : Even (i + i) := ⟨i, rfl⟩
    rw [e.neg_one_pow] at h
    linarith only [h]
  constructor
  · intro x hx i hi
    have step := hx.frame.step i hi.le
    have hc := (motzkin_continuous n a).continuousOn (s := Set.Icc (x (i + 1)) (x i))
    have h : ∃ y ∈ Set.Ioo (x (i + 1)) (x i), motzkin n a y = 0 := by
      rcases mul_neg_iff.mp (pair x hx i hi) with h | h
      · exact intermediate_value_Ioo' step.le hc ⟨h.2, h.1⟩
      · exact intermediate_value_Ioo step.le hc ⟨h.1, h.2⟩
    obtain ⟨y, hy, hz⟩ := h
    exact ⟨y, hy.1, hy.2, hz⟩
  · obtain ⟨x, hx⟩ := jacobi_nodes n
    let m := n / 2
    refine root_count _ n (degree_bound n a) _ (motzkin_continuous n a)
      ((motzkin_one n a).trans h0) (fun _ h _ => motzkin_transform _ _ h)
      (motzkin_parity _ _) (fun i => x (m - i)) ?_ ?_ ?_
    · exact (congrArg x (Nat.sub_self m)).trans hx.frame.top
    · intro i hi
      rw [show m - i = m - (i + 1) + 1 by omega]
      have h : m - (i + 1) < n / 2 := by omega
      exact ⟨(hx.frame.inside h).1, hx.frame.step _ h.le⟩
    · intro i hi
      right
      rw [show m - i = m - (i + 1) + 1 by omega]
      exact pair x hx _ (by omega)

end Schubert
