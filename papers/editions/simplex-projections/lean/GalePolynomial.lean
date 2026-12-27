module

public import GaleRootBound
public import GaleRootMasks
public import Mathlib.Algebra.BigOperators.Ring.List
public import Mathlib.Algebra.Polynomial.Eval.Defs

@[expose] public section

/-!
# The polynomial of odd-gap selections

Each mask is used once. Its monomial has the product of the selected
weights as coefficient and one factor of X per omitted position.
A mask contributes if and only if the selected indices have odd successive
cyclic gaps. The main result bounds every root, without a realizability
hypothesis on the corresponding angular diagram.
-/

namespace Gale.Diagram
open Polynomial
open scoped Classical

noncomputable section

def selectedProduct : List ℕ → List Bool → ℕ
  | [], _ => 1
  | _ :: _, [] => 1
  | b :: B, true :: m => b * selectedProduct B m
  | _ :: B, false :: m => selectedProduct B m

/-- The polynomial g in half-turn indexing, with the variable marking
omitted positions. Admissible masks contain at least one selection. -/
def polynomial (B : List ℕ) : Polynomial ℂ :=
  ((masks B.length).map (fun m =>
    if Admissible m then C (selectedProduct B m : ℂ) * X ^ (m.count false) else 0)).sum

private def term (r : ℂ) (B : List ℕ) (s t : Bool) (m : List Bool) : ℂ :=
  if walk s m = some t then (selectedProduct B m:ℂ) * r^(m.count false) else 0

private def walkSum (r : ℂ) (B : List ℕ) (s t : Bool) : ℂ :=
  ((masks B.length).map (term r B s t)).sum

private theorem term_selected (r : ℂ) (B : List ℕ) (b : ℕ) (t : Bool) (m : List Bool) :
    term r (b::B) true t (true::m) = b * term r B true t m := by
  by_cases h : walk true m = some t <;> simp [term,walk,h,selectedProduct,mul_assoc]

private theorem term_invalid (r : ℂ) (B : List ℕ) (b : ℕ) (t : Bool) (m : List Bool) :
    term r (b::B) false t (true::m) = 0 := by simp [term,walk]

private theorem term_omitted (r : ℂ) (B : List ℕ) (b : ℕ) (s t : Bool) (m : List Bool) :
    term r (b::B) s t (false::m) = r * term r B (!s) t m := by
  by_cases h : walk (!s) m = some t
  · simp [term,walk,h,selectedProduct,pow_succ]
    ring
  · simp [term,walk,h]

private theorem walkSum_true (r : ℂ) (B : List ℕ) (b : ℕ) (t : Bool) :
    walkSum r (b::B) true t = b * walkSum r B true t + r * walkSum r B false t := by
  simp only [walkSum,List.length_cons,masks,List.map_append,List.sum_append,List.map_map,
    Function.comp_def,term_selected,term_omitted,Bool.not_true,List.sum_map_mul_left]

private theorem walkSum_false (r : ℂ) (B : List ℕ) (b : ℕ) (t : Bool) :
    walkSum r (b::B) false t = r * walkSum r B true t := by
  simp only [walkSum,List.length_cons,masks,List.map_append,List.sum_append,List.map_map,
    Function.comp_def,term_invalid,term_omitted,Bool.not_false,List.sum_map_mul_left]
  simp

private theorem entries (r : ℂ) (B : List ℕ) :
    (product r B).a = walkSum r B true true ∧
    (product r B).b = walkSum r B false true ∧
    (product r B).c = walkSum r B true false ∧
    (product r B).d = walkSum r B false false := by
  induction B with
  | nil => simp [product,walkSum,masks,term,walk,selectedProduct]
  | cons b B ih =>
    obtain ⟨ha,hb,hc,hd⟩ := ih
    simp only [product,walkSum_true,walkSum_false,ha,hb,hc,hd,and_self]

theorem eval_eq_trace (r : ℂ) {B : List ℕ} (ho : B.length % 2 = 1) :
    (polynomial B).eval r = trace r B := by
  obtain ⟨ha,_,_,hd⟩ := entries r B
  rw [polynomial,eval_listSum,List.map_map,trace,ha,hd,walkSum,walkSum,← List.sum_map_add]
  apply congrArg List.sum
  apply List.map_congr_left
  intro m hm
  have hl : m.length % 2 = 1 := by rwa [(masks_complete _ _).mp hm]
  simp only [Function.comp_apply,term]
  by_cases ht : walk true m = some true
  · have hf : walk false m ≠ some false := unique_walk m hl ht
    simp [admissible_iff m hl,ht,hf]
  · by_cases hf : walk false m = some false <;> simp [admissible_iff m hl,ht,hf]

/-- Every complex root is purely imaginary. Its modulus reaches the sharp
bound exactly when the entire diagram consists of a balanced triangle. -/
theorem polynomial_root_bound {B : List ℕ} {r : ℂ}
    (hp : ∀ b ∈ B, 0 < b) (hm : 3 ≤ B.length)
    (ho : B.length % 2 = 1) (hr : (polynomial B).IsRoot r) :
    r.re = 0 ∧ ‖r‖ ≤ Real.sqrt ((best B.sum:ℝ) / B.sum) ∧
    (‖r‖ = Real.sqrt ((best B.sum:ℝ) / B.sum) ↔ B.length = 3 ∧ Balanced B) := by
  exact root_bound_of_trace hp hm ho ((eval_eq_trace r ho).symm.trans hr)

end
end Gale.Diagram
