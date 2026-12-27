module

public import Traversal
public import Forbidden

@[expose] public section

/-!
# Induced routes in a connected set

A path from a fixed vertex can be extended to an outside neighbour by
keeping only the prefix up to its first neighbour. This gives an induced
path without any minimal-distance API.
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {W : Finset V} {p : ℕ → V} {n : ℕ}

theorem Linked.propagate (h : Linked G W) {R : V → Prop} {a : V} (ha : a ∈ W)
    (h₀ : R a) (hstep : ∀ x ∈ W, R x → ∀ y ∈ W, G.Adj x y → R y) :
    ∀ y ∈ W, R y := by
  classical
  have sub : W ⊆ W.filter R := by
    refine h.2 _ (filter_subset _ _) ⟨a, mem_filter.mpr ⟨ha, h₀⟩⟩ ?_
    intro x hx y hy he
    obtain ⟨hxw, hr⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨hy, hstep x hxw hr y hy he⟩
  exact fun _ hy => (mem_filter.mp (sub hy)).2

theorem Induced.step (hp : Induced G p n) {i : ℕ} (hi : i < n) :
    G.Adj (p i) (p (i+1)) :=
  (hp.2 _ _ hi.le hi).mpr (.inl rfl)

theorem Induced.toTrace (hp : Induced G p n) (h : ∀ i ≤ n, p i ∈ W) :
    TracePath G W p n :=
  ⟨h, hp.1, fun _ hi => hp.step hi⟩

private theorem extend_prefix (hp : Induced G p n) {y : V}
    (out : ∀ i ≤ n, p i ≠ y) (hy : G.Adj (p n) y) :
    ∃ k ≤ n, Induced G (fun i => if i ≤ k then p i else y) (k+1) := by
  classical
  have hex : ∃ i, i ≤ n ∧ G.Adj (p i) y := ⟨n, le_rfl, hy⟩
  let k := Nat.find hex
  obtain ⟨hk, hky⟩ : k ≤ n ∧ G.Adj (p k) y := Nat.find_spec hex
  have at_end (i : ℕ) (hi : i ≤ k) : G.Adj (p i) y ↔ i = k := by
    refine ⟨fun he => le_antisymm hi (Nat.find_min' hex ⟨hi.trans hk, he⟩), ?_⟩
    rintro rfl
    exact hky
  refine ⟨k, hk, ?_, ?_⟩
  · intro i j hi hj hij
    dsimp only at hij
    split at hij <;> split at hij
    · exact hp.1 _ _ (by omega) (by omega) hij
    · exact (out i (by omega) hij).elim
    · exact (out j (by omega) hij.symm).elim
    · omega
  · intro i j hi hj
    dsimp only
    split <;> split
    · exact hp.2 _ _ (by omega) (by omega)
    · rw [at_end i (by omega)]
      omega
    · rw [G.adj_comm, at_end j (by omega)]
      omega
    · simp only [SimpleGraph.irrefl, false_iff]
      omega

/-- A connected induced graph contains an induced route between any two vertices. -/
theorem Linked.induced_route (h : Linked G W) {x y : V} (hx : x ∈ W) (hy : y ∈ W) :
    ∃ p : ℕ → V, ∃ n : ℕ, Induced G p n ∧ (∀ i ≤ n, p i ∈ W) ∧ p 0 = x ∧ p n = y := by
  let R := fun v => ∃ p : ℕ → V, ∃ n : ℕ, Induced G p n ∧
    (∀ i ≤ n, p i ∈ W) ∧ p 0 = x ∧ p n = v
  have h₀ : R x := by
    refine ⟨fun _ => x, 0, ⟨?_, ?_⟩, fun _ _ => hx, rfl, rfl⟩
    · intros
      omega
    · intro i j hi hj
      simp only [SimpleGraph.irrefl, false_iff]
      omega
  apply h.propagate (R := R) hx h₀ _ y hy
  rintro a _ ⟨p, n, hp, hw, hx', rfl⟩ b hb hab
  by_cases hin : ∃ i ≤ n, p i = b
  · obtain ⟨i, hi, rfl⟩ := hin
    exact ⟨p, i, ⟨fun _ _ ha hb => hp.1 _ _ (ha.trans hi) (hb.trans hi),
      fun _ _ ha hb => hp.2 _ _ (ha.trans hi) (hb.trans hi)⟩,
      fun _ hj => hw _ (hj.trans hi), hx', rfl⟩
  obtain ⟨k, hk, hk'⟩ := extend_prefix hp (fun i hi hei => hin ⟨i, hi, hei⟩) hab
  refine ⟨_, k+1, hk', ?_, by simpa using hx', by simp⟩
  intro i _
  split
  · exact hw i (by omega)
  · exact hb

theorem induced_three {x y z : V} (hxy : G.Adj x y) (hyz : G.Adj y z)
    (hxz : x ≠ z) (hn : ¬ G.Adj x z) :
    ∃ p : ℕ → V, Induced G p 2 ∧ p 0 = x ∧ p 1 = y ∧ p 2 = z := by
  let p := fun i : ℕ => if i = 0 then x else if i = 1 then y else z
  have hcases (i : ℕ) (hi : i ≤ 2) : i = 0 ∨ i = 1 ∨ i = 2 := by omega
  have hn' : ¬ G.Adj z x := fun h => hn h.symm
  refine ⟨p, ⟨?_, ?_⟩, rfl, rfl, rfl⟩
  · intro i j hi hj
    rcases hcases i hi with rfl | rfl | rfl <;> rcases hcases j hj with rfl | rfl | rfl <;>
      simp [p, hxy.ne, hxy.ne.symm, hyz.ne, hyz.ne.symm, hxz, hxz.symm]
  · intro i j hi hj
    rcases hcases i hi with rfl | rfl | rfl <;> rcases hcases j hj with rfl | rfl | rfl <;>
      simp [p, hxy, hxy.symm, hyz, hyz.symm, hn, hn']

variable [Fintype V]

/-- The vertex set of the component of x, as a finset. -/
def componentAt (G : SimpleGraph V) (x : V) : Finset V := by
  classical
  exact (exists_block (G := G) (Subset.rfl : (univ : Finset V) ⊆ univ)
    (mem_univ x)).choose

theorem componentAt_spec (G : SimpleGraph V) (x : V) :
    componentAt G x ∈ blocks G univ univ ∧ x ∈ componentAt G x := by
  classical
  exact (exists_block (G := G) (Subset.rfl : (univ : Finset V) ⊆ univ)
    (mem_univ x)).choose_spec

theorem componentAt_eq {x y : V} (h : G.Adj x y) :
    componentAt G x = componentAt G y := by
  classical
  obtain ⟨ha, hx⟩ := componentAt_spec G x
  obtain ⟨hb, hy⟩ := componentAt_spec G y
  exact unique_block ha hb ((mem_blocks.mp ha).2.2 _ hx _ (mem_univ _) h) hy

theorem Induced.in_component (hp : Induced G p n) :
    ∀ i ≤ n, p i ∈ componentAt G (p 0) := by
  intro i hi
  obtain ⟨hm, ha⟩ := componentAt_spec G (p 0)
  induction i with
  | zero => exact ha
  | succ i ih => exact (mem_blocks.mp hm).2.2 _ (ih (by omega)) _ (mem_univ _) (hp.step hi)


end InducedPaths
