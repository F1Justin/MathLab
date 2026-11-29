import Mathlib.Algebra.Polynomial.Splits
import Mathlib.Topology.Algebra.Polynomial
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! The near-arc loss, its conversion from saddle units, and the
degree-saturation argument. Interval inequalities enter as hypotheses. -/

open Polynomial Set

namespace PartitionRoots

theorem near_arc_loss {p d K b s c e F u : ℝ}
    (hp : 0 ≤ p) (hd : 0 ≤ d) (hb : 0 ≤ b ∧ b ≤ 2) (hc : -1 ≤ c)
    (hs : s = d * K - p * c) (hcos : 1 + c ≤ b * s)
    (hexp : e ≤ 1 - 32 / 5 * p) (hpoly : b * K + u / 10 ≤ F) :
    22 / 5 * p + d * u / 10 ≤ d * F - (c + e) := by
  have poly := mul_le_mul_of_nonneg_left hpoly hd
  have margin : 0 ≤ p * (b * (c + 1) + (2 - b)) :=
    mul_nonneg hp (add_nonneg (mul_nonneg hb.1 (by linarith)) (by linarith [hb.2]))
  rw [hs] at hcos
  nlinarith only [poly, hcos, hexp, margin]

theorem scale_closing_loss {p β t F : ℝ} (hp : 0 < p) (hβ : 0 < β)
    (hscale : β ≤ t * p ^ 2) (hloss : 2 / 5 * p + t / 10 ≤ F) :
    1 / (10 * p ^ 2) + 2 * p / (5 * β) ≤ F / β := by
  have hp2 : 0 < 10 * p ^ 2 := mul_pos (by norm_num) (sq_pos_of_pos hp)
  have ht : β / (10 * p ^ 2) ≤ t / 10 := (div_le_iff₀ hp2).mpr (by nlinarith only [hscale])
  apply (le_div_iff₀ hβ).mpr
  calc
    _ = β / (10 * p ^ 2) + 2 / 5 * p := by field_simp
    _ ≤ F := by linarith only [ht, hloss]

theorem splits_of_sign_brackets {p : ℝ[X]} (hp : p ≠ 0)
    {d : ℕ} (degree : p.natDegree = d)
    (left right : Fin d → ℝ)
    (width : ∀ i, left i < right i)
    (separate : ∀ i j, i < j → right i ≤ left j)
    (negative : ∀ i, right i ≤ 0)
    (signs : ∀ i, p.eval (left i) * p.eval (right i) < 0) :
    p.Splits ∧ p.roots.Nodup ∧ ∀ x ∈ p.roots, x < 0 := by
  classical
  have bracket (i : Fin d) :
      ∃ x ∈ Ioo (left i) (right i), p.eval x = 0 := by
    rcases mul_neg_iff.mp (signs i) with h | h
    · exact intermediate_value_Ioo' (width i).le p.continuousOn ⟨h.2, h.1⟩
    · exact intermediate_value_Ioo (width i).le p.continuousOn ⟨h.1, h.2⟩
  choose root inside vanishes using bracket
  have increasing : StrictMono root := fun i j hij =>
    (inside i).2.trans_le ((separate i j hij).trans (inside j).1.le)
  let rootsFound := Finset.univ.map (⟨root, increasing.injective⟩ : Fin d ↪ ℝ)
  have count : rootsFound.val.card = d := by
    change rootsFound.card = d
    simp [rootsFound]
  have inRoots : rootsFound.val ≤ p.roots := by
    apply Finset.val_le_iff_val_subset.mpr
    intro x hx
    obtain ⟨i, _, rfl⟩ := Finset.mem_map.mp (show x ∈ rootsFound from hx)
    exact (Polynomial.mem_roots hp).mpr (vanishes i)
  have allRoots : rootsFound.val = p.roots :=
    Multiset.eq_of_le_of_card_le inRoots (by simpa only [count, ← degree] using p.card_roots')
  refine ⟨Polynomial.splits_iff_card_roots.mpr (by rw [← allRoots, count, degree]),
    allRoots ▸ rootsFound.nodup, ?_⟩
  intro x hx
  rw [← allRoots] at hx
  obtain ⟨i, _, rfl⟩ := Finset.mem_map.mp (show x ∈ rootsFound from hx)
  exact (inside i).2.trans_le (negative i)

#print axioms near_arc_loss
#print axioms scale_closing_loss
#print axioms splits_of_sign_brackets

end PartitionRoots
