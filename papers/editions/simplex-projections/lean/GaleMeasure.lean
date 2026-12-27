module

public import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
public import Mathlib.MeasureTheory.Constructions.Pi

@[expose] public section

/-!
The standard corner simplex in real product coordinates.  We integrate the
first coordinate by slicing, keeping the side length as a parameter so the
induction applies even to a zero-length section.
-/

open MeasureTheory Set
open scoped ENNReal

namespace Gale

/-- Nonnegative vectors whose coordinate sum is at most `t`. -/
def corner (n : ℕ) (t : ℝ) : Set (Fin n → ℝ) :=
  {x | (∀ i, 0 ≤ x i) ∧ ∑ i, x i ≤ t}

theorem measurableSet_corner (n : ℕ) (t : ℝ) : MeasurableSet (corner n t) := by
  change MeasurableSet ({x : Fin n → ℝ | ∀ i, 0 ≤ x i} ∩ {x | ∑ i, x i ≤ t})
  refine MeasurableSet.inter ?_ (measurableSet_le (by fun_prop) measurable_const)
  rw [Set.ofPred_forall]
  exact MeasurableSet.iInter fun i => measurableSet_le measurable_const (measurable_pi_apply i)

private theorem corner_integral (n : ℕ) {t : ℝ} (ht : 0 ≤ t) :
    (∫⁻ x in Icc 0 t, ENNReal.ofReal ((t - x) ^ n / n.factorial)) =
      ENNReal.ofReal (t ^ (n + 1) / (n + 1).factorial) := by
  have hc : Continuous (fun x : ℝ => (t - x) ^ n / n.factorial) := by fun_prop
  have hn : 0 ≤ᵐ[volume.restrict (Icc 0 t)] (fun x : ℝ => (t - x) ^ n / n.factorial) := by
    filter_upwards [ae_restrict_mem measurableSet_Icc] with x hx
    exact div_nonneg (pow_nonneg (sub_nonneg.mpr hx.2) _) (Nat.cast_nonneg _)
  rw [← ofReal_integral_eq_lintegral_ofReal hc.integrableOn_Icc hn,
    integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le ht,
    intervalIntegral.integral_div,
    intervalIntegral.integral_comp_sub_left (f := fun x : ℝ => x ^ n) t, sub_self,
    sub_zero, integral_pow, zero_pow (Nat.succ_ne_zero n), sub_zero, div_div,
    Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one]

/-- Product Lebesgue measure of the corner simplex in all dimensions. -/
theorem volume_corner (n : ℕ) {t : ℝ} (ht : 0 ≤ t) :
    volume (corner n t) = ENNReal.ofReal (t ^ n / n.factorial) := by
  induction n generalizing t with
  | zero =>
    have hz : (0 : Fin 0 → ℝ) ∈ corner 0 t := by simp [corner, ht]
    rw [Measure.volume_pi_eq_dirac (0 : Fin 0 → ℝ), Measure.dirac_apply_of_mem hz]
    simp
  | succ n ih =>
    let e : ℝ × (Fin n → ℝ) ≃ᵐ (Fin (n + 1) → ℝ) :=
      (MeasurableEquiv.piFinSuccAbove (fun _ => ℝ) 0).symm
    have he : MeasurePreserving e :=
      (volume_preserving_piFinSuccAbove (fun _ : Fin (n + 1) => ℝ) 0).symm _
    have hs := measurableSet_corner (n + 1) t
    rw [← he.measure_preimage hs.nullMeasurableSet, Measure.volume_eq_prod,
      Measure.prod_apply (e.measurable hs), ← corner_integral n ht,
      ← lintegral_indicator measurableSet_Icc]
    refine lintegral_congr fun x => ?_
    have hsec : Prod.mk x ⁻¹' (e ⁻¹' corner (n + 1) t) =
        {y : Fin n → ℝ | 0 ≤ x ∧ y ∈ corner n (t - x)} := by
      ext y
      change Fin.insertNth (α := fun _ : Fin (n + 1) => ℝ) 0 x y ∈ corner (n + 1) t ↔ _
      rw [Fin.insertNth_zero']
      simp only [corner, mem_ofPred_eq, Fin.forall_fin_succ, Fin.cons_zero, Fin.cons_succ,
        Fin.sum_univ_succ, and_assoc, le_sub_iff_add_le']
    rw [hsec]
    by_cases hx : x ∈ Icc 0 t
    · rw [indicator_of_mem hx]
      simpa only [hx.1, true_and, ofPred_mem_eq] using ih (sub_nonneg.mpr hx.2)
    · rw [indicator_of_notMem hx]
      have hempty : {y : Fin n → ℝ | 0 ≤ x ∧ y ∈ corner n (t - x)} = ∅ := by
        refine Set.eq_empty_iff_forall_notMem.mpr ?_
        rintro y ⟨hx₀, hy, hy'⟩
        exact hx ⟨hx₀, sub_nonneg.mp ((Finset.sum_nonneg fun i _ => hy i).trans hy')⟩
      rw [hempty, measure_empty]

end Gale
