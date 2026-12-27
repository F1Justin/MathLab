module

public import SchubertPathCounts
public import SchubertJoint

@[expose] public section

/-! The path weights themselves, including the simultaneous mark.
The complements at times one, two, and both are computed by initial steps. -/

open Finset
noncomputable section
namespace Schubert.Excursion

def height : ℕ → Word → ℤ
  | 0, _ => 0
  | _ + 1, [] => 0
  | j + 1, .level :: w => height j w
  | j + 1, .up :: w => height j w + 1
  | j + 1, .down :: w => height j w - 1

def arch (n b : ℕ) : Finset Word :=
  prefixStep .up (prefixStep .down (if b = 0 then ∅ else paths n 0 (b - 1)))

theorem return_one (n b : ℕ) :
    (paths (n + 1) 0 b).filter (fun w => ¬0 < height 1 w) =
      prefixStep .level (paths n 0 b) := by
  cases b <;> simp [paths, prefixStep, filter_union, filter_image, height]

theorem return_two (n b : ℕ) :
    (paths (n + 2) 0 b).filter (fun w => ¬0 < height 2 w) =
      prefixStep .level (prefixStep .level (paths n 0 b)) ∪ arch n b := by
  by_cases e : b = 0 <;>
    simp only [paths, arch, prefixStep, e, ite_true, ite_false, filter_union, filter_image] <;>
    simp [height]

theorem return_either (n b : ℕ) :
    (paths (n + 2) 0 b).filter (fun w => ¬(0 < height 1 w ∧ 0 < height 2 w)) =
      prefixStep .level (paths (n + 1) 0 b) ∪ arch n b := by
  cases b with
  | zero => simp [paths, prefixStep, filter_image, height, arch]
  | succ b =>
    by_cases e : b = 0 <;> simp [paths, e, prefixStep, filter_union, filter_image, height, arch]

theorem size_arch (n b : ℕ) (s : Finset Word) :
    ((prefixStep .level s ∪ arch n b).card : ℝ) =
      (s.card : ℝ) + (if b = 0 then 0 else catCount n (b - 1)) := by
  unfold arch
  rw [card_union_of_disjoint (separate (by decide : Step.level ≠ .up) _ _),
    card_prefix, card_prefix, card_prefix, Nat.cast_add]
  by_cases e : b = 0
  · simp [e]
  · rw [ite_eq_right e, ite_eq_right e, ← paths_count]
    rfl

def reward (p q h : ℝ) (w : Word) : ℝ :=
  1 + (if 0 < height 1 w then p else 0) + (if 0 < height 2 w then q else 0) +
    (if 0 < height 1 w ∧ 0 < height 2 w then h else 0)

def weighted (n : ℕ) (p q h : ℝ) (b : ℕ) : ℝ :=
  ∑ w ∈ paths n 0 b, reward p q h w

theorem bonus_sum (s : Finset Word) (g : Word → Prop) [DecidablePred g] (a : ℝ) :
    (∑ w ∈ s, if g w then a else 0) =
      a * ((s.card : ℝ) - ((s.filter fun w => ¬g w).card : ℝ)) := by
  have hc := card_filter_add_card_filter_not (s := s) g
  have he : (((s.filter g).card : ℝ) + ((s.filter fun w => ¬g w).card : ℝ)) =
      (s.card : ℝ) := by exact_mod_cast hc
  rw [← sum_filter, sum_const, nsmul_eq_mul, ← he]
  ring

theorem weighted_coeff {n : ℕ} (hn : 3 ≤ n) (p q h : ℝ) :
    weighted n p q h = Joint.coeff n p q h := by
  obtain ⟨m, rfl⟩ : ∃ m : ℕ, n = m + 2 := ⟨n - 2, by omega⟩
  funext b
  unfold weighted reward
  rw [sum_add_distrib, sum_add_distrib, sum_add_distrib,
    bonus_sum _ (fun w => 0 < height 1 w) p,
    bonus_sum _ (fun w => 0 < height 2 w) q,
    bonus_sum _ (fun w => 0 < height 1 w ∧ 0 < height 2 w) h,
    return_one, return_two, return_either, size_arch, size_arch, card_prefix, card_prefix,
    sum_const, nsmul_eq_mul, mul_one]
  have count (j : ℕ) : ((paths j 0 b).card : ℝ) = catCount j b := paths_count j b
  simp only [count, Joint.coeff, blend, show m + 2 - 1 = m + 1 by omega, Nat.add_sub_cancel]
  ring

end Schubert.Excursion
