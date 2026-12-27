module

public import ProperLines
public import MainTheorems

@[expose] public section

/-!
# Stable forms with distinct normalized rows

On a noncomplete component the rows must lie on an affine line and
give a proper interval ordering. Complete components impose no condition.
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V ι : Type*} {G : SimpleGraph V} {P : V → ι → ℝ} {W : Finset V}

private theorem monotone_no_two {f : ℕ → ℝ} {n i j : ℕ}
    (h : ∀ i j, i ≤ j → j ≤ n → f i ≤ f j)
    (hij : i < j) (hj : j < n)
    (ci : Cross 0 (f i) (f (i+1))) (cj : Cross 0 (f j) (f (j+1))) : False := by
  rcases ci with ci | ci
  · rcases cj with cj | cj
    · exact ((h (i+1) j hij hj.le).trans_lt cj.1).not_ge ci.2.le
    · exact ((h j (j+1) (by omega) hj).trans_lt cj.1).not_ge cj.2.le
  · exact ((h i (i+1) (by omega) (by omega)).trans_lt ci.1).not_ge ci.2.le

private theorem affine_no_two {r f : ℕ → ℝ} {n i j : ℕ} {a b : ℝ}
    (hr : Rising r n) (hf : ∀ k ≤ n, f k = a + r k * b)
    (hij : i < j) (hj : j < n)
    (ci : Cross 0 (f i) (f (i+1))) (cj : Cross 0 (f j) (f (j+1))) : False := by
  have weak (u v : ℕ) (huv : u ≤ v) (hv : v ≤ n) : r u ≤ r v := by
    rcases eq_or_lt_of_le huv with rfl | h
    · exact le_rfl
    · exact (hr _ _ h hv).le
  rcases le_total 0 b with hb | hb
  · apply monotone_no_two _ hij hj ci cj
    intro u v huv hv
    rw [hf u (huv.trans hv), hf v hv]
    exact add_le_add_right (mul_le_mul_of_nonneg_right (weak u v huv hv) hb) _
  · have flip {x y : ℝ} (h : Cross 0 x y) : Cross 0 (-x) (-y) := by
      rcases h with h | h
      · exact .inr ⟨neg_neg_of_pos h.2, neg_pos.mpr h.1⟩
      · exact .inl ⟨neg_neg_of_pos h.2, neg_pos.mpr h.1⟩
    apply monotone_no_two (f := fun k => -f k) _ hij hj (flip ci) (flip cj)
    intro u v huv hv
    rw [neg_le_neg_iff, hf u (huv.trans hv), hf v hv]
    exact add_le_add_right (mul_le_mul_of_nonpos_right (weak u v huv hv) hb) _

theorem CompleteOn.short (h : CompleteOn G W) {p : ℕ → V} {n : ℕ}
    (hp : Induced G p n) (hw : ∀ i ≤ n, p i ∈ W) : n ≤ 1 := by
  by_contra! hn
  have he := h _ (hw 0 (by omega)) _ (hw 2 hn)
    (fun h' => by have := hp.1 0 2 (by omega) hn h'; omega)
  have := (hp.2 0 2 (by omega) hn).mp he
  omega

variable [Fintype ι]

theorem LineOrder.single_switch (h : LineOrder G P W) {p : ℕ → V} {n : ℕ}
    (hp : Induced G p n) (hw : ∀ i ≤ n, p i ∈ W) (t : ι → ℝ) {i j : ℕ}
    (hij : i < j) (hj : j < n)
    (ci : Cross 0 (value (P (p i)) t) (value (P (p (i+1))) t))
    (cj : Cross 0 (value (P (p j)) t) (value (P (p (j+1))) t)) : False := by
  obtain ⟨A, B, _, r, ho, he⟩ := h
  let f := fun k => value (P (p k)) t
  rcases ho.middle.monotone hp hw with hs | hs
  · refine affine_no_two (f := f) (a := value A t) (b := value B t - value A t)
      hs ?_ hij hj ci cj
    intro k hk
    unfold f
    rw [he _ (hw k hk), value_along]
    ring
  · refine affine_no_two (f := f) (a := value A t) (b := value A t - value B t)
      hs ?_ hij hj ci cj
    intro k hk
    unfold f
    rw [he _ (hw k hk), value_along]
    ring

variable [Fintype V]

def ComponentLines (G : SimpleGraph V) (P : V → ι → ℝ) : Prop :=
  ∀ W ∈ blocks G univ univ, ¬ CompleteOn G W → LineOrder G P W

omit [Fintype ι] in
theorem ComponentLines.claw_free (h : ComponentLines G P) : ClawFree G := by
  intro o x y z a b c hxy hxz hyz
  obtain ⟨hm, ho⟩ := componentAt_spec G o
  have keep := (mem_blocks.mp hm).2.2 _ ho
  have hx := keep _ (mem_univ _) a
  have hy := keep _ (mem_univ _) b
  have hz := keep _ (mem_univ _) c
  by_cases hc : CompleteOn G (componentAt G o)
  · exact .inl (hc _ hx _ hy hxy)
  obtain ⟨_, _, _, _, hr, _⟩ := h _ hm hc
  exact hr.middle.no_claw ho hx hy hz a b c hxy hxz hyz

theorem ComponentLines.sign_test (h : ComponentLines G P) : SignTest G P := by
  intro t _ p n hp i j hi hj ci cj
  obtain ⟨hm, _⟩ := componentAt_spec G (p 0)
  by_cases hc : CompleteOn G (componentAt G (p 0))
  · have := hc.short hp hp.in_component
    omega
  have ho := h _ hm hc
  rcases lt_trichotomy i j with hij | hij | hij
  · exact (ho.single_switch hp hp.in_component t hij hj ci cj).elim
  · rw [hij]
  · exact (ho.single_switch hp hp.in_component t hij hi cj ci).elim

/-- Corollary 3, the test for a specified family with pairwise distinct rows. -/
theorem stableF_iff_component_lines (G : SimpleGraph V) (L : V → ι → ℝ)
    (hL : ∀ v, NonnegativeForm (L v))
    (hi : Function.Injective (fun v => normalized (L v))) :
    StableF G L ↔ ComponentLines G (fun v => normalized (L v)) := by
  constructor
  · intro h W hw hn
    have hg := ((stableF_iff_geometry G L hL).mp h).2
    exact hg.ordered hi (fun v => normalized_unit (hL v)) (mem_blocks.mp hw).1.2 hn
  · intro h
    exact stableF_of_sign hL h.claw_free ((normalize_sign_test G L hL).mpr h.sign_test)


end InducedPaths
