import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Algebra.Polynomial.Coeff

/-! A block diagonal is the sum of the products of all input block pairs on
that diagonal. Its coefficients above the first block width belong to the
next output block. All tapes below use zero-based indices. -/

namespace MathLab.PhaseTen.BlockConvolution

open Finset

variable {R : Type*} [Semiring R]

def convolution (a x : ℕ → R) (n : ℕ) : R :=
  ∑ i ∈ range (n+1), a i * x (n-i)

/-- Coefficient i of the product of two blocks, each of width L. -/
def pairCoeff (L : ℕ) (a x : ℕ → R) (h k i : ℕ) : R :=
  ∑ r ∈ range L, if r ≤ i ∧ i-r < L then a (h*L+r) * x (k*L+(i-r)) else 0

def diagonal (L : ℕ) (a x : ℕ → R) (b i : ℕ) : R :=
  ∑ h ∈ range (b+1), pairCoeff L a x h (b-h) i

/-- A genuinely empty previous diagonal at block zero. -/
def previous (L : ℕ) (a x : ℕ → R) (b i : ℕ) : R :=
  ∑ h ∈ range b, pairCoeff L a x h (b-1-h) i

@[simp] theorem previous_zero (L : ℕ) (a x : ℕ → R) (i : ℕ) :
    previous L a x 0 i = 0 := by simp [previous]

@[simp] theorem previous_succ (L : ℕ) (a x : ℕ → R) (b i : ℕ) :
    previous L a x (b+1) i = diagonal L a x b i := by
  simp [previous, diagonal]

private theorem by_blocks (L b : ℕ) (f : ℕ → R) :
    (∑ i ∈ range (b*L), f i) =
      ∑ h ∈ range b, ∑ r ∈ range L, f (h*L+r) := by
  induction b with
  | zero => simp
  | succ b ih => rw [Nat.succ_mul, sum_range_add, ih, sum_range_succ]

private theorem one_full_block (L b h j : ℕ) (a x : ℕ → R)
    (hb : h < b) (hj : j < L) :
    (∑ r ∈ range L, a (h*L+r) * x (b*L+j-(h*L+r))) =
      pairCoeff L a x h (b-h) j + pairCoeff L a x h (b-1-h) (L+j) := by
  unfold pairCoeff
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro r hr
  have hr' := mem_range.mp hr
  have low : (b-h)*L+h*L=b*L := by
    rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hb)]
  have hi : (b-1-h)*L+h*L+L=b*L := by
    calc
      _ = (b-1-h+h+1)*L := by simp only [Nat.add_mul, Nat.one_mul]
      _ = b*L := by rw [show b-1-h+h+1=b by omega]
  by_cases hle : r ≤ j
  · have pos : r ≤ j ∧ j-r<L := by omega
    have neg : ¬(r ≤ L+j ∧ L+j-r<L) := by omega
    rw [if_pos pos, if_neg neg, add_zero,
      show b*L+j-(h*L+r)=(b-h)*L+(j-r) by omega]
  · have neg : ¬(r ≤ j ∧ j-r<L) := by omega
    have pos : r ≤ L+j ∧ L+j-r<L := by omega
    rw [if_neg neg, if_pos pos, zero_add,
      show b*L+j-(h*L+r)=(b-1-h)*L+(L+j-r) by omega]

private theorem end_block (L b j : ℕ) (a x : ℕ → R) (hj : j < L) :
    pairCoeff L a x b 0 j =
      ∑ r ∈ range (j+1), a (b*L+r) * x (j-r) := by
  classical
  unfold pairCoeff
  let f : ℕ → R := fun r =>
    if r ≤ j ∧ j-r<L then a (b*L+r)*x (0*L+(j-r)) else 0
  change (∑ r ∈ range L, f r) = _
  calc
    _ = ∑ r ∈ range (j+1), f r := by
      symm
      apply sum_subset (range_mono (by omega))
      intro r _ hr
      have h : ¬r≤j := by have := mt mem_range.mpr hr; omega
      simp [f, h]
    _ = _ := by
      apply sum_congr rfl
      intro r hr
      have hr' := mem_range.mp hr
      simp [f, show r ≤ j by omega, show j-r < L by omega]

/-- Every ordinary coefficient is the low lane on its own diagonal plus
the high lane on the preceding diagonal. The width is arbitrary. -/
theorem convolution_eq_diagonals (L b j : ℕ) (a x : ℕ → R) (hj : j < L) :
    convolution a x (b*L+j) =
      diagonal L a x b j + previous L a x b (L+j) := by
  have last :
      (∑ r ∈ range (j+1), a (b*L+r)*x (b*L+j-(b*L+r))) =
        pairCoeff L a x b 0 j := by
    rw [end_block L b j a x hj]
    apply sum_congr rfl
    intro r _
    rw [show b*L+j-(b*L+r)=j-r by omega]
  unfold convolution
  rw [show b*L+j+1=b*L+(j+1) by omega, sum_range_add,
    by_blocks L b (fun i => a i * x (b*L+j-i)), last]
  have split :
      (∑ h ∈ range b, ∑ r ∈ range L, a (h*L+r)*x (b*L+j-(h*L+r))) =
        ∑ h ∈ range b,
          (pairCoeff L a x h (b-h) j + pairCoeff L a x h (b-1-h) (L+j)) :=
    sum_congr rfl (fun h hh => one_full_block L b h j a x (mem_range.mp hh) hj)
  rw [split, sum_add_distrib]
  unfold diagonal previous
  rw [sum_range_succ]
  simp only [Nat.sub_self]
  ac_rfl

/-- The clipped count used by the last output block includes exactly the
lanes whose physical coefficient indices precede the exclusive cutoff. -/
theorem lane_before_cut (L b j stop : ℕ) :
    j < min L (stop-b*L) ↔ j<L ∧ b*L+j<stop := by
  rw [lt_min_iff]
  omega

def cut (stop : ℕ) (a : ℕ → R) (i : ℕ) : R := if i<stop then a i else 0

theorem before_cut (stop n : ℕ) (a x : ℕ → R) (hn : n<stop) :
    convolution (cut stop a) (cut stop x) n = convolution a x n := by
  unfold convolution
  apply sum_congr rfl
  intro i hi
  have hi' := mem_range.mp hi
  simp [cut, show i < stop by omega, show n-i < stop by omega]

theorem last_block (L b j stop : ℕ) (a x : ℕ → R)
    (hj : j < min L (stop-b*L)) :
    convolution a x (b*L+j) =
      diagonal L (cut stop a) (cut stop x) b j +
      previous L (cut stop a) (cut stop x) b (L+j) := by
  obtain ⟨hw, hn⟩ := (lane_before_cut L b j stop).mp hj
  exact (before_cut stop (b*L+j) a x hn).symm.trans
    (convolution_eq_diagonals L b j (cut stop a) (cut stop x) hw)

/-- Python omits multiplier blocks beyond the packet count. If the
multiplier tape is zero there, this truncation is an equality. -/
theorem diagonal_truncate (L b i blocks : ℕ) (a x : ℕ → R)
    (ha : ∀ k, blocks*L≤k → a k=0) :
    diagonal L a x b i =
      ∑ h ∈ range (min (b+1) blocks), pairCoeff L a x h (b-h) i := by
  classical
  unfold diagonal
  symm
  apply sum_subset (range_mono (Nat.min_le_left _ _))
  intro h hh hnot
  have hb := mem_range.mp hh
  have outside : blocks ≤ h := by
    apply Nat.le_of_not_gt
    intro lt
    exact hnot (mem_range.mpr (lt_min hb lt))
  have prod := Nat.mul_le_mul_right L outside
  unfold pairCoeff
  apply sum_eq_zero
  intro r _
  simp [ha (h*L+r) (by omega)]

/-- The actual input block polynomial with lane r as the coefficient of X^r. -/
noncomputable def blockPoly (L : ℕ) (a : ℕ → R) (h : ℕ) : Polynomial R :=
  ∑ r ∈ range L, Polynomial.monomial r (a (h*L+r))

theorem blockPoly_coeff (L : ℕ) (a : ℕ → R) (h i : ℕ) :
    (blockPoly L a h).coeff i = if i<L then a (h*L+i) else 0 := by
  classical
  simp [blockPoly, Polynomial.finsetSum_coeff, Polynomial.coeff_monomial,
    Finsupp.single_apply]

theorem polynomial_convolution (p q : Polynomial R) (n : ℕ) :
    (p*q).coeff n = convolution (fun i => p.coeff i) (fun i => q.coeff i) n := by
  rw [Polynomial.coeff_mul]
  exact Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun i j => p.coeff i * q.coeff j) n

private theorem swap_limits (u v : ℕ) (f : ℕ → R) :
    (∑ r ∈ range u, if r<v then f r else 0) =
      ∑ r ∈ range v, if r<u then f r else 0 := by
  classical
  have hs : (range u).filter (fun r => r<v) = (range v).filter (fun r => r<u) := by
    ext r
    simp [and_comm]
  simpa only [sum_filter] using congrArg (fun s : Finset ℕ => ∑ r ∈ s, f r) hs

theorem pairPoly_coeff (L : ℕ) (a x : ℕ → R) (h k i : ℕ) :
    (blockPoly L a h * blockPoly L x k).coeff i = pairCoeff L a x h k i := by
  rw [polynomial_convolution]
  unfold convolution
  simp only [blockPoly_coeff]
  let f : ℕ → R := fun r =>
    a (h*L+r) * (if i-r<L then x (k*L+(i-r)) else 0)
  calc
    _ = ∑ r ∈ range (i+1), if r<L then f r else 0 := by
      apply sum_congr rfl
      intro r _
      by_cases hr : r<L <;> simp [hr, f]
    _ = ∑ r ∈ range L, if r<i+1 then f r else 0 := swap_limits _ _ f
    _ = _ := by
      unfold pairCoeff
      apply sum_congr rfl
      intro r _
      by_cases h1 : r≤i <;> by_cases h2 : i-r<L <;>
        simp [f, Nat.lt_succ_iff, h1, h2]

noncomputable def diagonalPoly (L : ℕ) (a x : ℕ → R) (b : ℕ) : Polynomial R :=
  ∑ h ∈ range (b+1), blockPoly L a h * blockPoly L x (b-h)

noncomputable def previousPoly (L : ℕ) (a x : ℕ → R) (b : ℕ) : Polynomial R :=
  ∑ h ∈ range b, blockPoly L a h * blockPoly L x (b-1-h)

theorem diagonalPoly_coeff (L : ℕ) (a x : ℕ → R) (b i : ℕ) :
    (diagonalPoly L a x b).coeff i = diagonal L a x b i := by
  simp only [diagonalPoly, Polynomial.finsetSum_coeff, pairPoly_coeff, diagonal]

theorem previousPoly_coeff (L : ℕ) (a x : ℕ → R) (b i : ℕ) :
    (previousPoly L a x b).coeff i = previous L a x b i := by
  simp only [previousPoly, Polynomial.finsetSum_coeff, pairPoly_coeff, previous]

/-- Ordinary polynomial multiplication, partitioned into exactly the two
block-product diagonals that enter the packed checker. -/
theorem polynomial_block_convolution (p q : Polynomial R) (L b j : ℕ) (hj : j<L) :
    (p*q).coeff (b*L+j) =
      (diagonalPoly L (fun i => p.coeff i) (fun i => q.coeff i) b).coeff j +
      (previousPoly L (fun i => p.coeff i) (fun i => q.coeff i) b).coeff (L+j) := by
  rw [polynomial_convolution, diagonalPoly_coeff, previousPoly_coeff]
  exact convolution_eq_diagonals L b j _ _ hj

#print axioms convolution_eq_diagonals
#print axioms last_block
#print axioms diagonal_truncate
#print axioms polynomial_block_convolution

end MathLab.PhaseTen.BlockConvolution
