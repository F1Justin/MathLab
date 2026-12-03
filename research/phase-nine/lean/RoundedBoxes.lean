import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Kernel verification of integer boxes for real and rectangular complex arithmetic.
The denominator is external: a box contains a scaled real number. -/
namespace MathLab.PhaseNine

structure Box where
  lo : ℤ
  hi : ℤ
  deriving Repr

def Box.Contains (b : Box) (x : ℝ) : Prop := (b.lo : ℝ) ≤ x ∧ x ≤ b.hi

def Box.point (a : ℤ) : Box := ⟨a, a⟩
def Box.add (a b : Box) : Box := ⟨a.lo+b.lo, a.hi+b.hi⟩
def Box.neg (a : Box) : Box := ⟨-a.hi,-a.lo⟩
def Box.roundDiv (a : Box) (q : ℤ) : Box := ⟨a.lo / q, -((-a.hi) / q)⟩

def Box.mul (a b : Box) : Box :=
  ⟨min (min (a.lo*b.lo) (a.lo*b.hi)) (min (a.hi*b.lo) (a.hi*b.hi)),
   max (max (a.lo*b.lo) (a.lo*b.hi)) (max (a.hi*b.lo) (a.hi*b.hi))⟩

theorem Box.point_sound (a : ℤ) : (point a).Contains a := ⟨le_rfl, le_rfl⟩

theorem Box.add_sound {a b : Box} {x y : ℝ} (h : a.Contains x) (k : b.Contains y) :
    (add a b).Contains (x+y) := by
  rcases h with ⟨h₁,h₂⟩
  rcases k with ⟨k₁,k₂⟩
  simpa [Contains, add] using And.intro (add_le_add h₁ k₁) (add_le_add h₂ k₂)

theorem Box.neg_sound {a : Box} {x : ℝ} (h : a.Contains x) :
    a.neg.Contains (-x) := by
  simpa [Contains, neg] using And.intro (neg_le_neg h.2) (neg_le_neg h.1)

private theorem floor_lb (a q : ℤ) (hq : 0 < q) :
    ((a / q : ℤ) : ℝ) ≤ (a : ℝ)/q := by
  apply (le_div_iff₀ (show (0:ℝ) < q by exact_mod_cast hq)).2
  exact_mod_cast Int.ediv_mul_le a (ne_of_gt hq)

theorem Box.roundDiv_sound {a : Box} {x : ℝ} {q : ℤ} (h : a.Contains x) (hq : 0 < q) :
    (a.roundDiv q).Contains (x / q) := by
  have hq' : (0:ℝ) ≤ q := by exact_mod_cast hq.le
  constructor
  · exact (floor_lb a.lo q hq).trans (div_le_div_of_nonneg_right h.1 hq')
  · have hu := neg_le_neg (floor_lb (-a.hi) q hq)
    simp only [Int.cast_neg, neg_div, neg_neg] at hu
    simpa [roundDiv] using (div_le_div_of_nonneg_right h.2 hq').trans hu

private theorem corners {a b c d x y : ℝ}
    (ax : a ≤ x) (xb : x ≤ b) (cy : c ≤ y) (yd : y ≤ d) :
    min (min (a*c) (a*d)) (min (b*c) (b*d)) ≤ x*y ∧
    x*y ≤ max (max (a*c) (a*d)) (max (b*c) (b*d)) := by
  constructor
  · by_cases hy : 0 ≤ y
    · apply le_trans _ (mul_le_mul_of_nonneg_right ax hy)
      by_cases ha : 0 ≤ a
      · exact ((min_le_left _ _).trans (min_le_left _ _)).trans (mul_le_mul_of_nonneg_left cy ha)
      · exact ((min_le_left _ _).trans (min_le_right _ _)).trans (mul_le_mul_of_nonpos_left yd (le_of_not_ge ha))
    · apply le_trans _ (mul_le_mul_of_nonpos_right xb (le_of_not_ge hy))
      by_cases hb : 0 ≤ b
      · exact ((min_le_right _ _).trans (min_le_left _ _)).trans (mul_le_mul_of_nonneg_left cy hb)
      · exact ((min_le_right _ _).trans (min_le_right _ _)).trans (mul_le_mul_of_nonpos_left yd (le_of_not_ge hb))
  · by_cases hy : 0 ≤ y
    · apply (mul_le_mul_of_nonneg_right xb hy).trans
      by_cases hb : 0 ≤ b
      · exact (mul_le_mul_of_nonneg_left yd hb).trans ((le_max_right _ _).trans (le_max_right _ _))
      · exact (mul_le_mul_of_nonpos_left cy (le_of_not_ge hb)).trans ((le_max_left _ _).trans (le_max_right _ _))
    · apply (mul_le_mul_of_nonpos_right ax (le_of_not_ge hy)).trans
      by_cases ha : 0 ≤ a
      · exact (mul_le_mul_of_nonneg_left yd ha).trans ((le_max_right _ _).trans (le_max_left _ _))
      · exact (mul_le_mul_of_nonpos_left cy (le_of_not_ge ha)).trans ((le_max_left _ _).trans (le_max_left _ _))

theorem Box.mul_sound {a b : Box} {x y : ℝ} (h : a.Contains x) (k : b.Contains y) :
    (a.mul b).Contains (x*y) := by
  simpa [Contains, mul, or_assoc] using corners h.1 h.2 k.1 k.2

structure Rect where
  re : Box
  im : Box

def Rect.Contains (b : Rect) (x y : ℝ) : Prop := b.re.Contains x ∧ b.im.Contains y

def Rect.mulAt (a b : Rect) (q : ℤ) : Rect :=
  ⟨((a.re.mul b.re).add (a.im.mul b.im).neg).roundDiv q,
   ((a.re.mul b.im).add (a.im.mul b.re)).roundDiv q⟩

theorem Rect.mulAt_sound {a b : Rect} {x y u v : ℝ} {q : ℤ}
    (ha : a.Contains x y) (hb : b.Contains u v) (hq : 0 < q) :
    (a.mulAt b q).Contains ((x*u-y*v)/q) ((x*v+y*u)/q) := by
  exact ⟨by simpa only [mulAt, sub_eq_add_neg] using
              (Box.roundDiv_sound (Box.add_sound (Box.mul_sound ha.1 hb.1) (Box.neg_sound (Box.mul_sound ha.2 hb.2))) hq),
         Box.roundDiv_sound (Box.add_sound (Box.mul_sound ha.1 hb.2) (Box.mul_sound ha.2 hb.1)) hq⟩

def fails (p d h : Box) : Bool := decide ((d.mul d).hi < (p.mul h).lo)

theorem fails_sound {p d h : Box} {u v w : ℝ} (hp : p.Contains u) (hd : d.Contains v)
    (hh : h.Contains w) (check : fails p d h = true) : v^2 < u*w := by
  have hInt : (d.mul d).hi < (p.mul h).lo := of_decide_eq_true check
  have hReal : (((d.mul d).hi : ℤ) : ℝ) < (p.mul h).lo := by exact_mod_cast hInt
  simpa [pow_two] using (Box.mul_sound hd hd).2.trans_lt (hReal.trans_le (Box.mul_sound hp hh).1)


/-- Endpoint arithmetic of the three normalized Fourier enclosures at
t = -60293/125000 in units 10⁻¹². The analytic enclosure is a separate premise. -/
theorem row18420_box_check :
    fails ⟨-3354861,-3354860⟩ ⟨40364357490,40364357491⟩
          ⟨-12725976147841900,-12725976147841871⟩ = true := by decide +kernel

theorem row18420_box_implication {p d h : ℝ}
    (hp : (Box.mk (-3354861) (-3354860)).Contains p)
    (hd : (Box.mk 40364357490 40364357491).Contains d)
    (hh : (Box.mk (-12725976147841900) (-12725976147841871)).Contains h) :
    d^2 < p*h := fails_sound hp hd hh row18420_box_check

#print axioms row18420_box_check
#print axioms row18420_box_implication

#print axioms Box.roundDiv_sound
#print axioms Box.mul_sound
#print axioms Rect.mulAt_sound
#print axioms fails_sound
end MathLab.PhaseNine
