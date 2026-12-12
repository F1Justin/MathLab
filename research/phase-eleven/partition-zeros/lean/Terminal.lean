module
public import Graeffe
public import Kurtz
public import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Ring

/-! Transfer a finite signed Graeffe certificate to the original polynomial.
The interval and degree argument adapts PartitionRoots.splits_of_sign_brackets
from research/phase-three/PartitionClassification.lean, lines 36–69.
The brackets run from right to left, in order of increasing probe radius. -/
@[expose] public section
namespace Kurtz
open Polynomial Set
noncomputable section

theorem eval_continuous (p : ℝ[X]) : Continuous (fun x => p.eval x) := by
  simp only [eval_eq_sum_range]
  exact continuous_finsetSum _ fun i _ => continuous_const.mul (continuous_pow _)

theorem splits_of_sign_brackets {p : ℝ[X]} (hp : p ≠ 0)
    {d : ℕ} (degree : p.natDegree = d)
    (left right : Fin d → ℝ)
    (width : ∀ i, left i < right i)
    (separate : ∀ i j, i < j → right j ≤ left i)
    (negative : ∀ i, right i ≤ 0)
    (signs : ∀ i, p.eval (left i) * p.eval (right i) < 0) :
    p.Splits ∧ p.roots.Nodup ∧ ∀ x ∈ p.roots, x < 0 := by
  classical
  have bracket (i : Fin d) :
      ∃ x ∈ Ioo (left i) (right i), p.eval x = 0 := by
    rcases mul_neg_iff.mp (signs i) with h | h
    · exact intermediate_value_Ioo' (width i).le (eval_continuous p).continuousOn ⟨h.2, h.1⟩
    · exact intermediate_value_Ioo (width i).le (eval_continuous p).continuousOn ⟨h.1, h.2⟩
  choose root inside vanishes using bracket
  have decreasing : StrictAnti root := fun i j hij =>
    (inside j).2.trans_le ((separate i j hij).trans (inside i).1.le)
  let rootsFound := Finset.univ.map (⟨root, decreasing.injective⟩ : Fin d ↪ ℝ)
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

theorem radius_mono {c : ℕ → ℝ} {d : ℕ} (h : Strict c d)
    (i j : ℕ) (hij : i ≤ j) (hj : j ≤ d) : radius c i ≤ radius c j := by
  induction j, hij using Nat.le_induction with
  | base => exact le_rfl
  | succ j _ ih => exact (ih (Nat.le_of_succ_le hj)).trans (radius_step h j hj).le

theorem opposite_signs (i : ℕ) {x y : ℝ}
    (hx : 0 < (-1 : ℝ)^(i+1) * x) (hy : 0 < (-1 : ℝ)^i * y) : x * y < 0 := by
  have he : ((-1 : ℝ)^(i+1) * x) * ((-1 : ℝ)^i * y) = -(x * y) := by
    rw [pow_succ]
    calc
      _ = -((-1 : ℝ)^i * ((-1 : ℝ)^i * (x * y))) := by ring
      _ = _ := by rw [sign_cancel]
  have ht := mul_pos hx hy
  rwa [he, neg_pos] at ht

theorem nonzero {p : ℝ[X]} (h : Strict p.coeff p.natDegree) : p ≠ 0 := by
  intro he
  have h0 := h.pos 0 (Nat.zero_le _)
  simp [he] at h0

/-- Strict Kurtz inequalities give exactly deg p distinct negative real roots. -/
theorem splits {p : ℝ[X]} (h : Strict p.coeff p.natDegree) :
    p.Splits ∧ p.roots.Nodup ∧ ∀ x ∈ p.roots, x < 0 := by
  refine splits_of_sign_brackets (nonzero h) rfl
    (fun i => -radius p.coeff (i.val+1)) (fun i => -radius p.coeff i.val) ?_ ?_ ?_ ?_
  · intro i
    exact neg_lt_neg (radius_step h i.val i.isLt)
  · intro i j hij
    exact neg_le_neg (radius_mono h (i.val+1) j.val hij j.isLt.le)
  · intro i
    exact neg_nonpos.mpr (radius_mono h 0 i.val (Nat.zero_le _) i.isLt.le)
  · intro i
    exact opposite_signs i.val (eval_sign p h (i.val+1) i.isLt) (eval_sign p h i.val i.isLt.le)

theorem good_of_splits {p : ℝ[X]} (hp : p ≠ 0) (hs : p.Splits)
    (hn : p.roots.Nodup) (hneg : ∀ r ∈ p.roots, r < 0) : Graeffe.Good p := by
  intro z hz
  obtain ⟨r, rfl⟩ := hs.mem_range_of_isRoot hp (i := Complex.ofRealHom) (x := z) hz
  rw [eval_map_apply, Complex.ofRealHom_eq_coe, Complex.ofReal_eq_zero] at hz
  have hr := hneg r ((Polynomial.mem_roots hp).mpr hz)
  have hm := Multiset.nodup_iff_count_le_one.mp hn r
  rw [Polynomial.count_roots] at hm
  refine ⟨Complex.ofReal_im r, ?_, ?_⟩
  · rw [Complex.ofRealHom_eq_coe, ne_eq, Complex.ofReal_eq_zero]
    exact hr.ne
  · intro hd
    rw [derivative_map, eval_map_apply, Complex.ofRealHom_eq_coe, Complex.ofReal_eq_zero] at hd
    exact (not_lt_of_ge hm) ((one_lt_rootMultiplicity_iff_isRoot hp).mpr ⟨hz, hd⟩)

theorem good {p : ℝ[X]} (h : Strict p.coeff p.natDegree) : Graeffe.Good p := by
  obtain ⟨hs, hn, hneg⟩ := splits h
  exact good_of_splits (nonzero h) hs hn hneg

/-- Only the final iterate needs a coefficient gap. -/
theorem certificate (p : ℕ → ℝ[X]) (n : ℕ)
    (steps : ∀ i < n, Graeffe.Step (p i) (p (i+1)))
    (last : Strict (p n).coeff (p n).natDegree)
    (hc : ∀ i, 0 ≤ (p 0).coeff i) (h0 : 0 < (p 0).coeff 0) :
    ∀ z : ℂ, ((p 0).map Complex.ofRealHom).eval z = 0 →
      z.im = 0 ∧ z.re < 0 ∧ ((p 0).map Complex.ofRealHom).derivative.eval z ≠ 0 :=
  Graeffe.negative_of_nonneg (Graeffe.of_chain p n steps (good last)) hc h0

theorem certificate_of_parts (p e o : ℕ → ℝ[X]) (n : ℕ)
    (parts : ∀ i < n, p i = (e i).comp (X ^ 2) + X * (o i).comp (X ^ 2))
    (next : ∀ i < n, p (i+1) = (e i).comp (-X) ^ 2 + X * (o i).comp (-X) ^ 2)
    (last : Strict (p n).coeff (p n).natDegree)
    (hc : ∀ i, 0 ≤ (p 0).coeff i) (h0 : 0 < (p 0).coeff 0) :
    ∀ z : ℂ, ((p 0).map Complex.ofRealHom).eval z = 0 →
      z.im = 0 ∧ z.re < 0 ∧ ((p 0).map Complex.ofRealHom).derivative.eval z ≠ 0 :=
  certificate p n (fun i hi => Graeffe.step_of_parts (e i) (o i) (parts i hi) (next i hi))
    last hc h0

#print axioms eval_continuous
#print axioms splits_of_sign_brackets
#print axioms radius_mono
#print axioms opposite_signs
#print axioms nonzero
#print axioms splits
#print axioms good_of_splits
#print axioms good
#print axioms certificate
#print axioms certificate_of_parts
end
end Kurtz
