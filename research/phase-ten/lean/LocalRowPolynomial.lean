import BlockCoefficientBounds
import PacketOnes

/-! Local cap and indexed-row polynomials for the three integer expressions
in checkBlock. Every coefficient and both emitted scalar encodings are explicit. -/
namespace MathLab.PhaseTen.BlockConvolution

open MathLab.PhaseTen.Packets

noncomputable def indexedPoly (start : ℕ) (xs : List ℤ) : Polynomial ℤ :=
  listPoly ((xs.zipIdx start).map fun (z,i) => (i : ℤ)*z)

theorem indexedPoly_eval (start : ℕ) (xs : List ℤ) :
    (indexedPoly start xs).eval radix = indexed start xs := (encode_eq_eval _).symm

#print axioms indexedPoly_eval

theorem indexedPoly_coeff (start : ℕ) (xs : List ℤ) (i : ℕ) :
    (indexedPoly start xs).coeff i = ((start+i : ℕ) : ℤ)*(xs[i]?).getD 0 := by
  unfold indexedPoly
  rw [listPoly_coeff]
  induction xs generalizing start i with
  | nil => simp
  | cons z xs ih =>
    cases i with
    | zero => simp
    | succ i =>
      simpa [List.zipIdx_cons, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using
        ih (start+1) i

#print axioms indexedPoly_coeff

noncomputable def localRow (start L : ℕ) (xs : List ℤ) (cap slope : ℤ) : Polynomial ℤ :=
  Polynomial.C cap * onesPoly L + Polynomial.C slope * indexedPoly start xs

private theorem localRow_eval_at (w : ℤ) (start L : ℕ) (xs : List ℤ) (cap slope : ℤ) :
    (localRow start L xs cap slope).eval w =
      cap*(onesPoly L).eval w + slope*(indexedPoly start xs).eval w := by
  simp only [localRow, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C]

theorem localRow_eval (start L : ℕ) (xs : List ℤ) (cap slope : ℤ) :
    (localRow start L xs cap slope).eval radix = cap*ones L + slope*indexed start xs :=
  (localRow_eval_at radix start L xs cap slope).trans
    (congrArg₂ (fun k v : ℤ => cap*k+slope*v) (onesPoly_eval L) (indexedPoly_eval start xs))

#print axioms localRow_eval

theorem localRow_coeff (start L i : ℕ) (xs : List ℤ) (cap slope : ℤ) :
    (localRow start L xs cap slope).coeff i =
      cap*(if i<L then 1 else 0) + slope*((start+i : ℕ) : ℤ)*(xs[i]?).getD 0 := by
  rw [localRow, Polynomial.coeff_add, Polynomial.coeff_C_mul, Polynomial.coeff_C_mul,
    onesPoly_coeff, indexedPoly_coeff, mul_assoc]

theorem localRow_zero (start L i : ℕ) (xs : List ℤ) (cap slope : ℤ)
    (size : xs.length≤L) (hi : L≤i) :
    (localRow start L xs cap slope).coeff i = 0 := by
  rw [localRow_coeff, if_neg (by omega), List.getElem?_eq_none (size.trans hi)]
  simp

#print axioms localRow_zero

theorem localRow_bound (start L i N A : ℕ) (xs : List ℤ) (cap slope : ℤ)
    (size : xs.length≤L) (indexBound : start+L≤N+1)
    (entries : ∀ z ∈ xs, z.natAbs≤A) :
    ((localRow start L xs cap slope).coeff i).natAbs ≤ cap.natAbs+slope.natAbs*N*A := by
  by_cases hi : i<L
  · have hz : ((xs[i]?).getD 0).natAbs≤A := by
      cases eq : xs[i]? with
      | none => simp
      | some z => exact entries z (List.mem_of_getElem? eq)
    rw [localRow_coeff, if_pos hi, mul_one]
    apply (Int.natAbs_add_le _ _).trans
    apply Nat.add_le_add_left
    rw [Int.natAbs_mul, Int.natAbs_mul, Int.natAbs_natCast]
    exact Nat.mul_le_mul (Nat.mul_le_mul_left _ (by omega : start+i≤N)) hz
  · rw [localRow_zero start L i xs cap slope size (by omega)]
    simp

#print axioms localRow_bound

theorem actual_localRow_bound (b i : ℕ) (xs : List ℤ) (cap slope : ℤ)
    (hb : b<288) (size : xs.length≤64) (entries : ∀ z ∈ xs, z.natAbs≤2^7050)
    (hc : cap.natAbs≤2^7736) (hs : slope.natAbs≤2^7700) :
    ((localRow (b*64) 64 xs cap slope).coeff i).natAbs ≤ 2^14770 := by
  have h := localRow_bound (b*64) 64 i 18431 (2^7050) xs cap slope size (by omega) entries
  have h1 := Nat.mul_le_mul_right 18431 hs
  have h2 := Nat.mul_le_mul_right (2^7050) h1
  exact h.trans ((Nat.add_le_add hc h2).trans actual_local_limit)

#print axioms localRow_coeff
#print axioms actual_localRow_bound

end MathLab.PhaseTen.BlockConvolution
