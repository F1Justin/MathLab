module

public import PathForms
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Finset.Prod

@[expose] public section

/-!
# Connected components of the union of two independent sets

All vertices stay in a common type; finsets encode the induced subgraphs.
The component through a vertex is a smallest set closed under adjacency
within the union. Its uniqueness gives the additive decomposition without
any choices of an ordering of the components.
-/

noncomputable section
open scoped Classical
open Finset
namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {W U P Q A B : Finset V}

/-- Pairwise nonadjacency, including the automatic diagonal condition. -/
def Free (G : SimpleGraph V) (A : Finset V) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, ¬ G.Adj x y

theorem Free.subset (h : Free G A) (hB : B ⊆ A) : Free G B :=
  fun x hx y hy => h x (hB hx) y (hB hy)

theorem free_empty (G : SimpleGraph V) : Free G ∅ := by
  intro x hx
  exact (notMem_empty x hx).elim

theorem free_singleton (G : SimpleGraph V) (v : V) : Free G {v} := by
  intro x hx y hy hxy
  exact hxy.ne ((mem_singleton.mp hx).trans (mem_singleton.mp hy).symm)

def choices (G : SimpleGraph V) (W : Finset V) : Finset (Finset V) :=
  W.powerset.filter (Free G)

@[simp] theorem mem_choices : A ∈ choices G W ↔ A ⊆ W ∧ Free G A := by
  simp only [choices, mem_filter, mem_powerset]

/-- Closed under taking neighbours that are in U. -/
def ClosedIn (G : SimpleGraph V) (P U : Finset V) : Prop :=
  ∀ x ∈ P, ∀ y ∈ U, G.Adj x y → y ∈ P

/-- A nonempty vertex set with no nonempty proper relatively closed part. -/
def Linked (G : SimpleGraph V) (P : Finset V) : Prop :=
  P.Nonempty ∧ ∀ Q ⊆ P, Q.Nonempty → ClosedIn G Q P → P ⊆ Q

theorem linked_singleton (G : SimpleGraph V) (v : V) : Linked G {v} := by
  refine ⟨singleton_nonempty _, ?_⟩
  rintro Q hQ ⟨x, hx⟩ _
  have he := mem_singleton.mp (hQ hx)
  exact singleton_subset_iff.mpr (he ▸ hx)

def pieces (G : SimpleGraph V) (W : Finset V) : Finset (Finset V) :=
  W.powerset.filter (Linked G)

@[simp] theorem mem_pieces : P ∈ pieces G W ↔ P ⊆ W ∧ Linked G P := by
  simp only [pieces, mem_filter, mem_powerset]

def Mark (G : SimpleGraph V) (P U : Finset V) : Prop :=
  P ⊆ U ∧ ClosedIn G P U

def blocks (G : SimpleGraph V) (W U : Finset V) : Finset (Finset V) :=
  (pieces G W).filter (fun P => Mark G P U)

@[simp] theorem mem_blocks :
    P ∈ blocks G W U ↔ (P ⊆ W ∧ Linked G P) ∧ Mark G P U := by
  simp only [blocks, mem_filter, mem_pieces]

theorem Mark.trans (h : Mark G Q P) (k : Mark G P U) : Mark G Q U :=
  ⟨Subset.trans h.1 k.1,
    fun x hx y hy he => h.2 x hx y (k.2 x (h.1 hx) y hy he) he⟩

variable [DecidableEq V]

theorem Mark.complement (h : Mark G Q P) : Mark G (P \ Q) P := by
  refine ⟨sdiff_subset, ?_⟩
  intro x hx y hy he
  obtain ⟨hxp, hxq⟩ := mem_sdiff.mp hx
  exact mem_sdiff.mpr ⟨hy, fun hq => hxq (h.2 y hq x hxp he.symm)⟩

theorem exists_block (hU : U ⊆ W) {x : V} (hx : x ∈ U) :
    ∃ P ∈ blocks G W U, x ∈ P := by
  let pool := U.powerset.filter (fun P => x ∈ P ∧ ClosedIn G P U)
  have hin (S : Finset V) : S ∈ pool ↔ S ⊆ U ∧ x ∈ S ∧ ClosedIn G S U := by
    simp only [pool, mem_filter, mem_powerset]
  have hU' : U ∈ pool := (hin U).mpr ⟨Subset.rfl, hx, fun _ _ _ hy _ => hy⟩
  obtain ⟨P, hP, hmin⟩ := exists_min_image pool card ⟨U, hU'⟩
  obtain ⟨hpu, hxp, hclosed⟩ := (hin P).mp hP
  have hm : Mark G P U := ⟨hpu, hclosed⟩
  have minimal (S : Finset V) (hs : Mark G S P) (hxS : x ∈ S) : P ⊆ S := by
    have hu := hs.trans hm
    have hcard := hmin S ((hin S).mpr ⟨hu.1, hxS, hu.2⟩)
    exact (eq_of_subset_of_card_le hs.1 hcard).symm.subset
  refine ⟨P, mem_blocks.mpr ⟨⟨Subset.trans hpu hU, ⟨x, hxp⟩, ?_⟩, hm⟩, hxp⟩
  intro Q hq hqne hqcl
  have hq' : Mark G Q P := ⟨hq, hqcl⟩
  by_cases hxq : x ∈ Q
  · exact minimal Q hq' hxq
  · have hc := minimal _ hq'.complement (mem_sdiff.mpr ⟨hxp, hxq⟩)
    obtain ⟨y, hy⟩ := hqne
    exact False.elim ((mem_sdiff.mp (hc (hq hy))).2 hy)

theorem Linked.subset_of_mark (h : Linked G P) (hp : P ⊆ U)
    (hq : Mark G Q U) {x : V} (hx : x ∈ P) (hy : x ∈ Q) : P ⊆ Q := by
  have hcl : ClosedIn G (P ∩ Q) P := by
    intro a ha b hb he
    exact mem_inter.mpr ⟨hb, hq.2 a (mem_inter.mp ha).2 b (hp hb) he⟩
  exact Subset.trans (h.2 (P ∩ Q) inter_subset_left
    ⟨x, mem_inter.mpr ⟨hx, hy⟩⟩ hcl) inter_subset_right

theorem unique_block (hp : P ∈ blocks G W U) (hq : Q ∈ blocks G W U)
    {x : V} (hx : x ∈ P) (hy : x ∈ Q) : P = Q := by
  obtain ⟨⟨_, cp⟩, mp⟩ := mem_blocks.mp hp
  obtain ⟨⟨_, cq⟩, mq⟩ := mem_blocks.mp hq
  exact Subset.antisymm (cp.subset_of_mark mp.1 mq hx hy) (cq.subset_of_mark mq.1 mp hy hx)

/-- Split a sum on A over the connected components of the larger set U. -/
theorem sum_blocks (hU : U ⊆ W) (hA : A ⊆ U) (f : V → ℝ) :
    ∑ P ∈ blocks G W U, ∑ x ∈ A ∩ P, f x = ∑ x ∈ A, f x := by
  have hpart (P : Finset V) :
      ∑ x ∈ A ∩ P, f x = ∑ x ∈ A, if x ∈ P then f x else 0 := by
    rw [← sum_filter]
    have he : A.filter (· ∈ P) = A ∩ P := by ext; simp
    rw [he]
  simp_rw [hpart]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro x hx
  obtain ⟨P, hp, hxp⟩ := exists_block (G := G) hU (hA hx)
  rw [sum_eq_single_of_mem P hp]
  · exact ite_eq_left hxp
  · intro Q hq hne
    exact ite_eq_right (fun hxq => hne (unique_block hq hp hxq hxp))

end InducedPaths
