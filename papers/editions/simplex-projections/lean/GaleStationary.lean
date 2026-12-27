module

public import GaleEnergy
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Topology.Order.Compact

@[expose] public section

/-!
# Maximizing the form over all centred configurations

The order and signs are held fixed. Only the point supplied to the
inequality has to realize this order and signs as geometric data.
-/

namespace Gale
open Complex Finset

noncomputable section
variable {N : ℕ} {s : Fin N → Bool} {u : Fin N → ℂ}

/-- The two normalization conditions. -/
def Normal (u : Fin N → ℂ) : Prop := ∑ i, u i = 0 ∧ energy u = 2

def MaximalWord (s : Fin N → Bool) (u : Fin N → ℂ) : Prop :=
  Normal u ∧ ∀ v : Fin N → ℂ, Normal v → form s v ≤ form s u

theorem normal_compact (N : ℕ) : IsCompact {u : Fin N → ℂ | Normal u} := by
  have h : Continuous (fun u : Fin N → ℂ => ∑ i, u i) :=
    continuous_finsetSum _ fun i _ => continuous_apply _
  have he : Continuous (energy (N := N)) := by
    unfold energy
    refine continuous_finsetSum _ fun i _ => ?_
    simp only [normSq_eq_norm_sq]
    exact (continuous_apply _).norm.pow _
  have hc : IsClosed {u : Fin N → ℂ | Normal u} :=
    (isClosed_eq h continuous_const).inter (isClosed_eq he continuous_const)
  refine (isCompact_closedBall (0 : Fin N → ℂ) 2).of_isClosed_subset hc ?_
  intro v hv
  rw [Metric.mem_closedBall, dist_zero_right, pi_norm_le_iff_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
  intro i
  have hle : normSq (v i) ≤ energy v :=
    single_le_sum (f := fun j => normSq (v j)) (fun j _ => normSq_nonneg _) (mem_univ i)
  rw [normSq_eq_norm_sq, show energy v = 2 from hv.2] at hle
  nlinarith

theorem form_continuous (s : Fin N → Bool) : Continuous (form s) := by
  unfold form
  refine continuous_finsetSum _ fun i _ => continuous_finsetSum _ fun j _ => ?_
  split
  · unfold bracket
    exact ((continuous_re.comp (continuous_apply j)).mul (continuous_im.comp
      (continuous_apply i))).sub ((continuous_im.comp (continuous_apply j)).mul
        (continuous_re.comp (continuous_apply i)))
  · exact continuous_const

theorem Normal.exists_max (h : Normal u) (s : Fin N → Bool) :
    ∃ w, MaximalWord s w := by
  obtain ⟨w,hw,hm⟩ := (normal_compact N).exists_isMaxOn ⟨u,h⟩ (form_continuous s).continuousOn
  exact ⟨w,hw,fun _ hv => hm hv⟩

theorem MaximalWord.homogeneous (h : MaximalWord s u) (v : Fin N → ℂ)
    (hv : ∑ i, v i = 0) : 2 * form s v ≤ form s u * energy v := by
  rcases (energy_nonneg v).eq_or_lt with he | he
  · have hz := zero_of_energy v he.symm
    rw [hz]
    simp [form, energy, bracket]
  let r := Real.sqrt (2 / energy v)
  have hr : r^2 = 2 / energy v := Real.sq_sqrt (by positivity)
  have hn : Normal (fun i => (r:ℂ)*v i) :=
    ⟨by rw [← Finset.mul_sum, hv, mul_zero],
      by rw [energy_scale, hr, div_mul_cancel₀ _ he.ne']⟩
  have hu := h.2 _ hn
  rw [form_scale, hr, div_mul_eq_mul_div] at hu
  exact (div_le_iff₀ he).mp hu

private theorem linear_coefficient {A B : ℝ} (ha : 0 ≤ A)
    (h : ∀ r : ℝ, 0 ≤ A*r^2 + B*r) : B = 0 := by
  let r := -B / (A+1)
  have hr : r * (A+1) = -B := div_mul_cancel₀ _ (by positivity)
  have hb : B = -(r * (A+1)) := by rw [hr, neg_neg]
  have hh := h r
  rw [hb] at hh
  have hz : r = 0 := by nlinarith
  rw [hb, hz, zero_mul, neg_zero]

theorem MaximalWord.variation (h : MaximalWord s u) (v : Fin N → ℂ)
    (hv : ∑ i, v i = 0) :
    ∑ i, planeDot (I * velocity s u i - (form s u : ℂ)*u i) (v i) = 0 := by
  let A := form s u * energy v - 2 * form s v
  let B := ∑ i, planeDot (I * velocity s u i - (form s u : ℂ)*u i) (v i)
  have ha : 0 ≤ A := sub_nonneg.mpr (h.homogeneous v hv)
  have hh : ∀ r : ℝ, 0 ≤ A*r^2 + (-2*B)*r := by
    intro r
    have hm : ∑ i, move u v r i = 0 := by
      simp only [move, Finset.sum_add_distrib, ← Finset.mul_sum, hv, h.1.1, mul_zero, add_zero]
    have hg := h.homogeneous _ hm
    rw [form_move, energy_move, h.1.2] at hg
    simp only [A, B, planeDot_sub_left, planeDot_mul_real, Finset.sum_sub_distrib,
      ← Finset.mul_sum]
    linarith only [hg]
  exact (mul_eq_zero.mp (linear_coefficient ha hh)).resolve_left (by norm_num)

/-- Centered variations detect the gradient up to addition of a constant. -/
theorem constant_gradient (g : Fin N → ℂ)
    (h : ∀ v : Fin N → ℂ, ∑ i, v i = 0 → ∑ i, planeDot (g i) (v i) = 0) :
    ∀ i j, g i = g j := by
  intro i j
  let d := g i - g j
  let v : Fin N → ℂ := fun k => (if k = i then d else 0) - (if k = j then d else 0)
  have hv : ∑ k, v k = 0 := by simp [v, Finset.sum_sub_distrib]
  have e (x : ℂ) (k l : Fin N) :
      planeDot x (if k = l then d else 0) = if k = l then planeDot x d else 0 := by
    split <;> simp [planeDot]
  have hg := h v hv
  simp only [v, planeDot_sub_right, Finset.sum_sub_distrib, e,
    Finset.sum_ite_eq', mem_univ, ite_true] at hg
  rw [← planeDot_sub_left, ← show d = g i - g j from rfl, planeDot_self] at hg
  exact sub_eq_zero.mp (normSq_eq_zero.mp hg)

theorem MaximalWord.stationary (h : MaximalWord s u)
    (hR : 0 < form s u) (hN : 0 < N) :
    ∃ c : ℂ, ∀ i, u i = I * ((form s u)⁻¹:ℝ) * (c + velocity s u i) := by
  let g : Fin N → ℂ := fun i => I * velocity s u i - (form s u:ℂ)*u i
  let j : Fin N := ⟨0,hN⟩
  refine ⟨I * g j, fun i => ?_⟩
  have hi := constant_gradient g h.variation i j
  rw [← hi, ofReal_inv]
  change u i = I * (form s u:ℂ)⁻¹ *
    (I * (I * velocity s u i - (form s u:ℂ)*u i) + velocity s u i)
  rw [mul_sub, ← mul_assoc I I, I_mul_I]
  have hn : (form s u:ℂ) ≠ 0 := ofReal_ne_zero.mpr hR.ne'
  calc
    u i = -(I^2) * ((form s u:ℂ)⁻¹ * (form s u:ℂ)) * u i := by
      rw [I_sq, inv_mul_cancel₀ hn]
      ring
    _ = _ := by ring

end
end Gale
