module

public import PathForms
public import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
public import Mathlib.Order.Interval.Set.Infinite

@[expose] public section

/-!
# Testing two edges by arbitrary projections

On the hyperplane of coordinate sum one, subtracting a threshold is a
linear test. First omit genericity. If no two projected open segments
overlap, we recover the coordinates of each point on the second segment
from just its projection onto the first line.
-/

noncomputable section
namespace InducedPaths

theorem cross_iff_min_max {x y r : ℝ} :
    Cross r x y ↔ min x y < r ∧ r < max x y := by
  rw [min_lt_iff, lt_max_iff]
  constructor
  · rintro (⟨h, k⟩ | ⟨h, k⟩)
    · exact ⟨Or.inl h, Or.inr k⟩
    · exact ⟨Or.inr h, Or.inl k⟩
  · rintro ⟨h | h, k | k⟩
    · exact False.elim (not_lt_of_ge h.le k)
    · exact Or.inl ⟨h, k⟩
    · exact Or.inr ⟨h, k⟩
    · exact False.elim (not_lt_of_ge h.le k)

/-- Move a common crossing threshold without losing either strict crossing. -/
theorem generic_threshold {x y z w r : ℝ} (h : Cross r x y) (k : Cross r z w)
    (s : Finset ℝ) :
    ∃ u, u ∉ s ∧ Cross u x y ∧ Cross u z w := by
  obtain ⟨h₁, h₂⟩ := cross_iff_min_max.mp h
  obtain ⟨k₁, k₂⟩ := cross_iff_min_max.mp k
  have gap := (max_lt h₁ k₁).trans (lt_min h₂ k₂)
  obtain ⟨u, ⟨hu, hu'⟩, havoid⟩ := (Set.Ioo_infinite gap).exists_notMem_finset s
  exact ⟨u, havoid, cross_iff_min_max.mpr ⟨(max_lt_iff.mp hu).1, (lt_min_iff.mp hu').1⟩,
    cross_iff_min_max.mpr ⟨(max_lt_iff.mp hu).2, (lt_min_iff.mp hu').2⟩⟩

variable {ι : Type*}

/-- The affine line through two distinct points, with parameters 0 and 1. -/
def along (A B : ι → ℝ) (r : ℝ) : ι → ℝ :=
  fun i => (1 - r) * A i + r * B i

variable [Fintype ι] {A B C D : ι → ℝ}

theorem value_along (A B t : ι → ℝ) (r : ℝ) :
    value (along A B r) t = (1 - r) * value A t + r * value B t :=
  value_mix A B t (1 - r) r

def Separated (A B C D : ι → ℝ) : Prop :=
  ∀ t r, Cross r (value A t) (value B t) →
    Cross r (value C t) (value D t) → False

theorem Separated.flip (h : Separated A B C D) : Separated A B D C :=
  fun t r x y => h t r x y.symm

open scoped Classical in
def axis (j : ι) : ι → ℝ := fun i => if i = j then 1 else 0

theorem value_axis (p : ι → ℝ) (j : ι) : value p (axis j) = p j := by
  classical
  simp [value, axis]

/-- A coordinate separating the first endpoints gives a normalized test. -/
theorem zero_one_test (hA : UnitSum A) (hB : UnitSum B) (hne : A ≠ B) :
    ∃ t, value A t = 0 ∧ value B t = 1 := by
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hne
  refine ⟨fun j => (B i - A i)⁻¹ * (axis i j - A i), ?_, ?_⟩
  · rw [value_scale, value_shift hA, value_axis, sub_self, mul_zero]
  · rw [value_scale, value_shift hB, value_axis, inv_mul_cancel₀ (sub_ne_zero.mpr hi.symm)]

theorem Separated.collapse (h : Separated A B C D) {t : ι → ℝ}
    (h₁ : value A t < value C t) (h₂ : value C t < value B t) :
    value C t = value D t := by
  rcases lt_trichotomy (value C t) (value D t) with hcd | hcd | hcd
  · obtain ⟨r, hr, hr'⟩ := exists_between (lt_min h₂ hcd)
    obtain ⟨hrb, hrd⟩ := lt_min_iff.mp hr'
    exact False.elim (h t r (.inl ⟨h₁.trans hr, hrb⟩) (.inl ⟨hr, hrd⟩))
  · exact hcd
  · obtain ⟨r, hr, hr'⟩ := exists_between (max_lt h₁ hcd)
    obtain ⟨har, hdr⟩ := max_lt_iff.mp hr
    exact False.elim (h t r (.inl ⟨har, hr'.trans h₂⟩) (.inr ⟨hdr, hr'⟩))

/-- If C projects strictly between A and B, the collapse holds even
after a small perturbation in each coordinate. Thus C and D coincide. -/
theorem Separated.coincide (h : Separated A B C D) {t : ι → ℝ}
    (h₁ : value A t < value C t) (h₂ : value C t < value B t) : C = D := by
  funext i
  obtain ⟨m, hm⟩ := exists_gt (max ((A i - C i) / (value C t - value A t))
    ((C i - B i) / (value B t - value C t)))
  obtain ⟨hm₁, hm₂⟩ := max_lt_iff.mp hm
  have g₁ := (div_lt_iff₀ (sub_pos.mpr h₁)).mp hm₁
  have g₂ := (div_lt_iff₀ (sub_pos.mpr h₂)).mp hm₂
  let u : ι → ℝ := fun j => m * t j + axis i j
  have hu (p : ι → ℝ) : value p u = m * value p t + p i := by
    unfold u
    rw [value_add, value_scale, value_axis]
  have f₁ : value A u < value C u := by rw [hu, hu]; linarith only [g₁]
  have f₂ : value C u < value B u := by rw [hu, hu]; linarith only [g₂]
  have he := h.collapse f₁ f₂
  rw [hu, hu, h.collapse h₁ h₂] at he
  exact add_left_cancel he

/-- Every functional vanishing at A and B must vanish at C too. -/
theorem Separated.annihilate (h : Separated A B C D) (hne : C ≠ D)
    {t s : ι → ℝ} (htA : value A t = 0) (htB : value B t = 1)
    (hsA : value A s = 0) (hsB : value B s = 0) : value C s = 0 := by
  by_contra hc
  let k := (1 / 2 - value C t) / value C s
  let u : ι → ℝ := fun i => t i + k * s i
  have hu (p : ι → ℝ) : value p u = value p t + k * value p s := by
    unfold u
    rw [value_add, value_scale]
  have huC : value C u = 1 / 2 := by
    rw [hu, show k * value C s = 1 / 2 - value C t from div_mul_cancel₀ _ hc]
    ring
  apply hne
  apply h.coincide (t := u)
  · rw [huC, hu, htA, hsA]
    norm_num
  · rw [huC, hu, htB, hsB]
    norm_num

theorem Separated.on_line (h : Separated A B C D) (hne : C ≠ D)
    (hA : UnitSum A) (hB : UnitSum B) (hC : UnitSum C)
    {t : ι → ℝ} (htA : value A t = 0) (htB : value B t = 1) :
    C = along A B (value C t) := by
  funext i
  let s : ι → ℝ := fun j => (axis i j - A i) + (A i - B i) * t j
  have hs (p : ι → ℝ) (hp : UnitSum p) :
      value p s = p i - A i + (A i - B i) * value p t := by
    unfold s
    rw [value_add, value_shift hp, value_axis, value_scale]
  have hsA : value A s = 0 := by rw [hs A hA, htA]; ring
  have hsB : value B s = 0 := by rw [hs B hB, htB]; ring
  have hc := h.annihilate hne htA htB hsA hsB
  rw [hs C hC] at hc
  unfold along
  linarith only [hc]

end InducedPaths
