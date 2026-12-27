module

public import Mathlib.Data.List.Nodup
public import Mathlib.Data.List.Basic

@[expose] public section

/-!
# Odd cyclic gaps as two-state walks

A mask selects the positions marked true. The condition Paired consumes
each unselected position in an adjacent pair. Starting just after any
selected position, this is exactly an even number of unselected positions
before each subsequent selection, including the cyclic return.
-/

namespace Gale.Diagram

def masks : ℕ → List (List Bool)
  | 0 => [[]]
  | n+1 => (masks n).map (true :: ·) ++ (masks n).map (false :: ·)

theorem masks_complete (m : List Bool) (n : ℕ) : m ∈ masks n ↔ m.length = n := by
  induction n generalizing m with
  | zero => simp [masks]
  | succ n ih =>
    cases m with
    | nil => simp [masks]
    | cons b m => cases b <;> simp [masks,ih]

theorem masks_nodup (n : ℕ) : (masks n).Nodup := by
  induction n with
  | zero => simp [masks]
  | succ n ih =>
    rw [masks]
    refine (ih.map (f := (true :: ·)) (by intro a b h; exact (List.cons.inj h).2)).append
      (ih.map (f := (false :: ·)) (by intro a b h; exact (List.cons.inj h).2)) ?_
    intro m h₁ h₂
    obtain ⟨a,_,rfl⟩ := List.mem_map.mp h₁
    simp at h₂

inductive Paired : List Bool → Prop
  | nil : Paired []
  | selected {m} : Paired m → Paired (true :: m)
  | omitted {m} : Paired m → Paired (false :: false :: m)

/-- Cut immediately after one selected position. All omitted positions
come in pairs between consecutive selected positions, including across
the original cut. An empty selection is excluded. -/
def Admissible (m : List Bool) : Prop := ∃ a b, m = a ++ true :: b ∧ Paired (b ++ a)

def walk (s : Bool) : List Bool → Option Bool
  | [] => some s
  | true :: m => if s then walk true m else none
  | false :: m => walk (!s) m

private theorem walk_append (s t : Bool) (a b : List Bool) :
    walk s (a ++ b) = some t ↔ ∃ r : Bool, walk s a = some r ∧ walk r b = some t := by
  induction a generalizing s with
  | nil => simp [walk]
  | cons k a ih => cases k <;> cases s <;> simp [walk,ih]

private theorem walk_selection (s t : Bool) (a b : List Bool) :
    walk s (a ++ true :: b) = some t ↔ walk s a = some true ∧ walk true b = some t := by
  rw [walk_append]
  constructor
  · rintro ⟨r,h₁,h₂⟩
    cases r with
    | false => simp [walk] at h₂
    | true => exact ⟨h₁,h₂⟩
  · rintro ⟨h₁,h₂⟩
    exact ⟨true,h₁,h₂⟩

private theorem paired_of_walk (m : List Bool) (h : walk true m = some true) : Paired m := by
  match m with
  | [] => exact .nil
  | true :: l => exact .selected (paired_of_walk l h)
  | [false] => simp [walk] at h
  | false :: true :: l => simp [walk] at h
  | false :: false :: l => exact .omitted (paired_of_walk l h)

theorem paired_iff (m : List Bool) : Paired m ↔ walk true m = some true := by
  refine ⟨?_,paired_of_walk m⟩
  intro h
  induction h with
  | nil => rfl
  | selected _ ih => exact ih
  | omitted _ ih => exact ih

private theorem odd_closed_nonempty (m : List Bool) (ho : m.length % 2 = 1)
    (s : Bool) (h : walk s m = some s) : true ∈ m := by
  match m with
  | [] => simp at ho
  | true :: _ => simp
  | [false] => cases s <;> simp [walk] at h
  | false :: true :: _ => simp
  | false :: false :: l =>
    have hl : l.length % 2 = 1 := by simp only [List.length_cons] at ho; omega
    have he : walk s l = some s := by simpa [walk] using h
    exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (odd_closed_nonempty l hl s he))

theorem admissible_iff (m : List Bool) (ho : m.length % 2 = 1) :
    Admissible m ↔ walk true m = some true ∨ walk false m = some false := by
  constructor
  · rintro ⟨a,b,rfl,h⟩
    obtain ⟨s,hs,ht⟩ := (walk_append true true b a).mp ((paired_iff _).mp h)
    have hc := (walk_selection s s a b).mpr ⟨ht,hs⟩
    cases s with
    | false => exact .inr hc
    | true => exact .inl hc
  · have aux (s : Bool) (h : walk s m = some s) : Admissible m := by
      obtain ⟨a,b,rfl⟩ := List.mem_iff_append.mp (odd_closed_nonempty m ho s h)
      obtain ⟨h₁,h₂⟩ := (walk_selection s s a b).mp h
      exact ⟨a,b,rfl,(paired_iff _).mpr ((walk_append _ _ _ _).mpr ⟨s,h₂,h₁⟩)⟩
    exact fun h => h.elim (aux true) (aux false)

theorem unique_walk (m : List Bool) (ho : m.length % 2 = 1)
    (ht : walk true m = some true) (hf : walk false m = some false) : False := by
  obtain ⟨a,b,rfl⟩ := List.mem_iff_append.mp (odd_closed_nonempty m ho true ht)
  have h₁ := ((walk_selection true true a b).mp ht).2
  have h₂ := ((walk_selection false false a b).mp hf).2
  rw [h₁] at h₂
  contradiction

end Gale.Diagram
