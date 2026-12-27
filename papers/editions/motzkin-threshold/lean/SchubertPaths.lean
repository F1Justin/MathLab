module

public import SchubertCatalan

@[expose] public section

/-! Finite sets of words. A path starts at height k, never goes below zero,
uses b up-steps and ends at zero after n steps. The state k = 0 gives excursions. -/

open Finset
namespace Schubert.Excursion

inductive Step where
  | level
  | up
  | down
  deriving DecidableEq

abbrev Word := List Step

def prefixStep (s : Step) (X : Finset Word) : Finset Word := X.image (List.cons s)

theorem card_prefix (s : Step) (X : Finset Word) : (prefixStep s X).card = X.card :=
  card_image_of_injective X fun _ _ e => (List.cons.inj e).2

theorem separate {s t : Step} (hne : s ≠ t) (X Y : Finset Word) :
    Disjoint (prefixStep s X) (prefixStep t Y) := by
  rw [Finset.disjoint_left]
  intro w hw hw'
  obtain ⟨u, _, hu⟩ := mem_image.mp hw
  obtain ⟨v, _, hv⟩ := mem_image.mp hw'
  exact hne (List.cons.inj (hu.trans hv.symm)).1

theorem sizes (X Y Z : Finset Word) :
    (prefixStep .level X ∪ prefixStep .up Y ∪ prefixStep .down Z).card =
      X.card + Y.card + Z.card := by
  have hd : Disjoint (prefixStep .level X ∪ prefixStep .up Y) (prefixStep .down Z) := by
    rw [Finset.disjoint_left]
    intro w hw hv
    rcases mem_union.mp hw with h | h
    · exact Finset.disjoint_left.mp (separate (by decide : Step.level ≠ .down) X Z) h hv
    · exact Finset.disjoint_left.mp (separate (by decide : Step.up ≠ .down) Y Z) h hv
  rw [card_union_of_disjoint hd,
    card_union_of_disjoint (separate (by decide : Step.level ≠ .up) X Y),
    card_prefix, card_prefix, card_prefix]

def paths : ℕ → ℕ → ℕ → Finset Word
  | 0, k, b => if k = 0 ∧ b = 0 then {[]} else ∅
  | n + 1, k, b =>
    prefixStep .level (paths n k b) ∪
    prefixStep .up (if b = 0 then ∅ else paths n (k + 1) (b - 1)) ∪
    prefixStep .down (if k = 0 then ∅ else paths n (k - 1) b)

/-- Legal words are described without reference to their enumeration. -/
def legal : ℕ → ℕ → Word → Prop
  | k, b, [] => k = 0 ∧ b = 0
  | k, b, .level :: w => legal k b w
  | k, b, .up :: w => b ≠ 0 ∧ legal (k + 1) (b - 1) w
  | k, b, .down :: w => k ≠ 0 ∧ legal (k - 1) b w

theorem mem_paths (n k b : ℕ) (w : Word) :
    w ∈ paths n k b ↔ w.length = n ∧ legal k b w := by
  induction n generalizing k b w with
  | zero =>
    rw [paths]
    split_ifs with h
    · cases w <;> simp [legal, h]
    · cases w <;> simp [legal, h]
  | succ n ih =>
    cases w with
    | nil => simp [paths, prefixStep]
    | cons s w =>
      cases s <;> by_cases hk : k = 0 <;> by_cases hb : b = 0 <;>
        simp [paths, hk, hb, prefixStep, legal, ih]

noncomputable section

def ways (n k b : ℕ) : ℝ := (paths n k b).card

theorem ways_step (n k b : ℕ) :
    ways (n + 1) k b = ways n k b +
      (if b = 0 then 0 else ways n (k + 1) (b - 1)) +
      (if k = 0 then 0 else ways n (k - 1) b) := by
  unfold ways
  rw [paths, sizes]
  by_cases hk : k = 0 <;> by_cases hb : b = 0 <;> simp [hk, hb]

theorem impossible (n k b : ℕ) (hlt : n < 2 * b + k) : ways n k b = 0 := by
  induction n generalizing b k with
  | zero =>
    have bad : ¬(k = 0 ∧ b = 0) := by omega
    simp [ways, paths, bad]
  | succ n ih =>
    have up : (if b = 0 then 0 else ways n (k + 1) (b - 1)) = 0 := by
      split_ifs with h
      · rfl
      · exact ih _ _ (by omega)
    have down : (if k = 0 then 0 else ways n (k - 1) b) = 0 := by
      split_ifs with h
      · rfl
      · exact ih _ _ (by omega)
    rw [ways_step, ih k b (by omega), up, down, add_zero, add_zero]

end
end Schubert.Excursion
