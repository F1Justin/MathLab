module

public import SchubertPathWeights
public import SchubertWitness

@[expose] public section

/-! Statements for sums over words, without any factorial-count or sign hypotheses. -/

noncomputable section
namespace Schubert.Excursion

theorem additive {n : ℕ} (hn : 3 ≤ n) (p q : ℝ) :
    weighted n p q 0 = blend n p q := by
  rw [weighted_coeff hn]
  funext b
  simp [Joint.coeff]

theorem two_bonuses {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) :
    (∀ n, 3 ≤ n → MovesRight n (weighted n p q 0)) ↔ q * penalty 12 (Joint.r 12) < p := by
  have hr : FirstTwelve (Joint.r 12) := first_of_nodes (Joint.nodes 12)
  rw [← sharp_motion hr p q hp hq]
  exact forall_congr' fun _ => forall_congr' fun hn => by rw [additive hn]

theorem three_bonuses {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h) :
    (∀ n, 3 ≤ n → MovesRight n (weighted n p q h)) ↔ Joint.Five p q h := by
  rw [← Joint.five_iff hp hq hh]
  exact forall_congr' fun _ => forall_congr' fun hn => by rw [weighted_coeff hn]

theorem test_ranks {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h) :
    (∀ n, 3 ≤ n → MovesRight n (weighted n p q h)) ↔
      ∀ n, Joint.Active n → MovesRight n (weighted n p q h) := by
  rw [three_bonuses hp hq hh, ← Joint.five_ranks hp hq hh]
  exact forall_congr' fun _ => forall_congr' fun ha =>
    by rw [weighted_coeff (Joint.active_info ha).1]

theorem path_negative {p q h : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hh : 0 ≤ h)
    (tests : Joint.Five p q h) (n : ℕ) (hn : 3 ≤ n) :
    SimpleNegative (zPoly n (weighted n p q h)) n := by
  rw [weighted_coeff hn]
  exact Joint.five_negative hp hq hh tests n hn

theorem each_necessary {n : ℕ} (ha : Joint.Active n) :
    ∃ p h : ℝ, 0 < p ∧ 0 ≤ h ∧
      motzkin n (weighted n p 1 h) (Joint.r n) = 0 ∧ ¬MovesRight n (weighted n p 1 h) ∧
      ∀ m, 3 ≤ m → m ≠ n → MovesRight m (weighted m p 1 h) := by
  obtain ⟨p, h, hp, hh, hit, bad, good⟩ := Joint.indispensable ha
  refine ⟨p, h, hp, hh, ?_⟩
  rw [weighted_coeff (Joint.active_info ha).1]
  refine ⟨hit, bad, fun m hm diff => ?_⟩
  rw [weighted_coeff hm]
  exact good m hm diff

end Schubert.Excursion
