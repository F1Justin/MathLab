module

public import GaleCycle
public import GaleRounding
public import Mathlib.Analysis.Real.Sqrt

@[expose] public section

/-!
# The integer spectral bound for transfer traces
-/

namespace Gale

noncomputable def coeffs (B : List ℕ) (t : ℝ) : List ℝ :=
  B.map (fun b : ℕ => t*(b:ℝ))

theorem sum_coeffs (B : List ℕ) (t : ℝ) : (coeffs B t).sum = B.sum*t := by
  unfold coeffs
  induction B with
  | nil => simp
  | cons b B ih =>
    simp only [List.map_cons, List.sum_cons, ih, Nat.cast_add]
    ring

theorem coeffs_lower {B : List ℕ} {t : ℝ} (hp : ∀ b ∈ B, 0 < b) (ht : 0 < t) :
    ∀ x ∈ coeffs B t, t ≤ x := by
  intro x hx
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hx
  have hb' : (1:ℝ) ≤ b := by exact_mod_cast (show 1 ≤ b from hp b hb)
  exact le_mul_of_one_le_right ht.le hb'

theorem count_units {B : List ℕ} (hp : ∀ b ∈ B, 0 < b) :
    B.length ≤ B.sum ∧ (B.sum = B.length → B = List.replicate B.length 1) := by
  induction B with
  | nil => exact ⟨le_rfl, fun _ => rfl⟩
  | cons b B ih =>
    obtain ⟨h₁,h₂⟩ := ih (fun w hw => hp w (List.mem_cons_of_mem _ hw))
    have hb := hp b (by simp)
    simp only [List.length_cons, List.sum_cons]
    refine ⟨by omega, ?_⟩
    intro h
    have hb' : b = 1 := by omega
    rw [hb', List.replicate_succ]
    exact congrArg (List.cons 1) (h₂ (by omega))

private theorem trace_five_units {t : ℝ} (ht : 0 < t)
    (hz : tr [t,t,t,t,t] = 0) : 5 < 4*t^2 := by
  rw [tr_five_equal] at hz
  have he := (mul_eq_zero.mp hz).resolve_left ht.ne'
  by_contra! hle
  linarith only [he, hle, sq_nonneg (t^2-5/4)]

theorem trace_long {B : List ℕ} {t : ℝ} (ht : 0 < t) (hp : ∀ b ∈ B, 0 < b)
    (hm : 5 ≤ B.length) (ho : B.length % 2 = 1) (hz : tr (coeffs B t) = 0) :
    (B.sum:ℝ) < best B.sum*t^2 := by
  obtain ⟨hc,hu⟩ := count_units hp
  by_cases h₅ : B.sum = 5
  · have hl : B.length = 5 := by omega
    have hb := hu (by omega)
    rw [hl] at hb
    rw [hb] at hz
    have h : tr [t,t,t,t,t] = 0 := by
      simpa [coeffs, List.replicate_succ] using hz
    rw [h₅]
    norm_num [best]
    exact trace_five_units ht h
  · have h₆ : 6 ≤ B.sum := by omega
    by_contra! hle
    obtain ⟨h₁,h₂⟩ := small_total h₆ hle
    rw [← sum_coeffs B t] at h₁ h₂
    have hl : (coeffs B t).length = 2*((B.length-5)/2)+5 := by
      rw [coeffs, List.length_map]
      omega
    have hg := odd_gap _ _ _ ht hl (coeffs_lower hp ht) h₁ hz
    linarith only [hg, h₂, sq_nonneg t]

private theorem trace_three {a b c : ℕ} {t : ℝ} (ht : 0 < t)
    (hp : ∀ z ∈ [a,b,c], 0 < z) (hz : tr (coeffs [a,b,c] t) = 0) :
    (([a,b,c].sum:ℕ):ℝ) ≤ best [a,b,c].sum*t^2 ∧
      ((best [a,b,c].sum:ℝ)*t^2 = [a,b,c].sum ↔ Balanced [a,b,c]) := by
  obtain ⟨hu,hb⟩ := triple_best a b c (hp _ (by simp)) (hp _ (by simp)) (hp _ (by simp))
  change tr [t*a,t*b,t*c] = 0 at hz
  rw [tr_triple] at hz
  have he : ((a*b*c:ℕ):ℝ)*t^2 = ((a+b+c:ℕ):ℝ) := by
    push_cast
    apply mul_left_cancel₀ ht.ne'
    linarith only [hz]
  have he' : [a,b,c].sum = a+b+c := by simp [Nat.add_assoc]
  rw [he', ← he]
  refine ⟨mul_le_mul_of_nonneg_right (by exact_mod_cast hu) (sq_nonneg t), ?_⟩
  constructor
  · intro h
    apply hb.mp
    have hg := mul_right_cancel₀ (pow_pos ht 2).ne' h
    exact_mod_cast hg.symm
  · intro h
    rw [hb.mpr h]

/-- The complete strict integer bound for zero trace on any odd cycle
with positive integer weights. -/
theorem trace_bound {B : List ℕ} {t : ℝ} (ht : 0 < t) (hp : ∀ b ∈ B, 0 < b)
    (hm : 3 ≤ B.length) (ho : B.length % 2 = 1) (hz : tr (coeffs B t) = 0) :
    (B.sum:ℝ) ≤ best B.sum*t^2 ∧
      ((best B.sum:ℝ)*t^2 = B.sum ↔ B.length = 3 ∧ Balanced B) := by
  by_cases hl : B.length = 3
  · obtain ⟨a,b,c,rfl⟩ : ∃ a b c, B = [a,b,c] := by
      match B with
      | [a,b,c] => exact ⟨a,b,c,rfl⟩
      | [] | [_] | [_,_] | _ :: _ :: _ :: _ :: _ => simp at hl
    have hu := trace_three ht hp hz
    exact ⟨hu.1, fun e => ⟨rfl,hu.2.mp e⟩, fun h => hu.2.mpr h.2⟩
  · have hg := trace_long ht hp (by omega) ho hz
    exact ⟨hg.le,fun e => (hg.ne e.symm).elim,fun h => (hl h.1).elim⟩

theorem spectrum_sqrt {N : ℕ} {t : ℝ} (hN : 3 ≤ N) (ht : 0 < t)
    (h : (N:ℝ) ≤ best N*t^2) :
    Real.sqrt ((N:ℝ)/best N) ≤ t ∧
      (t = Real.sqrt ((N:ℝ)/best N) ↔ (best N:ℝ)*t^2 = N) := by
  have hb : 0 < (best N:ℝ) := by exact_mod_cast best_pos hN
  have hs := Real.sq_sqrt (show 0 ≤ (N:ℝ)/best N by positivity)
  have h' : (N:ℝ)/best N ≤ t^2 := (div_le_iff₀ hb).mpr (by rw [mul_comm]; exact h)
  refine ⟨(Real.sqrt_le_iff.mpr ⟨ht.le,h'⟩), ?_⟩
  constructor
  · intro e
    rw [e,hs,mul_div_cancel₀ _ hb.ne']
  · intro e
    have he : t^2 = (N:ℝ)/best N := (eq_div_iff hb.ne').mpr (by rw [mul_comm]; exact e)
    rw [← he, Real.sqrt_sq ht.le]

end Gale
