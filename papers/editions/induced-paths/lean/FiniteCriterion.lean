module

public import EdgeProjection
public import Mathlib.Analysis.Convex.Segment
public import Mathlib.Algebra.Module.Pi

@[expose] public section

/-!
# Induced paths and stable substitutions, Theorem 1 (3) ↔ (4)

The geometric statement uses Mathlib's actual open segments. On a
nondegenerate segment this is its relative interior. Coincident endpoints
give a separate alternative; in particular a singleton segment never
constrains the other edge.
-/

noncomputable section
namespace InducedPaths

variable {V ι : Type*}

/-- Both segments lie on a single line and have disjoint relative
interiors, or one of the two pairs coincides. -/
def EdgeTest (A B C D : ι → ℝ) : Prop :=
  A = B ∨ C = D ∨
    ((∃ u v, C = along A B u ∧ D = along A B v) ∧
      Disjoint (openSegment ℝ A B) (openSegment ℝ C D))

def GeometryTest (G : SimpleGraph V) (P : V → ι → ℝ) : Prop :=
  ∀ (p : ℕ → V) (n : ℕ), Induced G p n →
    ∀ i j, i < n → j < n → i % 2 ≠ j % 2 →
      EdgeTest (P (p i)) (P (p (i + 1))) (P (p j)) (P (p (j + 1)))

private theorem cross_mix {x y a b : ℝ} (hxy : x ≠ y)
    (ha : 0 < a) (hb : 0 < b) (hab : a + b = 1) :
    Cross (a * x + b * y) x y := by
  have h₁ : 0 < 1 - b := by linarith
  rw [show a = 1 - b by linarith]
  rcases lt_or_gt_of_ne hxy with h | h
  · exact .inl ⟨by linarith only [mul_pos hb (sub_pos.mpr h)],
      by linarith only [mul_pos h₁ (sub_pos.mpr h)]⟩
  · exact .inr ⟨by linarith only [mul_pos h₁ (sub_pos.mpr h)],
      by linarith only [mul_pos hb (sub_pos.mpr h)]⟩

private theorem combine_along {A B C D p : ι → ℝ} {u v : ℝ}
    (hC : C = along A B u) (hD : D = along A B v)
    (hp : p ∈ openSegment ℝ C D) : ∃ r, p = along A B r := by
  obtain ⟨a, b, _, _, hab, rfl⟩ := hp
  refine ⟨a * u + b * v, ?_⟩
  rw [hC, hD, show a = 1 - b by linarith]
  funext i
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, along]
  ring

variable [Fintype ι] {A B C D t p : ι → ℝ} {r : ℝ}

private theorem value_combo (A B t : ι → ℝ) (a b : ℝ) :
    value (a • A + b • B) t = a * value A t + b * value B t :=
  value_mix A B t a b

private theorem strict_value (hne : value A t ≠ value B t)
    (hp : p ∈ openSegment ℝ A B) : Cross (value p t) (value A t) (value B t) := by
  obtain ⟨a, b, ha, hb, hab, rfl⟩ := hp
  rw [value_combo]
  exact cross_mix hne ha hb hab

private theorem hit_increasing (ha : value A t < r) (hb : r < value B t) :
    ∃ p ∈ openSegment ℝ A B, value p t = r := by
  let a := value B t - r
  let b := r - value A t
  have h₁ : 0 < a := sub_pos.mpr hb
  have h₂ : 0 < b := sub_pos.mpr ha
  refine ⟨(a / (a + b)) • A + (b / (a + b)) • B,
    mem_openSegment_iff_div.mpr ⟨a, b, h₁, h₂, rfl⟩, ?_⟩
  rw [value_combo, div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div,
    div_eq_iff (add_pos h₁ h₂).ne']
  unfold a b
  ring

private theorem hit_segment (h : Cross r (value A t) (value B t)) :
    ∃ p ∈ openSegment ℝ A B, value p t = r := by
  rcases h with ⟨ha, hb⟩ | ⟨hb, ha⟩
  · exact hit_increasing ha hb
  · rw [openSegment_symm]
    exact hit_increasing hb ha

private theorem unique_along (h : value A t ≠ value B t) {u v : ℝ}
    (he : value (along A B u) t = value (along A B v) t) : u = v := by
  rw [value_along, value_along] at he
  have hz : (u - v) * (value A t - value B t) = 0 := by linarith only [he]
  exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_right (sub_ne_zero.mpr h))

theorem EdgeTest.separated (h : EdgeTest A B C D) : Separated A B C D := by
  intro t r h₁ h₂
  rcases h with rfl | rfl | ⟨⟨u, v, hC, hD⟩, hd⟩
  · exact h₁.ne rfl
  · exact h₂.ne rfl
  obtain ⟨p, hp, hp'⟩ := hit_segment h₁
  obtain ⟨q, hq, hq'⟩ := hit_segment h₂
  obtain ⟨x, hx⟩ := combine_along (A := A) (B := B) (u := 0) (v := 1)
    (by funext i; simp [along]) (by funext i; simp [along]) hp
  obtain ⟨y, hy⟩ := combine_along hC hD hq
  have he : value (along A B x) t = value (along A B y) t := by
    rw [← hx, ← hy, hp', hq']
  have hpq : p = q := by rw [hx, hy, unique_along h₁.ne he]
  exact Set.disjoint_left.mp hd hp (hpq.symm ▸ hq)

/-- Exact geometric characterization of the absence of a simultaneous
strict crossing. Nonnegativity is unnecessary once rows have unit sum. -/
theorem separated_iff_edgeTest (hA : UnitSum A) (hB : UnitSum B)
    (hC : UnitSum C) (hD : UnitSum D) :
    Separated A B C D ↔ EdgeTest A B C D := by
  refine ⟨fun h => ?_, EdgeTest.separated⟩
  by_cases hab : A = B
  · exact .inl hab
  by_cases hcd : C = D
  · exact .inr (.inl hcd)
  obtain ⟨t, ha, hb⟩ := zero_one_test hA hB hab
  have hc := h.on_line hcd hA hB hC ha hb
  have hd := h.flip.on_line (Ne.symm hcd) hA hB hD ha hb
  have f : value A t ≠ value B t := by rw [ha, hb]; exact zero_ne_one
  have g : value C t ≠ value D t := by
    intro he
    apply hcd
    exact hc.trans ((congrArg (along A B) he).trans hd.symm)
  refine .inr (.inr ⟨⟨_, _, hc, hd⟩, Set.disjoint_left.mpr ?_⟩)
  intro p hp hq
  exact h t (value p t) (strict_value f hp) (strict_value g hq)

theorem sign_of_geometry (G : SimpleGraph V) (P : V → ι → ℝ)
    (h : GeometryTest G P) : SignTest G P := by
  intro t _ p n hp i j hi hj ci cj
  by_contra hne
  exact (h p n hp i j hi hj hne).separated t 0 ci cj

variable [Fintype V]

theorem unit_sign_iff_geometry (G : SimpleGraph V) (P : V → ι → ℝ)
    (hu : ∀ v, UnitSum (P v)) : SignTest G P ↔ GeometryTest G P := by
  classical
  refine ⟨fun h => ?_, sign_of_geometry G P⟩
  intro p n hp i j hi hj hne
  apply (separated_iff_edgeTest (hu _) (hu _) (hu _) (hu _)).mp
  intro t r h₁ h₂
  obtain ⟨u, ha, hi', hj'⟩ := generic_threshold h₁ h₂
    (Finset.univ.image (fun v => value (P v) t))
  let s := fun k => t k - u
  have hs (v : V) : value (P v) s = value (P v) t - u :=
    value_shift (hu v) t u
  have hz (v : V) : value (P v) s ≠ 0 := by
    rw [hs]
    exact sub_ne_zero.mpr (fun he => ha (Finset.mem_image.mpr ⟨v, Finset.mem_univ v, he⟩))
  apply hne
  apply h s hz p n hp i j hi hj
  · simp only [hs, cross_shift]
    exact hi'
  · simp only [hs, cross_shift]
    exact hj'

/-- The finite criterion on all induced paths, independent of claw-freeness. -/
theorem sign_iff_geometry (G : SimpleGraph V) (L : V → ι → ℝ)
    (hL : ∀ v, NonnegativeForm (L v)) :
    SignTest G L ↔ GeometryTest G (fun v => normalized (L v)) :=
  (normalize_sign_test G L hL).trans
    (unit_sign_iff_geometry G _ (fun v => normalized_unit (hL v)))

/-- Conditions (3) and (4) in Theorem 1. -/
theorem theorem_one_34 (G : SimpleGraph V) (L : V → ι → ℝ)
    (hL : ∀ v, NonnegativeForm (L v)) :
    (ClawFree G ∧ SignTest G L) ↔
      (ClawFree G ∧ GeometryTest G (fun v => normalized (L v))) :=
  and_congr_right (fun _ => sign_iff_geometry G L hL)


end InducedPaths
