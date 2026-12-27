module

public import GaleFiberFrame
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Tactic.Ring

@[expose] public section

/-! Fourier–Motzkin elimination along the second row of a two-dimensional fiber. -/

namespace Gale
open Finset
variable {ι : Type*} [Fintype ι] {d : ℕ} {p : ι → Fin d → ℝ} {a b x y : ι → ℝ}
  {q r : ι × ι}

/-- Otherwise all Gale vectors would lie on one side of the line through a
positive-height vector of maximum slope. Centering forces equality on that line. -/
theorem cuttingPairs_nonempty (hf : FiberFrame p a b) (hcut : ∀ i, b i = 0 → a i = 0) :
    (cuttingPairs a b).Nonempty := by
  have hp : (univ.filter fun i => 0 < b i).Nonempty := by
    by_contra h
    have hb : ∀ i ∈ univ, b i ≤ 0 :=
      fun i hi => le_of_not_gt fun ht => h ⟨i, mem_filter.mpr ⟨hi, ht⟩⟩
    have hz : ∀ i, b i = 0 :=
      fun i => (sum_eq_zero_iff_of_nonpos hb).mp hf.sum_b i (mem_univ i)
    have := hf.bb
    simp [hz] at this
  obtain ⟨i, hi, hmax⟩ := exists_max_image _ (fun i => a i / b i) hp
  have hbi : 0 < b i := (mem_filter.mp hi).2
  let c := a i / b i
  by_contra hn
  have hle : ∀ j ∈ univ, a j ≤ c * b j := by
    intro j hj
    rcases lt_trichotomy (b j) 0 with h | h | h
    · have hbad : b i * a j - a i * b j ≤ 0 :=
        le_of_not_gt fun hw => hn ⟨(i, j), mem_cuttingPairs.mpr ⟨hbi, h, hw⟩⟩
      rw [show c * b j = a i * b j / b i from div_mul_eq_mul_div₀ _ _ _, le_div_iff₀ hbi,
        mul_comm (a j)]
      exact sub_nonpos.mp hbad
    · rw [hcut j h, h, mul_zero]
    · exact (div_le_iff₀ h).mp (hmax j (mem_filter.mpr ⟨hj, h⟩))
  have he : ∀ j ∈ univ, a j = c * b j :=
    (sum_eq_sum_iff_of_le hle).mp (by rw [← mul_sum, hf.sum_a, hf.sum_b, mul_zero])
  apply one_ne_zero (α := ℝ)
  calc
    (1 : ℝ) = ∑ j, a j * a j := hf.aa.symm
    _ = ∑ j, c * (a j * b j) := by
      refine sum_congr rfl fun j hj => ?_
      rw [he j hj]
      ring
    _ = 0 := by rw [← mul_sum, hf.ab, mul_zero]

/-- The pair with maximal lower bound in the first coordinate determines
a nonnegative lift having both of those barycentric coordinates zero. -/
theorem cut_fiber (hp : (cuttingPairs a b).Nonempty) (hcut : ∀ i, b i = 0 → a i = 0)
    (hx : ∀ i, 0 ≤ x i) :
    ∃ q ∈ cuttingPairs a b, ∃ s t : ℝ,
      (∀ i, 0 ≤ x i + a i * s + b i * t) ∧
      x q.1 + a q.1 * s + b q.1 * t = 0 ∧ x q.2 + a q.2 * s + b q.2 * t = 0 := by
  let w (i j : ι) := b i * a j - a i * b j
  let z (i j : ι) := b j * x i - b i * x j
  have hz (i j : ι) (hi : 0 < b i) (hj : b j < 0) : z i j ≤ 0 :=
    sub_nonpos.mpr ((mul_nonpos_of_nonpos_of_nonneg hj.le (hx i)).trans
      (mul_nonneg hi.le (hx j)))
  obtain ⟨q, hq, hmax⟩ := exists_max_image _ (fun q => z q.1 q.2 / w q.1 q.2) hp
  obtain ⟨h₁, h₂, hw⟩ := mem_cuttingPairs.mp hq
  let s := z q.1 q.2 / w q.1 q.2
  have hs : s ≤ 0 := div_nonpos_of_nonpos_of_nonneg (hz _ _ h₁ h₂) hw.le
  have hle (i j : ι) (hi : 0 < b i) (hj : b j < 0) : z i j ≤ w i j * s := by
    by_cases h : 0 < w i j
    · rw [mul_comm]
      exact (div_le_iff₀ h).mp (hmax (i,j) (mem_cuttingPairs.mpr ⟨hi,hj,h⟩))
    · exact (hz _ _ hi hj).trans (mul_nonneg_of_nonpos_of_nonpos (le_of_not_gt h) hs)
  let t := -(x q.1 + a q.1 * s) / b q.1
  let v (i : ι) := x i + a i * s + b i * t
  have elim (i j : ι) : b i * v j - b j * v i = w i j * s - z i j := by
    dsimp only [v, w, z]
    ring
  have hv₁ : v q.1 = 0 := by
    unfold v t
    rw [mul_div_cancel₀ _ h₁.ne', add_neg_cancel]
  have hv₂ : v q.2 = 0 := by
    have e : w q.1 q.2 * s = z q.1 q.2 := mul_div_cancel₀ _ hw.ne'
    have h := elim q.1 q.2
    rw [e, hv₁, mul_zero, sub_zero, sub_self] at h
    exact (mul_eq_zero.mp h).resolve_left h₁.ne'
  refine ⟨q, hq, s, t, ?_, hv₁, hv₂⟩
  intro i
  change 0 ≤ v i
  rcases lt_trichotomy (b i) 0 with hi | hi | hi
  · have h := elim q.1 i
    rw [hv₁, mul_zero, sub_zero] at h
    exact nonneg_of_mul_nonneg_right ((sub_nonneg.mpr (hle _ _ h₁ hi)).trans h.ge) h₁
  · simp [v, hcut i hi, hi, hx i]
  · have h := elim i q.2
    rw [hv₂, mul_zero, zero_sub, ← neg_mul] at h
    exact nonneg_of_mul_nonneg_right ((sub_nonneg.mpr (hle _ _ hi h₂)).trans h.ge)
      (neg_pos.mpr h₂)

end Gale
