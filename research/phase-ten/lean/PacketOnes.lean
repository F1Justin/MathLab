import BlockPacketEvaluation
import Mathlib.Tactic.Ring

/-! A run of unit digits, first proved at symbolic width and length. -/
namespace MathLab.PhaseTen.BlockConvolution

open MathLab.PhaseTen.Packets

noncomputable def onesPoly (L : ℕ) : Polynomial ℤ := listPoly (List.replicate L 1)

theorem onesPoly_coeff (L i : ℕ) :
    (onesPoly L).coeff i = if i<L then 1 else 0 := by
  rw [onesPoly, listPoly_coeff]
  by_cases hi : i<L
  · have h : i<(List.replicate L (1:ℤ)).length := by simpa using hi
    rw [if_pos hi, List.getElem?_eq_getElem h]
    simp
  · have h : (List.replicate L (1:ℤ)).length≤i := by simpa using (Nat.le_of_not_gt hi)
    rw [if_neg hi, List.getElem?_eq_none h] <;> rfl

#print axioms onesPoly_coeff

private def geom (q : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => 1+q*geom q n

private theorem geom_mul (q n : ℕ) (hq : 1≤q) :
    (q-1)*geom q n + 1 = q^n := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    change (q-1)*(1+q*geom q n)+1 = q^(n+1)
    calc
      _ = ((q-1)+1)+q*((q-1)*geom q n) := by ring
      _ = q*((q-1)*geom q n + 1) := by rw [Nat.sub_add_cancel hq]; ring
      _ = q^(n+1) := by rw [ih, pow_succ, Nat.mul_comm]

private theorem geom_div (q n : ℕ) (hq : 1<q) :
    (q^n-1)/(q-1) = geom q n := by
  have h := geom_mul q n (Nat.le_of_lt hq)
  rw [show q^n-1=(q-1)*geom q n by omega]
  exact Nat.mul_div_cancel_left _ (by omega)

#print axioms geom_div

private theorem ones_at_nat (q n : ℕ) :
    (onesPoly n).eval (q:ℤ) = (geom q n : ℕ) := by
  rw [onesPoly, eval_listPoly]
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.replicate_succ, List.foldr_cons, ih]
    change 1+(q:ℤ)*(geom q n : ℕ) = ((1+q*geom q n : ℕ) : ℤ)
    simp

private theorem ones_word (w n : ℕ) (hw : 0<w) :
    (((1 <<< (w*n))-1)/((1 <<< w)-1) : ℕ) = geom (1 <<< w) n := by
  have word : (1 <<< (w*n) : ℕ) = (1 <<< w)^n := by
    simp [Nat.shiftLeft_eq, pow_mul]
  have big : 1 < (1 <<< w : ℕ) := by
    obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show w≠0 by omega)
    simp only [Nat.shiftLeft_eq, Nat.one_mul, pow_succ]
    have positive : 0<(2:ℕ)^k := Nat.two_pow_pos k
    omega
  rw [word, geom_div _ _ big]

theorem ones_at_width (w L : ℕ) (hw : 0<w) :
    (onesPoly L).eval (Int.ofNat (1 <<< w)) =
      Int.ofNat (((1 <<< (w*L))-1)/((1 <<< w)-1)) :=
  (ones_at_nat (1 <<< w) L).trans (congrArg Int.ofNat (ones_word w L hw).symm)

#print axioms ones_at_width

theorem onesPoly_eval (L : ℕ) : (onesPoly L).eval radix = ones L :=
  ones_at_width width L (by decide)

#print axioms onesPoly_eval

end MathLab.PhaseTen.BlockConvolution
