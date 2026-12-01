import ActualScalarRecurrence
import SquareMeaning
import JetBands

namespace MathLab.PhaseTen.Actual
open Packets Scalar Square

def capM : ℤ := scale * Int.ofNat (1 <<< 12)
def capR : ℤ := Int.ofNat (1 <<< 6900)
def capP : ℤ := Int.ofNat (1 <<< 7050)

private theorem natural_cap (d : ℕ) (z : ℤ) (h : z.natAbs≤2^d) :
    |(z:ℝ)|≤((Int.ofNat (1 <<< d):ℤ):ℝ) := by
  rw [abs_cast_int,nat_int_real,Nat.shiftLeft_eq,Nat.one_mul]
  exact_mod_cast h

theorem cap_center (i : ℕ) : |(p i:ℝ)|≤(capP:ℝ) := natural_cap _ _ (caps i).1
theorem cap_radius (i : ℕ) : (r i:ℝ)≤(capR:ℝ) :=
  (le_abs_self _).trans (natural_cap _ _ (caps i).2)

set_option exponentiation.threshold 20000 in
private theorem reserve : 2^7711+1 ≤ (1 <<< 7700)*(1 <<< 12 : ℕ) := by decide +kernel

private theorem room (i : ℕ) : |(u i:ℝ)|+1≤(capM:ℝ) := by
  have n := (Nat.add_le_add_right (mark_bounds i).2 1).trans reserve
  have cast : (((u i).natAbs+1:ℕ):ℝ)≤(((1 <<< 7700)*(1 <<< 12):ℕ):ℝ) :=
    Nat.cast_le.mpr n
  rw [abs_cast_int,capM,scale,Int.cast_mul,nat_int_real,nat_int_real]
  simpa only [Nat.cast_add,Nat.cast_one,Nat.cast_mul] using cast

theorem cap_u (i : ℕ) : |(u i:ℝ)|≤(capM:ℝ) := by linarith only [room i]
theorem cap_exact (i : ℕ) : |Input.exactU i|≤(capM:ℝ) := by
  have b := (rounded i).2
  have id : Input.exactU i = (Input.exactU i-(u i:ℝ))+(u i:ℝ) := by ring
  calc
    |Input.exactU i| = |(Input.exactU i-(u i:ℝ))+(u i:ℝ)| := congrArg abs id
    _ ≤ _ := (abs_add_le _ _).trans ((add_le_add b le_rfl).trans (by linarith only [room i]))

theorem exact_mark (i : ℕ) : Input.exactU i=(scale:ℝ)*markSeries 9 i := by
  rw [Input.exactU,Input.unum,Input.factorial_true,scale_real,markSeries]
  by_cases hi : (9 : Nat) ≤ i
  · simp only [if_pos hi,nat_int_real,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat]
    ring
  · simp [hi]

#print axioms cap_exact
#print axioms exact_mark
end MathLab.PhaseTen.Actual
