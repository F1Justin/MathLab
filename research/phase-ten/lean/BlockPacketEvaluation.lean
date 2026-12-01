import BlockConvolution
import ConvolutionPackets
import Mathlib.Algebra.Polynomial.Eval.Defs

/-! A low-first packet is an ordinary integer polynomial evaluated at the
shared radix. Signed inputs and zero-padded final packets use the same law. -/
namespace MathLab.PhaseTen.BlockConvolution

open Finset
open MathLab.PhaseTen.Packets

noncomputable def listPoly : List ℤ → Polynomial ℤ
  | [] => 0
  | v :: vs => Polynomial.C v + Polynomial.X * listPoly vs

theorem eval_listPoly (y : ℤ) (vs : List ℤ) :
    (listPoly vs).eval y = vs.foldr (fun v acc => v+y*acc) 0 := by
  induction vs with
  | nil => simp [listPoly]
  | cons v vs ih => simp [listPoly, ih]

theorem listPoly_coeff (vs : List ℤ) (i : ℕ) :
    (listPoly vs).coeff i = (vs[i]?).getD 0 := by
  induction vs generalizing i with
  | nil => simp [listPoly]
  | cons v vs ih =>
    cases i with
    | zero => simp [listPoly]
    | succ i =>
      rw [listPoly, Polynomial.coeff_add, Polynomial.coeff_C_succ]
      simp [ih]

theorem encode_eq_eval (vs : List ℤ) :
    encode vs = (listPoly vs).eval radix := (eval_listPoly radix vs).symm

theorem blockPoly_of_entries (L h : ℕ) (a : ℕ → ℤ) (vs : List ℤ)
    (entries : ∀ i, (vs[i]?).getD 0 = if i<L then a (h*L+i) else 0) :
    listPoly vs = blockPoly L a h := by
  apply Polynomial.ext
  intro i
  rw [listPoly_coeff, blockPoly_coeff, entries]

theorem encode_block (L h : ℕ) (a : ℕ → ℤ) (vs : List ℤ)
    (entries : ∀ i, (vs[i]?).getD 0 = if i<L then a (h*L+i) else 0) :
    encode vs = (blockPoly L a h).eval radix := by
  rw [encode_eq_eval, blockPoly_of_entries L h a vs entries]

/-- The integer diagonal formed by the emitter, including its multiplier
packet-count cutoff. -/
def packetDiagonal (b blocks : ℕ) (k p : ℕ → List ℤ) : ℤ :=
  ∑ h ∈ range (min (b+1) blocks), encode (k h) * encode (p (b-h))

/-- Evaluation respects the actual truncated list of packet products. The
hypotheses identify each stored packet with consecutive coefficient lanes
and assert that omitted multiplier packets represent the zero polynomial. -/
theorem packetDiagonal_eq_eval (L b blocks : ℕ) (a x : ℕ → ℤ) (k p : ℕ → List ℤ)
    (ak : ∀ h i, ((k h)[i]?).getD 0 = if i<L then a (h*L+i) else 0)
    (xp : ∀ h i, ((p h)[i]?).getD 0 = if i<L then x (h*L+i) else 0)
    (ha : ∀ i, blocks*L≤i → a i=0) :
    packetDiagonal b blocks k p = (diagonalPoly L a x b).eval radix := by
  classical
  let ev := Polynomial.evalRingHom radix
  change _ = ev (∑ h ∈ range (b+1), blockPoly L a h * blockPoly L x (b-h))
  rw [map_sum]
  let f : ℕ → ℤ := fun h => ev (blockPoly L a h * blockPoly L x (b-h))
  calc
    _ = ∑ h ∈ range (min (b+1) blocks), f h := by
      unfold packetDiagonal
      apply sum_congr rfl
      intro h _
      change _ = ev (_ * _)
      rw [map_mul, encode_block L h a (k h) (ak h),
        encode_block L (b-h) x (p (b-h)) (xp (b-h))] <;> rfl
    _ = ∑ h ∈ range (b+1), f h := by
      apply sum_subset (range_mono (Nat.min_le_left _ _))
      intro h hh hn
      have hh' := mem_range.mp hh
      have outside : blocks ≤ h := by
        apply Nat.le_of_not_gt
        intro lt
        exact hn (mem_range.mpr (lt_min hh' lt))
      have hp := Nat.mul_le_mul_right L outside
      have hz : blockPoly L a h = 0 := by
        apply Polynomial.ext
        intro i
        simp [blockPoly_coeff, ha (h*L+i) (by omega)]
      simp [f, hz]

def previousPacketDiagonal (b blocks : ℕ) (k p : ℕ → List ℤ) : ℤ :=
  match b with
  | 0 => 0
  | b+1 => packetDiagonal b blocks k p

theorem previousPacketDiagonal_eq_eval (L b blocks : ℕ)
    (a x : ℕ → ℤ) (k p : ℕ → List ℤ)
    (ak : ∀ h i, ((k h)[i]?).getD 0 = if i<L then a (h*L+i) else 0)
    (xp : ∀ h i, ((p h)[i]?).getD 0 = if i<L then x (h*L+i) else 0)
    (ha : ∀ i, blocks*L≤i → a i=0) :
    previousPacketDiagonal b blocks k p = (previousPoly L a x b).eval radix := by
  cases b with
  | zero => simp [previousPacketDiagonal, previousPoly]
  | succ b =>
    simpa [previousPacketDiagonal, previousPoly, diagonalPoly] using
      packetDiagonal_eq_eval L b blocks a x k p ak xp ha

noncomputable def joinedPoly (L b : ℕ) (a x : ℕ → ℤ) : Polynomial ℤ :=
  Polynomial.X^L * diagonalPoly L a x b + previousPoly L a x b

theorem joinedPoly_coeff (L b j : ℕ) (a x : ℕ → ℤ) (hj : j<L) :
    (joinedPoly L b a x).coeff (L+j) = convolution a x (b*L+j) := by
  rw [joinedPoly, Polynomial.coeff_add,
    show L+j=j+L by omega, Polynomial.coeff_X_pow_mul,
    diagonalPoly_coeff, previousPoly_coeff, show j+L=L+j by omega]
  exact (convolution_eq_diagonals L b j a x hj).symm

theorem joinedPoly_eval (L b blocks : ℕ) (a x : ℕ → ℤ) (k p : ℕ → List ℤ)
    (ak : ∀ h i, ((k h)[i]?).getD 0 = if i<L then a (h*L+i) else 0)
    (xp : ∀ h i, ((p h)[i]?).getD 0 = if i<L then x (h*L+i) else 0)
    (ha : ∀ i, blocks*L≤i → a i=0) :
    (joinedPoly L b a x).eval radix =
      radix^L * packetDiagonal b blocks k p + previousPacketDiagonal b blocks k p := by
  rw [packetDiagonal_eq_eval L b blocks a x k p ak xp ha,
    previousPacketDiagonal_eq_eval L b blocks a x k p ak xp ha]
  simp [joinedPoly]

private theorem shifted_one_pow (w L : ℕ) :
    ((1 <<< (w*L) : ℕ) : ℤ) = ((1 <<< w : ℕ) : ℤ)^L := by
  simp [Nat.shiftLeft_eq, pow_mul]

theorem packet_pitch : pitch = radix^length := shifted_one_pow width length

/-- Read a coefficient directly from the packet containing it, with short
packets zero-padded. This avoids a separate witness per coefficient. -/
def tape (L : ℕ) (packets : ℕ → List ℤ) (n : ℕ) : ℤ :=
  ((packets (n/L))[n%L]?).getD 0

theorem tape_entries (L : ℕ) (packets : ℕ → List ℤ)
    (sizes : ∀ h, (packets h).length≤L) (h i : ℕ) :
    ((packets h)[i]?).getD 0 = if i<L then tape L packets (h*L+i) else 0 := by
  by_cases hi : i<L
  · have hd : (h*L+i)/L=h := Nat.div_eq_of_lt_le (by omega)
      (by rw [Nat.succ_mul]; omega)
    simp [tape, hi, hd, Nat.mul_add_mod_self_right, Nat.mod_eq_of_lt hi]
  · have hn : (packets h).length≤i := (sizes h).trans (by omega)
    simp [hi, List.getElem?_eq_none hn]

/-- A single integer whose evaluation and actual mathematical convolution
coefficient are both determined solely by the stored packet families. -/
theorem stored_pair_semantics (L b j blocks : ℕ) (k p : ℕ → List ℤ)
    (ks : ∀ h, (k h).length≤L) (ps : ∀ h, (p h).length≤L)
    (empty : ∀ h, blocks≤h → k h=[]) (hj : j<L) :
    ∃ P : Polynomial ℤ,
      P.eval radix = radix^L * packetDiagonal b blocks k p +
        previousPacketDiagonal b blocks k p ∧
      P.coeff (L+j) = convolution (tape L k) (tape L p) (b*L+j) := by
  have hL : 0<L := by omega
  have ha (n : ℕ) (hn : blocks*L≤n) : tape L k n=0 := by
    have hb : blocks≤n/L := (Nat.le_div_iff_mul_le hL).mpr hn
    simp [tape, empty _ hb]
  exact ⟨joinedPoly L b (tape L k) (tape L p),
    joinedPoly_eval L b blocks _ _ k p (tape_entries L k ks) (tape_entries L p ps) ha,
    joinedPoly_coeff L b j _ _ hj⟩

#print axioms encode_eq_eval
#print axioms packetDiagonal_eq_eval
#print axioms joinedPoly_coeff
#print axioms joinedPoly_eval
#print axioms packet_pitch
#print axioms stored_pair_semantics

end MathLab.PhaseTen.BlockConvolution
