module

public import Deletion
public import Forbidden

@[expose] public section

/-!
# Recurrences on induced paths

The indexing parameter of front is the number of vertices. In particular
front p 0 is empty, as needed when the forbidden path has order three.
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V R : Type*} [DecidableEq V] {G : SimpleGraph V} {p : ℕ → V} {m n : ℕ}

def front (p : ℕ → V) (k : ℕ) : Finset V := (range k).image p

@[simp] theorem mem_front {x : V} {k : ℕ} :
    x ∈ front p k ↔ ∃ i < k, p i = x := by
  simp only [front, mem_image, mem_range]

@[simp] theorem front_zero (p : ℕ → V) : front p 0 = ∅ := by simp [front]

@[simp] theorem front_one (p : ℕ → V) : front p 1 = {p 0} := by simp [front]

omit [DecidableEq V] in
theorem Induced.iff_eq (hp : Induced G p n) {i j : ℕ} (hi : i ≤ n) (hj : j ≤ n) :
    p i = p j ↔ i = j := ⟨hp.1 _ _ hi hj, congrArg p⟩

theorem Induced.last_erase (hp : Induced G p n) :
    (front p (n+1)).erase (p n) = front p n := by
  ext x
  rw [mem_erase, mem_front, mem_front]
  constructor
  · rintro ⟨hne, i, hi, rfl⟩
    exact ⟨i, by have h : i ≠ n := fun h => hne (congrArg p h); omega, rfl⟩
  · rintro ⟨i, hi, rfl⟩
    exact ⟨fun h => hi.ne (hp.1 _ _ hi.le le_rfl h), i, by omega, rfl⟩

theorem Induced.last_exterior (hp : Induced G p (n+1)) :
    exterior G (front p (n+2)) {p (n+1)} = front p n := by
  ext x
  rw [exterior_one, mem_front, mem_front]
  constructor
  · rintro ⟨⟨i, hi, rfl⟩, hne, hn⟩
    have hi' : i ≠ n+1 := fun h => hne (congrArg p h)
    rw [hp.2 (n+1) i le_rfl (by omega)] at hn
    exact ⟨i, by omega, rfl⟩
  · rintro ⟨i, hi, rfl⟩
    refine ⟨⟨i, by omega, rfl⟩, ?_, ?_⟩
    · rw [Ne, hp.iff_eq (by omega) le_rfl]
      omega
    · rw [hp.2 (n+1) i le_rfl (by omega)]
      omega

/-- Delete the last vertex of a path on n+2 vertices. -/
theorem Induced.end_recurrence [CommSemiring R] (hp : Induced G p (n+1)) (w : V → R) :
    indSum G (front p (n+2)) w =
      indSum G (front p (n+1)) w + w (p (n+1)) * indSum G (front p n) w := by
  have h : p (n+1) ∈ front p (n+2) := mem_front.mpr ⟨_, by omega, rfl⟩
  rw [indSum_delete G w h, hp.last_erase, hp.last_exterior]

def backward (p : ℕ → V) (m i : ℕ) : V := p (2*m+2-i)

omit [DecidableEq V] in
theorem Induced.backward (hp : Induced G p (2*m+2)) :
    Induced G (InducedPaths.backward p m) (2*m+2) := hp.reverse

theorem Induced.center_erase (hp : Induced G p (2*m+2)) :
    (front p (2*m+3)).erase (p (m+1)) =
      front p (m+1) ∪ front (InducedPaths.backward p m) (m+1) := by
  ext x
  simp only [mem_erase, mem_front, mem_union, InducedPaths.backward]
  constructor
  · rintro ⟨hne, i, hi, rfl⟩
    have h : i ≠ m+1 := fun e => hne (congrArg p e)
    by_cases hl : i < m+1
    · exact .inl ⟨i, hl, rfl⟩
    · exact .inr ⟨2*m+2-i, by omega, congrArg p (by omega)⟩
  · rintro (⟨i, hi, rfl⟩ | ⟨i, hi, rfl⟩)
    · refine ⟨?_, i, by omega, rfl⟩
      rw [Ne, hp.iff_eq (by omega) (by omega)]
      omega
    · refine ⟨?_, 2*m+2-i, by omega, rfl⟩
      rw [Ne, hp.iff_eq (by omega) (by omega)]
      omega

theorem Induced.center_exterior (hp : Induced G p (2*m+2)) :
    exterior G (front p (2*m+3)) {p (m+1)} =
      front p m ∪ front (InducedPaths.backward p m) m := by
  ext x
  simp only [exterior_one, mem_front, mem_union, InducedPaths.backward]
  constructor
  · rintro ⟨⟨i, hi, rfl⟩, hne, hn⟩
    have h : i ≠ m+1 := fun e => hne (congrArg p e)
    rw [hp.2 (m+1) i (by omega) (by omega)] at hn
    by_cases hl : i < m
    · exact .inl ⟨i, hl, rfl⟩
    · exact .inr ⟨2*m+2-i, by omega, congrArg p (by omega)⟩
  · rintro (⟨i, hi, rfl⟩ | ⟨i, hi, rfl⟩)
    · refine ⟨⟨i, by omega, rfl⟩, ?_, ?_⟩
      · rw [Ne, hp.iff_eq (by omega) (by omega)]
        omega
      · rw [hp.2 (m+1) i (by omega) (by omega)]
        omega
    · refine ⟨⟨2*m+2-i, by omega, rfl⟩, ?_, ?_⟩
      · rw [Ne, hp.iff_eq (by omega) (by omega)]
        omega
      · rw [hp.2 (m+1) (2*m+2-i) (by omega) (by omega)]
        omega

theorem Induced.separate [CommSemiring R] (hp : Induced G p (2*m+2))
    (w : V → R) {k : ℕ} (hk : k ≤ m+1) :
    indSum G (front p k ∪ front (InducedPaths.backward p m) k) w =
      indSum G (front p k) w * indSum G (front (InducedPaths.backward p m) k) w := by
  apply indSum_union
  · apply disjoint_left.mpr
    intro x hx hy
    obtain ⟨i, hi, rfl⟩ := mem_front.mp hx
    obtain ⟨j, hj, he⟩ := mem_front.mp hy
    have := hp.1 (2*m+2-j) i (by omega) (by omega) he
    omega
  · intro x hx y hy
    obtain ⟨i, hi, rfl⟩ := mem_front.mp hx
    obtain ⟨j, hj, rfl⟩ := mem_front.mp hy
    unfold InducedPaths.backward
    rw [hp.2 i (2*m+2-j) (by omega) (by omega)]
    omega

/-- The centre deletion identity used in the perturbation proof. -/
theorem Induced.center_recurrence [CommSemiring R] (hp : Induced G p (2*m+2)) (w : V → R) :
    indSum G (front p (2*m+3)) w =
      indSum G (front p (m+1)) w * indSum G (front (InducedPaths.backward p m) (m+1)) w +
      w (p (m+1)) *
        (indSum G (front p m) w * indSum G (front (InducedPaths.backward p m) m) w) := by
  have h : p (m+1) ∈ front p (2*m+3) := mem_front.mpr ⟨_, by omega, rfl⟩
  rw [indSum_delete G w h, hp.center_erase, hp.center_exterior, hp.separate w le_rfl,
    hp.separate w (Nat.le_succ m)]


end InducedPaths
