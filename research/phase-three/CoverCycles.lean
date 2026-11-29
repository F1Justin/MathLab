import Std

/-! Prefix and cycle separation for CRT prescriptions, with the escape digit
represented by none. A word with n escapes encodes exponent n+1. -/
namespace CoverCycles

def word {α : Type} (label : α) : Nat → List (Option α)
  | 0 => [some label]
  | n+1 => none :: word label n

def compatible {α : Type} : List α → List α → Prop
  | [], _ => True
  | _, [] => True
  | a::as, b::bs => a = b ∧ compatible as bs

theorem prefix_separates {α : Type} (i j : α) (n m : Nat)
    (h : compatible (word i n) (word j m)) : n = m ∧ i = j := by
  induction n generalizing m with
  | zero =>
    cases m <;> simp_all [word, compatible]
  | succ n ih =>
    cases m with
    | zero => simp [word, compatible] at h
    | succ m =>
      have tail : compatible (word i n) (word j m) := h.2
      obtain ⟨hm, hj⟩ := ih m tail
      exact ⟨congrArg Nat.succ hm, hj⟩

def walk {α : Type} (next : α → α) (start : α) : Nat → α
  | 0 => start
  | n+1 => next (walk next start n)

structure Cycle (α : Type) where
  member : α → Prop
  next : α → α
  closed : ∀ x, member x → member (next x)
  reaches : ∀ x y, member x → member y → ∃ n, walk next x n = y

theorem orbit_in_other {α : Type} (S T : Cycle α)
    (agree : ∀ x, S.member x → T.member x → S.next x = T.next x)
    (x : α) (hs : S.member x) (ht : T.member x) (n : Nat) :
    S.member (walk S.next x n) ∧ T.member (walk S.next x n) := by
  induction n with
  | zero => exact ⟨hs, ht⟩
  | succ n ih =>
    constructor
    · exact S.closed _ ih.1
    · change T.member (S.next (walk S.next x n))
      rw [agree _ ih.1 ih.2]
      exact T.closed _ ih.2

theorem compatible_supports {α : Type} (S T : Cycle α) (e f : α → Nat)
    (overlap : ∃ x, S.member x ∧ T.member x)
    (matchAt : ∀ x, S.member x → T.member x →
      compatible (word (S.next x) (e x)) (word (T.next x) (f x))) :
    (∀ y, S.member y ↔ T.member y) ∧ (∀ y, S.member y → e y = f y) := by
  obtain ⟨x, hs, ht⟩ := overlap
  have agree := fun y sy ty => (prefix_separates _ _ _ _ (matchAt y sy ty)).2
  have same : ∀ y, S.member y ↔ T.member y := by
    intro y
    constructor
    · intro sy
      obtain ⟨n, hn⟩ := S.reaches x y hs sy
      exact hn ▸ (orbit_in_other S T agree x hs ht n).2
    · intro ty
      obtain ⟨n, hn⟩ := T.reaches x y ht ty
      exact hn ▸ (orbit_in_other T S (fun z tz sz => (agree z sz tz).symm) x ht hs n).2
  exact ⟨same, fun y sy => (prefix_separates _ _ _ _ (matchAt y sy ((same y).mp sy))).1⟩

#print axioms prefix_separates
#print axioms compatible_supports
end CoverCycles
