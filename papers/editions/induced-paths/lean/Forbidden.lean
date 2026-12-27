module

public import PathForms
public import Mathlib.Data.Nat.Find

@[expose] public section

/-!
# Extracting the forbidden odd path

There are no graph hypotheses besides simplicity: a failure of parity
has an induced witness with two equal endpoint signs and the opposite
sign at all 2m+1 internal vertices.
-/

namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {p : ℕ → V} {n : ℕ}

theorem Induced.slice (hp : Induced G p n) (a k : ℕ) (hak : a + k ≤ n) :
    Induced G (fun i => p (a + i)) k := by
  constructor
  · intro i j hi hj he
    exact Nat.add_left_cancel (hp.1 _ _ (by omega) (by omega) he)
  · intro i j hi hj
    rw [hp.2 (a + i) (a + j) (by omega) (by omega)]
    omega

theorem Induced.reverse (hp : Induced G p n) :
    Induced G (fun i => p (n - i)) n := by
  constructor
  · intro i j hi hj he
    have hx := hp.1 (n - i) (n - j) (by omega) (by omega) he
    omega
  · intro i j hi hj
    rw [hp.2 (n - i) (n - j) (by omega) (by omega)]
    omega

def Signs (s : V → ℝ) : Prop := ∀ v, s v = 1 ∨ s v = -1

theorem Signs.nonzero {s : V → ℝ} (hs : Signs s) (x : V) : s x ≠ 0 := by
  rcases hs x with h | h <;> rw [h] <;> norm_num

theorem Signs.cross_iff {s : V → ℝ} (hs : Signs s) (x y : V) :
    Cross 0 (s x) (s y) ↔ s x ≠ s y := by
  rcases hs x with h | h <;> rcases hs y with k | k <;> rw [h, k] <;> norm_num [Cross]

theorem Signs.neg_of_ne {s : V → ℝ} (hs : Signs s) {x y : V}
    (hne : s x ≠ s y) : s y = -s x := by
  rcases hs x with h | h <;> rcases hs y with k | k <;> rw [h, k] at hne ⊢ <;> norm_num at *

def Forbidden (G : SimpleGraph V) (s : V → ℝ) : Prop :=
  ∃ (p : ℕ → V) (m : ℕ), Induced G p (2 * m + 2) ∧
    s (p (2 * m + 2)) = s (p 0) ∧
    ∀ i, 0 < i → i < 2 * m + 2 → s (p i) = -s (p 0)

private theorem adjacent_switches {f : ℕ → ℝ} {i j n : ℕ} (hi : i < n) (hj : j < n)
    (ci : f i ≠ f (i + 1)) (cj : f j ≠ f (j + 1)) (hne : i % 2 ≠ j % 2) :
    ∃ a d, d % 2 = 1 ∧ a + d < n ∧ f a ≠ f (a + 1) ∧
      f (a + d) ≠ f (a + d + 1) ∧ ∀ k, a < k → k ≤ a + d → f k = f (a + 1) := by
  classical
  let bad (d : ℕ) := d % 2 = 1 ∧ ∃ a, a + d < n ∧ f a ≠ f (a + 1) ∧
    f (a + d) ≠ f (a + d + 1)
  have exists_bad : ∃ d, bad d := by
    rcases le_total i j with h | h
    · refine ⟨j - i, by omega, i, by omega, ci, ?_⟩
      rwa [Nat.add_sub_of_le h]
    · refine ⟨i - j, by omega, j, by omega, cj, ?_⟩
      rwa [Nat.add_sub_of_le h]
  let d := Nat.find exists_bad
  have hmin : ∀ e < d, ¬ bad e := fun _ he => Nat.find_min exists_bad he
  obtain ⟨hd, a, ha, ca, cb⟩ : bad d := Nat.find_spec exists_bad
  have flat (k : ℕ) (hk : a < k) (hk' : k < a + d) : f k = f (k + 1) := by
    by_contra ck
    by_cases h : (k - a) % 2 = 1
    · apply hmin (k - a) (by omega)
      refine ⟨h, a, by omega, ca, ?_⟩
      rwa [Nat.add_sub_of_le hk.le]
    · apply hmin (a + d - k) (by omega)
      refine ⟨by omega, k, by omega, ck, ?_⟩
      rwa [Nat.add_sub_of_le hk'.le]
  refine ⟨a, d, hd, ha, ca, cb, ?_⟩
  intro k hk hk'
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases h : k = a
    · rw [h]
    · exact (flat k (by omega) (by omega)).symm.trans (ih (by omega) (by omega))

theorem forbidden_of_failure {s : V → ℝ} (hs : Signs s) (h : ¬ PathParity G s) :
    Forbidden G s := by
  simp only [PathParity, not_forall] at h
  obtain ⟨p, n, hp, i, j, hi, hj, ci, cj, hne⟩ := h
  obtain ⟨a, d, hd, ha, ca, cb, flat⟩ :=
    adjacent_switches (f := fun k => s (p k)) hi hj
      ((hs.cross_iff _ _).mp ci) ((hs.cross_iff _ _).mp cj) hne
  let m := d / 2
  have hm : 2 * m + 2 = d + 1 := by unfold m; omega
  refine ⟨fun k => p (a + k), m, hp.slice a _ (by omega), ?_, ?_⟩
  · change s (p (a + (2 * m + 2))) = s (p a)
    rw [hm, ← Nat.add_assoc, hs.neg_of_ne cb,
      flat (a + d) (by omega) le_rfl, hs.neg_of_ne ca, neg_neg]
  · intro k hk hk'
    exact (flat (a + k) (by omega) (by omega)).trans (hs.neg_of_ne ca)

theorem Forbidden.failure {s : V → ℝ} (h : Forbidden G s) (hs : Signs s) :
    ¬ PathParity G s := by
  obtain ⟨p, m, hp, he, hi⟩ := h
  intro hpar
  have h₁ : s (p 0) ≠ s (p (0 + 1)) := by
    rw [hi (0 + 1) (by omega) (by omega)]
    exact fun h => hs.nonzero (p 0) (by linarith)
  have h₂ : s (p (2 * m + 1)) ≠ s (p (2 * m + 1 + 1)) := by
    rw [hi _ (by omega) (by omega), he]
    exact fun h => hs.nonzero (p 0) (by linarith)
  have hf := hpar p _ hp 0 (2 * m + 1) (by omega) (by omega)
    ((hs.cross_iff _ _).mpr h₁) ((hs.cross_iff _ _).mpr h₂)
  omega

theorem forbidden_iff_failure (G : SimpleGraph V) (s : V → ℝ) (hs : Signs s) :
    Forbidden G s ↔ ¬ PathParity G s :=
  ⟨fun h => h.failure hs, forbidden_of_failure hs⟩


end InducedPaths
