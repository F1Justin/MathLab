import Row18420AllSquares
import ActualTapes
import PositiveDigits
import BlockCoefficientBounds

namespace MathLab.PhaseTen.Square
open Finset Polynomial MathLab.PhaseTen.Packets MathLab.PhaseTen.BlockConvolution
open MathLab.PhaseTen.Actual

theorem mark_bounds (s : ℕ) : 0≤u s ∧ (u s).natAbs≤2^7711 := by
  by_cases hs : s/64<23
  · have h := input_at s hs
    simp only [Input.entry, Bool.and_eq_true, decide_eq_true_eq] at h
    exact ⟨h.1.1.2, h.1.2.le.trans_eq (by rw [Nat.shiftLeft_eq,Nat.one_mul])⟩
  · rw [(outside_input s (by omega)).2]
    exact ⟨le_refl _,Nat.zero_le _⟩

private def words (h : ℕ) := encodePositive (markTape h)
private def q : ℤ := (2:ℤ)^positiveRadixWidth

private theorem at_word (h : ℕ) :
    longWord words h=(blockPoly length u h).eval q := by
  have eq := blockPoly_of_entries length h u (markTape h)
    (tape_entries length markTape (fun k => (input_sizes k).2) h)
  rw [← eq]
  by_cases hh : h<23
  · exact (if_pos hh : longWord words h=words h).trans (encode_positive_eval _)
  · rw [longWord,if_neg hh,(absent_kernel h (by omega)).2]
    simp [listPoly]

private theorem square_eval (b : ℕ) :
    squareDiagonal b words=(diagonalPoly length u u b).eval q := by
  classical
  unfold squareDiagonal
  rw [sumTerms_eq_range]
  let f (h : ℕ) := longWord words h*longWord words (b-h)
  calc
    _ = ∑ h ∈ range (b+1), f h := by
      apply sum_subset (range_mono (Nat.min_le_left _ _))
      intro i hi hm
      have hn : ¬i<23 := by
        intro h
        exact hm (mem_range.mpr (lt_min (mem_range.mp hi) h))
      simp [f,longWord,hn]
    _ = _ := by
      change _ = Polynomial.evalRingHom q (∑ h ∈ range (b+1), _)
      rw [map_sum]
      apply sum_congr rfl
      intro h _
      change longWord words h * longWord words (b-h) = (_*_ : Polynomial ℤ).eval q
      rw [eval_mul,at_word,at_word]

private theorem prev_eval (b : ℕ) :
    previousSquare b words=(previousPoly length u u b).eval q := by
  cases b with
  | zero => simp [previousSquare, previousPoly]
  | succ b => simpa [previousSquare,previousPoly,diagonalPoly] using square_eval b

private theorem shift_pow (w L : ℕ) :
    ((1 <<< (w*L) : ℕ) : ℤ) = ((2:ℤ)^w)^L := by
  simp [Nat.shiftLeft_eq,pow_mul]

private theorem square_repr (b : ℕ) :
    previousSquare b words+((1 <<< (positiveRadixWidth*length) : ℕ) : ℤ)*
      squareDiagonal b words = (joinedPoly length b u u).eval q := by
  rw [prev_eval,square_eval,shift_pow]
  simp only [joinedPoly,eval_add,eval_mul,eval_pow,eval_X]
  exact add_comm _ _

private theorem pair_pos (L h k i : ℕ) :
    0 ≤ pairCoeff L u u h k i := by
  apply sum_nonneg
  intro r _
  split
  · exact mul_nonneg (mark_bounds _).1 (mark_bounds _).1
  · exact le_rfl

private theorem joined_pos (L b i : ℕ) :
    0≤(joinedPoly L b u u).coeff i := by
  rw [joinedPoly,coeff_add,coeff_X_pow_mul',previousPoly_coeff]
  apply add_nonneg
  · split
    · rw [diagonalPoly_coeff]
      exact sum_nonneg (fun _ _ => pair_pos ..)
    · exact le_rfl
  · exact sum_nonneg (fun _ _ => pair_pos ..)

set_option exponentiation.threshold 20000 in
private theorem positive_carry (b : ℕ) (hb : b<46) :
    2*(b+1)*64*(2:ℕ)^7711*2^7711 < 2^positiveRadixWidth := by
  have h := Nat.mul_le_mul_left 2 (show b+1≤46 by omega)
  have h64 := Nat.mul_le_mul_right 64 h
  exact (Nat.mul_le_mul_right (2^7711) (Nat.mul_le_mul_right (2^7711) h64)).trans_lt
    (by decide +kernel)

private theorem toNat_le_size (z : ℤ) : z.toNat≤z.natAbs := by cases z <;> simp

private theorem joined_carry (L b i A w : ℕ) (x : ℕ → ℤ)
    (bounds : ∀ n, (x n).natAbs≤A) (limit : 2*(b+1)*L*A*A<2^w) :
    ((joinedPoly L b x x).coeff i).toNat<2^w :=
  (toNat_le_size _).trans_lt ((joined_coeff_natAbs_le L b i A A x x bounds bounds).trans_lt limit)

theorem square_entry (b j : ℕ) (hb : b<46) (hj : j<length) :
    (squareTape b)[j]?.getD 0 = convolution u u (b*length+j) := by
  let P := joinedPoly length b u u
  have guard (i : ℕ) (_ : i<3*length) : 0≤P.coeff i ∧ (P.coeff i).toNat<2^positiveRadixWidth := by
    exact ⟨joined_pos length b i,joined_carry length b i (2^7711) positiveRadixWidth u
      (fun n => (mark_bounds n).2) (positive_carry b hb)⟩
  have h := squareBlock_coeff (squareTape b) (squareDiagonal b words) (previousSquare b words)
    P (allSquarePackets b hb) (square_repr b)
    (fun i hi => joined_support length b i u u hi) guard j hj
  exact h.trans (joinedPoly_coeff length b j u u hj)

#print axioms mark_bounds
#print axioms square_entry
end MathLab.PhaseTen.Square
