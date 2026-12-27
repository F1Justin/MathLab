module

public import Lubell.Refinement
public import Lubell.DualCount
public import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Counting negative boundary witnesses

For a fixed functional and a fixed set of column indices, all binary
strings can be encoded by translating the columns in the target direction.
Averaging over functionals and accounting for multiplicity gives the
rank-dependent bound, including the empty set and the full ground set.
-/

open Finset

namespace Lubell

variable {n r : ℕ}

/-- A binary field element is determined by whether it vanishes. -/
private theorem same_bit :
    ∀ a b : ZMod 2, (a = 0 ↔ b = 0) → a = b := by decide

/-- For fixed f with f y = 1, the fraction of matrices whose f-zero set is
exactly s is at most 1/2^n. No rank assumption on the matrix is used. -/
theorem zero_pattern (y : Vec r) (f : Dual r) (hfy : f y = 1) (s : Finset (Fin n)) :
    (univ.filter fun v : Fin n → Vec r =>
       ∀ i : Fin n, (i ∈ s ↔ f (v i) = 0)).card * 2 ^ n ≤
      Fintype.card (Fin n → Vec r) := by
  classical
  let P := fun v : Fin n → Vec r => ∀ i : Fin n, (i ∈ s ↔ f (v i) = 0)
  let E : {v // P v} × Vec n → (Fin n → Vec r) :=
    fun p i => p.1.val i + p.2 i • y
  have hinj : Function.Injective E := by
    rintro ⟨⟨v,hv⟩, a⟩ ⟨⟨w,hw⟩, b⟩ h
    have he (i : Fin n) : v i + a i • y = w i + b i • y := congrFun h i
    have hab : a = b := by
      funext i
      have hbits := same_bit (f (v i)) (f (w i)) ((hv i).symm.trans (hw i))
      have happ := congrArg f (he i)
      rw [map_add, map_add, map_smul, map_smul, hfy, smul_eq_mul, smul_eq_mul,
        mul_one, mul_one, hbits] at happ
      exact add_left_cancel happ
    subst b
    have hvw : v = w := funext fun i => add_right_cancel (he i)
    subst w
    rfl
  have hcount := Nat.card_le_card_of_injective E hinj
  have hb : Nat.card (Vec n) = 2^n := by
    rw [Nat.card_fun, Nat.card_zmod, Nat.card_fin]
  rw [Nat.card_prod, hb, Nat.card_eq_fintype_card, Fintype.card_subtype,
    Nat.card_eq_fintype_card] at hcount
  exact hcount

/-- Count incidence pairs (matrix, separating functional) in both orders. -/
theorem pattern_multiplicity (y : Vec r) (s : Finset (Fin n)) (m : ℕ) :
    (univ.filter fun v : Fin n → Vec r =>
        m ≤ Nat.card {f : Dual r // f y = 1 ∧ ∀ i, (i ∈ s ↔ f (v i) = 0)}).card *
          m * 2^n ≤
        Nat.card {f : Dual r // f y = 1} * Fintype.card (Fin n → Vec r) := by
  classical
  have : Finite (Dual r) :=
    Finite.of_injective (fun f : Dual r => (f : Vec r → ZMod 2)) DFunLike.coe_injective
  let _ : Fintype (Dual r) := Fintype.ofFinite _
  let D := Finset.univ.filter (fun f : Dual r => f y = 1)
  let M := (univ : Finset (Fin n → Vec r))
  let P := fun (v : Fin n → Vec r) (f : Dual r) => ∀ i, (i ∈ s ↔ f (v i) = 0)
  let count := fun v => (D.filter (P v)).card
  have hcount (v : Fin n → Vec r) :
      Nat.card {f : Dual r // f y = 1 ∧ ∀ i, (i ∈ s ↔ f (v i) = 0)} = count v := by
    rw [Nat.card_eq_fintype_card, Fintype.card_subtype]
    simp only [count, D, P, filter_filter]
  have hD : Nat.card {f : Dual r // f y = 1} = D.card := by
    rw [Nat.card_eq_fintype_card, Fintype.card_subtype]
  have switch : ∑ v ∈ M, count v = ∑ f ∈ D, (M.filter (fun v => P v f)).card := by
    simp only [count, card_filter]
    exact sum_comm
  simp_rw [hcount, hD]
  calc
    _ ≤ (∑ v ∈ M, count v) * 2^n := by
      apply Nat.mul_le_mul_right
      rw [← Nat.nsmul_eq_mul, ← sum_const]
      refine le_trans (sum_le_sum (fun v hv => (mem_filter.mp hv).2)) ?_
      exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => Nat.zero_le _)
    _ = ∑ f ∈ D, (M.filter (fun v => P v f)).card * 2^n := by rw [switch, sum_mul]
    _ ≤ ∑ _f ∈ D, Fintype.card (Fin n → Vec r) :=
      sum_le_sum fun f hf => zero_pattern y f (mem_filter.mp hf).2 s
    _ = _ := by rw [sum_const, smul_eq_mul]

/-- The probability estimate used for maximal negative sets. -/
theorem negative_bound {n r : ℕ} (y : Vec r) (hy : y ≠ 0) (s : Finset (Fin n)) :
    ((univ.filter fun v : Fin n → Vec r =>
       2 ^ (r - 1 - s.card) ≤ Nat.card
         {f : Dual r // f y = 1 ∧ ∀ i, (i ∈ s ↔ f (v i) = 0)}).card : ℝ) ≤
      (Fintype.card (Fin n → Vec r) : ℝ) * ((2 : ℝ) ^ min s.card (r-1) / 2^n) := by
  let B := (univ.filter fun v : Fin n → Vec r =>
       2 ^ (r - 1 - s.card) ≤ Nat.card
         {f : Dual r // f y = 1 ∧ ∀ i, (i ∈ s ↔ f (v i) = 0)})
  have h := pattern_multiplicity y s (2 ^ (r - 1 - s.card))
  rw [count_dual_one y hy] at h
  have key : B.card * 2 ^ n ≤ Fintype.card (Fin n → Vec r) * 2 ^ min s.card (r - 1) := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 2 ^ (r - 1 - s.card) by positivity)
    rw [mul_right_comm B.card, mul_assoc (Fintype.card _), ← pow_add,
      show min s.card (r - 1) + (r - 1 - s.card) = r - 1 by omega, mul_comm (Fintype.card _)]
    exact h
  rw [← mul_div_assoc, le_div_iff₀ (pow_pos (zero_lt_two : (0 : ℝ) < 2) n)]
  exact_mod_cast key

end Lubell
