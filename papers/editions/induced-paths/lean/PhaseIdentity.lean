module

public import PairSplit
public import Mathlib.Basic.Complex.BigOperators

@[expose] public section

/-!
# A component identity for complex independence sums

The weight marking a selected vertex can be any real number. Taking
this mark to be the vertex phase will make every connected contribution
nonnegative under the alternating-sum bound.
-/

noncomputable section
open scoped Classical ComplexConjugate
open Finset
namespace InducedPaths

variable {V R : Type*} {G : SimpleGraph V} {W P : Finset V}

def weight [CommMonoid R] (z : V → R) (A : Finset V) : R := ∏ x ∈ A, z x

/-- Evaluation of the independence polynomial on the vertices of W. -/
def indSum [CommSemiring R] (G : SimpleGraph V) (W : Finset V) (z : V → R) : R :=
  ∑ A ∈ choices G W, weight z A

theorem indSum_empty [CommSemiring R] (G : SimpleGraph V) (z : V → R) :
    indSum G ∅ z = 1 := by
  have h : choices G ∅ = {∅} := by
    ext A
    simp only [mem_choices, mem_singleton, subset_empty]
    exact ⟨And.left, fun he => ⟨he, he.symm ▸ free_empty G⟩⟩
  simp [indSum, h, weight]

def moment (G : SimpleGraph V) (W : Finset V) (f : V → ℝ) (z : V → ℂ) : ℂ :=
  ∑ A ∈ choices G W, ((∑ x ∈ A, f x : ℝ) : ℂ) * weight z A

def gap (f : V → ℝ) (q : Duo V) : ℝ :=
  ∑ x ∈ q.1, f x - ∑ x ∈ q.2, f x

def pairWeight (z : V → ℂ) (q : Duo V) : ℂ :=
  weight z q.1 * conj (weight z q.2)

def markedWeight (f : V → ℝ) (z : V → ℂ) (q : Duo V) : ℂ :=
  (gap f q : ℂ) * pairWeight z q

theorem pair_weight_sum (G : SimpleGraph V) (W : Finset V) (z : V → ℂ) :
    ∑ q ∈ pairs G W, pairWeight z q = (Complex.normSq (indSum G W z) : ℂ) := by
  rw [← Complex.mul_conj]
  unfold indSum pairs
  rw [sum_product, map_sum, sum_mul]
  simp only [pairWeight, mul_sum]

theorem marked_weight_sum (G : SimpleGraph V) (W : Finset V)
    (f : V → ℝ) (z : V → ℂ) :
    ∑ q ∈ pairs G W, markedWeight f z q =
      moment G W f z * conj (indSum G W z) - indSum G W z * conj (moment G W f z) := by
  unfold moment indSum pairs
  rw [sum_product, map_sum, map_sum, sum_mul, sum_mul, ← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro A _
  rw [mul_sum, mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro B _
  simp only [markedWeight, gap, pairWeight, Complex.ofReal_sub, map_mul, Complex.conj_ofReal]
  ring

variable [DecidableEq V] {q r : Duo V}

theorem gap_blocks (h : q ∈ pairs G W) (f : V → ℝ) :
    ∑ P ∈ blocks G W (carrier q), gap f (trim P q) = gap f q := by
  have hu := carrier_subset h
  simp only [gap, trim, sum_sub_distrib]
  rw [sum_blocks hu subset_union_left, sum_blocks hu subset_union_right]

theorem pairWeight_join (hq : q ∈ covers G P) (hr : r ∈ pairs G (exterior G W P))
    (z : V → ℂ) :
    pairWeight z (joinPair q r) = pairWeight z q * pairWeight z r := by
  obtain ⟨ha, hb⟩ := mem_pairs.mp (mem_covers.mp hq).1
  obtain ⟨hc, hd⟩ := mem_pairs.mp hr
  have h₁ := interior_disjoint (mem_choices.mp ha).1 (mem_choices.mp hc).1
  have h₂ := interior_disjoint (mem_choices.mp hb).1 (mem_choices.mp hd).1
  simp only [pairWeight, weight, joinPair, prod_union h₁, prod_union h₂, map_mul]
  ring

theorem split_weight (hp : P ⊆ W) (f : V → ℝ) (z : V → ℂ) :
    ∑ q ∈ marked G W P, (gap f (trim P q) : ℂ) * pairWeight z q =
      ∑ q ∈ covers G P, markedWeight f z q * (Complex.normSq
        (indSum G (exterior G W P) z) : ℂ) := by
  rw [sum_marked hp, ← pair_weight_sum]
  refine sum_congr rfl ?_
  intro q hq
  rw [mul_sum]
  refine sum_congr rfl ?_
  intro r hr
  rw [(undo_join hq hr).1, pairWeight_join hq hr]
  exact (mul_assoc _ _ _).symm

theorem component_expansion (G : SimpleGraph V) (W : Finset V) (f : V → ℝ) (z : V → ℂ) :
    ∑ q ∈ pairs G W, markedWeight f z q =
      ∑ P ∈ pieces G W, ∑ q ∈ covers G P, markedWeight f z q *
        (Complex.normSq (indSum G (exterior G W P) z) : ℂ) := by
  calc
    _ = ∑ P ∈ pieces G W, ∑ q ∈ marked G W P,
        (gap f (trim P q) : ℂ) * pairWeight z q := by
      unfold marked
      simp_rw [sum_filter]
      rw [sum_comm]
      refine sum_congr rfl ?_
      intro q hq
      rw [← sum_filter]
      change markedWeight f z q = ∑ P ∈ blocks G W (carrier q),
        (gap f (trim P q) : ℂ) * pairWeight z q
      rw [← sum_mul, ← Complex.ofReal_sum, gap_blocks hq]
      rfl
    _ = _ := sum_congr rfl (fun _ hp => split_weight (mem_pieces.mp hp).1 f z)

/-- The phase-marked analogue of the Bencs identity. It holds for all
graphs, with the two orders of the independent sets counted separately. -/
theorem phase_identity (G : SimpleGraph V) (W : Finset V) (f : V → ℝ) (z : V → ℂ) :
    2 * (moment G W f z * conj (indSum G W z)).im =
      ∑ P ∈ pieces G W, ∑ q ∈ covers G P,
        gap f q * (pairWeight z q).im * Complex.normSq (indSum G (exterior G W P) z) := by
  have h := component_expansion G W f z
  rw [marked_weight_sum] at h
  have him := congrArg Complex.im h
  simp only [Complex.sub_im, Complex.im_sum, markedWeight,
    Complex.mul_im, Complex.ofReal_im, Complex.ofReal_re, Complex.conj_im,
    Complex.conj_re, zero_mul, mul_zero, add_zero, zero_add] at him ⊢
  linarith only [him]


end InducedPaths
