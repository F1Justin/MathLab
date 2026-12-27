module

public import LevelBound
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
public import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset

@[expose] public section

/-!
# The phase criterion for the independence polynomial

All vertex arguments lie strictly between -π and π and in a common
interval [-a,b] of width at most π. If their threshold words satisfy
path parity, the independence polynomial does not vanish.
-/

noncomputable section
open Finset
open scoped Real ComplexConjugate
namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {W P : Finset V}
  {f ρ : V → ℝ} {z : V → ℂ}

def Polar (z : V → ℂ) (ρ f : V → ℝ) : Prop :=
  ∀ x, z x = (ρ x : ℂ) * Complex.exp ((f x : ℂ) * Complex.I)

theorem Polar.product (hz : Polar z ρ f) (A : Finset V) :
    weight z A = ((weight ρ A : ℝ) : ℂ) *
      Complex.exp (((∑ x ∈ A, f x : ℝ) : ℂ) * Complex.I) := by
  unfold weight
  unfold Polar at hz
  simp_rw [hz]
  rw [prod_mul_distrib, Complex.ofReal_prod, Complex.ofReal_sum, sum_mul, Complex.exp_sum]

theorem Polar.pair_im (hz : Polar z ρ f) (q : Duo V) :
    (pairWeight z q).im = (weight ρ q.1 * weight ρ q.2) * Real.sin (gap f q) := by
  have h : pairWeight z q = ((weight ρ q.1 * weight ρ q.2 : ℝ) : ℂ) *
      Complex.exp ((gap f q : ℂ) * Complex.I) := by
    rw [pairWeight, hz.product, hz.product, map_mul, Complex.conj_ofReal,
      ← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I, mul_neg,
      gap, Complex.ofReal_sub, sub_mul, sub_eq_add_neg, Complex.exp_add, Complex.ofReal_mul]
    ring
  rw [h, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul, add_zero,
    Complex.exp_ofReal_mul_I_im]

theorem weight_pos (hρ : ∀ v, 0 < ρ v) (A : Finset V) : 0 < weight ρ A :=
  prod_pos (fun i _ => hρ i)

private theorem sin_nonneg {d : ℝ} (hd : |d| ≤ π) : 0 ≤ d * Real.sin d := by
  rcases le_total 0 d with h | h
  · exact mul_nonneg h (Real.sin_nonneg_of_nonneg_of_le_pi h (abs_le.mp hd).2)
  · exact mul_nonneg_of_nonpos_of_nonpos h
      (Real.sin_nonpos_of_nonpos_of_neg_pi_le h (abs_le.mp hd).1)

private theorem sin_pos {d : ℝ} (hd : |d| < π) (hne : d ≠ 0) : 0 < d * Real.sin d := by
  rcases lt_or_gt_of_ne hne with h | h
  · exact mul_pos_of_neg_of_neg h
      (Real.sin_neg_of_neg_of_neg_pi_lt h (abs_lt.mp hd).1)
  · exact mul_pos h (Real.sin_pos_of_pos_of_lt_pi h (abs_lt.mp hd).2)

theorem Polar.term_nonneg (hz : Polar z ρ f) (hρ : ∀ v, 0 < ρ v)
    (q : Duo V) (hd : |gap f q| ≤ π) : 0 ≤ gap f q * (pairWeight z q).im := by
  rw [hz.pair_im, mul_left_comm]
  exact mul_nonneg (mul_pos (weight_pos hρ _) (weight_pos hρ _)).le (sin_nonneg hd)

theorem Polar.term_pos (hz : Polar z ρ f) (hρ : ∀ v, 0 < ρ v)
    (q : Duo V) (hd : |gap f q| < π) (hne : gap f q ≠ 0) :
    0 < gap f q * (pairWeight z q).im := by
  rw [hz.pair_im, mul_left_comm]
  exact mul_pos (mul_pos (weight_pos hρ _) (weight_pos hρ _)) (sin_pos hd hne)

theorem indSum_pos (G : SimpleGraph V) (W : Finset V) (hρ : ∀ v, 0 < ρ v) :
    0 < indSum G W ρ := by
  have he : ∅ ∈ choices G W := mem_choices.mpr ⟨empty_subset _, free_empty _⟩
  exact sum_pos (fun _ _ => weight_pos hρ _) ⟨∅, he⟩

theorem Polar.zero_angles (hz : Polar z ρ f) (hρ : ∀ v, 0 < ρ v)
    (h : ∀ v ∈ W, f v = 0) (G : SimpleGraph V) : indSum G W z ≠ 0 := by
  have he : indSum G W z = ((indSum G W ρ : ℝ) : ℂ) := by
    unfold indSum
    rw [Complex.ofReal_sum]
    refine sum_congr rfl ?_
    intro A hA
    have hs : ∑ i ∈ A, f i = 0 := sum_eq_zero (fun i hi => h i ((mem_choices.mp hA).1 hi))
    rw [hz.product, hs]
    simp
  rw [he]
  exact Complex.ofReal_ne_zero.mpr (indSum_pos G W hρ).ne'

/-- A graph-independent sufficient condition, expressed entirely in
terms of connected covers. -/
theorem nonvanish_of_connected_gaps [DecidableEq V] (G : SimpleGraph V) (W : Finset V)
    (hz : Polar z ρ f) (hρ : ∀ v, 0 < ρ v) (harg : ∀ v, |f v| < π)
    (hgap : ∀ P, Linked G P → ∀ q ∈ covers G P, |gap f q| ≤ π) :
    indSum G W z ≠ 0 := by
  induction W using Finset.strongInductionOn with
  | _ W ih =>
    by_cases he : ∀ v ∈ W, f v = 0
    · exact hz.zero_angles hρ he G
    simp only [not_forall] at he
    obtain ⟨v, hv, hne⟩ := he
    intro hzero
    have hn (P : Finset V) (hp : P ∈ pieces G W) (q : Duo V) (hq : q ∈ covers G P) :
        0 ≤ gap f q * (pairWeight z q).im * Complex.normSq (indSum G (exterior G W P) z) :=
      mul_nonneg (hz.term_nonneg hρ q (hgap _ (mem_pieces.mp hp).2 _ hq))
        (Complex.normSq_nonneg _)
    have hpos : 0 < 2 * (moment G W f z * conj (indSum G W z)).im := by
      rw [phase_identity]
      refine sum_pos' (fun P hp => sum_nonneg (hn P hp)) ?_
      have hsub : ({v} : Finset V) ⊆ W := singleton_subset_iff.mpr hv
      have hp : {v} ∈ pieces G W := mem_pieces.mpr ⟨hsub, linked_singleton G v⟩
      refine ⟨{v}, hp, sum_pos' (hn _ hp) ?_⟩
      let q : Duo V := ({v}, ∅)
      have hq : q ∈ covers G {v} := by
        refine mem_covers.mpr ⟨mem_pairs.mpr
          ⟨mem_choices.mpr ⟨Subset.rfl, free_singleton _ _⟩,
           mem_choices.mpr ⟨empty_subset _, free_empty _⟩⟩, ?_⟩
        simp [q, carrier]
      have hd : gap f q = f v := by simp [q, gap]
      have hlt := exterior_ssubset G hsub (singleton_nonempty _)
      refine ⟨q, hq, mul_pos (hz.term_pos hρ q ?_ ?_) (Complex.normSq_pos.mpr (ih _ hlt))⟩
      · exact hd.symm ▸ harg v
      · exact hd.symm ▸ hne
    simp [hzero] at hpos

/-- The phase criterion on any induced subgraph of a claw-free graph. -/
theorem phase_criterion (hg : ClawFree G) (W : Finset V)
    (hz : Polar z ρ f) (hρ : ∀ v, 0 < ρ v) (harg : ∀ v, |f v| < π)
    (hf : Levels G f) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hw : a + b ≤ π)
    (hlo : ∀ v, -a ≤ f v) (hhi : ∀ v, f v ≤ b) :
    indSum G W z ≠ 0 := by
  classical
  exact nonvanish_of_connected_gaps G W hz hρ harg
    (fun _ hp _ hq => (gap_levels hg hp hq hf ha hb hlo hhi).trans hw)


end InducedPaths
