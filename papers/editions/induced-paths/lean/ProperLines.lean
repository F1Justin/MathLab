module

public import ProperOrder
public import FiniteCriterion
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# Geometry of distinct rows

The existence of one induced triple fixes a line in a connected
noncomplete component. A hypothetical vertex outside the line would
see that whole triple, forcing its own row onto the line.
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V ι : Type*} {G : SimpleGraph V} {P : V → ι → ℝ} {W : Finset V}

def OnLine (A B C : ι → ℝ) : Prop := ∃ t, C = along A B t

private theorem line_left (A B : ι → ℝ) : OnLine A B A := by
  exact ⟨0, by funext i; simp [along]⟩

private theorem line_right (A B : ι → ℝ) : OnLine A B B := by
  exact ⟨1, by funext i; simp [along]⟩

theorem OnLine.combine {A B C D E : ι → ℝ}
    (hc : OnLine A B C) (hd : OnLine A B D) (he : OnLine C D E) : OnLine A B E := by
  obtain ⟨u, rfl⟩ := hc
  obtain ⟨v, rfl⟩ := hd
  obtain ⟨t, rfl⟩ := he
  refine ⟨(1-t)*u+t*v, ?_⟩
  funext i
  unfold along
  ring

theorem OnLine.exchange {A B C : ι → ℝ}
    (h : OnLine A B C) (hne : A ≠ C) : OnLine A C B := by
  obtain ⟨t, rfl⟩ := h
  have ht : t ≠ 0 := by
    rintro rfl
    exact hne (by funext i; simp [along])
  refine ⟨t⁻¹, ?_⟩
  funext i
  unfold along
  field_simp
  ring

theorem GeometryTest.triple (h : GeometryTest G P) {x y z : V} (hxy : G.Adj x y)
    (hyz : G.Adj y z) (hne : x ≠ z) (hn : ¬ G.Adj x z) :
    EdgeTest (P x) (P y) (P y) (P z) := by
  obtain ⟨p, hp, h₀, h₁, h₂⟩ := induced_three hxy hyz hne hn
  have ht := h p 2 hp 0 1 (by decide) (by decide) (by decide)
  change EdgeTest (P (p 0)) (P (p 1)) (P (p 1)) (P (p 2)) at ht
  rwa [h₀, h₁, h₂] at ht

theorem GeometryTest.line (h : GeometryTest G P) (hi : Function.Injective P)
    {x y z : V} (hxy : G.Adj x y) (hyz : G.Adj y z) (hne : x ≠ z) (hn : ¬ G.Adj x z) :
    OnLine (P x) (P y) (P z) := by
  rcases h.triple hxy hyz hne hn with he | he | ⟨⟨_, t, _, ht⟩, _⟩
  · exact (hxy.ne (hi he)).elim
  · exact (hyz.ne (hi he)).elim
  · exact ⟨t, ht⟩

private theorem start_triple (hw : Linked G W) (hn : ¬ CompleteOn G W) :
    ∃ x ∈ W, ∃ y ∈ W, ∃ z ∈ W, G.Adj x y ∧ G.Adj y z ∧ x ≠ z ∧ ¬ G.Adj x z := by
  simp only [CompleteOn, not_forall] at hn
  obtain ⟨a, ha, b, hb, hab, hne⟩ := hn
  obtain ⟨p, n, hp, hmem, rfl, rfl⟩ := hw.induced_route ha hb
  have hn' : 2 ≤ n := by
    by_contra! hn'
    rcases (show n = 0 ∨ n = 1 by omega) with rfl | rfl
    · exact hab rfl
    · exact hne (hp.step (by decide))
  exact ⟨_, hmem 0 (by omega), _, hmem 1 (by omega), _, hmem 2 hn',
    hp.step (by omega), hp.step (by omega),
    fun he => (by have := hp.1 0 2 (by omega) hn' he; omega),
    fun he => (by have := (hp.2 0 2 (by omega) hn').mp he; omega)⟩

theorem GeometryTest.component_line (h : GeometryTest G P) (hi : Function.Injective P)
    (hw : Linked G W) (hn : ¬ CompleteOn G W) :
    ∃ x ∈ W, ∃ y ∈ W, x ≠ y ∧ ∀ v ∈ W, OnLine (P x) (P y) (P v) := by
  classical
  obtain ⟨x, hx, y, hy, z, hz, hxy, hyz, hxz, hnz⟩ := start_triple hw hn
  let R := fun v => OnLine (P x) (P y) (P v)
  let U := W.filter R
  have hx' : x ∈ U := mem_filter.mpr ⟨hx, line_left _ _⟩
  have hy' : y ∈ U := mem_filter.mpr ⟨hy, line_right _ _⟩
  have hz' : z ∈ U := mem_filter.mpr ⟨hz, h.line hi hxy hyz hxz hnz⟩
  obtain ⟨T, ht, hxt⟩ := exists_block (G := G) (filter_subset R W) hx'
  obtain ⟨⟨htw, htc⟩, htu⟩ := mem_blocks.mp ht
  have htR (v : V) (hv : v ∈ T) : R v := (mem_filter.mp (htu.1 hv)).2
  have hyt := htu.2 _ hxt _ hy' hxy
  have hzt := htu.2 _ hyt _ hz' hyz
  have hcl : ClosedIn G T W := by
    intro a ha b hb hab
    by_cases hbR : R b
    · exact htu.2 _ ha _ (mem_filter.mpr ⟨hb, hbR⟩) hab
    have alladj : ∀ u ∈ T, G.Adj b u := by
      apply htc.propagate (R := G.Adj b) ha hab.symm
      intro u hu hbu v hv huv
      by_contra hbv
      have hne : v ≠ b := fun he => hbR (he ▸ htR v hv)
      exact hbR ((htR v hv).combine (htR u hu)
        (h.line hi huv.symm hbu.symm hne (fun he => hbv he.symm)))
    have hxb := alladj x hxt
    have hzb := alladj z hzt
    have hr := (h.line hi hxb.symm hzb hxz hnz).exchange (hi.ne hxz)
    exact (hbR ((htR x hxt).combine (htR z hzt) hr)).elim
  have allT := hw.2 T htw ⟨x, hxt⟩ hcl
  exact ⟨x, hx, y, hy, hxy.ne, fun v hv => htR v (allT hv)⟩

def LineOrder (G : SimpleGraph V) (P : V → ι → ℝ) (W : Finset V) : Prop :=
  ∃ A B : ι → ℝ, A ≠ B ∧ ∃ r : V → ℝ, ProperOrderOn G W r ∧
    ∀ v ∈ W, P v = along A B (r v)

variable [Fintype ι]

private theorem separated_middle {A B C t : ι → ℝ}
    (h : Separated A B B C) (hab : value A t ≠ value B t) (hbc : value B t ≠ value C t) :
    Cross (value B t) (value A t) (value C t) := by
  rcases lt_or_gt_of_ne hab with ha | ha <;> rcases lt_or_gt_of_ne hbc with hb | hb
  · exact .inl ⟨ha, hb⟩
  · obtain ⟨u, hu, hu'⟩ := exists_between (max_lt ha hb)
    obtain ⟨h₁, h₂⟩ := max_lt_iff.mp hu
    exact (h t u (.inl ⟨h₁, hu'⟩) (.inr ⟨h₂, hu'⟩)).elim
  · obtain ⟨u, hu, hu'⟩ := exists_between (lt_min ha hb)
    obtain ⟨h₁, h₂⟩ := lt_min_iff.mp hu'
    exact (h t u (.inr ⟨hu, h₁⟩) (.inl ⟨hu, h₂⟩)).elim
  · exact .inr ⟨hb, ha⟩

theorem GeometryTest.ordered (h : GeometryTest G P) (hi : Function.Injective P)
    (hu : ∀ v, UnitSum (P v)) (hw : Linked G W) (hn : ¬ CompleteOn G W) :
    LineOrder G P W := by
  obtain ⟨x, _, y, _, hne, hline⟩ := h.component_line hi hw hn
  obtain ⟨t, hx, hy⟩ := zero_one_test (hu x) (hu y) (hi.ne hne)
  let r := fun v => value (P v) t
  have hrow (v : V) (hv : v ∈ W) : P v = along (P x) (P y) (r v) := by
    obtain ⟨u, he⟩ := hline v hv
    unfold r
    rw [he, value_along, hx, hy, mul_zero, zero_add, mul_one]
  have hr : Set.InjOn r W := by
    intro u ha v hb huv
    exact hi (by rw [hrow u ha, hrow v hb, huv])
  refine ⟨P x, P y, hi.ne hne, r, MiddleOn.proper ⟨hr, ?_⟩ hw, hrow⟩
  intro a ha b hb c hc hab hbc hac hnac
  exact separated_middle (t := t) (h.triple hab hbc hac hnac).separated
    (fun he => hab.ne (hr ha hb he)) (fun he => hbc.ne (hr hb hc he))


end InducedPaths
