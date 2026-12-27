module

public import GaleWord
public import GaleStationary

@[expose] public section

/-!
# The sharp bound for every fixed word, including non-geometric words
-/

namespace Gale
open Complex Finset

noncomputable section
variable {N : ℕ} {s : Fin N → Bool} {u : Fin N → ℂ} {t : ℝ}

private theorem build_scan (l : List ℂ) (x y : ℕ → ℂ)
    (h : ∀ i : ℕ, ∀ hi : i < l.length,
      (l[i] = turn t (y i) ∧ x (i+1) = x i - l[i] ∧ y (i+1) = y i) ∨
      (l[i] = turn t (x i) ∧ x (i+1) = x i ∧ y (i+1) = y i - l[i])) :
    Scan t l (x 0) (y 0) (x l.length) (y l.length) := by
  induction l generalizing x y with
  | nil => exact .nil _ _
  | cons v l ih =>
    have ht := ih (fun i => x (i+1)) (fun i => y (i+1)) (by
      intro i hi
      have hh := h (i+1) (by simp [hi])
      rw [List.getElem_cons_succ] at hh
      exact hh)
    have h₀ := h 0 (by simp)
    rw [List.getElem_cons_zero] at h₀
    rw [List.length_cons]
    rcases h₀ with ⟨e,hx,hy⟩ | ⟨e,hx,hy⟩
    · rw [hx,hy,e] at ht
      rw [e]
      exact .left ht
    · rw [hx,hy,e] at ht
      rw [e]
      exact .right ht

theorem plus_step (s : Fin N → Bool) (u : Fin N → ℂ) (i : Fin N) :
    plusBefore s u (i.val+1) = plusBefore s u i.val + if s i = true then u i else 0 := by
  have h (j : Fin N) :
      (if s j = true ∧ j.val < i.val+1 then u j else 0) =
      (if s j = true ∧ j.val < i.val then u j else 0) +
      (if j = i then (if s i = true then u i else 0) else 0) := by
    by_cases hj : j = i
    · subst j
      simp
    have hne : j.val ≠ i.val := fun e => hj (Fin.ext e)
    simp [hj, show j.val < i.val+1 ↔ j.val < i.val by omega]
  simp only [plusBefore, h, Finset.sum_add_distrib, Finset.sum_ite_eq', mem_univ, ite_true]

theorem minus_step (s : Fin N → Bool) (u : Fin N → ℂ) (i : Fin N) :
    minusFrom s u i.val = minusFrom s u (i.val+1) + if s i = false then u i else 0 := by
  have h (j : Fin N) :
      (if s j = false ∧ i.val ≤ j.val then u j else 0) =
      (if s j = false ∧ i.val+1 ≤ j.val then u j else 0) +
      (if j = i then (if s i = false then u i else 0) else 0) := by
    by_cases hj : j = i
    · subst j
      simp
    have hne : j.val ≠ i.val := fun e => hj (Fin.ext e)
    simp [hj, show i.val ≤ j.val ↔ i.val+1 ≤ j.val by omega]
  simp only [minusFrom, h, Finset.sum_add_distrib, Finset.sum_ite_eq', mem_univ, ite_true]

theorem MaximalWord.scan (h : MaximalWord s u) (hR : 0 < form s u) (hN : 0 < N) :
    ∃ p q, Scan (form s u)⁻¹ (List.ofFn u) p q q p := by
  obtain ⟨c,hc⟩ := h.stationary hR hN
  let x := fun k => c - plusBefore s u k
  let y := fun k => c + minusFrom s u k
  have hx : x 0 = c := by simp [x, plusBefore]
  have hy : y N = c := by
    have hlt (i : Fin N) : ¬N ≤ i.val := not_le.mpr i.isLt
    simp [y, minusFrom, hlt]
  have hs : plusBefore s u N + minusFrom s u 0 = 0 := by
    refine Eq.trans ?_ h.1.1
    rw [plusBefore, minusFrom, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    cases hj : s j <;> simp [j.isLt]
  have hxy : x N = y 0 := by
    change c - plusBefore s u N = c + minusFrom s u 0
    rw [eq_neg_of_add_eq_zero_left hs, sub_neg_eq_add]
  have hz : Scan (form s u)⁻¹ (List.ofFn u) (x 0) (y 0)
      (x (List.ofFn u).length) (y (List.ofFn u).length) := by
    apply build_scan
    intro k hk
    let i : Fin N := ⟨k,by simpa using hk⟩
    rw [List.getElem_ofFn]
    have he := hc i
    have hp := plus_step s u i
    have hm := minus_step s u i
    cases hi : s i with
    | true =>
      left
      simp only [velocity, hi, Bool.true_eq_false, ite_true, ite_false, add_zero] at he hp hm
      change u i = turn _ (c + minusFrom s u i.val) ∧
        c - plusBefore s u (i.val+1) = c - plusBefore s u i.val - u i ∧
        c + minusFrom s u (i.val+1) = c + minusFrom s u i.val
      rw [hm, hp, ← sub_sub]
      exact ⟨he,rfl,rfl⟩
    | false =>
      right
      simp only [velocity, hi, Bool.false_eq_true, ite_true, ite_false, add_zero] at he hp hm
      change u i = turn _ (c - plusBefore s u i.val) ∧
        c - plusBefore s u (i.val+1) = c - plusBefore s u i.val ∧
        c + minusFrom s u (i.val+1) = c + minusFrom s u i.val - u i
      rw [hp,hm,← add_assoc,add_sub_cancel_right,sub_eq_add_neg]
      exact ⟨he,rfl,rfl⟩
  rw [List.length_ofFn,hx,hy,hxy] at hz
  exact ⟨c,y 0,hz⟩
theorem MaximalWord.bound (h : MaximalWord s u) (hN : 3 ≤ N) :
    form s u ≤ Real.sqrt ((best N:ℝ)/N) ∧
    (form s u = Real.sqrt ((best N:ℝ)/N) → ThreeCopies (List.ofFn u)) := by
  have hN' : 0 < (N:ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hb : 0 < (best N:ℝ) := by exact_mod_cast best_pos hN
  rcases le_or_gt (form s u) 0 with hR | hR
  · have he : form s u < Real.sqrt ((best N:ℝ)/N) :=
      lt_of_le_of_lt hR (Real.sqrt_pos.mpr (div_pos hb hN'))
    exact ⟨he.le,fun e => (he.ne e).elim⟩
  obtain ⟨p,q,hs⟩ := h.scan hR (by omega)
  have hn : ∃ w ∈ List.ofFn u, w ≠ 0 := by
    by_contra! hz
    have he : u = 0 := funext fun i => hz (u i) (by simp)
    have hu := h.1.2
    simp [he,energy] at hu
  obtain ⟨hle,heq⟩ := hs.bound (inv_pos.mpr hR) hn
  rw [List.length_ofFn, inv_pow, ← div_eq_mul_inv] at hle heq
  have hR' : 0 < form s u ^ 2 := pow_pos hR 2
  have hsq : form s u ^ 2 ≤ (best N:ℝ)/N :=
    (le_div_iff₀ hN').mpr (by rw [mul_comm]; exact (le_div_iff₀ hR').mp hle)
  refine ⟨(Real.le_sqrt hR.le (div_pos hb hN').le).mpr hsq,?_⟩
  intro e
  apply heq
  apply (div_eq_iff hR'.ne').mpr
  rw [e,Real.sq_sqrt (div_pos hb hN').le, mul_div_cancel₀ _ hN'.ne']

/-- The word estimate, with no assumptions on the order of its arguments. -/
theorem word_bound (s : Fin N → Bool) (h : Normal u) (hN : 3 ≤ N) :
    form s u ≤ Real.sqrt ((best N:ℝ)/N) ∧
    (form s u = Real.sqrt ((best N:ℝ)/N) → ThreeCopies (List.ofFn u)) := by
  obtain ⟨w,hw⟩ := h.exists_max s
  have hb := hw.2 u h |>.trans (hw.bound hN).1
  refine ⟨hb,fun he => ?_⟩
  have hm : MaximalWord s u := ⟨h,fun v hv => by
    rw [he]
    exact (hw.2 v hv).trans (hw.bound hN).1⟩
  exact (hm.bound hN).2 he

end
end Gale
