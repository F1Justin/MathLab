module

public import PairSplit

@[expose] public section

/-!
# A spanning path for a connected two-colourable piece

A claw-free graph covered by two independent sets has degree at most
two. In any finite connected graph of degree at most two a longest
simple path visits every vertex. Its only possible chord joins the two
endpoints.
-/

noncomputable section
open scoped Classical
open Finset
namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {P : Finset V}
  {p : ℕ → V} {n : ℕ}

/-- At most two neighbours within P. -/
def Thin (G : SimpleGraph V) (P : Finset V) : Prop :=
  ∀ x ∈ P, ∀ y ∈ P, ∀ z ∈ P, ∀ u ∈ P,
    G.Adj x y → G.Adj x z → G.Adj x u → y ≠ z → u = y ∨ u = z

section
variable [DecidableEq V] {q : Duo V}

theorem adj_other (hq : q ∈ covers G P) {x y : V}
    (hx : x ∈ P) (hy : y ∈ P) (he : G.Adj x y) :
    (x ∈ q.1 ∧ x ∉ q.2 ∧ y ∈ q.2 ∧ y ∉ q.1) ∨
    (x ∈ q.2 ∧ x ∉ q.1 ∧ y ∈ q.1 ∧ y ∉ q.2) := by
  obtain ⟨hq', hc⟩ := mem_covers.mp hq
  obtain ⟨ha, hb⟩ := mem_pairs.mp hq'
  have fa := (mem_choices.mp ha).2
  have fb := (mem_choices.mp hb).2
  rw [← hc] at hx hy
  rcases mem_union.mp hx with h | h
  · have k : y ∉ q.1 := fun hy' => fa x h y hy' he
    have h' := (mem_union.mp hy).resolve_left k
    exact .inl ⟨h, fun hx' => fb x hx' y h' he, h', k⟩
  · have k : y ∉ q.2 := fun hy' => fb x h y hy' he
    have h' := (mem_union.mp hy).resolve_right k
    exact .inr ⟨h, fun hx' => fa x hx' y h' he, h', k⟩

theorem thin_of_cover (hg : ClawFree G) (hq : q ∈ covers G P) : Thin G P := by
  intro x hx y hy z hz u hu e₁ e₂ e₃ hne
  by_cases h : u = y
  · exact .inl h
  by_cases k : u = z
  · exact .inr k
  obtain ⟨ha, hb⟩ := mem_pairs.mp (mem_covers.mp hq).1
  have noclique (a b : V) (ha' : a ∈ P) (hb' : b ∈ P)
      (ea : G.Adj x a) (eb : G.Adj x b) : ¬ G.Adj a b := by
    rcases adj_other hq hx ha' ea with h₁ | h₁ <;>
      rcases adj_other hq hx hb' eb with h₂ | h₂
    · exact (mem_choices.mp hb).2 a h₁.2.2.1 b h₂.2.2.1
    · exact (h₁.2.1 h₂.1).elim
    · exact (h₁.2.1 h₂.1).elim
    · exact (mem_choices.mp ha).2 a h₁.2.2.1 b h₂.2.2.1
  rcases hg x y z u e₁ e₂ e₃ hne (Ne.symm h) (Ne.symm k) with e | e | e
  · exact (noclique _ _ hy hz e₁ e₂ e).elim
  · exact (noclique _ _ hy hu e₁ e₃ e).elim
  · exact (noclique _ _ hz hu e₂ e₃ e).elim

end

/-- A simple path in the specified vertex set, chords allowed. -/
structure TracePath (G : SimpleGraph V) (P : Finset V) (p : ℕ → V) (n : ℕ) : Prop where
  mem : ∀ i ≤ n, p i ∈ P
  inj : ∀ i j, i ≤ n → j ≤ n → p i = p j → i = j
  edge : ∀ i < n, G.Adj (p i) (p (i + 1))

theorem TracePath.reverse (h : TracePath G P p n) :
    TracePath G P (fun i => p (n - i)) n := by
  constructor
  · exact fun i _ => h.mem _ (Nat.sub_le _ _)
  · intro i j hi hj he
    have hx := h.inj (n - i) (n - j) (by omega) (by omega) he
    omega
  · intro i hi
    have he := (h.edge (n - (i + 1)) (by omega)).symm
    rwa [show n - (i + 1) + 1 = n - i by omega] at he

theorem TracePath.interior (h : TracePath G P p n) (ht : Thin G P)
    {i : ℕ} (hi : 0 < i) (hi' : i < n) {y : V} (hy : y ∈ P) (he : G.Adj (p i) y) :
    y = p (i - 1) ∨ y = p (i + 1) := by
  have hprev := (h.edge (i - 1) (by omega)).symm
  rw [Nat.sub_add_cancel hi] at hprev
  apply ht _ (h.mem i hi'.le) _ (h.mem (i - 1) (by omega))
    _ (h.mem (i + 1) hi') _ hy hprev (h.edge i hi') he
  intro hEq
  have := h.inj (i - 1) (i + 1) (by omega) hi' hEq
  omega

theorem TracePath.chord (h : TracePath G P p n) (ht : Thin G P)
    {i j : ℕ} (hi : i ≤ n) (hj : j ≤ n) (he : G.Adj (p i) (p j)) :
    i + 1 = j ∨ j + 1 = i ∨ (i = 0 ∧ j = n) ∨ (j = 0 ∧ i = n) := by
  have step (a b : ℕ) (ha : 0 < a ∧ a < n) (hb : b ≤ n)
      (e : G.Adj (p a) (p b)) : a + 1 = b ∨ b + 1 = a := by
    rcases h.interior ht ha.1 ha.2 (h.mem b hb) e with e' | e'
    · have := h.inj b (a - 1) hb (by omega) e'
      omega
    · have := h.inj b (a + 1) hb ha.2 e'
      omega
  have hne : i ≠ j := fun hij => he.ne (congrArg p hij)
  by_cases h₁ : 0 < i ∧ i < n
  · have := step i j h₁ hj he
    omega
  by_cases h₂ : 0 < j ∧ j < n
  · have := step j i h₂ hi he.symm
    omega
  omega

/-- A subpath is induced unless it includes both endpoints and they
are adjacent. -/
theorem TracePath.slice (h : TracePath G P p n) (ht : Thin G P)
    (a k : ℕ) (hak : a + k ≤ n)
    (hok : k < n ∨ ¬ G.Adj (p 0) (p n)) :
    Induced G (fun i => p (a + i)) k := by
  constructor
  · intro i j hi hj he
    exact Nat.add_left_cancel (h.inj _ _ (by omega) (by omega) he)
  · intro i j hi hj
    change G.Adj (p (a + i)) (p (a + j)) ↔ _
    constructor
    · intro he
      rcases h.chord ht (i := a + i) (j := a + j) (by omega) (by omega) he with e | e | e | e
      · omega
      · omega
      · rw [e.1, e.2] at he
        exact (hok.resolve_left (by omega) he).elim
      · rw [e.1, e.2] at he
        exact (hok.resolve_left (by omega) he.symm).elim
    · rintro (rfl | rfl)
      · rw [← Nat.add_assoc]
        exact h.edge _ (by omega)
      · rw [← Nat.add_assoc]
        exact (h.edge _ (by omega)).symm

section
variable [DecidableEq V]

def visited (p : ℕ → V) (n : ℕ) : Finset V := (range (n + 1)).image p

@[simp] theorem mem_visited {x : V} :
    x ∈ visited p n ↔ ∃ i ≤ n, p i = x := by
  simp only [visited, mem_image, mem_range, Nat.lt_succ_iff]

theorem TracePath.visited_subset (h : TracePath G P p n) : visited p n ⊆ P := by
  intro x hx
  obtain ⟨i, hi, rfl⟩ := mem_visited.mp hx
  exact h.mem i hi

theorem TracePath.card (h : TracePath G P p n) : (visited p n).card = n + 1 := by
  have hi : Set.InjOn p (↑(range (n + 1)) : Set ℕ) := by
    intro i hii j hjj he
    exact h.inj i j (Nat.le_of_lt_succ (mem_range.mp hii))
      (Nat.le_of_lt_succ (mem_range.mp hjj)) he
  exact (card_image_of_injOn hi).trans (card_range _)

theorem TracePath.append (h : TracePath G P p n) {y : V} (hy : y ∈ P)
    (hy' : y ∉ visited p n) (he : G.Adj (p n) y) :
    TracePath G P (fun i => if i ≤ n then p i else y) (n + 1) := by
  constructor
  · intro i _
    split
    · exact h.mem _ (by assumption)
    · exact hy
  · intro i j hi hj hij
    split at hij <;> split at hij
    · exact h.inj _ _ (by assumption) (by assumption) hij
    · exact (hy' (mem_visited.mpr ⟨_, by assumption, hij⟩)).elim
    · exact (hy' (mem_visited.mpr ⟨_, by assumption, hij.symm⟩)).elim
    · omega
  · intro i hi
    rw [ite_eq_left (show i ≤ n by omega)]
    by_cases h₁ : i < n
    · rw [ite_eq_left (show i + 1 ≤ n by omega)]
      exact h.edge _ h₁
    · rw [ite_eq_right (show ¬ i + 1 ≤ n by omega), show i = n by omega]
      exact he

/-- Connected and thin suffices for a spanning simple path. -/
theorem exists_spanning_trace (hc : Linked G P) (ht : Thin G P) :
    ∃ p n, TracePath G P p n ∧ visited p n = P := by
  let S := (range (P.card + 1)).filter (fun n => ∃ p, TracePath G P p n)
  have hs (n : ℕ) (p : ℕ → V) (hp : TracePath G P p n) : n ∈ S := by
    have hle := card_le_card hp.visited_subset
    rw [hp.card] at hle
    exact mem_filter.mpr ⟨mem_range.mpr (by omega), p, hp⟩
  obtain ⟨v, hv⟩ := hc.1
  have hzero : TracePath G P (fun _ => v) 0 :=
    ⟨fun _ _ => hv, fun _ _ _ _ _ => by omega, fun _ hi => by omega⟩
  obtain ⟨n, hn, hmax⟩ := exists_max_image S id ⟨0, hs _ _ hzero⟩
  obtain ⟨_, p, hp⟩ := mem_filter.mp hn
  have last (q : ℕ → V) (hq : TracePath G P q n) {y : V}
      (hy : y ∈ P) (he : G.Adj (q n) y) : y ∈ visited q n := by
    by_contra hny
    have hle : n + 1 ≤ n := hmax _ (hs _ _ (hq.append hy hny he))
    omega
  refine ⟨p, n, hp, Subset.antisymm hp.visited_subset
    (hc.2 _ hp.visited_subset ⟨p 0, mem_visited.mpr ⟨0, Nat.zero_le _, rfl⟩⟩ ?_)⟩
  intro x hx y hy he
  obtain ⟨i, hi, rfl⟩ := mem_visited.mp hx
  by_cases h₁ : i = n
  · subst i
    exact last p hp hy he
  by_cases h₂ : i = 0
  · subst i
    have hrev : G.Adj (p (n - n)) y := by simpa using he
    obtain ⟨k, _, hk⟩ := mem_visited.mp (last _ hp.reverse hy hrev)
    exact mem_visited.mpr ⟨n - k, Nat.sub_le _ _, hk⟩
  rcases hp.interior ht (i := i) (by omega) (by omega) hy he with h | h
  · exact mem_visited.mpr ⟨i - 1, by omega, h.symm⟩
  · exact mem_visited.mpr ⟨i + 1, by omega, h.symm⟩

end
end InducedPaths
