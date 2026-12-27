module

public import GaleFiberCut
public import GaleFiberWeights

@[expose] public section

/-! Coverage by the cells chosen by the Gale cut, and control of their intersections. -/

namespace Gale
open Finset
variable {ι : Type*} [Fintype ι] {d : ℕ} {p : ι → Fin d → ℝ} {a b x y : ι → ℝ}
  {q r : ι × ι}

theorem fiber_cover (hf : FiberFrame p a b) (hcut : ∀ i, b i = 0 → a i = 0) :
    convexHull ℝ (Set.range p) = ⋃ q ∈ cuttingPairs a b, cell p q := by
  apply Set.Subset.antisymm
  · intro u hu
    obtain ⟨v, hv, sv, pv⟩ := mem_hull_range.mp hu
    obtain ⟨q, hq, s, t, hx, h₁, h₂⟩ :=
      cut_fiber (cuttingPairs_nonempty hf hcut) hcut hv
    exact Set.mem_iUnion.mpr ⟨q, Set.mem_iUnion.mpr ⟨hq, mem_cell.mpr
      ⟨fun i => v i + a i * s + b i * t, hx, by
        rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, hf.sum_a, hf.sum_b, sv]
        simp, by
        intro k
        calc
          _ = ∑ i, (v i * p i k + a i * p i k * s + b i * p i k * t) := by
            refine sum_congr rfl fun i _ => ?_
            ring
          _ = u k := by
            rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, hf.ap, hf.bp, pv]
            simp, h₁, h₂⟩⟩⟩
  · refine Set.iUnion_subset fun q => Set.iUnion_subset fun _ => ?_
    exact convexHull_mono (Set.image_subset_range p (keep q))

private theorem active_nonneg {s t : ℝ} (hq : q ∈ cuttingPairs a b)
    (hx : x q.1 = 0 ∧ x q.2 = 0) (hy : ∀ i, 0 ≤ y i)
    (hxy : ∀ i, y i - x i = a i * s + b i * t) : 0 ≤ s := by
  obtain ⟨h₁, h₂, hw⟩ := mem_cuttingPairs.mp hq
  apply nonneg_of_mul_nonneg_right _ hw
  calc
    0 ≤ b q.1 * y q.2 - b q.2 * y q.1 :=
      sub_nonneg.mpr ((mul_nonpos_of_nonpos_of_nonneg h₂.le (hy _)).trans
        (mul_nonneg h₁.le (hy _)))
    _ = b q.1 * (y q.2 - x q.2) - b q.2 * (y q.1 - x q.1) := by
      rw [hx.1, hx.2, sub_zero, sub_zero]
    _ = _ := by rw [hxy, hxy]; ring

theorem cut_fiber_unique {s t : ℝ} (hq : q ∈ cuttingPairs a b) (hr : r ∈ cuttingPairs a b)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (zx : x q.1 = 0 ∧ x q.2 = 0) (zy : y r.1 = 0 ∧ y r.2 = 0)
    (hxy : ∀ i, y i - x i = a i * s + b i * t) : x = y := by
  have hs' : 0 ≤ -s := active_nonneg (t := -t) hr zy hx (by
    intro i
    rw [← neg_sub (y i), hxy]
    ring)
  have hs : s = 0 := le_antisymm (neg_nonneg.mp hs') (active_nonneg hq zx hy hxy)
  have e₁ : y q.1 = b q.1 * t := by simpa [hs, zx.1] using hxy q.1
  have e₂ : y q.2 = b q.2 * t := by simpa [hs, zx.2] using hxy q.2
  obtain ⟨h₁, h₂, _⟩ := mem_cuttingPairs.mp hq
  have ht₁ := nonneg_of_mul_nonneg_right ((hy _).trans e₁.le) h₁
  have ht₂ : 0 ≤ -t := nonneg_of_mul_nonneg_right (by
    rw [neg_mul_neg]
    exact (hy _).trans e₂.le) (neg_pos.mpr h₂)
  have ht : t = 0 := le_antisymm (neg_nonneg.mp ht₂) ht₁
  funext i
  exact (sub_eq_zero.mp (by simpa [hs, ht] using hxy i : y i - x i = 0)).symm

theorem fiber_inter (hk : FiberKernel p a b)
    (hq : q ∈ cuttingPairs a b) (hr : r ∈ cuttingPairs a b) :
    cell p q ∩ cell p r ⊆ convexHull ℝ (p '' (keep q ∩ keep r)) := by
  rintro u ⟨hu, hu'⟩
  obtain ⟨x, hx, sx, px, zx⟩ := mem_cell.mp hu
  obtain ⟨y, hy, sy, py, zy⟩ := mem_cell.mp hu'
  obtain ⟨s, t, hxy⟩ := hk (fun i => y i - x i) (by rw [sum_sub_distrib, sy, sx, sub_self])
    (by intro k; simp only [sub_mul, sum_sub_distrib, py, px, sub_self])
  have e := cut_fiber_unique hq hr hx hy zx zy hxy
  subst y
  refine mem_hull_image.mpr ⟨x, hx, sx, px, ?_⟩
  intro i hi
  by_contra h
  exact hi ⟨⟨fun e => h (e.symm ▸ zx.1), fun e => h (e.symm ▸ zx.2)⟩,
    ⟨fun e => h (e.symm ▸ zy.1), fun e => h (e.symm ▸ zy.2)⟩⟩


end Gale
