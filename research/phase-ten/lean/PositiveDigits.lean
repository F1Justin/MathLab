import PacketCoefficientList
import EndpointPackets
import PackedDigits

namespace MathLab.PhaseTen.Square
open MathLab.PhaseNine.Packed MathLab.PhaseTen.BlockConvolution MathLab.PhaseTen.Packets

theorem digit_in_slice (w L j x : ℕ) (hj : j<L) :
    digit w j ((x >>> (w*L)) % 2^(w*L)) = digit w (L+j) x := by
  apply Nat.eq_of_testBit_eq
  intro t
  simp only [digit, Nat.testBit_mod_two_pow, Nat.testBit_shiftRight]
  by_cases ht : t<w
  · have h : w*j+t<w*L := calc
      _ < w*j+w := Nat.add_lt_add_left ht _
      _ = w*(j+1) := (Nat.mul_succ _ _).symm
      _ ≤ _ := Nat.mul_le_mul_left w hj
    simp [ht,h,Nat.mul_add,Nat.add_assoc]
  · simp [ht]

theorem eval_positive (w : ℕ) (xs : List ℤ) (hp : ∀ z ∈ xs, 0≤z) :
    (listPoly xs).eval ((2:ℤ)^w) = (pack w xs Int.toNat : ℕ) := by
  induction xs with
  | nil => simp [listPoly,pack]
  | cons z xs ih =>
    have h := ih (fun v hv => hp v (List.mem_cons_of_mem _ hv))
    have hz := Int.toNat_of_nonneg (hp z (List.mem_cons_self ..))
    simp only [listPoly, Polynomial.eval_add, Polynomial.eval_C, Polynomial.eval_mul,
      Polynomial.eval_X, pack, List.foldr_cons, Nat.cast_add, Nat.cast_mul, Nat.cast_pow,
      Nat.cast_ofNat] at *
    rw [h,hz,add_comm]

theorem list_digit (w : ℕ) (xs : List ℤ) (j : ℕ) (hj : j<xs.length)
    (guard : ∀ z ∈ xs, 0≤z ∧ z.toNat<2^w) :
    digit w j ((listPoly xs).eval ((2:ℤ)^w)).toNat = (xs[j]?.getD 0).toNat := by
  rw [eval_positive w xs (fun z hz => (guard z hz).1),Int.toNat_natCast,
    digit_pack w xs Int.toNat (fun z hz => (guard z hz).2) ⟨j,hj⟩,
    List.getElem?_eq_getElem hj]
  rfl

theorem polynomial_digit (w N j : ℕ) (P : Polynomial ℤ) (hj : j<N)
    (supp : ∀ i, N≤i → P.coeff i=0)
    (guard : ∀ i<N, 0≤P.coeff i ∧ (P.coeff i).toNat<2^w) :
    digit w j (P.eval ((2:ℤ)^w)).toNat = (P.coeff j).toNat := by
  let xs := coefficients P N
  have size : xs.length=N := coefficients_length _ _
  have poly : listPoly xs=P := (listPoly_coefficients_iff P N).mpr supp
  have valid (z : ℤ) (hz : z∈xs) : 0≤z ∧ z.toNat<2^w := by
    obtain ⟨i,hi⟩ := List.get_of_mem hz
    have bound : i.val<N := size ▸ i.isLt
    have entry := coefficients_entry P N i.val
    change xs[i.val]?.getD 0 = _ at entry
    rw [if_pos bound, List.getElem?_eq_getElem i.isLt] at entry
    rw [← hi]
    change 0≤xs[i.val] ∧ (xs[i.val]).toNat < 2^w
    change xs[i.val] = P.coeff i.val at entry
    rw [entry]
    exact guard _ bound
  have h := list_digit w xs j (size ▸ hj) valid
  rw [poly] at h
  simpa only [xs,coefficients_entry,if_pos hj] using h

private theorem shift_as_power (w : ℕ) : ((1 <<< w : ℕ) : ℤ) = (2:ℤ)^w := by
  simp [Nat.shiftLeft_eq]

private theorem nonnegative_size (z : ℤ) (hz : 0≤z) : z.toNat=z.natAbs := by
  cases z <;> simp_all

theorem encode_positive_eval (xs : List ℤ) :
    encodePositive xs = (listPoly xs).eval ((2:ℤ)^positiveRadixWidth) := by
  rw [eval_listPoly, encodePositive, ← shift_as_power]
  rfl

private theorem positive_target (w L : ℕ) (target : List ℤ) (P : Polynomial ℤ)
    (size : target.length=L) (targetGuard : ∀ z ∈ target, 0≤z ∧ z.toNat<2^w)
    (supp : ∀ i, 3*L≤i → P.coeff i=0)
    (guard : ∀ i<3*L, 0≤P.coeff i ∧ (P.coeff i).toNat<2^w)
    (word : ((P.eval ((2:ℤ)^w)).toNat >>> (w*L)) % 2^(w*L) =
      ((listPoly target).eval ((2:ℤ)^w)).toNat)
    (j : ℕ) (hj : j<L) : target[j]?.getD 0 = P.coeff (L+j) := by
  have lt : L+j < 3*L := by omega
  have ht : j<target.length := size ▸ hj
  have eq := congrArg (digit w j) word
  change digit w j (((P.eval ((2:ℤ)^w)).toNat >>> (w*L)) % 2^(w*L)) =
    digit w j ((listPoly target).eval ((2:ℤ)^w)).toNat at eq
  rw [digit_in_slice w L j _ hj, polynomial_digit w (3*L) (L+j) P lt supp guard,
    list_digit w target j ht targetGuard] at eq
  have pos : 0≤target[j]?.getD 0 := by
    rw [List.getElem?_eq_getElem ht]
    exact (targetGuard _ (List.getElem_mem ht)).1
  exact (Int.toNat_of_nonneg pos).symm.trans ((congrArg Int.ofNat eq.symm).trans
    (Int.toNat_of_nonneg (guard _ lt).1))

private theorem unsigned_slice (x y : ℤ) (w n : ℕ)
    (ok : Int.ofNat ((x.toNat >>> (w*n)) % (1 <<< (w*n)))=y) :
    (x.toNat >>> (w*n)) % 2^(w*n) = y.toNat := by
  have eq := congrArg Int.toNat ok
  change (x.toNat >>> (w*n)) % (1 <<< (w*n))=y.toNat at eq
  simpa only [Nat.shiftLeft_eq,Nat.one_mul] using eq

private theorem target_guard (z : ℤ) (w : ℕ) (hz : 0≤z)
    (hb : z.natAbs<1 <<< w) {v : ℕ} (limit : (1 <<< w : ℕ) ≤ 2^v) :
    0≤z ∧ z.toNat<2^v := ⟨hz,(nonnegative_size z hz).symm ▸ hb.trans_le limit⟩

#print axioms positive_target

/-- The accepted central slice contains exactly the specified
nonnegative coefficients of the integer product polynomial. -/
theorem squareBlock_coeff (target : List ℤ) (current previous : ℤ) (P : Polynomial ℤ)
    (ok : squareBlock target current previous = true)
    (repr : previous+((1 <<< (positiveRadixWidth*length) : ℕ) : ℤ)*current =
      P.eval ((2:ℤ)^positiveRadixWidth))
    (supp : ∀ i, 3*length≤i → P.coeff i=0)
    (guard : ∀ i<3*length, 0≤P.coeff i ∧ (P.coeff i).toNat<2^positiveRadixWidth)
    (j : ℕ) (hj : j<length) : target[j]?.getD 0 = P.coeff (length+j) := by
  simp only [squareBlock,Bool.and_eq_true,beq_iff_eq,List.all_eq_true,
    decide_eq_true_eq] at ok
  have lim : (1 <<< 15510 : ℕ) ≤ 2^positiveRadixWidth := by decide +kernel
  have tg (z : ℤ) (hz : z∈target) : 0≤z ∧ z.toNat<2^positiveRadixWidth :=
    target_guard z 15510 (ok.1.2 z hz).1 (ok.1.2 z hz).2 lim
  have lhs := unsigned_slice _ _ positiveRadixWidth length ok.2
  change previous + Int.ofNat (1 <<< (positiveRadixWidth*length))*current =
    P.eval ((2:ℤ)^positiveRadixWidth) at repr
  rw [repr, encode_positive_eval] at lhs
  exact positive_target _ _ target P ok.1.1 tg supp guard lhs j hj

#print axioms digit_in_slice
#print axioms polynomial_digit
#print axioms squareBlock_coeff
end MathLab.PhaseTen.Square
