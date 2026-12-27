module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.ByContra
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# The last reduction of an odd transfer cycle

The sole hypothesis on the three surviving weights is the cubic trace equation.
All estimates are polynomial over the reals. In particular no decimal or
floating point approximations enter the length-five bound.
-/

namespace Gale

/-- A positive triple with zero trace has squared sum at least 27. -/
theorem triple_sum {p s q : ℝ} (hp : 0 < p) (hs : 0 < s) (hq : 0 < q)
    (ht : p * s * q = p + s + q) : 27 ≤ (p + s + q) ^ 2 := by
  have h₁ := mul_nonneg (sq_nonneg (2*s - (p+q)))
    (show 0 ≤ s + 4*(p+q) by positivity)
  have h₂ := mul_nonneg hs.le (sq_nonneg (p-q))
  apply le_of_mul_le_mul_left _ (show 0 < p+s+q by positivity)
  linarith only [h₁, h₂, ht]

/-- A rational support line for the two remaining coordinates of a triple. -/
theorem triple_chord {p s q : ℝ} (hp : 0 < p) (hs : 0 < s) (hq : 0 < q)
    (ht : p * s * q = p + s + q) : 16 + 8*s ≤ 5*(s*(p+q)) := by
  have h₁ : 4*(p + s + q) ≤ s*(p+q)^2 := by
    linarith only [ht, mul_nonneg hs.le (sq_nonneg (p-q))]
  have h₂ : 4 < s*(p+q) := by
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ p+q by positivity)
    linarith only [h₁, hs]
  have h₃ : 4*(1 + s^2) ≤ (s*(p+q)-2)^2 := by
    linarith only [mul_le_mul_of_nonneg_left h₁ hs.le]
  have h₄ : (6+8*s)^2 ≤ (5*(s*(p+q)-2))^2 := by
    linarith only [h₃, sq_nonneg (4-3*s)]
  by_contra! h
  have h₅ : 0 < 6+8*s - 5*(s*(p+q)-2) := by linarith only [h]
  have h₆ : 0 < 6+8*s + 5*(s*(p+q)-2) := by linarith only [h₂, hs]
  linarith only [h₄, mul_pos h₅ h₆]

/-- With two additional neighbors outside the central three, the new
coefficient is positive. -/
theorem middle_pos {x h y s : ℝ}
    (hh : 0 < h) (hx : h ≤ x) (hy : h ≤ y)
    (hb : x+y+3*h ≤ 107/20) (he : s = x+y-h*x*y) : 0 < s := by
  have h₁ : h*(x+y) < 4 := by
    linarith only [mul_le_mul_of_nonneg_left hb hh.le, sq_nonneg (6*h-107/20)]
  have h₂ : 0 < x+y := by linarith only [hx, hy, hh]
  linarith only [he, mul_pos (sub_pos.mpr h₁) h₂,
    mul_nonneg hh.le (sq_nonneg (x-y))]

/-- At lengths at least seven the new weight exceeds the smallest old weight. -/
theorem middle_gt_min {x h y s : ℝ}
    (hh : 0 < h) (hx : h ≤ x) (hy : h ≤ y)
    (hb : x+y+5*h ≤ 107/20) (he : s = x+y-h*x*y) : h < s := by
  have h₁ : h*(x+y) < 2 := by
    linarith only [mul_le_mul_of_nonneg_left hb hh.le, sq_nonneg (10*h-107/20)]
  have h₂ : 0 < x+y := by linarith only [hx, hy, hh]
  linarith only [he, hx, hy, mul_pos (sub_pos.mpr h₁) h₂,
    mul_nonneg hh.le (sq_nonneg (x-y))]

/-- Change of the total, with the denominator cleared. -/
theorem drop_identity {b x h y a s p q : ℝ}
    (he : s = x+y-h*x*y) (hp : s*p = s*b+y*h) (hq : s*q = s*a+x*h) :
    s * ((b+x+h+y+a) - (p+s+q)) = h*x*y*(s-h) := by
  have he' : (s-h)*s = (s-h)*(x+y-h*x*y) := congrArg ((s-h) * ·) he
  linarith only [hp, hq, he']

private theorem middle_bound {b x h y a s p q : ℝ}
    (hh : 0 < h) (hx : h ≤ x) (hy : h ≤ y) (hb : h ≤ b) (ha : h ≤ a)
    (htot : b+x+h+y+a ≤ 107/20)
    (he : s = x+y-h*x*y) (hp : s*p = s*b+y*h) (hq : s*q = s*a+x*h)
    (hs : 0 < s) : 12*(s*(p+q)) ≤ (107/20 + 2*s)^2 := by
  rcases le_total h s with hle | hle
  · have hx' : 0 < x := hh.trans_le hx
    have hy' : 0 < y := hh.trans_le hy
    have h₁ : 0 ≤ h*x*y*(s-h) :=
      mul_nonneg (by positivity) (sub_nonneg.mpr hle)
    linarith only [h₁, drop_identity he hp hq, mul_le_mul_of_nonneg_left htot hs.le,
      sq_nonneg (107/20 - 4*s)]
  · have h₁ : x+y ≤ 107/20-3*h := by linarith only [htot, hb, ha]
    linarith only [hp, hq, mul_le_mul_of_nonneg_left htot hs.le,
      mul_le_mul_of_nonneg_left h₁ (sub_nonneg.mpr hle), sq_nonneg (6*h-(107/20+2*s))]

/-- The last new middle weight is strictly larger than 13/10. -/
theorem last_middle {b x h y a s p q : ℝ}
    (hh : 0 < h) (hx : h ≤ x) (hy : h ≤ y) (hb : h ≤ b) (ha : h ≤ a)
    (htot : b+x+h+y+a ≤ 107/20)
    (he : s = x+y-h*x*y) (hp : s*p = s*b+y*h) (hq : s*q = s*a+x*h)
    (hp' : 0 < p) (hs : 0 < s) (hq' : 0 < q)
    (ht : p*s*q = p+s+q) : 13/10 < s := by
  have h₁ := middle_bound hh hx hy hb ha htot he hp hq hs
  have h₂ := triple_chord hp' hs hq' ht
  by_contra! hle
  linarith only [h₁, h₂, hle, mul_le_mul_of_nonneg_left hle hs.le]

/-- A uniform strict saving. This replaces the endpoints at 7 and 8
and the separate cubic estimates in the manuscript. -/
theorem last_drop {x h y s : ℝ}
    (hh : 0 < h) (hx : h ≤ x) (hy : h ≤ y) (he : s = x+y-h*x*y)
    (hs : 13/10 < s) (hm : h < s) :
    s * (h^2/2) < h*x*y*(s-h) := by
  have hx' : 0 < x := hh.trans_le hx
  have hy' : 0 < y := hh.trans_le hy
  have h₁ : h*(s-h) ≤ (1-h^2)*(x*y) := by
    have he' : h*s = h*(x+y-h*x*y) := congrArg (h * ·) he
    linarith only [he',
      mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)]
  have h₂ : 0 < 1-h^2 := by
    apply lt_of_mul_lt_mul_right _ (mul_pos hx' hy').le
    simpa only [zero_mul] using (mul_pos hh (sub_pos.mpr hm)).trans_le h₁
  have h₃ : s/2 < s^2-1 := by
    linarith only [hs, sq_nonneg (s-13/10)]
  have h₄ : (1-h^2)*(s/2) < (s-h)^2 := by
    linarith only [mul_lt_mul_of_pos_left h₃ h₂, sq_nonneg (s*h-1)]
  apply lt_of_mul_lt_mul_left _ h₂.le
  linarith only [mul_lt_mul_of_pos_left h₄ (pow_pos hh 2),
    mul_le_mul_of_nonneg_left h₁ (mul_pos hh (sub_pos.mpr hm)).le]

end Gale
