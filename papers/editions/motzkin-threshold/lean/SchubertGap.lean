module

public import SchubertBasis

@[expose] public section

/-!
An upper bound for the number of distinct positive zeros without invoking
orthogonality. A descending mesh of half the rank exhausts the positive zeros.
-/

open Finset Polynomial
noncomputable section
namespace Schubert

theorem at_most_half (n : ℕ) (a : ℕ → ℝ) (h0 : a 0 = 1)
    (s : Finset ℝ) (valid : ∀ y ∈ s, 0 < y ∧ y < 1 ∧ motzkin n a y = 0) :
    s.card ≤ n / 2 := by
  have nz : zPoly n a ≠ 0 := by
    intro h
    have bad := motzkin_transform n a (y := 1) (by norm_num)
    norm_num [h, motzkin_one, h0] at bad
  let neg : ℝ ↪ ℝ := ⟨fun y => -y, fun _ _ h => neg_injective h⟩
  let u := s ∪ s.map neg
  have disj : Disjoint s (s.map neg) := by
    rw [Finset.disjoint_left]
    intro y hy hm
    obtain ⟨x, hx, rfl⟩ := mem_map.mp hm
    have h : 0 < -x := (valid _ hy).1
    linarith only [h, (valid x hx).1]
  have good (y : ℝ) (hy : y ∈ u) : -1 < y ∧ motzkin n a y = 0 := by
    rcases mem_union.mp hy with hy | hy
    · obtain ⟨h, _, hz⟩ := valid y hy
      exact ⟨by linarith only [h], hz⟩
    · obtain ⟨x, hx, rfl⟩ := mem_map.mp hy
      obtain ⟨_, h, hz⟩ := valid x hx
      change -1 < -x ∧ motzkin n a (-x) = 0
      rw [motzkin_parity, hz, mul_zero]
      exact ⟨neg_lt_neg h, rfl⟩
  have inj : Set.InjOn mobius (↑u : Set ℝ) :=
    fun _ ha _ hb h => mobius_inj (good _ ha).1 (good _ hb).1 h
  have subset : (u.image mobius).val ≤ (zPoly n a).roots := by
    apply Finset.val_le_iff_val_subset.mpr
    intro t ht
    obtain ⟨y, hy, rfl⟩ := mem_image.mp (show t ∈ u.image mobius from ht)
    obtain ⟨hl, hv⟩ := good y hy
    apply (Polynomial.mem_roots nz).mpr
    show (zPoly n a).eval (mobius y) = 0
    rw [motzkin_transform n a hl, hv, mul_zero]
  have count : (u.image mobius).card ≤ n :=
    (Multiset.card_le_card subset).trans ((zPoly n a).card_roots'.trans (degree_bound n a))
  rw [card_image_of_injOn inj] at count
  unfold u at count
  rw [card_union_of_disjoint disj, card_map] at count
  omega

/-- x 0 = 1, x 1 through x m are the positive roots, x (m+1) = 0. -/
structure Ladder (x : ℕ → ℝ) (m : ℕ) : Prop where
  top : x 0 = 1
  bottom : x (m + 1) = 0
  step : ∀ i ≤ m, x (i + 1) < x i

namespace Ladder

variable {x : ℕ → ℝ} {m : ℕ}

theorem strict (h : Ladder x m) {i j : ℕ} (hij : i < j) (hj : j ≤ m + 1) :
    x j < x i := by
  induction j, hij using Nat.le_induction with
  | base => exact h.step i (by omega)
  | succ j _ ih => exact (h.step j (by omega)).trans (ih (by omega))

theorem nonneg (h : Ladder x m) {i : ℕ} (hi : i ≤ m + 1) : 0 ≤ x i := by
  rcases hi.eq_or_lt with e | e
  · rw [e, h.bottom]
  · have hx := h.strict e le_rfl
    rw [h.bottom] at hx
    exact hx.le

theorem le_one (h : Ladder x m) {i : ℕ} (hi : i ≤ m + 1) : x i ≤ 1 := by
  rcases (Nat.zero_le i).eq_or_lt with e | e
  · rw [← e, h.top]
  · have hx := h.strict e hi
    rw [h.top] at hx
    exact hx.le

theorem inside (h : Ladder x m) {i : ℕ} (hi : i < m) : 0 < x (i + 1) ∧ x (i + 1) < 1 :=
  ⟨lt_of_le_of_lt (h.nonneg (i := i + 2) (by omega)) (h.step (i + 1) (by omega)),
    (h.step i hi.le).trans_le (h.le_one (by omega))⟩

theorem gap_ne {n : ℕ} {a : ℕ → ℝ} (h : Ladder x (n / 2)) (h0 : a 0 = 1)
    (hr : ∀ i < n / 2, motzkin n a (x (i + 1)) = 0) {i : ℕ} (hi : i ≤ n / 2)
    {y : ℝ} (hl : x (i + 1) < y) (hu : y < x i) : motzkin n a y ≠ 0 := by
  intro hy
  let s := (range (n / 2)).image (fun j => x (j + 1))
  have inj : Set.InjOn (fun j => x (j + 1)) (↑(range (n / 2)) : Set ℕ) := by
    intro j hj k hk he
    have hj' := mem_range.mp hj
    have hk' := mem_range.mp hk
    rcases lt_trichotomy j k with lt | eq | gt
    · exact False.elim ((h.strict (i := j + 1) (j := k + 1) (by omega) (by omega)).ne he.symm)
    · exact eq
    · exact False.elim ((h.strict (i := k + 1) (j := j + 1) (by omega) (by omega)).ne he)
  have fresh : y ∉ s := by
    intro hs
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hs
    have hj' := mem_range.mp hj
    rcases lt_trichotomy j i with lt | eq | gt
    · rcases (show j + 1 ≤ i by omega).eq_or_lt with he | he
      · rw [he] at hu
        exact (lt_irrefl _) hu
      · exact (h.strict he (by omega)).not_ge hu.le
    · subst j
      exact (lt_irrefl _) hl
    · exact (h.strict (i := i + 1) (j := j + 1) (by omega) (by omega)).not_ge hl.le
  have bound : (insert y s).card ≤ n / 2 := by
    apply at_most_half n a h0
    intro z hz
    rcases mem_insert.mp hz with rfl | hz
    · exact ⟨(h.nonneg (by omega)).trans_lt hl, hu.trans_le (h.le_one (by omega)), hy⟩
    · obtain ⟨j, hj, rfl⟩ := mem_image.mp hz
      have hj' := mem_range.mp hj
      exact ⟨(h.inside hj').1, (h.inside hj').2, hr j hj'⟩
  rw [card_insert_of_notMem fresh] at bound
  unfold s at bound
  rw [card_image_of_injOn inj, card_range] at bound
  omega

end Ladder

/-- Transfer a strict sign from one point of the closed interval to every point
of the open interval, provided the interior is zero-free. -/
theorem transfer_sign {f : ℝ → ℝ} {l r x y : ℝ} (hc : Continuous f)
    (hz : ∀ z, l < z → z < r → f z ≠ 0) (hl : l ≤ x) (hu : x ≤ r)
    (hp : 0 < f x) (hy : l < y) (hy' : y < r) : 0 < f y := by
  by_contra! h
  have hn := h.lt_of_ne (hz y hy hy')
  rcases le_total x y with hxy | hyx
  · obtain ⟨z, hzr, hv⟩ := intermediate_value_Ioo' hxy hc.continuousOn
      (show (0 : ℝ) ∈ Set.Ioo (f y) (f x) from ⟨hn, hp⟩)
    exact hz z (hl.trans_lt hzr.1) (hzr.2.trans hy') hv
  · obtain ⟨z, hzr, hv⟩ := intermediate_value_Ioo hyx hc.continuousOn
      (show (0 : ℝ) ∈ Set.Ioo (f y) (f x) from ⟨hn, hp⟩)
    exact hz z (hy.trans hzr.1) (hzr.2.trans_le hu) hv

end Schubert
