module

public import DistinctRows
public import Mathlib.Data.Fintype.EquivFin

@[expose] public section

/-!
# Stable forms in two variables on proper interval graphs

The global ordering is obtained by putting the component orders into
pairwise disjoint unit intervals. Conversely any proper ordering can
be carried by the normalized binary rows (1-t,t).
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V ι : Type*} {G : SimpleGraph V} {W : Finset V} {r : V → ℝ}

theorem ProperOrderOn.relabel (h : ProperOrderOn G W r) {f : V → ℝ}
    (he : ∀ x ∈ W, ∀ y ∈ W, f x < f y ↔ r x < r y) :
    ProperOrderOn G W f := by
  constructor
  · intro x hx y hy hxy
    apply h.1 hx hy
    rcases lt_trichotomy (r x) (r y) with hc | hc | hc
    · exact (((he x hx y hy).mpr hc).ne hxy).elim
    · exact hc
    · exact (((he y hy x hx).mpr hc).ne hxy.symm).elim
  · intro x hx y hy z hz a b e
    exact h.2 _ hx _ hy _ hz ((he _ hx _ hy).mp a) ((he _ hy _ hz).mp b) e

private theorem to_unit_interval (h : ProperOrderOn G W r) (hW : W.Nonempty) :
    ∃ u : V → ℝ, ProperOrderOn G W u ∧ ∀ x ∈ W, 0 < u x ∧ u x < 1 := by
  obtain ⟨a, ha, hlo⟩ := exists_min_image W r hW
  obtain ⟨b, _, hhi⟩ := exists_max_image W r hW
  let d := r b - r a + 2
  have hd : 0 < d := by unfold d; linarith [hhi a ha]
  let u := fun x => (r x - r a + 1) / d
  refine ⟨u, h.relabel ?_, ?_⟩
  · intro x _ y _
    unfold u
    rw [div_lt_div_iff_of_pos_right hd, add_lt_add_iff_right, sub_lt_sub_iff_right]
  · intro x hx
    exact ⟨div_pos (by linarith [hlo x hx]) hd,
      (div_lt_one hd).mpr (by unfold d; linarith [hhi x hx])⟩

variable [Fintype V]

def ProperInterval (G : SimpleGraph V) : Prop := ∃ r, ProperOrderOn G univ r

private def code (V : Type*) [Fintype V] (x : V) : ℕ := (Fintype.equivFin V x).val

private theorem code_inj (V : Type*) [Fintype V] : Function.Injective (code V) :=
  fun _ _ he => (Fintype.equivFin V).injective (Fin.ext he)

private theorem complete_order (h : CompleteOn G W) :
    ∃ r, ProperOrderOn G W r := by
  refine ⟨fun v => (code V v : ℝ), ?_, ?_⟩
  · intro x _ y _ hxy
    exact code_inj V (Nat.cast_injective (R := ℝ) hxy)
  · intro x hx y hy z hz a b _
    exact ⟨h _ hx _ hy (by rintro rfl; exact lt_irrefl _ a),
      h _ hy _ hz (by rintro rfl; exact lt_irrefl _ b)⟩

theorem concatenate_orders
    (h : ∀ W ∈ blocks G univ univ, ∃ r, ProperOrderOn G W r) : ProperInterval G := by
  classical
  have orders (W : Finset V) : ∃ u : V → ℝ, W ∈ blocks G univ univ →
      ProperOrderOn G W u ∧ ∀ x ∈ W, 0 < u x ∧ u x < 1 := by
    by_cases hm : W ∈ blocks G univ univ
    · obtain ⟨_, ho⟩ := h W hm
      obtain ⟨u, hu⟩ := to_unit_interval ho (mem_blocks.mp hm).1.2.1
      exact ⟨u, fun _ => hu⟩
    · exact ⟨fun _ => 0, fun he => (hm he).elim⟩
  choose u hu using orders
  let c := componentAt G
  let index (x : V) := code (Finset V) (c x)
  let f (x : V) := (index x : ℝ) + u (c x) x
  have hc (x : V) : c x ∈ blocks G univ univ ∧ x ∈ c x := componentAt_spec G x
  have range_f (x : V) : (index x : ℝ) < f x ∧ f x < (index x : ℝ) + 1 := by
    obtain ⟨a, b⟩ := (hu (c x) (hc x).1).2 x (hc x).2
    unfold f
    constructor <;> linarith
  have step (x y : V) (hxy : index x < index y) : f x < f y := by
    have hz : (index x : ℝ) + 1 ≤ (index y : ℝ) := by exact_mod_cast hxy
    exact (range_f x).2.trans (hz.trans_lt (range_f y).1)
  have same (x y : V) (hxy : index x = index y) : c x = c y :=
    code_inj _ hxy
  have local_order (W : Finset V) (hw : W ∈ blocks G univ univ) :
      ProperOrderOn G W f := by
    apply (hu W hw).1.relabel
    intro x hx y hy
    have ex : c x = W := unique_block (hc x).1 hw (hc x).2 hx
    have ey : c y = W := unique_block (hc y).1 hw (hc y).2 hy
    unfold f index
    rw [ex, ey, add_lt_add_iff_left]
  refine ⟨f, ?_, ?_⟩
  · intro x _ y _ he
    rcases lt_trichotomy (index x) (index y) with hl | hl | hl
    · exact ((step _ _ hl).ne he).elim
    · exact (local_order _ (hc x).1).1 (hc x).2 ((same _ _ hl).symm ▸ (hc y).2) he
    · exact ((step _ _ hl).ne he.symm).elim
  · intro x _ y _ z _ a b e
    have exz : c x = c z := componentAt_eq e
    have ixz : index x = index z := by unfold index; rw [exz]
    have ixy : index x = index y := by
      rcases lt_trichotomy (index x) (index y) with hl | hl | hl
      · exact (b.not_ge (step z y (ixz ▸ hl)).le).elim
      · exact hl
      · exact (a.not_ge (step y x hl).le).elim
    have hy : y ∈ c x := (same x y ixy).symm ▸ (hc y).2
    have hz : z ∈ c x := exz.symm ▸ (hc z).2
    exact (local_order _ (hc x).1).2 x (hc x).2 y hy z hz a b e

theorem ComponentLines.proper_interval {P : V → ι → ℝ}
    (h : ComponentLines G P) : ProperInterval G := by
  apply concatenate_orders
  intro W hw
  by_cases hc : CompleteOn G W
  · exact complete_order hc
  obtain ⟨_, _, _, u, hu, _⟩ := h W hw hc
  exact ⟨u, hu⟩

/-- Existence with a fixed finite coordinate type, including the case of an empty graph. -/
def AdmitsDistinct (G : SimpleGraph V) (ι : Type*) [Fintype ι] : Prop :=
  ∃ L : V → ι → ℝ, (∀ v, NonnegativeForm (L v)) ∧
    Function.Injective (fun v => normalized (L v)) ∧ StableF G L

theorem AdmitsDistinct.proper_interval [Fintype ι] (h : AdmitsDistinct G ι) :
    ProperInterval G := by
  obtain ⟨L, hL, hi, hst⟩ := h
  exact ((stableF_iff_component_lines G L hL hi).mp hst).proper_interval

theorem ProperInterval.two_variables (h : ProperInterval G) : AdmitsDistinct G Bool := by
  obtain ⟨r, ho⟩ := h
  have unit : ∃ u : V → ℝ, ProperOrderOn G univ u ∧ ∀ x, 0 < u x ∧ u x < 1 := by
    rcases (univ : Finset V).eq_empty_or_nonempty with hn | hn
    · exact ⟨r, ho, fun x => (notMem_empty x (hn ▸ mem_univ x)).elim⟩
    · obtain ⟨u, hu, hu'⟩ := to_unit_interval ho hn
      exact ⟨u, hu, fun x => hu' _ (mem_univ x)⟩
  obtain ⟨u, hu, hv⟩ := unit
  let L := fun v (i : Bool) => if i then u v else 1 - u v
  have hL (v : V) : NonnegativeForm (L v) := by
    constructor
    · intro i
      cases i
      · exact sub_nonneg.mpr (hv v).2.le
      · exact (hv v).1.le
    · intro he
      exact (hv v).1.ne' (congrFun he true)
  have norm (v : V) : normalized (L v) = L v := by
    have hsum : ∑ i, L v i = 1 := by simp [L]
    funext i
    rw [normalized, hsum, div_one]
  have hi : Function.Injective (fun v => normalized (L v)) := by
    intro x y he
    dsimp only at he
    rw [norm, norm] at he
    exact hu.1 (mem_univ x) (mem_univ y) (congrFun he true)
  refine ⟨L, hL, hi, (stableF_iff_component_lines G L hL hi).mpr ?_⟩
  intro W _ _
  let A : Bool → ℝ := fun i => if i then 0 else 1
  let B : Bool → ℝ := fun i => if i then 1 else 0
  refine ⟨A, B, fun he => zero_ne_one (congrFun he true), u, ?_, ?_⟩
  · exact ⟨fun x _ y _ => hu.1 (mem_univ x) (mem_univ y),
      fun x _ y _ z _ => hu.2 _ (mem_univ x) _ (mem_univ y) _ (mem_univ z)⟩
  · intro x _
    dsimp only
    rw [norm]
    funext i
    cases i <;> simp [along, L, A, B]

/-- Corollary 3, arbitrary finite dimension versus two variables. -/
theorem proper_interval_iff_distinct (G : SimpleGraph V) :
    (ProperInterval G ↔ AdmitsDistinct G Bool) ∧
    (ProperInterval G ↔ ∃ (ι : Type) (f : Fintype ι), @AdmitsDistinct V _ G ι f) := by
  exact ⟨⟨ProperInterval.two_variables, AdmitsDistinct.proper_interval⟩,
    ⟨fun h => ⟨Bool, inferInstance, h.two_variables⟩,
      fun ⟨_, _, h⟩ => h.proper_interval⟩⟩


end InducedPaths
