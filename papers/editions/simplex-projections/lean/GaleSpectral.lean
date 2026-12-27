module

public import GaleTrace
public import Mathlib.Basic.Complex.Basic

@[expose] public section

/-!
# The spectral parameter of a weighted odd cycle

The list is ordered chronologically. The first equation is centered at index
one, and the last at index m, so that the boundary condition is simply
z_m = z_0, z_{m+1} = z_1. Complex numbers model the oriented Euclidean plane.
-/

namespace Gale

open Complex

/-- A single full period with a nonzero state and the two wrap equations. -/
def PeriodicSolution (B : List ℕ) (t : ℝ) (z : ℕ → ℂ) : Prop :=
  (z 0 ≠ 0 ∨ z 1 ≠ 0) ∧ z B.length = z 0 ∧ z (B.length+1) = z 1 ∧
  ∀ j : ℕ, ∀ hj : j < B.length,
    z (j+2) - z j = -I * (t:ℂ) * (B[j]:ℂ) * z (j+1)

/-- The transfer matrix acts on any solution of the real-coefficient recurrence. -/
theorem transfer_action (l : List ℝ) (y : ℕ → ℂ)
    (hy : ∀ j : ℕ, ∀ hj : j < l.length,
      y (j+2) = (l[j]:ℂ)*y (j+1) - y j) :
    y (l.length+1) = ((transfer l).a:ℂ)*y 1 + ((transfer l).b:ℂ)*y 0 ∧
    y l.length = ((transfer l).c:ℂ)*y 1 + ((transfer l).d:ℂ)*y 0 := by
  induction l generalizing y with
  | nil => simp [transfer]
  | cons x l ih =>
    let u : ℕ → ℂ := fun n => y (n+1)
    have hu : ∀ j : ℕ, ∀ hj : j < l.length,
        u (j+2) = (l[j]:ℂ)*u (j+1) - u j := by
      intro j hj
      have hr := hy (j+1) (by simp [hj])
      rw [List.getElem_cons_succ] at hr
      exact hr
    obtain ⟨ha,hb⟩ := ih u hu
    have hc : y 2 = (x:ℂ)*y 1 - y 0 := by
      have hr := hy 0 (by simp)
      rw [List.getElem_cons_zero] at hr
      exact hr
    change y (l.length+1+1) = ((transfer l).a:ℂ)*y 2 + ((transfer l).b:ℂ)*y 1 at ha
    change y (l.length+1) = ((transfer l).c:ℂ)*y 2 + ((transfer l).d:ℂ)*y 1 at hb
    rw [List.length_cons, ha, hb, hc, transfer]
    simp only [step, Complex.ofReal_add, Complex.ofReal_mul, Complex.ofReal_neg]
    constructor <;> ring

/-- A two-by-two block of determinant one with an eigenvalue squaring to
minus one has trace zero. -/
private theorem eigen_trace {a b c d μ x y : ℂ}
    (hd : a*d - b*c = 1) (hm : μ^2 = -1)
    (hx : μ*x = a*x + b*y) (hy : μ*y = c*x + d*y) (hn : x ≠ 0 ∨ y ≠ 0) :
    a+d = 0 := by
  have hu : μ ≠ 0 := by
    rintro rfl
    norm_num at hm
  have hx' : μ*(a+d)*x = 0 := by
    calc
      _ = (μ^2+(a*d-b*c))*x - ((μ-d)*(μ*x-(a*x+b*y)) + b*(μ*y-(c*x+d*y))) := by ring
      _ = 0 := by rw [hd, hm, hx, hy]; ring
  have hy' : μ*(a+d)*y = 0 := by
    calc
      _ = (μ^2+(a*d-b*c))*y - ((μ-a)*(μ*y-(c*x+d*y)) + c*(μ*x-(a*x+b*y))) := by ring
      _ = 0 := by rw [hd, hm, hx, hy]; ring
  apply (mul_eq_zero.mp (show μ*(a+d) = 0 from ?_)).resolve_left hu
  exact hn.elim (fun h => (mul_eq_zero.mp hx').resolve_right h)
    (fun h => (mul_eq_zero.mp hy').resolve_right h)

theorem solution_trace {B : List ℕ} {t : ℝ} {z : ℕ → ℂ}
    (ho : B.length % 2 = 1) (hz : PeriodicSolution B t z) :
    tr (coeffs B t) = 0 := by
  obtain ⟨hne,h₀,h₁,he⟩ := hz
  let y : ℕ → ℂ := fun j => I^j * z j
  have hl : (coeffs B t).length = B.length := by simp [coeffs]
  have hy : ∀ j : ℕ, ∀ hj : j < (coeffs B t).length,
      y (j+2) = ((coeffs B t)[j]:ℂ)*y (j+1) - y j := by
    intro j hj
    have hj' : j < B.length := by rwa [hl] at hj
    have he' := sub_eq_iff_eq_add.mp (he j hj')
    simp only [y, coeffs, List.getElem_map, ofReal_mul, ofReal_natCast,
      pow_add, I_sq, he', pow_one]
    ring
  obtain ⟨ha,hb⟩ := transfer_action (coeffs B t) y hy
  have hp : I ^ B.length * y 1 = y (B.length+1) := by
    simp [y, pow_add, h₁, mul_assoc]
  have hq : I ^ B.length * y 0 = y B.length := by simp [y,h₀]
  rw [hl, ← hp] at ha
  rw [hl, ← hq] at hb
  have hdet := congrArg Complex.ofReal (transfer_det (coeffs B t))
  simp only [ofReal_sub, ofReal_mul, ofReal_one] at hdet
  have hμ : (I ^ B.length)^2 = -1 := by
    rw [← pow_mul, Nat.mul_comm, pow_mul, I_sq]
    have e : B.length = 2*(B.length/2)+1 := by omega
    calc
      _ = (-1:ℂ) ^ (2*(B.length/2)+1) := congrArg ((-1:ℂ) ^ ·) e
      _ = -1 := by rw [pow_succ, pow_mul]; norm_num
  have hn : y 1 ≠ 0 ∨ y 0 ≠ 0 := by
    rcases hne with h | h
    · exact .inr (by simpa [y] using h)
    · exact .inl (by simpa [y] using h)
  have htr := eigen_trace hdet hμ ha hb hn
  exact Complex.ofReal_eq_zero.mp (by rw [tr, ofReal_add]; exact htr)

/-- Theorem 2 of the manuscript, including both directions at equality. -/
theorem odd_cycle_bound {B : List ℕ} {t : ℝ} {z : ℕ → ℂ}
    (ht : 0 < t) (hp : ∀ b ∈ B, 0 < b) (hm : 3 ≤ B.length)
    (ho : B.length % 2 = 1) (hz : PeriodicSolution B t z) :
    Real.sqrt ((B.sum:ℝ)/best B.sum) ≤ t ∧
      (t = Real.sqrt ((B.sum:ℝ)/best B.sum) ↔ B.length = 3 ∧ Balanced B) := by
  obtain ⟨h₁,h₂⟩ := trace_bound ht hp hm ho (solution_trace ho hz)
  obtain ⟨h₃,h₄⟩ := spectrum_sqrt (hm.trans (count_units hp).1) ht h₁
  exact ⟨h₃, h₄.trans h₂⟩

end Gale
