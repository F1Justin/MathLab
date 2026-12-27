module

public import GaleTriangle

@[expose] public section

/-!
# Every balanced triangle attains the bound
-/

namespace Gale
open Complex Finset

noncomputable section

variable {N : ℕ} {u : Fin N → ℂ} {A B C : ℕ} {x y z : ℂ}

private def pick (s t : Bool) (d : ℝ) : ℝ :=
  if s = true ∧ t = false ∧ 0 < d then d else 0

private theorem pick_cut {r : ℝ} (hr : 0 < r) (x y : ℂ) (hy : y.im ≠ 0) :
    r * cutTerm x y = pick (letter x) (letter y) (r * bracket y x) := by
  have he : y.im ≤ 0 ↔ y.im < 0 := ⟨fun h => lt_of_le_of_ne h hy, fun h => h.le⟩
  simp only [pick, letter, decide_eq_true_eq, decide_eq_false_iff_not, not_lt, he,
    mul_pos_iff_of_pos_left hr, cutTerm, mul_ite, mul_zero]

private theorem three_picks (s t v : Bool) (d : ℝ) (hne : ¬ (s = t ∧ t = v)) :
    pick s t (-d) + pick t s d + (pick t v (-d) + pick v t d) +
      (pick v s (-d) + pick s v d) = |d| := by
  have he : (if 0 < d then d else 0) + (if 0 < -d then -d else 0) = |d| := by
    rcases lt_trichotomy d 0 with h | h | h
    · simp [h, not_lt.mpr h.le, abs_of_neg h]
    · simp [h]
    · simp [h, not_lt.mpr h.le, abs_of_pos h]
  rw [← he]
  cases s <;> cases t <;> cases v <;> simp [pick] at hne ⊢ <;> ring

private theorem cut_diag (x : ℂ) : cutTerm x x = 0 := by
  have e : bracket x x = 0 := by unfold bracket; ring
  simp [cutTerm,e]

private theorem all_terms (h : Tally u A B C x y z) :
    cutMass u =
      ((A:ℝ)*B * cutTerm x y + (A:ℝ)*B * cutTerm y x) +
      ((B:ℝ)*C * cutTerm y z + (B:ℝ)*C * cutTerm z y) +
      ((C:ℝ)*A * cutTerm z x + (C:ℝ)*A * cutTerm x z) := by
  rw [cutMass, h (fun w => ∑ j, cutTerm w (u j)), h (cutTerm x), h (cutTerm y), h (cutTerm z),
    cut_diag, cut_diag, cut_diag]
  ring

private theorem triangle_signs {a b c : ℝ} (h : Triangle a b c x y z)
    (hx : x.im ≠ 0) (hy : y.im ≠ 0) (hz : z.im ≠ 0) :
    ¬ (letter x = letter y ∧ letter y = letter z) := by
  intro hq
  have hs : letter x = letter z := hq.1.trans hq.2
  have ht := hq.1
  unfold letter at hs ht
  rcases hx.lt_or_gt with h₁ | h₁
  · have h₂ : y.im < 0 := lt_of_le_of_ne (by simpa [not_lt.mpr h₁.le] using ht) hy
    have h₃ : z.im < 0 := lt_of_le_of_ne (by simpa [not_lt.mpr h₁.le] using hs) hz
    exact (add_neg (add_neg (mul_neg_of_pos_of_neg h.posA h₁)
      (mul_neg_of_pos_of_neg h.posB h₂)) (mul_neg_of_pos_of_neg h.posC h₃)).ne h.im
  · have h₂ : 0 < y.im := by simpa [h₁] using ht
    have h₃ : 0 < z.im := by simpa [h₁] using hs
    exact (add_pos (add_pos (mul_pos h.posA h₁) (mul_pos h.posB h₂)) (mul_pos h.posC h₃)).ne'
      h.im

theorem triangle_mass (ht : Tally u A B C x y z) (h : Triangle A B C x y z)
    (hx : x.im ≠ 0) (hy : y.im ≠ 0) (hz : z.im ≠ 0) :
    cutMass u = |(A:ℝ)*B * bracket x y| := by
  have h₁ : (B:ℝ)*C * bracket y z = (A:ℝ)*B * bracket x y := by
    linear_combination (B:ℝ) * h.yz
  have h₂ : (C:ℝ)*A * bracket z x = (A:ℝ)*B * bracket x y := by
    linear_combination (A:ℝ) * h.zx
  have hab := mul_pos h.posA h.posB
  have hbc := mul_pos h.posB h.posC
  have hca := mul_pos h.posC h.posA
  rw [all_terms ht, pick_cut hab x y hy, pick_cut hab y x hx, pick_cut hbc y z hz,
    pick_cut hbc z y hy, pick_cut hca z x hx, pick_cut hca x z hz, bracket_flip x y,
    bracket_flip y z, bracket_flip z x, mul_neg, mul_neg, mul_neg, h₁, h₂]
  exact three_picks _ _ _ _ (triangle_signs h hx hy hz)

theorem triangle_attains (ht : Tally u A B C x y z) (h : Triangle A B C x y z)
    (hb : Balanced [A,B,C]) (hx : x.im ≠ 0) (hy : y.im ≠ 0) (hz : z.im ≠ 0) :
    cutMass u = Real.sqrt ((best N:ℝ)/N) := by
  have ha : 0 < A := by exact_mod_cast h.posA
  have hb' : 0 < B := by exact_mod_cast h.posB
  have hc : 0 < C := by exact_mod_cast h.posC
  have he : A*B*C = best N := by rw [ht.size]; exact (triple_best A B C ha hb' hc).2.mpr hb
  have hN : 0 < (N:ℝ) := by rw [ht.size]; positivity
  have hd : ((A:ℝ)*B * bracket x y)^2 = (best N:ℝ)/N := by
    apply (eq_div_iff hN.ne').mpr
    rw [mul_comm, ← he, ht.size]
    push_cast
    exact h.det
  rw [triangle_mass ht h hx hy hz, ← hd, Real.sqrt_sq_eq_abs]

end
end Gale
