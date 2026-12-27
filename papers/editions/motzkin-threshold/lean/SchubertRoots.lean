module

public import Mathlib.Algebra.Polynomial.Splits
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Topology.Order.IntermediateValue
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
The root argument in Section 9. The positive mesh has m nodes followed by 1.
Left endpoints are allowed as roots, which also treats the zero mixture.
The polynomial is only assumed to have degree at most the rank.
-/

open Finset Polynomial
noncomputable section
namespace Schubert

theorem positive_hits (F : ℝ → ℝ) (hc : Continuous F) (x : ℕ → ℝ)
    (m : ℕ) (hx : ∀ i < m, 0 < x i ∧ x i < x (i + 1))
    (hs : ∀ i < m, F (x i) = 0 ∨ F (x i) * F (x (i + 1)) < 0) :
    ∃ s : Finset ℝ, s.card = m ∧ ∀ y ∈ s, 0 < y ∧ y < x m ∧ F y = 0 := by
  induction m with
  | zero => exact ⟨∅, by simp⟩
  | succ m ih =>
    obtain ⟨s, size, valid⟩ := ih (fun i hi => hx i (by omega)) (fun i hi => hs i (by omega))
    obtain ⟨pos, lt⟩ := hx m (by omega)
    have hit : ∃ y, x m ≤ y ∧ y < x (m + 1) ∧ F y = 0 := by
      rcases hs m (by omega) with h | h
      · exact ⟨x m, le_rfl, lt, h⟩
      have interval : ∃ y ∈ Set.Ioo (x m) (x (m + 1)), F y = 0 := by
        rcases mul_neg_iff.mp h with h | h
        · exact intermediate_value_Ioo' lt.le hc.continuousOn ⟨h.2, h.1⟩
        · exact intermediate_value_Ioo lt.le hc.continuousOn ⟨h.1, h.2⟩
      obtain ⟨y, hy, hz⟩ := interval
      exact ⟨y, hy.1.le, hy.2, hz⟩
    obtain ⟨y, lower, upper, vanish⟩ := hit
    have fresh : y ∉ s := fun h => (not_lt.mpr lower) (valid y h).2.1
    refine ⟨insert y s, by rw [card_insert_of_notMem fresh, size], ?_⟩
    intro z hz
    rcases mem_insert.mp hz with rfl | hz
    · exact ⟨pos.trans_le lower, upper, vanish⟩
    · obtain ⟨hp, hu, hv⟩ := valid z hz
      exact ⟨hp, hu.trans lt, hv⟩

theorem reflect_hits (F : ℝ → ℝ) (n : ℕ)
    (parity : ∀ x, F (-x) = (-1 : ℝ) ^ n * F x)
    (s : Finset ℝ) (size : s.card = n / 2)
    (valid : ∀ y ∈ s, 0 < y ∧ y < 1 ∧ F y = 0) :
    ∃ w : Finset ℝ, w.card = n ∧ ∀ y ∈ w, -1 < y ∧ y < 1 ∧ F y = 0 := by
  let neg : ℝ ↪ ℝ := ⟨fun y => -y, fun _ _ h => neg_injective h⟩
  let u := s ∪ s.map neg
  have disj : Disjoint s (s.map neg) := by
    rw [Finset.disjoint_left]
    intro y hy hm
    obtain ⟨x, hx, rfl⟩ := mem_map.mp hm
    have h : 0 < -x := (valid _ hy).1
    linarith only [h, (valid x hx).1]
  have count : u.card = n / 2 + n / 2 := by
    unfold u
    rw [card_union_of_disjoint disj, card_map, size]
  have good (y : ℝ) (hy : y ∈ u) : -1 < y ∧ y < 1 ∧ F y = 0 ∧ y ≠ 0 := by
    rcases mem_union.mp hy with hy | hy
    · obtain ⟨h, h', h0⟩ := valid y hy
      exact ⟨by linarith only [h], h', h0, h.ne'⟩
    · obtain ⟨x, hx, rfl⟩ := mem_map.mp hy
      obtain ⟨h, h', h0⟩ := valid x hx
      change -1 < -x ∧ -x < 1 ∧ F (-x) = 0 ∧ -x ≠ 0
      rw [parity, h0, mul_zero]
      exact ⟨neg_lt_neg h', by linarith only [h], rfl, neg_ne_zero.mpr h.ne'⟩
  by_cases even : n = n / 2 + n / 2
  · refine ⟨u, count.trans even.symm, ?_⟩
    intro y hy
    obtain ⟨h, h', h0, _⟩ := good y hy
    exact ⟨h, h', h0⟩
  · have odd : Odd n := ⟨n / 2, by omega⟩
    have h0 := parity 0
    rw [neg_zero, odd.neg_one_pow] at h0
    have fresh : (0 : ℝ) ∉ u := fun h => (good 0 h).2.2.2 rfl
    refine ⟨insert 0 u, by rw [card_insert_of_notMem fresh, count]; omega, ?_⟩
    intro y hy
    rcases mem_insert.mp hy with rfl | hy
    · exact ⟨by norm_num, zero_lt_one, by linarith only [h0]⟩
    · obtain ⟨h, h', hzero, _⟩ := good y hy
      exact ⟨h, h', hzero⟩

def mobius (y : ℝ) : ℝ := (y - 1) / (y + 1)

theorem mobius_inj {x y : ℝ} (hx : -1 < x) (hy : -1 < y)
    (h : mobius x = mobius y) : x = y := by
  have a : 0 < x + 1 := by linarith only [hx]
  have b : 0 < y + 1 := by linarith only [hy]
  have he := (div_eq_div_iff a.ne' b.ne').mp h
  linarith only [he]

def SimpleNegative (Z : ℝ[X]) (n : ℕ) : Prop :=
  Z.natDegree = n ∧ Z.Splits ∧ Z.roots.Nodup ∧ ∀ t ∈ Z.roots, t < 0

theorem root_count (Z : ℝ[X]) (n : ℕ) (degree : Z.natDegree ≤ n)
    (F : ℝ → ℝ) (hc : Continuous F) (h1 : F 1 = 1)
    (transform : ∀ y, -1 < y → y ≤ 1 → Z.eval (mobius y) = (2 / (y + 1)) ^ n * F y)
    (parity : ∀ y, F (-y) = (-1 : ℝ) ^ n * F y)
    (x : ℕ → ℝ) (last : x (n / 2) = 1)
    (hx : ∀ i < n / 2, 0 < x i ∧ x i < x (i + 1))
    (hs : ∀ i < n / 2, F (x i) = 0 ∨ F (x i) * F (x (i + 1)) < 0) :
    SimpleNegative Z n := by
  have nz : Z ≠ 0 := by
    intro h
    have bad := transform 1 (by norm_num) le_rfl
    norm_num [h, h1] at bad
  obtain ⟨s, size, valid⟩ := positive_hits F hc x (n / 2) hx hs
  rw [last] at valid
  obtain ⟨w, count, good⟩ := reflect_hits F n parity s size valid
  have inj : Set.InjOn mobius (↑w : Set ℝ) :=
    fun _ ha _ hb h => mobius_inj (good _ ha).1 (good _ hb).1 h
  let rootsFound := w.image mobius
  have num : rootsFound.val.card = n := (card_image_of_injOn inj).trans count
  have subset : rootsFound.val ≤ Z.roots := by
    apply Finset.val_le_iff_val_subset.mpr
    intro t ht
    obtain ⟨y, hy, rfl⟩ := mem_image.mp (show t ∈ w.image mobius from ht)
    obtain ⟨hl, hu, hv⟩ := good y hy
    apply (Polynomial.mem_roots nz).mpr
    show Z.eval (mobius y) = 0
    rw [transform y hl hu.le, hv, mul_zero]
  have allRoots : rootsFound.val = Z.roots := by
    apply Multiset.eq_of_le_of_card_le subset
    rw [num]
    exact Z.card_roots'.trans degree
  have eq : Z.natDegree = n := by
    apply le_antisymm degree
    rw [← num, allRoots]
    exact Z.card_roots'
  refine ⟨eq, Polynomial.splits_iff_card_roots.mpr (by rw [← allRoots, num, eq]),
    allRoots ▸ rootsFound.nodup, ?_⟩
  intro t ht
  rw [← allRoots] at ht
  obtain ⟨y, hy, rfl⟩ := mem_image.mp (show t ∈ w.image mobius from ht)
  obtain ⟨hl, hu, _⟩ := good y hy
  exact div_neg_of_neg_of_pos (sub_neg.mpr hu) (by linarith only [hl])

end Schubert
