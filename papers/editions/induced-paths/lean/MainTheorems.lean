module

public import Obstruction
public import AffineTests
public import StableDirection

@[expose] public section

/-!
# Induced paths and stable substitutions in independence polynomials

The two complete equivalences. The signs and coefficients are inputs,
with no graph size bounds or additional nondegeneracy conditions.
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V ι : Type*} {G : SimpleGraph V}

def signWord (w : V → ℝ) (v : V) : ℝ := if w v < 0 then -1 else 1

theorem signs_signWord (w : V → ℝ) : Signs (signWord w) := by
  intro v
  unfold signWord
  split <;> simp

theorem signWord_pos {w : V → ℝ} (x : V) (hx : w x ≠ 0) : 0 < signWord w x * w x := by
  rcases lt_or_gt_of_ne hx with h | h
  · simp [signWord, h]
  · simpa [signWord, not_lt.mpr h.le] using h

theorem parity_of_word {w : V → ℝ} (h : PathParity G (signWord w)) : PathParity G w := by
  have lift (x y : V) (he : Cross 0 (w x) (w y)) :
      Cross 0 (signWord w x) (signWord w y) := by
    rcases he with ⟨hx, hy⟩ | ⟨hy, hx⟩
    · norm_num [signWord, hx, not_lt.mpr hy.le, Cross]
    · norm_num [signWord, hy, not_lt.mpr hx.le, Cross]
  intro p n hp i j hi hj ci cj
  exact h p n hp i j hi hj (lift _ _ ci) (lift _ _ cj)

variable [Fintype V] {s : V → ℝ}

/-- The obstruction does not require a claw-free ambient graph. -/
theorem SignedRoots.parity (h : SignedRoots G s) (hs : Signs s) : PathParity G s := by
  classical
  by_contra hf
  obtain ⟨p, m, hp, he, hi⟩ := forbidden_of_failure hs hf
  let k := s (p 0)
  let d := fun v => s v * k
  let a := fun v => -(s v * k)
  have hpos : 0 < d (p 0) := mul_self_pos.mpr (hs.nonzero _)
  have hleft : a (p 0) < 0 := neg_neg_of_pos hpos
  have hright : d (p (2*m+2)) = d (p 0) := by unfold d; rw [he]
  have hright' : 0 < d (p (2*m+2)) := hright.symm ▸ hpos
  have hdata : HalfData G p m a d := by
    refine ⟨hp, hleft, hpos, ?_⟩
    intro i hi' hi''
    unfold a
    rw [hi i hi' hi'', neg_mul, neg_neg]
    exact hpos
  have ht := (h.lag_test (k := k) (hs.nonzero _)).restrict (subset_univ (front p (2*m+3)))
  exact path_obstruction hdata (neg_neg_of_pos hright') hright' ht

/-- Theorem 2, with the positive magnitudes universally quantified. -/
theorem theorem_two (hg : ClawFree G) (hs : Signs s) :
    SignedRoots G s ↔ PathParity G s :=
  ⟨fun h => h.parity hs, signed_roots_of_parity hg hs⟩

theorem signed_failure_iff (hg : ClawFree G) (hs : Signs s) :
    ¬ SignedRoots G s ↔ Forbidden G s :=
  (not_congr (theorem_two hg hs)).trans (forbidden_iff_failure G s hs).symm

variable [Fintype ι] {L : V → ι → ℝ}

theorem LineTests.sign_test (ht : LineTests G L) (hL : ∀ v, NonnegativeForm (L v)) :
    SignTest G L := by
  classical
  intro x hx
  let w := fun v => value (L v) x
  let s := signWord w
  have hs : Signs s := signs_signWord w
  have hw (v : V) : 0 < s v * w v := signWord_pos v (hx v)
  apply parity_of_word
  change PathParity G s
  by_contra hf
  obtain ⟨p, m, hp, he, hi⟩ := forbidden_of_failure hs hf
  let y := fun i => -s (p 0) * x i
  let a := fun v => value (L v) y
  let d := fun v => ∑ i, L v i
  have ha (v : V) : a v = -s (p 0) * w v := value_scale _ _ _
  have hd (v : V) : 0 < d v := (hL v).total_pos
  have hdata : HalfData G p m a d := by
    refine ⟨hp, ?_, hd _, ?_⟩
    · rw [ha, neg_mul]
      exact neg_neg_of_pos (hw _)
    · intro i hi' hi''
      rw [ha, ← hi i hi' hi'']
      exact hw _
  have hr : a (p (2*m+2)) < 0 := by
    rw [ha, ← he, neg_mul]
    exact neg_neg_of_pos (hw _)
  exact path_obstruction hdata hr (hd _) ((ht y).restrict (subset_univ _))

theorem stableI_iff_sign (hL : ∀ v, NonnegativeForm (L v)) :
    StableI G L ↔ ClawFree G ∧ SignTest G L := by
  refine ⟨fun h => ?_, fun h => stableI_of_sign hL h.1 h.2⟩
  have hl := line_tests_of_stable (.inl h)
  exact ⟨hl.claw_free hL, hl.sign_test hL⟩

theorem stableF_iff_sign (hL : ∀ v, NonnegativeForm (L v)) :
    StableF G L ↔ ClawFree G ∧ SignTest G L := by
  refine ⟨fun h => ?_, fun h => stableF_of_sign hL h.1 h.2⟩
  have hl := line_tests_of_stable (.inr h)
  exact ⟨hl.claw_free hL, hl.sign_test hL⟩

/-- Theorem 1, all four conditions in the order of the manuscript. -/
theorem theorem_one (G : SimpleGraph V) (L : V → ι → ℝ)
    (hL : ∀ v, NonnegativeForm (L v)) :
    (StableF G L ↔ StableI G L) ∧
    (StableI G L ↔ ClawFree G ∧ SignTest G L) ∧
    ((ClawFree G ∧ SignTest G L) ↔
      (ClawFree G ∧ GeometryTest G (fun v => normalized (L v)))) :=
  ⟨(stableF_iff_sign hL).trans (stableI_iff_sign hL).symm,
    stableI_iff_sign hL, theorem_one_34 G L hL⟩

/-- Direct version of Theorem 1 for the finite test. -/
theorem stableF_iff_geometry (G : SimpleGraph V) (L : V → ι → ℝ)
    (hL : ∀ v, NonnegativeForm (L v)) :
    StableF G L ↔ ClawFree G ∧ GeometryTest G (fun v => normalized (L v)) :=
  (stableF_iff_sign hL).trans (theorem_one_34 G L hL)


end InducedPaths
