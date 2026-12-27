module

public import CutBound

@[expose] public section

/-!
# Finite level decomposition

Peel off the least positive value at each step. This is a finite
alternative to integrating the high-level indicators of a function.
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {P : Finset V} {q : Duo V}

private theorem high_binary (f : V → ℝ) (r : ℝ) (x : V) :
    high f r x = 0 ∨ high f r x = 1 := by
  unfold high
  split <;> simp

private theorem high_residual (f : V → ℝ) (c : ℝ) {r : ℝ} (hr : 0 ≤ r) :
    high (fun v => max (f v - c) 0) r = high f (r + c) := by
  funext v
  simp only [high, lt_max_iff, not_lt.mpr hr, or_false, lt_sub_iff_add_lt]

variable [DecidableEq V]

theorem gap_add_scale (q : Duo V) (f g h : V → ℝ) (c : ℝ)
    (he : ∀ v ∈ carrier q, f v = c * g v + h v) :
    gap f q = c * gap g q + gap h q := by
  rw [gap_eq_colour, gap_eq_colour, gap_eq_colour, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl ?_
  intro v hv
  rw [he v hv]
  ring

private theorem gap_nonneg_aux (q : Duo V) (k : ℕ) (f : V → ℝ) (M : ℝ)
    (hM : 0 ≤ M) (hb : ∀ x ∈ carrier q, 0 ≤ f x ∧ f x ≤ M)
    (hc : ∀ r, 0 ≤ r → |gap (high f r) q| ≤ 1)
    (hk : ((carrier q).filter (fun x => 0 < f x)).card ≤ k) :
    |gap f q| ≤ M := by
  induction k using Nat.strong_induction_on generalizing f M with
  | ind k ih =>
    let S := (carrier q).filter (fun x => 0 < f x)
    by_cases hs : S.Nonempty
    · obtain ⟨x, hx, hmin⟩ := exists_min_image S f hs
      obtain ⟨hxin, hpos⟩ := mem_filter.mp hx
      let g := fun v => max (f v - f x) 0
      let T := (carrier q).filter (fun v => 0 < g v)
      have sub : T ⊂ S := by
        constructor
        · intro v hv
          obtain ⟨hv, hgv⟩ := mem_filter.mp hv
          have hf : f x < f v := sub_pos.mp ((lt_max_iff.mp hgv).resolve_right (lt_irrefl _))
          exact mem_filter.mpr ⟨hv, hpos.trans hf⟩
        · intro h
          have gx := (mem_filter.mp (h hx)).2
          simp [g] at gx
      have ht : T.card < k := (card_lt_card sub).trans_le hk
      have hM' : 0 ≤ M - f x := sub_nonneg.mpr (hb x hxin).2
      have hb' (v : V) (hv : v ∈ carrier q) : 0 ≤ g v ∧ g v ≤ M - f x :=
        ⟨le_max_right _ _, max_le (sub_le_sub_right (hb v hv).2 _) hM'⟩
      have hc' (r : ℝ) (hr : 0 ≤ r) : |gap (high g r) q| ≤ 1 := by
        unfold g
        rw [high_residual f (f x) hr]
        exact hc _ (add_nonneg hr hpos.le)
      have hsmall := ih T.card ht g _ hM' hb' hc' le_rfl
      have he (v : V) (hv : v ∈ carrier q) : f v = f x * high f 0 v + g v := by
        by_cases h : 0 < f v
        · have hle := hmin v (mem_filter.mpr ⟨hv, h⟩)
          simp only [high, ite_eq_left h, g, max_eq_left (sub_nonneg.mpr hle), mul_one]
          ring
        · have hzero := le_antisymm (le_of_not_gt h) (hb v hv).1
          simp [high, g, hzero, max_eq_right (neg_nonpos.mpr hpos.le)]
      rw [gap_add_scale q f (high f 0) g (f x) he]
      calc
        _ ≤ |f x * gap (high f 0) q| + |gap g q| := abs_add_le _ _
        _ ≤ f x * 1 + (M - f x) := by
          rw [abs_mul, abs_of_pos hpos]
          exact add_le_add (mul_le_mul_of_nonneg_left (hc 0 le_rfl) hpos.le) hsmall
        _ = M := by ring
    · have hz : gap f q = 0 := by
        rw [gap_eq_colour]
        refine sum_eq_zero ?_
        intro v hv
        have hno : ¬ 0 < f v := fun h => hs ⟨v, mem_filter.mpr ⟨hv, h⟩⟩
        rw [le_antisymm (le_of_not_gt hno) (hb v hv).1, mul_zero]
      rwa [hz, abs_zero]

private theorem gap_positive (hg : ClawFree G) (hp : Linked G P) (hq : q ∈ covers G P)
    {f : V → ℝ} (hf : Levels G f) {M : ℝ} (hM : 0 ≤ M) (hb : ∀ v, f v ≤ M) :
    |gap (fun v => max (f v) 0) q| ≤ M := by
  refine gap_nonneg_aux q _ _ M hM
    (fun v _ => ⟨le_max_right _ _, max_le (hb v) hM⟩) ?_ le_rfl
  intro r hr
  have he : high (fun v => max (f v) 0) r = high f r := by
    funext v
    simp only [high, lt_max_iff, not_lt.mpr hr, or_false]
  rw [he]
  exact gap_cut_le_one hg hp hq (hf.cuts r) (high_binary f r)

/-- Quantitative form needed for phase stability. -/
theorem gap_levels (hg : ClawFree G) (hp : Linked G P) (hq : q ∈ covers G P)
    {f : V → ℝ} (hf : Levels G f) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hlo : ∀ x, -a ≤ f x) (hhi : ∀ x, f x ≤ b) :
    |gap f q| ≤ a + b := by
  let u := fun v => max (f v) 0
  let w := fun v => max (-f v) 0
  have hu : |gap u q| ≤ b := gap_positive hg hp hq hf hb hhi
  have hw : |gap w q| ≤ a := gap_positive hg hp hq hf.neg ha
    (fun x => by linarith only [hlo x])
  have he (v : V) (_ : v ∈ carrier q) : f v = -1 * w v + u v := by
    unfold w u
    rcases le_total (f v) 0 with h | h
    · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h)]
      ring
    · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h)]
      ring
  rw [gap_add_scale q f w u (-1) he, neg_one_mul]
  exact (abs_add_le _ _).trans (add_le_add (by rwa [abs_neg]) hu)


end InducedPaths
