import MultiplierChecks
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace MathLab.PhaseTen.Input

set_option maxRecDepth 4096

theorem factorial_true (n : ℕ) : factorial n = n.factorial := by
  induction n with
  | zero => rfl
  | succ n ih => rw [factorial, Nat.factorial_succ, ih]

def knum (s : ℕ) : ℤ :=
  Int.ofNat s * (if s < 9 then 125000 else -60293) * Int.ofNat (T*9^s)
def unum (s : ℕ) : ℤ := if 9 ≤ s then Int.ofNat (T*9^s) else 0
noncomputable def exactK (s : ℕ) : ℝ := (knum s : ℝ)/(125000*factorial s : ℕ)
noncomputable def exactU (s : ℕ) : ℝ := (unum s : ℝ)/(factorial s : ℕ)

private theorem rounded {num k : ℤ} {d : ℕ} (hd : 0 < d)
    (bound : ((d : ℤ)*k-num).natAbs ≤ d) :
    |(num : ℝ)/(d : ℝ)-(k : ℝ)| ≤ 1 := by
  have castBound (x : ℤ) (h : x.natAbs ≤ d) : |(x : ℝ)| ≤ (d : ℝ) := by
    have hx : -((d:ℤ)) ≤ x ∧ x ≤ (d:ℤ) := by cases x <;> simp_all <;> omega
    exact abs_le.mpr ⟨by exact_mod_cast hx.1, by exact_mod_cast hx.2⟩
  have pos : (0:ℝ) < d := by exact_mod_cast hd
  have h := castBound _ bound
  push_cast at h
  have id : (num:ℝ)/d-k = -(((d:ℝ)*k-num)/d) := by field_simp; ring
  rw [id,abs_neg,abs_div,abs_of_pos pos,div_le_iff₀ pos,one_mul]
  exact h

theorem entry_sound (s : ℕ) (k u : ℤ) (ok : entry s k u = true) :
    |exactK s - k| ≤ 1 ∧ |exactU s - u| ≤ 1 := by
  have dpos : 0 < factorial s := by rw [factorial_true]; exact Nat.factorial_pos _
  simp only [entry, Bool.and_eq_true, decide_eq_true_eq] at ok
  constructor
  · apply rounded (Nat.mul_pos (by decide) dpos)
    simp only [Nat.cast_mul, Nat.cast_ofNat]
    unfold knum
    first | exact ok.1 | exact ok.1.1.1.1
  · apply rounded dpos
    unfold unum
    first | exact ok.2.1 | exact ok.1.1.1.2

theorem tail_factorial (m : ℕ) (hm : 1450 ≤ m) : T*9^(m+1) ≤ factorial m := by
  induction m, hm using Nat.le_induction with
  | base => exact tail_start
  | succ m hm ih =>
    rw [pow_succ, ← Nat.mul_assoc, factorial]
    exact (Nat.mul_le_mul_right 9 ih).trans (by
      rw [Nat.mul_comm (factorial m)]
      exact Nat.mul_le_mul_right (factorial m) (by omega))

theorem tail_sound (s : ℕ) (hs : 1451 ≤ s) : |exactK s| ≤ 1 ∧ |exactU s| ≤ 1 := by
  obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show s≠0 by omega)
  have h := tail_factorial m (by omega)
  have h1 : (m+1)*(T*9^(m+1)) ≤ factorial (m+1) := Nat.mul_le_mul_left (m+1) h
  have h2 : T*9^(m+1) ≤ factorial (m+1) := (Nat.le_mul_of_pos_left _ (by omega)).trans h1
  have dpos : 0 < factorial (m+1) := by rw [factorial_true]; exact Nat.factorial_pos _
  have hk : (knum (m+1)).natAbs ≤ 125000*factorial (m+1) := by
    have q := Nat.mul_le_mul (by decide : 60293 ≤ 125000) h1
    rw [knum,if_neg (show ¬m+1<9 by omega),Int.natAbs_mul,Int.natAbs_mul]
    change ((m+1)*60293)*(T*9^(m+1)) ≤ _
    simpa only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using q
  have hu : (unum (m+1)).natAbs ≤ factorial (m+1) := by
    rw [unum,if_pos (show 9≤m+1 by omega)]
    exact h2
  have k := rounded (num:=knum (m+1)) (k:=0) (Nat.mul_pos (by decide : 0<125000) dpos)
      (by simpa using hk)
  have u := rounded (num:=unum (m+1)) (k:=0) dpos (by simpa using hu)
  exact ⟨by simpa [exactK] using k, by simpa [exactU] using u⟩

#print axioms entry_sound
#print axioms tail_sound
end MathLab.PhaseTen.Input
