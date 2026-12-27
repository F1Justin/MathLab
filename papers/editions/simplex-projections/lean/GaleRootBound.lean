module

public import GaleRootTransfer
public import GaleEnergy
public import Mathlib.Analysis.Complex.Basic

@[expose] public section

/-!
# All roots are imaginary, and the sharp modulus bound
-/

namespace Gale.Diagram
open Complex Finset
open scoped ComplexConjugate

noncomputable section
variable {B : List ℕ} {c X : ℂ} {z : ℕ → ℂ}

/-- The coefficient has zero real part. The scalar products of consecutive
states telescope, even when individual states vanish. -/
theorem Cyclic.pure (h : Cyclic B c z) (hp : ∀ b ∈ B, 0 < b) (hm : 0 < B.length) :
    c.re = 0 := by
  let w := fun j => ((B[j]?.getD 0 : ℕ):ℝ) * normSq (z (j+1))
  let f := fun j => planeDot (z (j+1)) (z j)
  have hs : c.re * ∑ j ∈ range B.length, w j = 0 := by
    rw [Finset.mul_sum]
    calc
      _ = ∑ j ∈ range B.length, (f (j+1) - f j) := by
        refine sum_congr rfl fun j hj => ?_
        have hj' := mem_range.mp hj
        have he := h.2.2.2 j hj'
        change c.re * (((B[j]?.getD 0 : ℕ):ℝ) * normSq (z (j+1))) =
          planeDot (z (j+2)) (z (j+1)) - planeDot (z (j+1)) (z j)
        rw [List.getElem?_eq_getElem hj',Option.getD_some,sub_eq_iff_eq_add.mp he]
        simp [planeDot, normSq_apply, mul_re, mul_im]
        ring
      _ = 0 := by rw [sum_range_sub]; simp [f,h.2.1,h.2.2.1]
  have hw (j : ℕ) (hj : j ∈ range B.length) :
      0 < ((B[j]?.getD 0 : ℕ):ℝ) := by
    rw [List.getElem?_eq_getElem (mem_range.mp hj),Option.getD_some]
    exact_mod_cast hp _ (List.getElem_mem _)
  by_contra hn
  have he := (mul_eq_zero.mp hs).resolve_left hn
  have hz (j : ℕ) (hj : j < B.length) : z (j+1) = 0 := by
    have hk := mem_range.mpr hj
    have hg (k : ℕ) (hk : k ∈ range B.length) : 0 ≤ w k :=
      mul_nonneg (hw k hk).le (normSq_nonneg _)
    have hc := mul_eq_zero.mp ((sum_eq_zero_iff_of_nonneg hg).mp he j hk)
    exact normSq_eq_zero.mp (hc.resolve_left (hw j hk).ne')
  have hz₀ := hz (B.length-1) (by omega)
  rw [Nat.sub_add_cancel hm,h.2.1] at hz₀
  exact h.1.elim (fun hn => hn hz₀) (fun hn => hn (hz 0 hm))

theorem Cyclic.periodic (h : Cyclic B c z) (hp : ∀ b ∈ B, 0 < b)
    (hm : 0 < B.length) : ∃ y, PeriodicSolution B ‖c‖ y := by
  have hr := h.pure hp hm
  have hc : c = I * (c.im:ℂ) := by apply Complex.ext <;> simp [hr]
  have he : ‖c‖ = |c.im| := by
    calc
      _ = ‖I * (c.im:ℂ)‖ := congrArg norm hc
      _ = _ := by rw [norm_mul,norm_I,one_mul,norm_real,Real.norm_eq_abs]
  rcases le_total c.im 0 with hle | hle
  · have ht : c = -I * (‖c‖:ℂ) := by rw [he,abs_of_nonpos hle,ofReal_neg,neg_mul_neg]; exact hc
    refine ⟨z,h.1,h.2.1,h.2.2.1,fun j hj => ?_⟩
    rw [h.2.2.2 j hj]
    exact congrArg (fun r => r * (B[j]:ℂ) * z (j+1)) ht
  · have ht : conj c = -I * (‖c‖:ℂ) := by
      rw [he,abs_of_nonneg hle]
      exact (congrArg conj hc).trans (by rw [map_mul,conj_I,conj_ofReal])
    refine ⟨fun j => conj (z j),?_,congrArg conj h.2.1,congrArg conj h.2.2.1,fun j hj => ?_⟩
    · simpa using h.1
    · have hz := congrArg conj (h.2.2.2 j hj)
      simp only [map_sub,map_mul,conj_natCast,ht] at hz
      exact hz

theorem root_bound_of_trace (hp : ∀ b ∈ B, 0 < b) (hm : 3 ≤ B.length)
    (ho : B.length % 2 = 1) (ht : trace X B = 0) :
    X.re = 0 ∧ ‖X‖ ≤ Real.sqrt ((best B.sum:ℝ) / B.sum) ∧
    (‖X‖ = Real.sqrt ((best B.sum:ℝ) / B.sum) ↔ B.length = 3 ∧ Balanced B) := by
  obtain ⟨hn,z,hz⟩ := cyclic_of_trace hp ho ht
  have hr := hz.pure hp (by omega)
  rw [inv_re] at hr
  have hx : X.re = 0 := (div_eq_zero_iff.mp hr).resolve_right (mt normSq_eq_zero.mp hn)
  obtain ⟨y,hy⟩ := hz.periodic hp (by omega)
  obtain ⟨hb,he⟩ := odd_cycle_bound (norm_pos_iff.mpr (inv_ne_zero hn)) hp hm ho hy
  rw [norm_inv] at hb he
  have h₀ : (Real.sqrt ((B.sum:ℝ) / best B.sum))⁻¹ =
      Real.sqrt ((best B.sum:ℝ) / B.sum) := by rw [← Real.sqrt_inv, inv_div]
  rw [← h₀]
  refine ⟨hx,?_,?_⟩
  · have hN := hm.trans (count_units hp).1
    have hA : 0 < B.sum := by omega
    have hB := best_pos hN
    simpa using (one_div_le_one_div_of_le (by positivity) hb)
  · rw [← he]
    exact ⟨fun e => by rw [e,inv_inv],fun e => by rw [← e,inv_inv]⟩

end
end Gale.Diagram
