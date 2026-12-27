module

public import GaleFiberDefs
public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Tactic.Ring

@[expose] public section

/-! Barycentric weights on a specified set of labels. Distinct labels are allowed
to give the same point. No affine-independence assumption is needed. -/

namespace Gale

open Finset
variable {ι : Type*} [Fintype ι] {d : ℕ} {p : ι → Fin d → ℝ} {y : Fin d → ℝ}

theorem mem_hull_image {S : Set ι} :
    y ∈ convexHull ℝ (p '' S) ↔
      ∃ x : ι → ℝ, (∀ i, 0 ≤ x i) ∧ (∑ i, x i) = 1 ∧
        (∀ k, ∑ i, x i * p i k = y k) ∧ ∀ i, i ∉ S → x i = 0 := by
  classical
  constructor
  · let C : Set (Fin d → ℝ) :=
      {z | ∃ x : ι → ℝ, (∀ i, 0 ≤ x i) ∧ (∑ i, x i) = 1 ∧
        (∀ k, ∑ i, x i * p i k = z k) ∧ ∀ i, i ∉ S → x i = 0}
    have sub : p '' S ⊆ C := by
      rintro _ ⟨i, hi, rfl⟩
      refine ⟨fun j => if i = j then 1 else 0, ?_, ?_, ?_, ?_⟩
      · intro j; by_cases hij : i = j <;> simp [hij]
      · simp
      · intro k; simp [ite_mul]
      · intro j hj
        have hij : i ≠ j := fun hij => hj (hij ▸ hi)
        simp [hij]
    have hc : Convex ℝ C := by
      rintro z ⟨x, hx, sx, px, zx⟩ z' ⟨w, hw, sw, pw, zw⟩ u v hu hv huv
      refine ⟨fun i => u * x i + v * w i, ?_, ?_, ?_, ?_⟩
      · exact fun i => add_nonneg (mul_nonneg hu (hx i)) (mul_nonneg hv (hw i))
      · rw [sum_add_distrib, ← mul_sum, ← mul_sum, sx, sw, mul_one, mul_one, huv]
      · intro k
        simp only [add_mul, mul_assoc, sum_add_distrib, ← mul_sum, px, pw,
          Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      · intro i hi; simp [zx i hi, zw i hi]
    exact fun hy => convexHull_min sub hc hy
  · rintro ⟨x, hx, sx, px, zx⟩
    have he : (∑ i, x i • p i) = y := by
      ext k
      rw [Finset.sum_apply]
      exact px k
    have hh := (convex_convexHull ℝ (p '' S)).finsum_mem (z := p) hx
      (by rw [finsum_eq_sum_of_fintype, sx])
      (fun i hi => subset_convexHull ℝ (p '' S)
        ⟨i, Classical.byContradiction fun h => hi (zx i h), rfl⟩)
    rwa [finsum_eq_sum_of_fintype, he] at hh

theorem mem_hull_range :
    y ∈ convexHull ℝ (Set.range p) ↔
      ∃ x : ι → ℝ, (∀ i, 0 ≤ x i) ∧ (∑ i, x i) = 1 ∧ ∀ k, ∑ i, x i * p i k = y k := by
  simpa using (mem_hull_image (p := p) (y := y) (S := Set.univ))

theorem mem_cell {q : ι × ι} :
    y ∈ cell p q ↔ ∃ x : ι → ℝ, (∀ i, 0 ≤ x i) ∧ (∑ i, x i) = 1 ∧
      (∀ k, ∑ i, x i * p i k = y k) ∧ x q.1 = 0 ∧ x q.2 = 0 := by
  unfold cell
  rw [mem_hull_image]
  constructor
  · rintro ⟨x, hx, sx, px, zx⟩
    exact ⟨x, hx, sx, px, zx _ (by simp [keep]), zx _ (by simp [keep])⟩
  · rintro ⟨x, hx, sx, px, h₁, h₂⟩
    refine ⟨x, hx, sx, px, ?_⟩
    intro i hi
    by_cases h : i = q.1
    · exact h.symm ▸ h₁
    · have e : i = q.2 := Classical.byContradiction fun h' => hi ⟨h, h'⟩
      exact e.symm ▸ h₂

end Gale
