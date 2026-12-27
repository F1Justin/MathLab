module

public import HalfPath

@[expose] public section

/-!
# A forbidden path fails the local Laguerre inequality

Only endpoint slopes must be positive. Internal slopes are arbitrary.
The argument works for both signed weights and linear substitutions.
-/

noncomputable section
open Finset Polynomial
namespace InducedPaths

variable {V : Type*} [DecidableEq V] {G : SimpleGraph V} {p : ℕ → V} {m : ℕ}
  {a d : V → ℝ}

theorem activities_backward (p : ℕ → V) (m : ℕ) (a d : V → ℝ) (t : ℝ) :
    activities (InducedPaths.backward p m) m a d t = activities p m a d t := by
  funext v
  simp [activities, scaled, tuned, backward, or_comm]

theorem tuned_pos (h : HalfData G p m a d) (he : a (p (2*m+2)) < 0)
    {t : ℝ} (ht : 0 < t) (x : V) (hx : x ∈ front p (2*m+3)) :
    0 < tuned p m a t x := by
  unfold tuned
  split
  · next e =>
    apply div_pos_of_neg_of_neg (neg_neg_of_pos (ratio_pos _ _))
    rcases e with rfl | rfl
    · exact h.left
    · exact he
  · next e =>
    obtain ⟨i, hi, rfl⟩ := mem_front.mp hx
    have hlo : i ≠ 0 := fun h' => e (.inl (congrArg p h'))
    have hhi : i ≠ 2*m+2 := fun h' => e (.inr (congrArg p h'))
    exact div_pos (pow_pos ht 2) (h.inside i (by omega) (by omega))

/-- Vary the centre alone. Neither half nor either shortened half
contains it. -/
theorem Induced.change_center (hp : Induced G p (2*m+2)) (w : V → ℝ[X])
    (l : V → ℝ[X]) (b : V → ℝ) (c : ℝ) (hw : w = scaled b l) :
    indSum G (front p (2*m+3))
        (scaled (fun x => if x = p (m+1) then c else b x) l) =
      indSum G (front p (m+1)) w * indSum G (front (InducedPaths.backward p m) (m+1)) w +
      C c * (l (p (m+1)) *
        (indSum G (front p m) w * indSum G (front (InducedPaths.backward p m) m) w)) := by
  let w' := scaled (fun x => if x = p (m+1) then c else b x) l
  have hoff (x : V) (hx : x ≠ p (m+1)) : w' x = w x := by
    simp [hw, w', scaled, hx]
  have hcenter : w' (p (m+1)) = C c * l (p (m+1)) := by simp [w', scaled]
  have hleft (k : ℕ) (hk : k ≤ m+1) :
      indSum G (front p k) w' = indSum G (front p k) w := by
    apply indSum_congr
    intro x hx
    obtain ⟨i, hi, rfl⟩ := mem_front.mp hx
    apply hoff
    intro he
    have := hp.1 i (m+1) (by omega) (by omega) he
    omega
  have hright (k : ℕ) (hk : k ≤ m+1) :
      indSum G (front (InducedPaths.backward p m) k) w' = indSum G (front (InducedPaths.backward p m) k) w := by
    apply indSum_congr
    intro x hx
    obtain ⟨i, hi, rfl⟩ := mem_front.mp hx
    apply hoff
    intro he
    have := hp.1 (2*m+2-i) (m+1) (by omega) (by omega) he
    omega
  rw [hp.center_recurrence w', hcenter, hleft _ le_rfl, hright _ le_rfl,
    hleft m (by omega), hright m (by omega), mul_assoc (C c)]

omit [DecidableEq V] in
theorem HalfData.reverse (h : HalfData G p m a d) (he : a (p (2*m+2)) < 0)
    (he' : 0 < d (p (2*m+2))) : HalfData G (InducedPaths.backward p m) m a d := by
  refine ⟨h.path.backward, he, he', ?_⟩
  intro i hi hi'
  exact h.inside (2*m+2-i) (by omega) (by omega)

set_option maxHeartbeats 650000 in
theorem path_obstruction (h : HalfData G p m a d) (he : a (p (2*m+2)) < 0)
    (he' : 0 < d (p (2*m+2))) :
    ¬ LagTest G (front p (2*m+3)) (fun v => linePoly (a v) (d v)) := by
  let l := fun v => linePoly (a v) (d v)
  let w := activities p m a d
  let r := backward p m
  let left := front p (m+1)
  let right := front r (m+1)
  have hr := h.reverse he he'
  have er : ∀ t, activities r m a d t = w t := activities_backward p m a d
  have hl' : 0 < (indSum G left (w 0)).coeff 1 := h.derivative_zero
  have hr' : 0 < (indSum G right (w 0)).coeff 1 := by
    rw [← er]
    exact hr.derivative_zero
  obtain ⟨t, ht, h₁, h₂⟩ := simultaneous_positive
    (activities_cont G p m a d left 1) (activities_cont G p m a d right 1) hl' hr'
  have hl (k : ℕ) (hk : k ≤ m+1) :
      (indSum G (front p k) (w t)).coeff 0 = continuant (-ratio m t) (t^2) k :=
    h.constants t hk
  have hr₀ (k : ℕ) (hk : k ≤ m+1) :
      (indSum G (front r k) (w t)).coeff 0 = continuant (-ratio m t) (t^2) k := by
    rw [← er]
    exact hr.constants t hk
  have hP : (indSum G left (w t)).coeff 0 = 0 := (hl _ le_rfl).trans (ratio_root m t)
  have hQ : (indSum G right (w t)).coeff 0 = 0 := (hr₀ _ le_rfl).trans (ratio_root m t)
  have hsmall := continuant_previous (pow_pos ht 2) m (ratio_root m t)
  let u := l (p (m+1)) * (indSum G (front p m) (w t) * indSum G (front r m) (w t))
  have hu : 0 < u.coeff 0 := by
    unfold u l
    rw [mul_coeff_zero, linePoly_zero, mul_coeff_zero, hl m (by omega), hr₀ m (by omega)]
    exact mul_pos (h.inside _ (by omega) (by omega)) (mul_self_pos.mpr hsmall)
  obtain ⟨c, hc, hneg⟩ := negative_lag_perturbation hP hQ h₁ h₂ hu
  intro htest
  let b := tuned p m a t
  have hb (v : V) (hv : v ∈ front p (2*m+3)) :
      0 < (if v = p (m+1) then c else b v) := by
    split
    · exact hc
    · exact tuned_pos h he ht v hv
  have hnon := htest (fun v => if v = p (m+1) then c else b v) hb
  rw [h.path.change_center (w t) l b c rfl] at hnon
  exact hneg.not_ge hnon


end InducedPaths
