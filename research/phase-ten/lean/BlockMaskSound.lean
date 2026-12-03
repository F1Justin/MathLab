import PolynomialMasks
import LocalRowPolynomial

namespace MathLab.PhaseTen.BlockConvolution
open Polynomial MathLab.PhaseTen.Packets MathLab.PhaseTen.Digits

private def maskOp {α : Type*} [Add α] [Sub α] (plus : Bool) (l r : α) : α :=
  if plus then l+r else l-r

private theorem maskOp_eval (plus : Bool) (L : ℕ) (P J : Polynomial ℤ) (q : ℤ) :
    (maskOp plus (Polynomial.X^L*P) J).eval q =
      maskOp plus (q^L*P.eval q) (J.eval q) := by
  cases plus <;> simp [maskOp]

private theorem maskOp_coeff (plus : Bool) (L j : ℕ) (P J : Polynomial ℤ) :
    (maskOp plus (Polynomial.X^L*P) J).coeff (L+j) =
      maskOp plus (P.coeff j) (J.coeff (L+j)) := by
  have shift : ((Polynomial.X^L*P).coeff (L+j))=P.coeff j := by
    rw [Nat.add_comm L j, Polynomial.coeff_X_pow_mul]
  cases plus <;> simp only [maskOp, Bool.false_eq_true, if_false, if_true,
    Polynomial.coeff_sub, Polynomial.coeff_add, shift]

private theorem shifted_half (w : ℕ) : (1 <<< w : ℕ)=2^w := by simp [Nat.shiftLeft_eq]

private theorem guard_of_bound {z : ℤ} (h : z.natAbs < 2^(width-1)) :
    0≤z+(half:ℤ) ∧ (z+(half:ℤ)).toNat<2^width := by
  have e : half=2^(width-1) := shifted_half _
  rw [e]
  exact guard_of_natAbs_lt width (by decide) z h

private theorem upper_lane (L n : ℕ) (hn : 3*L≤n) : L≤n ∧ L≤n-L := by omega

private theorem middle_index (L first j : ℕ) (hj : first+j<L) :
    L+first+j<3*L := by omega

private theorem mask_support (plus : Bool) (L n : ℕ) (P J : Polynomial ℤ)
    (leftZero : ∀ i, L≤i → P.coeff i=0) (rightZero : J.coeff n=0)
    (hn : 3*L≤n) : (maskOp plus (Polynomial.X^L*P) J).coeff n=0 := by
  have shift := (Polynomial.coeff_X_pow_mul' P L n).trans
    ((if_pos (upper_lane L n hn).1).trans (leftZero _ (upper_lane L n hn).2))
  cases plus
  · change (Polynomial.X^L*P-J).coeff n=0
    rw [Polynomial.coeff_sub, shift, rightZero, sub_zero]
  · change (Polynomial.X^L*P+J).coeff n=0
    rw [Polynomial.coeff_add, shift, rightZero, add_zero]

private theorem mask_carry (plus : Bool) (L b n A X D H : ℕ) (a x : ℕ → ℤ) (P : Polynomial ℤ)
    (kh : ∀ i, (a i).natAbs≤A) (xh : ∀ i, (x i).natAbs≤X)
    (direct : ∀ i, (P.coeff i).natAbs≤D) (capacity : D+2*(b+1)*L*A*X<H) :
    ((maskOp plus (Polynomial.X^L*P) (joinedPoly L b a x)).coeff n).natAbs<H := by
  have c := checkBlock_coeff_bounds L b n A X D a x P kh xh direct
  cases plus
  · exact Nat.lt_of_le_of_lt c.2 capacity
  · exact Nat.lt_of_le_of_lt c.1 capacity

private theorem local_mask_support (plus : Bool) (L b n : ℕ) (a x : ℕ → ℤ)
    (xs : List ℤ) (cap slope : ℤ) (size : xs.length≤L) (hn : 3*L≤n) :
    (maskOp plus (Polynomial.X^L*localRow (b*L) L xs cap slope)
      (joinedPoly L b a x)).coeff n=0 :=
  mask_support plus L n (localRow (b*L) L xs cap slope) (joinedPoly L b a x)
    (fun i hi => localRow_zero (b*L) L i xs cap slope size hi)
    (joined_support L b n a x hn) hn

#print axioms mask_support
#print axioms mask_carry
#print axioms local_mask_support

set_option maxRecDepth 4096 in
/-- A single true mask yields its ordinary convolution inequality for a
stored lane. The two operation signs use the same carry and support proof. -/
theorem actual_mask_lane (plus : Bool) (b first count j : ℕ) (hb : b<288)
    (a x : ℕ → ℤ) (xs : List ℤ) (cap slope : ℤ)
    (kh : ∀ i, (a i).natAbs≤2^7720) (xh : ∀ i, (x i).natAbs≤2^7050)
    (size : xs.length≤length) (entries : ∀ z ∈ xs, z.natAbs≤2^7050)
    (near : ∀ i, i<length → (xs[i]?).getD 0=x (b*length+i))
    (hc : cap.natAbs≤2^7736) (hs : slope.natAbs≤2^7700)
    (kind : (first=0 ∧ count=64) ∨ (first=1 ∧ count=63) ∨ (first=0 ∧ count=53))
    (hj : j<count) (hl : first+j<length)
    (test : middleNonneg
      (if plus then pitch*(cap*ones length+slope*indexed (b*length) xs) +
          (joinedPoly length b a x).eval radix
       else pitch*(cap*ones length+slope*indexed (b*length) xs) -
          (joinedPoly length b a x).eval radix) first count = true) :
    let i := b*length+(first+j)
    0 ≤ (if plus then (cap+slope*(i:ℤ)*x i)+convolution a x i
      else (cap+slope*(i:ℤ)*x i)-convolution a x i) := by
  let P := localRow (b*length) length xs cap slope
  let J := joinedPoly length b a x
  let W := maskOp plus (Polynomial.X^length*P) J
  have support (n : ℕ) (hn : 3*length≤n) : W.coeff n=0 :=
    local_mask_support plus length b n a x xs cap slope size hn
  have guard (n : ℕ) (_ : n<3*length) : 0≤W.coeff n+(half:ℤ) ∧
      (W.coeff n+(half:ℤ)).toNat < 2^width := by
    have local_bound := fun v : ℕ =>
      actual_localRow_bound b v xs cap slope hb size entries hc hs
    exact guard_of_bound (mask_carry plus length b n (2^7720) (2^7050) (2^14770)
      (2^(width-1)) a x P kh xh local_bound (actual_carry_limit b hb))
  have accept : middleNonneg (W.eval radix) first count = true := by
    change middleNonneg ((maskOp plus (Polynomial.X^length*P) J).eval radix) _ _ = true
    rw [maskOp_eval, ← packet_pitch, show P.eval radix = _ from
      localRow_eval (b*length) length xs cap slope]
    exact test
  have hn := middle_polynomial W first count j support guard kind hj
    (middle_index length first j hl) accept
  rw [Nat.add_assoc, show W.coeff (length+(first+j)) =
    maskOp plus (P.coeff (first+j)) (J.coeff (length+(first+j))) from maskOp_coeff ..] at hn
  have hP : P.coeff (first+j) =
      cap+slope*((b*length+(first+j) : ℕ):ℤ)*x (b*length+(first+j)) := by
    rw [show P=localRow (b*length) length xs cap slope by rfl, localRow_coeff,
      if_pos hl, mul_one, near _ hl]
  rw [hP, show J.coeff (length+(first+j)) = _ from joinedPoly_coeff length b _ a x hl] at hn
  exact hn

#print axioms actual_mask_lane

end MathLab.PhaseTen.BlockConvolution
