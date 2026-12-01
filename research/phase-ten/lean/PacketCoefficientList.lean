import BlockPacketEvaluation

/-! Recover the finite signed coefficient list used by the digit checker
from its ordinary polynomial. All statements are independent of the row. -/
namespace MathLab.PhaseTen.BlockConvolution

open Finset MathLab.PhaseTen.Packets

noncomputable def coefficients (P : Polynomial ℤ) (N : ℕ) : List ℤ :=
  List.ofFn fun i : Fin N => P.coeff i

@[simp] theorem coefficients_length (P : Polynomial ℤ) (N : ℕ) :
    (coefficients P N).length = N := by simp [coefficients]

theorem coefficients_entry (P : Polynomial ℤ) (N i : ℕ) :
    ((coefficients P N)[i]?).getD 0 = if i<N then P.coeff i else 0 := by
  by_cases hi : i<N
  · have hn : i<(coefficients P N).length := by simpa using hi
    rw [List.getElem?_eq_getElem hn, if_pos hi] <;> simp [coefficients]
  · have hn : (coefficients P N).length≤i := by rw [coefficients_length]; omega
    rw [List.getElem?_eq_none hn, if_neg hi] <;> rfl

theorem listPoly_coefficients_iff (P : Polynomial ℤ) (N : ℕ) :
    listPoly (coefficients P N) = P ↔ ∀ i, N≤i → P.coeff i=0 := by
  constructor
  · intro eq i hi
    have h := congrArg (fun Q : Polynomial ℤ => Q.coeff i) eq
    simp only [listPoly_coeff, coefficients_entry, if_neg (Nat.not_lt.mpr hi)] at h
    exact h.symm
  · intro support
    apply Polynomial.ext
    intro i
    rw [listPoly_coeff, coefficients_entry]
    by_cases hi : i<N
    · rw [if_pos hi]
    · rw [if_neg hi, support i (by omega)]

theorem coefficients_listPoly (vs : List ℤ) :
    coefficients (listPoly vs) vs.length = vs := by
  apply List.ext_getElem (by simp)
  intro i _ hi
  simp [coefficients, listPoly_coeff, List.getElem?_eq_getElem hi]

private theorem shifted_unit (w : ℕ) : ((1 <<< w : ℕ) : ℤ) = (2:ℤ)^w := by
  simp [Nat.shiftLeft_eq]

private theorem radix_eq_two_pow : radix = (2:ℤ)^width := shifted_unit width

theorem signed_fold_eq_encode (vs : List ℤ) :
    vs.foldr (fun z acc => (2:ℤ)^width*acc+z) 0 = encode vs := by
  induction vs with
  | nil => rfl
  | cons z vs ih =>
    change (2:ℤ)^width * vs.foldr (fun v acc => (2:ℤ)^width*acc+v) 0 + z =
      z + radix * encode vs
    rw [ih, ← radix_eq_two_pow, add_comm]

/-- The right side is definitionally the signed base-word interpretation
in Digits.signed. Thus this lemma supplies the repr argument of middle_sound. -/
theorem eval_eq_signed_coefficients (P : Polynomial ℤ) (N : ℕ)
    (support : ∀ i, N≤i → P.coeff i=0) :
    P.eval radix = (coefficients P N).foldr (fun z acc => (2:ℤ)^width*acc+z) 0 := by
  rw [signed_fold_eq_encode, encode_eq_eval, (listPoly_coefficients_iff P N).mpr support]

private theorem pair_zero (L : ℕ) (a x : ℕ → ℤ) (h k i : ℕ) (hi : 2*L≤i) :
    pairCoeff L a x h k i = 0 := by
  unfold pairCoeff
  apply sum_eq_zero
  intro r hr
  have hr' := mem_range.mp hr
  have outside : ¬(r≤i ∧ i-r<L) := by omega
  simp [outside]

theorem diagonal_support (L b i : ℕ) (a x : ℕ → ℤ) (hi : 2*L≤i) :
    (diagonalPoly L a x b).coeff i=0 ∧ (previousPoly L a x b).coeff i=0 := by
  rw [diagonalPoly_coeff, previousPoly_coeff]
  constructor
  · unfold diagonal
    exact sum_eq_zero (fun h _ => pair_zero L a x h (b-h) i hi)
  · unfold previous
    exact sum_eq_zero (fun h _ => pair_zero L a x h (b-1-h) i hi)

theorem joined_support (L b i : ℕ) (a x : ℕ → ℤ) (hi : 3*L≤i) :
    (joinedPoly L b a x).coeff i=0 := by
  have hl : L≤i := by omega
  rw [joinedPoly, Polynomial.coeff_add, Polynomial.coeff_X_pow_mul', if_pos hl,
    (diagonal_support L b (i-L) a x (by omega)).1,
    (diagonal_support L b i a x (by omega)).2, add_zero]

/-- The physical convolution is literally the indicated entry of the
length-3L list after the same signed integer is expressed in packet radix. -/
theorem joined_list_semantics (L b j : ℕ) (a x : ℕ → ℤ) (hj : j<L) :
    let P := joinedPoly L b a x
    (coefficients P (3*L)).length = 3*L ∧
    P.eval radix = (coefficients P (3*L)).foldr (fun z acc => (2:ℤ)^width*acc+z) 0 ∧
    ((coefficients P (3*L))[L+j]?).getD 0 = convolution a x (b*L+j) := by
  dsimp only
  refine ⟨coefficients_length _ _, eval_eq_signed_coefficients _ _
    (fun i hi => joined_support L b i a x hi), ?_⟩
  rw [coefficients_entry, if_pos (show L+j<3*L by omega), joinedPoly_coeff L b j a x hj]

#print axioms listPoly_coefficients_iff
#print axioms eval_eq_signed_coefficients
#print axioms joined_list_semantics

end MathLab.PhaseTen.BlockConvolution
