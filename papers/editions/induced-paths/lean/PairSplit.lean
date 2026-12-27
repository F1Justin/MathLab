module

public import Components

@[expose] public section

/-!
# Separating a distinguished component from its exterior

We give inverse maps, including the possibility that a vertex belongs
to both sets. This makes it unnecessary to choose either colouring.
-/

noncomputable section
open scoped Classical
open Finset
namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {W U P A B : Finset V}

abbrev Duo (V : Type*) := Finset V × Finset V

def pairs (G : SimpleGraph V) (W : Finset V) : Finset (Duo V) :=
  choices G W ×ˢ choices G W

@[simp] theorem mem_pairs {q : Duo V} :
    q ∈ pairs G W ↔ q.1 ∈ choices G W ∧ q.2 ∈ choices G W :=
  mem_product

variable [DecidableEq V] {q r : Duo V}

def carrier (q : Duo V) : Finset V := q.1 ∪ q.2

def trim (P : Finset V) (q : Duo V) : Duo V := (q.1 ∩ P, q.2 ∩ P)

def strip (P : Finset V) (q : Duo V) : Duo V := (q.1 \ P, q.2 \ P)

def joinPair (q r : Duo V) : Duo V := (q.1 ∪ r.1, q.2 ∪ r.2)

def exterior (G : SimpleGraph V) (W P : Finset V) : Finset V :=
  W.filter (fun y => y ∉ P ∧ ∀ x ∈ P, ¬G.Adj x y)

def marked (G : SimpleGraph V) (W P : Finset V) : Finset (Duo V) :=
  (pairs G W).filter (fun q => Mark G P (carrier q))

def covers (G : SimpleGraph V) (P : Finset V) : Finset (Duo V) :=
  (pairs G P).filter (fun q => carrier q = P)

@[simp] theorem mem_exterior {y : V} :
    y ∈ exterior G W P ↔ y ∈ W ∧ y ∉ P ∧ ∀ x ∈ P, ¬G.Adj x y := mem_filter

@[simp] theorem mem_marked :
    q ∈ marked G W P ↔ q ∈ pairs G W ∧ Mark G P (carrier q) := mem_filter

@[simp] theorem mem_covers : q ∈ covers G P ↔ q ∈ pairs G P ∧ carrier q = P :=
  mem_filter

theorem exterior_subset (G : SimpleGraph V) (W P : Finset V) :
    exterior G W P ⊆ W := filter_subset _ _

theorem exterior_ssubset (G : SimpleGraph V) (hP : P ⊆ W) (hne : P.Nonempty) :
    exterior G W P ⊂ W := by
  obtain ⟨x, hx⟩ := hne
  exact ⟨exterior_subset _ _ _, fun h => (mem_exterior.mp (h (hP hx))).2.1 hx⟩

theorem carrier_subset (h : q ∈ pairs G W) : carrier q ⊆ W := by
  obtain ⟨ha, hb⟩ := mem_pairs.mp h
  exact union_subset (mem_choices.mp ha).1 (mem_choices.mp hb).1

theorem interior_disjoint (hA : A ⊆ P) (hB : B ⊆ exterior G W P) : Disjoint A B := by
  exact disjoint_left.mpr (fun _ hx hy => (mem_exterior.mp (hB hy)).2.1 (hA hx))

theorem join_choice (hp : P ⊆ W) (hA : A ∈ choices G P)
    (hB : B ∈ choices G (exterior G W P)) : A ∪ B ∈ choices G W := by
  obtain ⟨ha, fa⟩ := mem_choices.mp hA
  obtain ⟨hb, fb⟩ := mem_choices.mp hB
  refine mem_choices.mpr ⟨union_subset (Subset.trans ha hp)
    (Subset.trans hb (exterior_subset _ _ _)), ?_⟩
  intro x hx y hy he
  rcases mem_union.mp hx with hx | hx <;> rcases mem_union.mp hy with hy | hy
  · exact fa x hx y hy he
  · exact (mem_exterior.mp (hb hy)).2.2 x (ha hx) he
  · exact (mem_exterior.mp (hb hx)).2.2 y (ha hy) he.symm
  · exact fb x hx y hy he

theorem join_marked (hp : P ⊆ W) (hq : q ∈ covers G P)
    (hr : r ∈ pairs G (exterior G W P)) : joinPair q r ∈ marked G W P := by
  obtain ⟨hq', hqeq⟩ := mem_covers.mp hq
  obtain ⟨ha, hb⟩ := mem_pairs.mp hq'
  obtain ⟨hc, hd⟩ := mem_pairs.mp hr
  refine mem_marked.mpr ⟨mem_pairs.mpr ⟨join_choice hp ha hc, join_choice hp hb hd⟩, ?_⟩
  have hu : carrier (joinPair q r) = P ∪ carrier r := by
    rw [← hqeq]
    simp only [carrier, joinPair]
    ac_rfl
  rw [hu]
  refine ⟨subset_union_left, ?_⟩
  intro x hx y hy he
  rcases mem_union.mp hy with hy | hy
  · exact hy
  · exact False.elim ((mem_exterior.mp (carrier_subset hr hy)).2.2 x hx he)

theorem trim_cover (h : q ∈ marked G W P) : trim P q ∈ covers G P := by
  obtain ⟨hq, hm⟩ := mem_marked.mp h
  obtain ⟨ha, hb⟩ := mem_pairs.mp hq
  refine mem_covers.mpr ⟨mem_pairs.mpr
    ⟨mem_choices.mpr ⟨inter_subset_right, (mem_choices.mp ha).2.subset inter_subset_left⟩,
     mem_choices.mpr ⟨inter_subset_right, (mem_choices.mp hb).2.subset inter_subset_left⟩⟩, ?_⟩
  change (q.1 ∩ P) ∪ (q.2 ∩ P) = P
  rw [← union_inter_distrib_right]
  exact inter_eq_right.mpr hm.1

theorem strip_choice (h : A ∈ choices G W) (hA : A ⊆ U)
    (hm : Mark G P U) : A \ P ∈ choices G (exterior G W P) := by
  obtain ⟨ha, fa⟩ := mem_choices.mp h
  refine mem_choices.mpr ⟨?_, fa.subset sdiff_subset⟩
  intro x hx
  obtain ⟨hxa, hxp⟩ := mem_sdiff.mp hx
  exact mem_exterior.mpr ⟨ha hxa, hxp, fun y hy he => hxp (hm.2 y hy x (hA hxa) he)⟩

theorem strip_pair (h : q ∈ marked G W P) : strip P q ∈ pairs G (exterior G W P) := by
  obtain ⟨hq, hm⟩ := mem_marked.mp h
  obtain ⟨ha, hb⟩ := mem_pairs.mp hq
  exact mem_pairs.mpr ⟨strip_choice ha subset_union_left hm, strip_choice hb subset_union_right hm⟩

private theorem undo_union (ha : A ⊆ P) (hb : B ⊆ exterior G W P) :
    (A ∪ B) ∩ P = A ∧ (A ∪ B) \ P = B := by
  have hnb {x} (hx : x ∈ B) : x ∉ P := (mem_exterior.mp (hb hx)).2.1
  constructor
  · ext x
    simp only [mem_inter, mem_union]
    exact ⟨fun h => h.1.resolve_right (fun h' => hnb h' h.2), fun h => ⟨.inl h, ha h⟩⟩
  · ext x
    simp only [mem_sdiff, mem_union]
    exact ⟨fun h => h.1.resolve_left (fun h' => h.2 (ha h')), fun h => ⟨.inr h, hnb h⟩⟩

theorem undo_join (hq : q ∈ covers G P) (hr : r ∈ pairs G (exterior G W P)) :
    trim P (joinPair q r) = q ∧ strip P (joinPair q r) = r := by
  obtain ⟨ha, hb⟩ := mem_pairs.mp (mem_covers.mp hq).1
  obtain ⟨hc, hd⟩ := mem_pairs.mp hr
  obtain ⟨ha', hc'⟩ := undo_union (mem_choices.mp ha).1 (mem_choices.mp hc).1
  obtain ⟨hb', hd'⟩ := undo_union (mem_choices.mp hb).1 (mem_choices.mp hd).1
  exact ⟨Prod.ext ha' hb', Prod.ext hc' hd'⟩

theorem join_split (P : Finset V) (q : Duo V) :
    joinPair (trim P q) (strip P q) = q := by
  apply Prod.ext <;> simp only [joinPair, trim, strip] <;> rw [union_comm, sdiff_union_inter]

/-- Sum over marked pairs by independent interior and exterior choices. -/
theorem sum_marked {M : Type*} [AddCommMonoid M] (hp : P ⊆ W) (F : Duo V → M) :
    ∑ q ∈ marked G W P, F q =
      ∑ q ∈ covers G P, ∑ r ∈ pairs G (exterior G W P), F (joinPair q r) := by
  rw [← sum_product']
  apply sum_nbij' (fun q => (trim P q, strip P q)) (fun u => joinPair u.1 u.2)
  · exact fun _ h => mem_product.mpr ⟨trim_cover h, strip_pair h⟩
  · exact fun _ h => join_marked hp (mem_product.mp h).1 (mem_product.mp h).2
  · exact fun _ _ => join_split _ _
  · intro u hu
    obtain ⟨h₁, h₂⟩ := mem_product.mp hu
    exact Prod.ext (undo_join h₁ h₂).1 (undo_join h₁ h₂).2
  · intro q _
    exact congrArg F (join_split P q).symm

end InducedPaths
