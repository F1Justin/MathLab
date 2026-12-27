module

public import Traversal
public import PhaseIdentity

@[expose] public section

/-!
# Threshold words on a path or cycle

This file handles the wrap-around issue for a spanning path in a cycle.
Two edges of opposite index parity cannot together span a cycle with
one closing edge deleted. They therefore occur in an induced subpath.
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {P : Finset V} {p : ℕ → V} {n : ℕ}

/-- All strict level crossings along an induced path have the same parity.
An endpoint equal to the threshold makes that edge a non-crossing. -/
def Levels (G : SimpleGraph V) (f : V → ℝ) : Prop :=
  ∀ r, PathParity G (fun v => f v - r)

def high (f : V → ℝ) (r : ℝ) (v : V) : ℝ := if r < f v then 1 else 0

def Cuts (G : SimpleGraph V) (w : V → ℝ) : Prop :=
  ∀ (p : ℕ → V) (n : ℕ), Induced G p n →
    ∀ i j, i < n → j < n → w (p i) ≠ w (p (i+1)) →
      w (p j) ≠ w (p (j+1)) → i % 2 = j % 2

theorem Levels.neg {f : V → ℝ} (h : Levels G f) : Levels G (fun v => -f v) := by
  have flip (x y r : ℝ) : Cross 0 (-x - r) (-y - r) → Cross 0 (x - -r) (y - -r) := by
    rw [cross_shift, cross_shift]
    rintro (⟨h₁, h₂⟩ | ⟨h₁, h₂⟩)
    · exact .inr ⟨by linarith, by linarith⟩
    · exact .inl ⟨by linarith, by linarith⟩
  intro r p n hp i j hi hj ci cj
  exact h (-r) p n hp i j hi hj (flip _ _ _ ci) (flip _ _ _ cj)

private theorem lift_switch {f : V → ℝ} {x y : V} {r : ℝ}
    (h : high f r x ≠ high f r y) :
    ∃ u > r, ∀ s, r < s → s < u → Cross 0 (f x - s) (f y - s) := by
  by_cases hx : r < f x
  · have hy : f y ≤ r := le_of_not_gt (fun k => h (by simp [high, hx, k]))
    exact ⟨f x, hx, fun _ hs hs' => (cross_shift _ _ _).mpr (.inr ⟨hy.trans_lt hs, hs'⟩)⟩
  · have hy : r < f y := by
      by_contra k
      exact h (by simp [high, hx, k])
    exact ⟨f y, hy, fun _ hs hs' =>
      (cross_shift _ _ _).mpr (.inl ⟨(le_of_not_gt hx).trans_lt hs, hs'⟩)⟩

theorem Levels.cuts {f : V → ℝ} (h : Levels G f) (r : ℝ) : Cuts G (high f r) := by
  intro p n hp i j hi hj ci cj
  obtain ⟨u, hu, hu'⟩ := lift_switch ci
  obtain ⟨v, hv, hv'⟩ := lift_switch cj
  obtain ⟨s, hs, hs'⟩ := exists_between (lt_min hu hv)
  exact h s p n hp i j hi hj (hu' s hs (lt_min_iff.mp hs').1)
    (hv' s hs (lt_min_iff.mp hs').2)

/-- On the non-switch parity, pairs cancel. Only uncovered endpoints
survive, and if both survive they have opposite colour. -/
private theorem cancel_pairs (g : ℕ → ℝ) (a n : ℕ)
    (h : ∀ i < n, i % 2 = a % 2 → g (i + 1) = - g i) :
    ∑ i ∈ range (n + 1), g i =
      (if a % 2 = 1 then g 0 else 0) + if n % 2 = a % 2 then g n else 0 := by
  induction n with
  | zero =>
    rw [sum_range_succ, sum_range_zero, zero_add]
    by_cases h₀ : a % 2 = 1
    · rw [ite_eq_left h₀, ite_eq_right (show 0 % 2 ≠ a % 2 by omega), add_zero]
    · rw [ite_eq_right h₀, ite_eq_left (show 0 % 2 = a % 2 by omega), zero_add]
  | succ n ih =>
    rw [sum_range_succ, ih (fun i hi => h i (by omega))]
    by_cases h₀ : n % 2 = a % 2
    · rw [ite_eq_left h₀, ite_eq_right (show (n + 1) % 2 ≠ a % 2 by omega),
        h n (by omega) h₀]
      ring
    · rw [ite_eq_right h₀, ite_eq_left (show (n + 1) % 2 = a % 2 by omega), add_zero]

variable [DecidableEq V] {q : Duo V}

def colour (q : Duo V) (x : V) : ℝ :=
  (if x ∈ q.1 then 1 else 0) - (if x ∈ q.2 then 1 else 0)

theorem colour_bound (q : Duo V) (x : V) : |colour q x| ≤ 1 := by
  unfold colour
  split <;> split <;> norm_num

theorem adj_colour (hq : q ∈ covers G P) {x y : V}
    (hx : x ∈ P) (hy : y ∈ P) (he : G.Adj x y) :
    colour q y = - colour q x ∧ colour q x ≠ 0 := by
  rcases adj_other hq hx hy he with ⟨a,b,c,d⟩ | ⟨a,b,c,d⟩ <;>
    norm_num [colour, a, b, c, d]

theorem TracePath.colours (hp : TracePath G P p n) (hq : q ∈ covers G P)
    (i : ℕ) (hi : i ≤ n) :
    colour q (p i) = if i % 2 = 0 then colour q (p 0) else - colour q (p 0) := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [(adj_colour hq (hp.mem i (by omega)) (hp.mem (i+1) hi) (hp.edge i hi)).1,
      ih (by omega)]
    split <;> split <;> first | rfl | exact neg_neg _ | omega

theorem TracePath.odd_of_close (hp : TracePath G P p n) (hq : q ∈ covers G P)
    (he : G.Adj (p 0) (p n)) : n % 2 = 1 := by
  obtain ⟨hc, hn⟩ := adj_colour hq (hp.mem 0 (Nat.zero_le _)) (hp.mem n le_rfl) he
  by_contra h
  rw [hp.colours hq n le_rfl, ite_eq_left (show n % 2 = 0 by omega)] at hc
  exact hn (by linarith only [hc])

theorem TracePath.cut_parity (hp : TracePath G P p n) (ht : Thin G P)
    (hq : q ∈ covers G P) {w : V → ℝ} (hw : Cuts G w)
    {i j : ℕ} (hi : i < n) (hj : j < n) (ci : w (p i) ≠ w (p (i+1)))
    (cj : w (p j) ≠ w (p (j+1))) : i % 2 = j % 2 := by
  by_contra hne
  let a := min i j
  let k := max i j + 1 - a
  have ha : a ≤ i ∧ a ≤ j := ⟨min_le_left _ _, min_le_right _ _⟩
  have hb : a + k ≤ n := by unfold k a; omega
  have hk : k % 2 = 0 := by unfold k a; omega
  have hok : k < n ∨ ¬ G.Adj (p 0) (p n) := by
    by_cases he : G.Adj (p 0) (p n)
    · have := hp.odd_of_close hq he
      exact .inl (by omega)
    · exact .inr he
  have e₁ : w (p (a + (i - a))) ≠ w (p (a + (i - a + 1))) := by
    rwa [← Nat.add_assoc, Nat.add_sub_of_le ha.1]
  have e₂ : w (p (a + (j - a))) ≠ w (p (a + (j - a + 1))) := by
    rwa [← Nat.add_assoc, Nat.add_sub_of_le ha.2]
  have h := hw _ _ (hp.slice ht a k hb hok) (i - a) (j - a)
    (by unfold k; omega) (by unfold k; omega) e₁ e₂
  omega

theorem gap_eq_colour (q : Duo V) (f : V → ℝ) :
    gap f q = ∑ x ∈ carrier q, colour q x * f x := by
  have ha : (carrier q).filter (· ∈ q.1) = q.1 := by ext; simp [carrier]
  have hb : (carrier q).filter (· ∈ q.2) = q.2 := by ext; simp [carrier]
  simp only [colour, sub_mul, ite_mul, one_mul, zero_mul, sum_sub_distrib, ← sum_filter, ha, hb,
    gap]

theorem TracePath.gap (hp : TracePath G P p n) (hv : visited p n = P)
    (hq : q ∈ covers G P) (f : V → ℝ) :
    InducedPaths.gap f q = ∑ i ∈ range (n+1), colour q (p i) * f (p i) := by
  rw [gap_eq_colour, (mem_covers.mp hq).2, ← hv]
  unfold visited
  exact sum_image (fun i hi j hj he => hp.inj i j
    (Nat.le_of_lt_succ (mem_range.mp hi)) (Nat.le_of_lt_succ (mem_range.mp hj)) he)

/-- The disparity between the two colour classes in a high-level set
is at most one, for all connected induced two-colourable pieces. -/
theorem gap_cut_le_one (hg : ClawFree G) (hc : Linked G P) (hq : q ∈ covers G P)
    {w : V → ℝ} (hw : Cuts G w) (hb : ∀ x, w x = 0 ∨ w x = 1) :
    |gap w q| ≤ 1 := by
  have ht := thin_of_cover hg hq
  obtain ⟨p, n, hp, hv⟩ := exists_spanning_trace hc ht
  let g := fun i => colour q (p i) * w (p i)
  have gb (i : ℕ) : |g i| ≤ 1 := by
    rcases hb (p i) with h | h
    · simp [g, h]
    · simpa [g, h] using colour_bound q (p i)
  have exists_a : ∃ a : ℕ, ∀ i < n, i % 2 = a % 2 → w (p i) = w (p (i+1)) := by
    by_cases h : ∃ j < n, w (p j) ≠ w (p (j+1))
    · obtain ⟨j, hj, cj⟩ := h
      refine ⟨j+1, ?_⟩
      intro i hi he
      by_contra ci
      have := hp.cut_parity ht hq hw hi hj ci cj
      omega
    · exact ⟨0, fun i hi _ => Classical.byContradiction fun ci => h ⟨i, hi, ci⟩⟩
  obtain ⟨a, ha⟩ := exists_a
  have cancel (i : ℕ) (hi : i < n) (he : i % 2 = a % 2) : g (i+1) = -g i := by
    unfold g
    rw [(adj_colour hq (hp.mem i hi.le) (hp.mem (i+1) hi) (hp.edge i hi)).1,
      ha i hi he, neg_mul]
  rw [hp.gap hv hq]
  change |∑ i ∈ range (n + 1), g i| ≤ 1
  rw [cancel_pairs g a n cancel]
  split
  · next haa =>
    split
    · next he =>
      have hn : n % 2 ≠ 0 := by omega
      unfold g
      rw [hp.colours hq n le_rfl, ite_eq_right hn]
      rcases hb (p 0) with h₀ | h₀ <;> rcases hb (p n) with h₁ | h₁ <;>
        simp [h₀, h₁, colour_bound]
    · simpa using gb 0
  · split
    · simpa using gb n
    · norm_num


end InducedPaths
