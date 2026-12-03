import BlockConvolution
import EndpointPackets

namespace MathLab.PhaseTen.Square
open MathLab.PhaseTen.Packets MathLab.PhaseTen.BlockConvolution Finset

theorem back_entry (p q : Packet) (hp : p.center.length=64) (hq : q.center.length=64)
    (j : ℕ) (hj : j<64) :
    (backwards p q)[j]? = if j<53 then p.center[52-j]? else q.center[116-j]? := by
  have hc : (p.center.take 53).length=53 := by simp [hp]
  have hd : (q.center.drop 53).length=11 := by simp [hq]
  unfold backwards
  by_cases h : j<53
  · rw [if_pos h,List.getElem?_append_left (by simpa [hc] using h),
      List.getElem?_reverse' (j:=52-j) (by rw [hc]; omega),
      List.getElem?_take_of_lt (by omega)]
  · rw [if_neg h,List.getElem?_append_right (by simp [hc]; omega),List.length_reverse,hc,
      List.getElem?_reverse' (j:=63-j) (by rw [hd]; omega), List.getElem?_drop,
      show 53+(63-j)=116-j by omega]

theorem dot_range (xs ys : List ℤ) :
    dot xs ys = ∑ j ∈ range xs.length, xs[j]?.getD 0 * ys[j]?.getD 0 := by
  induction xs generalizing ys with
  | nil => simp [dot]
  | cons x xs ih =>
    cases ys with
    | nil => simp [dot]
    | cons y ys =>
      rw [List.length_cons,sum_range_succ']
      simp only [List.getElem?_cons_succ,List.getElem?_cons_zero,Option.getD_some]
      change x*y + dot xs ys = _ + x*y
      rw [ih, add_comm]

theorem sum_block_ranges {R : Type*} [AddCommMonoid R] (L b : ℕ) (f : ℕ → R) :
    (∑ h ∈ range b, ∑ j ∈ range L, f (h*L+j)) =
      ∑ i ∈ range (b*L), f i := by
  induction b with
  | zero => simp
  | succ b ih => rw [sum_range_succ, Nat.succ_mul, sum_range_add, ← ih]

/-- A row of 64 dot-product terms may be read in physical order, even
when the descending sequence crosses from one stored packet to another. -/
theorem sum_compact_dots (L blocks n : ℕ) (row reverse : ℕ → List ℤ) (a x : ℕ → ℤ)
    (size : ∀ b<blocks, (row b).length=L)
    (entries : ∀ b<blocks, ∀ j<L, ((row b)[j]?).getD 0 = a (b*L+j))
    (back : ∀ b<blocks, ∀ j<L, ((reverse b)[j]?).getD 0 = x (n-(b*L+j)))
    (cover : blocks*L≤n+1) (tail : ∀ i, blocks*L≤i → a i=0) :
    (∑ b ∈ range blocks, dot (row b) (reverse b)) = convolution a x n := by
  calc
    _ = ∑ b ∈ range blocks, ∑ j ∈ range L, a (b*L+j)*x (n-(b*L+j)) := by
      apply sum_congr rfl
      intro b hb
      have h := mem_range.mp hb
      rw [dot_range,size b h]
      exact sum_congr rfl (fun j hj => by rw [entries b h j (mem_range.mp hj),
        back b h j (mem_range.mp hj)])
    _ = ∑ i ∈ range (blocks*L), a i*x (n-i) :=
      sum_block_ranges L blocks (fun i => a i*x (n-i))
    _ = _ := by
      apply sum_subset (range_mono cover)
      intro i _ hi
      rw [tail i (Nat.le_of_not_gt (fun h => hi (mem_range.mpr h))),zero_mul]

/-- The Cauchy product of any three infinite coefficient sequences is
associative at each index. Only coefficients up to that index enter. -/
theorem convolution_assoc {S : Type*} [Semiring S] (a b c : ℕ → S) (n : ℕ) :
    convolution (convolution a b) c n = convolution a (convolution b c) n := by
  classical
  let trunc (v : ℕ → S) := blockPoly (n+1) v 0
  have coeff (v : ℕ → S) (i : ℕ) (hi : i≤n) : (trunc v).coeff i = v i := by
    simp [trunc,blockPoly_coeff,show i<n+1 by omega]
  have congr_at (v w : ℕ → S) (P Q : Polynomial S) (m : ℕ) (hm : m≤n)
      (vp : ∀ i≤m, P.coeff i=v i) (wq : ∀ i≤m, Q.coeff i=w i) :
      (P*Q).coeff m = convolution v w m := by
    rw [polynomial_convolution]
    unfold convolution
    apply sum_congr rfl
    intro i hi
    change P.coeff i * Q.coeff (m-i) = v i * w (m-i)
    rw [vp i (by have := mem_range.mp hi; omega),wq (m-i) (Nat.sub_le ..)]
  have pair (v w : ℕ → S) (m : ℕ) (hm : m≤n) :
      (trunc v*trunc w).coeff m=convolution v w m :=
    congr_at v w _ _ m hm (fun i h => coeff v i (h.trans hm)) (fun i h => coeff w i (h.trans hm))
  rw [← congr_at _ _ (trunc a*trunc b) (trunc c) n le_rfl (pair a b) (coeff c),
    mul_assoc, congr_at _ _ (trunc a) (trunc b*trunc c) n le_rfl (coeff a) (pair b c)]

#print axioms back_entry
#print axioms sum_compact_dots
#print axioms convolution_assoc
end MathLab.PhaseTen.Square
