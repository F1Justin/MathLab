module

public import Independence

@[expose] public section

/-!
# Deletion, disjoint unions and the claw

The identities hold in every commutative semiring, both for polynomial
activities and after specialization.
-/

noncomputable section
open scoped Classical
open Finset
namespace InducedPaths

variable {V R : Type*} [DecidableEq V] {G : SimpleGraph V}
  {W A B : Finset V} {v : V}

@[simp] theorem exterior_one {x : V} :
    x ∈ exterior G W {v} ↔ x ∈ W ∧ x ≠ v ∧ ¬ G.Adj v x := by
  simp [mem_exterior]

theorem choices_erase (G : SimpleGraph V) (W : Finset V) (v : V) :
    (choices G W).filter (fun A => v ∉ A) = choices G (W.erase v) := by
  ext A
  rw [mem_filter, mem_choices, mem_choices]
  constructor
  · rintro ⟨⟨ha, hf⟩, hne⟩
    refine ⟨?_, hf⟩
    intro x hx
    exact mem_erase.mpr ⟨fun he => hne (he ▸ hx), ha hx⟩
  · rintro ⟨ha, hf⟩
    exact ⟨⟨Subset.trans ha (erase_subset _ _), hf⟩, fun h => notMem_erase _ _ (ha h)⟩

theorem choice_insert (hv : v ∈ W) (ha : A ∈ choices G (exterior G W {v})) :
    insert v A ∈ choices G W := by
  have h := join_choice (singleton_subset_iff.mpr hv)
    (mem_choices.mpr ⟨Subset.rfl, free_singleton G v⟩) ha
  rwa [singleton_union] at h

theorem choice_remove (ha : A ∈ choices G W) (hv : v ∈ A) :
    A.erase v ∈ choices G (exterior G W {v}) := by
  obtain ⟨hsub, hf⟩ := mem_choices.mp ha
  refine mem_choices.mpr ⟨?_, hf.subset (erase_subset _ _)⟩
  intro x hx
  obtain ⟨hne, hx'⟩ := mem_erase.mp hx
  exact exterior_one.mpr ⟨hsub hx', hne, hf v hv x hx'⟩

theorem choice_outside (ha : A ∈ choices G (exterior G W {v})) : v ∉ A :=
  fun hv => (exterior_one.mp ((mem_choices.mp ha).1 hv)).2.1 rfl

variable [CommSemiring R]

theorem indSum_delete (G : SimpleGraph V) (w : V → R) (hv : v ∈ W) :
    indSum G W w = indSum G (W.erase v) w + w v * indSum G (exterior G W {v}) w := by
  unfold indSum
  rw [← choices_erase, ← sum_filter_add_sum_filter_not (choices G W) (fun A => v ∈ A),
    add_comm, mul_sum]
  congr 1
  apply sum_nbij' (fun A => A.erase v) (fun B => insert v B)
  · intro A ha
    obtain ⟨ha, hv⟩ := mem_filter.mp ha
    exact choice_remove ha hv
  · intro B hb
    exact mem_filter.mpr ⟨choice_insert hv hb, mem_insert_self _ _⟩
  · intro A ha
    exact insert_erase (mem_filter.mp ha).2
  · intro B hb
    exact erase_insert (choice_outside hb)
  · intro A ha
    exact (mul_prod_erase A w (mem_filter.mp ha).2).symm

theorem indSum_singleton (G : SimpleGraph V) (w : V → R) (v : V) :
    indSum G {v} w = 1 + w v := by
  have he : exterior G {v} {v} = ∅ := by
    ext x
    simp only [exterior_one, mem_singleton, notMem_empty, iff_false]
    exact fun h => h.2.1 h.1
  rw [indSum_delete G w (mem_singleton_self v), he, erase_singleton, indSum_empty, mul_one]

theorem indSum_union (G : SimpleGraph V) (w : V → R) (hd : Disjoint A B)
    (hs : ∀ x ∈ A, ∀ y ∈ B, ¬ G.Adj x y) :
    indSum G (A ∪ B) w = indSum G A w * indSum G B w := by
  have hB : B ⊆ exterior G (A ∪ B) A := by
    intro y hy
    exact mem_exterior.mpr ⟨mem_union_right _ hy, disjoint_right.mp hd hy,
      fun x hx => hs x hx y hy⟩
  have hdis {U T : Finset V} (hu : U ∈ choices G A) (ht : T ∈ choices G B) :
      Disjoint U T := hd.mono (mem_choices.mp hu).1 (mem_choices.mp ht).1
  unfold indSum
  rw [sum_mul_sum, ← sum_product']
  symm
  apply sum_nbij' (fun q => q.1 ∪ q.2) (fun S => (S ∩ A, S ∩ B))
  · intro q hq
    obtain ⟨hu, ht⟩ := mem_product.mp hq
    obtain ⟨htb, ft⟩ := mem_choices.mp ht
    exact join_choice subset_union_left hu (mem_choices.mpr ⟨Subset.trans htb hB, ft⟩)
  · intro S hS
    have hf := (mem_choices.mp hS).2
    exact mem_product.mpr ⟨mem_choices.mpr ⟨inter_subset_right, hf.subset inter_subset_left⟩,
      mem_choices.mpr ⟨inter_subset_right, hf.subset inter_subset_left⟩⟩
  · intro q hq
    obtain ⟨hu, ht⟩ := mem_product.mp hq
    have ha := (mem_choices.mp hu).1
    have hb := (mem_choices.mp ht).1
    apply Prod.ext
    · change (q.1 ∪ q.2) ∩ A = q.1
      rw [union_inter_distrib_right, inter_eq_left.mpr ha,
        disjoint_iff_inter_eq_empty.mp (hd.symm.mono_left hb), union_empty]
    · change (q.1 ∪ q.2) ∩ B = q.2
      rw [union_inter_distrib_right, inter_eq_left.mpr hb,
        disjoint_iff_inter_eq_empty.mp (hd.mono_left ha), empty_union]
  · intro S hS
    change S ∩ A ∪ S ∩ B = S
    rw [← inter_union_distrib_left, inter_eq_left.mpr (mem_choices.mp hS).1]
  · intro q hq
    obtain ⟨hu, ht⟩ := mem_product.mp hq
    exact (prod_union (hdis hu ht)).symm

theorem indSum_claw (G : SimpleGraph V) (w : V → R) {o x y z : V}
    (ex : G.Adj o x) (ey : G.Adj o y) (ez : G.Adj o z)
    (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (nxy : ¬ G.Adj x y) (nxz : ¬ G.Adj x z) (nyz : ¬ G.Adj y z) :
    indSum G {o,x,y,z} w = (1 + w x) * ((1 + w y) * (1 + w z)) + w o := by
  have hout : exterior G {o,x,y,z} {o} = ∅ := by
    ext a
    simp only [exterior_one, mem_insert, mem_singleton, notMem_empty, iff_false]
    rintro ⟨rfl | rfl | rfl | rfl, hn, he⟩
    · exact hn rfl
    · exact he ex
    · exact he ey
    · exact he ez
  have ho : o ∉ ({x,y,z} : Finset V) := by simp [ex.ne, ey.ne, ez.ne]
  have h₁ : Disjoint ({x} : Finset V) {y,z} := by simp [hxy, hxz]
  have h₂ : Disjoint ({y} : Finset V) {z} := by simp [hyz]
  have e₁ := indSum_union G w h₁ (by simp [nxy, nxz])
  have e₂ := indSum_union G w h₂ (by simp [nyz])
  rw [singleton_union] at e₁ e₂
  rw [indSum_delete G w (mem_insert_self o {x,y,z}), hout, erase_insert ho, e₁, e₂,
    indSum_empty, mul_one, indSum_singleton, indSum_singleton, indSum_singleton]

end InducedPaths
