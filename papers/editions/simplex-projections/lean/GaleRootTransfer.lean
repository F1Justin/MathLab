module

public import GaleSpectral
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# A homogeneous transfer matrix for the diagram polynomial

For a variable X and weight b, a step is [[b,X],[X,0]]. The trace of
the full product is the sum of the odd-gap monomials. At a zero of the
trace the eigenvalue X^m gives a nonzero periodic solution after division
by X at every step.
-/

namespace Gale.Diagram
open Complex

noncomputable section

structure Entries where
  a : ℂ
  b : ℂ
  c : ℂ
  d : ℂ

def product (X : ℂ) : List ℕ → Entries
  | [] => ⟨1,0,0,1⟩
  | k :: B =>
    let r := product X B
    ⟨k*r.a+X*r.b, X*r.a, k*r.c+X*r.d, X*r.c⟩

def trace (X : ℂ) (B : List ℕ) : ℂ := (product X B).a + (product X B).d

theorem determinant (X : ℂ) (B : List ℕ) :
    (product X B).a * (product X B).d - (product X B).b * (product X B).c =
    (-1)^B.length * (X^B.length)^2 := by
  induction B with
  | nil => simp [product]
  | cons b B ih =>
    simp only [product,List.length_cons,pow_succ]
    linear_combination -X^2 * ih

private theorem first_nonzero {B : List ℕ} (hp : ∀ b ∈ B, 0 < b) :
    (product 0 B).a ≠ 0 := by
  induction B with
  | nil => simp [product]
  | cons b B ih =>
    have hb := hp b (by simp)
    simpa only [product,zero_mul,add_zero] using
      mul_ne_zero (show (b:ℂ) ≠ 0 by exact_mod_cast hb.ne')
        (ih (fun k hk => hp k (List.mem_cons_of_mem _ hk)))

theorem trace_at_zero {B : List ℕ} (hp : ∀ b ∈ B, 0 < b) : trace 0 B ≠ 0 := by
  cases B with
  | nil => norm_num [trace,product]
  | cons b B =>
    have h : (product 0 (b::B)).d = 0 := by simp [product]
    rw [trace,h,add_zero]
    exact first_nonzero hp

private theorem eigen {a b c d r : ℂ} (hr : r ≠ 0)
    (hd : a*d-b*c = -(r^2)) (ht : a+d = 0) :
    ∃ x y, (x ≠ 0 ∨ y ≠ 0) ∧ a*x+b*y = r*x ∧ c*x+d*y = r*y := by
  by_cases h : b ≠ 0 ∨ r-a ≠ 0
  · refine ⟨b,r-a,h,by ring,?_⟩
    linear_combination r * ht - hd
  · push Not at h
    obtain ⟨hb,ha⟩ := h
    have hne : r-d ≠ 0 := by
      intro he
      apply hr
      linear_combination (he+ha+ht)/2
    refine ⟨r-d,c,.inl hne,?_,by ring⟩
    linear_combination r * ht - hd

/-- A full homogeneous transfer, with arbitrary initial values. -/
theorem action {X : ℂ} (B : List ℕ) (z : ℕ → ℂ)
    (h : ∀ j : ℕ, ∀ hj : j < B.length,
      X*z (j+2) = (B[j]:ℂ)*z (j+1) + X*z j) :
    X^B.length*z (B.length+1) = (product X B).a*z 1 + (product X B).b*z 0 ∧
    X^B.length*z B.length = (product X B).c*z 1 + (product X B).d*z 0 := by
  induction B generalizing z with
  | nil => simp [product]
  | cons b B ih =>
    obtain ⟨h₁,h₂⟩ := ih (fun n => z (n+1)) (by
      intro j hj
      have he := h (j+1) (by simp [hj])
      rw [List.getElem_cons_succ] at he
      exact he)
    have h₀ : X*z 2 = (b:ℂ)*z 1 + X*z 0 := by
      have he := h 0 (by simp)
      rw [List.getElem_cons_zero] at he
      exact he
    simp only [product,List.length_cons,pow_succ]
    constructor
    · linear_combination X * h₁ + (product X B).a * h₀
    · linear_combination X * h₂ + (product X B).c * h₀

private def orbit (X : ℂ) (B : List ℕ) (x y : ℂ) : ℕ → ℂ × ℂ
  | 0 => (x,y)
  | j+1 =>
    let p := orbit X B x y j
    (X⁻¹ * ((B[j]?.getD 0 : ℕ):ℂ) * p.1 + p.2, p.1)

/-- A cyclic equation with a complex coefficient, before establishing that
the coefficient is purely imaginary. -/
def Cyclic (B : List ℕ) (c : ℂ) (z : ℕ → ℂ) : Prop :=
  (z 0 ≠ 0 ∨ z 1 ≠ 0) ∧ z B.length = z 0 ∧ z (B.length+1) = z 1 ∧
  ∀ j : ℕ, ∀ hj : j < B.length, z (j+2) - z j = c * (B[j]:ℂ) * z (j+1)

theorem cyclic_of_trace {B : List ℕ} {X : ℂ} (hp : ∀ b ∈ B, 0 < b)
    (ho : B.length % 2 = 1) (ht : trace X B = 0) :
    X ≠ 0 ∧ ∃ z, Cyclic B X⁻¹ z := by
  have hX : X ≠ 0 := fun e => trace_at_zero hp (by rwa [e] at ht)
  have hr := pow_ne_zero B.length hX
  have hd := determinant X B
  have hm : (-1:ℂ)^B.length = -1 := by
    have hl : B.length = 2*(B.length/2)+1 := by omega
    calc
      _ = (-1:ℂ)^(2*(B.length/2)+1) := congrArg ((-1:ℂ)^·) hl
      _ = -1 := by rw [pow_succ,pow_mul]; norm_num
  rw [hm,neg_one_mul] at hd
  obtain ⟨x,y,hn,h₁,h₂⟩ := eigen hr hd ht
  let z := fun n => (orbit X B x y n).2
  have hz : ∀ j : ℕ, ∀ hj : j < B.length,
      z (j+2) - z j = X⁻¹ * (B[j]:ℂ) * z (j+1) := by
    intro j hj
    change X⁻¹ * ((B[j]?.getD 0 : ℕ):ℂ) * z (j+1) + z j - z j = _
    rw [List.getElem?_eq_getElem hj,Option.getD_some,add_sub_cancel_right]
  obtain ⟨ha,hb⟩ := action (X := X) B z (by
    intro j hj
    rw [sub_eq_iff_eq_add.mp (hz j hj),mul_add,← mul_assoc,← mul_assoc,mul_inv_cancel₀ hX,
      one_mul])
  exact ⟨hX,z,hn.symm,mul_left_cancel₀ hr (hb.trans h₂),mul_left_cancel₀ hr (ha.trans h₁),hz⟩

end
end Gale.Diagram
