module

public import GaleGap

@[expose] public section

/-!
# Real two-by-two transfer through an odd cycle

After replacing z_j by i^j z_j, the single step has rows (a, -1) and (1, 0).
The chronological list L represents the product with its last factor on the left.
-/

namespace Gale

noncomputable section

/-- Entries in row-major order. -/
structure Block where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ

def compose (u v : Block) : Block :=
  ⟨u.a*v.a+u.b*v.c, u.a*v.b+u.b*v.d, u.c*v.a+u.d*v.c, u.c*v.b+u.d*v.d⟩

def step (u : Block) (x : ℝ) : Block :=
  ⟨u.a*x+u.b, -u.a, u.c*x+u.d, -u.c⟩

def transfer : List ℝ → Block
  | [] => ⟨1,0,0,1⟩
  | x :: xs => step (transfer xs) x

def tr (l : List ℝ) : ℝ := (transfer l).a + (transfer l).d

theorem transfer_append (l r : List ℝ) :
    transfer (l ++ r) = compose (transfer r) (transfer l) := by
  induction l with
  | nil =>
    simp [transfer, compose]
  | cons x l ih =>
    rw [List.cons_append, transfer, ih, transfer]
    simp only [compose, step, Block.mk.injEq]
    constructor
    · ring
    constructor
    · ring
    constructor <;> ring

theorem tr_rotate (l r : List ℝ) : tr (l ++ r) = tr (r ++ l) := by
  simp only [tr, transfer_append, compose]
  ring

theorem tr_reverse (l : List ℝ) : tr l.reverse = tr l := by
  have aux : transfer l.reverse =
      ⟨(transfer l).a, -(transfer l).c, -(transfer l).b, (transfer l).d⟩ := by
    induction l with
    | nil => simp [transfer]
    | cons x l ih =>
      rw [List.reverse_cons, transfer_append, ih]
      simp only [compose, transfer, step, Block.mk.injEq]
      refine ⟨?_, ?_, ?_, ?_⟩ <;> ring
  rw [tr, aux]
  rfl

theorem transfer_det (l : List ℝ) :
    (transfer l).a * (transfer l).d - (transfer l).b * (transfer l).c = 1 := by
  induction l with
  | nil => simp [transfer]
  | cons x l ih =>
    simp only [transfer, step]
    linarith only [ih]

theorem tr_triple (p s q : ℝ) : tr [p,s,q] = p*s*q-(p+s+q) := by
  simp only [tr, transfer, step]
  ring

theorem tr_five_equal (t : ℝ) : tr [t,t,t,t,t] = t*(t^4-5*t^2+5) := by
  simp only [tr, transfer, step]
  ring

private theorem upper_left {b x h y a p s q : ℝ}
    (hs : 0 < s) (he : s = x+y-h*x*y)
    (hp : s*p = s*b+y*h) (hq : s*q = s*a+x*h) :
    -(s*a*b)+a*(1-y*h)-(x*h-1)*b+h = -(q*s*p)+p+q := by
  have hd : s*p*(s*q) = (s*b+y*h)*(s*a+x*h) := by rw [hp, hq]
  have hh : h*s = h*(x+y-h*x*y) := congrArg (h * ·) he
  apply mul_left_cancel₀ hs.ne'
  linarith only [hd, hh, hp, hq]

/-- Eliminating a central triple changes the full local transfer only by sign.
It therefore preserves trace zero even when the complementary list is empty. -/
theorem transfer_five {b x h y a p s q : ℝ}
    (hs : 0 < s) (he : s = x+y-h*x*y)
    (hp : s*p = s*b+y*h) (hq : s*q = s*a+x*h) :
    transfer [b,x,h,y,a] =
      ⟨-(transfer [p,s,q]).a, -(transfer [p,s,q]).b,
       -(transfer [p,s,q]).c, -(transfer [p,s,q]).d⟩ := by
  have e₁ : s*a*b = (x+y-h*x*y)*a*b := by rw [he]
  have e₂ : s*a = (x+y-h*x*y)*a := by rw [he]
  have e₃ : s*b = (x+y-h*x*y)*b := by rw [he]
  simp only [transfer, step, Block.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_⟩
  · linarith only [upper_left hs he hp hq, e₁]
  · linarith only [hq, e₂]
  · linarith only [hp, e₃]
  · linarith only [he]

theorem tr_reduce {b x h y a p s q : ℝ} (r : List ℝ)
    (hs : 0 < s) (he : s = x+y-h*x*y)
    (hp : s*p = s*b+y*h) (hq : s*q = s*a+x*h) :
    tr ([b,x,h,y,a] ++ r) = -tr ([p,s,q] ++ r) := by
  rw [tr, tr, transfer_append, transfer_append, transfer_five hs he hp hq]
  simp only [compose]
  ring

end

end Gale
