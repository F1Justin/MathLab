import PrefixData
import SplitBack
import MathLab.PartitionCounterexample.Horner

/-! Direct integer checks on the original threshold-nine partition rows.
The list is in ascending degree order, as in PartitionCounterexample.polynomial. -/
namespace PartitionCounterexample.Prefix
open Polynomial

theorem coeff_entry (cs : List ℕ) (i : ℕ) :
    (polynomial cs).coeff i = (entry cs i : ℝ) := by
  induction cs generalizing i with
  | nil => simp [polynomial, entry]
  | cons c cs ih =>
    cases i with
    | zero => simp [polynomial, entry]
    | succ i => simp [polynomial, entry, coeff_X_mul, ih]

theorem entry_outside (cs : List ℕ) (i : ℕ) (hi : cs.length ≤ i) : entry cs i = 0 := by
  induction cs generalizing i with
  | nil => rfl
  | cons c cs ih =>
    cases i with
    | zero => simp at hi
    | succ i => exact ih i (Nat.le_of_succ_le_succ hi)

theorem degree_bound (cs : List ℕ) : (polynomial cs).natDegree ≤ cs.length - 1 := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro i hi
  rw [coeff_entry, entry_outside cs i (by omega), Nat.cast_zero]

theorem check_sound (cs : List ℕ) (hc : check cs = true) :
    Kurtz.Strict (polynomial cs).coeff (polynomial cs).natDegree := by
  simp only [check, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at hc
  obtain ⟨hlen, hpos, hgap⟩ := hc
  have hd := degree_bound cs
  constructor
  · intro i hi
    have h : 0 < entry cs i :=
      hpos i (List.mem_range.mpr (by omega))
    rw [coeff_entry]
    exact_mod_cast h
  · intro i hi
    have h : 4 * entry cs i * entry cs (i+2) < entry cs (i+1) ^ 2 :=
      hgap i (List.mem_range.mpr (by omega))
    rw [coeff_entry, coeff_entry, coeff_entry]
    exact_mod_cast h

theorem checkRows_sound {start count : ℕ} (hc : checkRows start count = true)
    (n : ℕ) (lo : start ≤ n) (hi : n < start + count) :
    let p := polynomial (coefficients n)
    p.Splits ∧ p.roots.Nodup ∧ ∀ r ∈ p.roots, r < 0 := by
  unfold checkRows at hc
  have h := List.all_eq_true.mp hc (n - start) (List.mem_range.mpr (by omega))
  rw [Nat.add_sub_of_le lo] at h
  exact Kurtz.splits (check_sound _ h)

theorem initial_rows (n : ℕ) (hn : n < 36) :
    let p := polynomial (coefficients n)
    p.Splits ∧ p.roots.Nodup ∧ ∀ r ∈ p.roots, r < 0 :=
  checkRows_sound initial_check n (Nat.zero_le n) hn

/-- Only the remaining rows and the failing endpoint are hypotheses. -/
theorem first_failure_18420
    (endpoint : ¬ (polynomial (coefficients 18420)).Splits)
    (rest : ∀ n, 36 ≤ n → n < 18420 → (polynomial (coefficients n)).Splits) :
    IsLeast {n : ℕ | ¬ (polynomial (coefficients n)).Splits} 18420 := by
  refine ⟨endpoint, ?_⟩
  intro n hn
  apply le_of_not_gt
  intro hlt
  apply hn
  rcases lt_or_ge n 36 with h | h
  · exact (initial_rows n h).1
  · exact rest n h hlt

#print axioms coeff_entry
#print axioms entry_outside
#print axioms degree_bound
#print axioms check_sound
#print axioms checkRows_sound
#print axioms initial_check
#print axioms initial_rows
#print axioms first_failure_18420
end PartitionCounterexample.Prefix
