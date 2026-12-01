import DigitSound
import PacketCoefficientList

namespace MathLab.PhaseTen.BlockConvolution
open Polynomial MathLab.PhaseTen.Packets MathLab.PhaseTen.Digits

/-- An accepted central bit is a nonnegative coefficient of an actual
polynomial after checking its support and the common signed digit bound. -/
theorem middle_polynomial (P : Polynomial ℤ) (start count j : ℕ)
    (support : ∀ i, 3*length ≤ i → P.coeff i=0)
    (guard : ∀ i < 3*length, 0 ≤ P.coeff i+(half:ℤ) ∧
      (P.coeff i+(half:ℤ)).toNat < 2^width)
    (kind : (start=0 ∧ count=64) ∨ (start=1 ∧ count=63) ∨ (start=0 ∧ count=53))
    (hj : j<count) (ht : length+start+j < 3*length)
    (test : middleNonneg (P.eval radix) start count = true) :
    0 ≤ P.coeff (length+start+j) := by
  let xs := coefficients P (3*length)
  have size : xs.length = 3*length := coefficients_length _ _
  have at_index (i : Fin xs.length) : xs.get i = P.coeff i := by
    have hi : i.val < 3*length := size ▸ i.isLt
    have h := coefficients_entry P (3*length) i
    rw [if_pos hi] at h
    change xs[i.val]?.getD 0 = _ at h
    rw [List.getElem?_eq_getElem i.isLt] at h
    exact h
  have accept := middle_sound (P.eval radix) xs start count j size
    (eval_eq_signed_coefficients P _ support) (by
      intro z hz
      obtain ⟨i,hi⟩ := List.get_of_mem hz
      rw [← hi,at_index i]
      exact guard i (size ▸ i.isLt)) kind hj (size ▸ ht) test
  simpa only [at_index] using accept

/-- For every block used by the actual row the only other prerequisites of
the signed digit lemma are the carry guard and the polynomial identities. -/
theorem row_mask_shape (b : ℕ) (hb : b<288) :
    let first := if b=0 then 1 else 0
    let last := min length (18421-b*length)
    (first=0 ∧ last-first=64) ∨ (first=1 ∧ last-first=63) ∨
      (first=0 ∧ last-first=53) := by
  dsimp only
  change _ ∨ _ ∨ _
  unfold length
  by_cases h0 : b=0
  · subst b
    decide
  · simp only [if_neg h0]
    by_cases h : b=287
    · subst b
      decide
    · left
      rw [Nat.min_eq_left (by omega : 64 ≤ 18421-b*64)]
      decide

/-- True integer separation of the three block-polynomial coefficients.
The first two comparisons are signed, and the third includes radius slack. -/
theorem row_middle_bounds (C E L : ℤ)
    (h1 : 0 ≤ (L-1)+C) (h2 : 0 ≤ (L-1)-C) (h3 : 0 ≤ E-2*L) :
    C.natAbs < L.toNat ∧ 2*L ≤ E := by
  have hL : 0<L := by omega
  cases C <;> simp_all <;> omega

#print axioms middle_polynomial
#print axioms row_mask_shape
#print axioms row_middle_bounds
end MathLab.PhaseTen.BlockConvolution
