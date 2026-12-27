module

public import GaleOptimize
public import GaleFiberFrame
public import Mathlib.Data.Fin.Tuple.Sort
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# A straight cut in the Gale plane

Choose a horizontal direction avoiding every nonzero column. Sort slopes
in descending order, with either order allowed at ties. Zero columns count
as negative letters and contribute zero. No generic-position argument is
needed to pass from cutting pairs to the quadratic form.
-/

namespace Gale
open Complex Finset

noncomputable section

variable {ι : Type*} [Fintype ι] {N d : ℕ}

def columns (a b : ι → ℝ) : ι → ℂ := fun i => ⟨a i, b i⟩

def cutTerm (x y : ℂ) : ℝ :=
  if 0 < x.im ∧ y.im < 0 ∧ 0 < bracket y x then bracket y x else 0

def cutMass (u : ι → ℂ) : ℝ := ∑ i, ∑ j, cutTerm (u i) (u j)

def AvoidsCut (u : ι → ℂ) : Prop := ∀ i, (u i).im = 0 → (u i).re = 0

theorem mass_eq (a b : ι → ℝ) :
    cutMass (columns a b) =
      ∑ q ∈ cuttingPairs a b, (b q.1 * a q.2 - a q.1 * b q.2) := by
  rw [cuttingPairs, sum_filter, Fintype.sum_prod_type]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  simp only [cutTerm, bracket, columns, mul_comm (a j), mul_comm (b j)]

theorem FiberFrame.normal {a b : Fin N → ℝ} {p : Fin N → Fin d → ℝ}
    (h : FiberFrame p a b) : Normal (columns a b) := by
  constructor
  · apply Complex.ext <;> simp [columns, re_sum, im_sum, h.sum_a, h.sum_b]
  · simp only [energy, normSq_apply, columns, sum_add_distrib, h.aa, h.bb]
    norm_num

theorem Normal.perm {u : Fin N → ℂ} (h : Normal u) (e : Equiv.Perm (Fin N)) :
    Normal (u ∘ e) := by
  constructor
  · exact (Equiv.sum_comp e u).trans h.1
  · exact (Equiv.sum_comp e (fun i => normSq (u i))).trans h.2

def slope (z : ℂ) : ℝ := z.re / z.im

def letter (z : ℂ) : Bool := decide (0 < z.im)

private theorem slope_product {x y : ℂ} (hx : 0 < x.im) (hy : y.im < 0) :
    bracket y x = (slope x - slope y) * (x.im * -y.im) := by
  unfold slope bracket
  have hn := hy.ne
  field_simp
  ring

private theorem ordered_term {u : Fin N → ℂ} (hc : AvoidsCut u)
    (ho : Antitone (slope ∘ u)) (i j : Fin N) :
    cutTerm (u i) (u j) =
      if letter (u i) = true ∧ letter (u j) = false ∧ i.val < j.val
      then bracket (u j) (u i) else 0 := by
  simp only [cutTerm, letter, decide_eq_true_eq, decide_eq_false_iff_not, not_lt]
  by_cases hi : 0 < (u i).im
  · rcases lt_trichotomy (u j).im 0 with hj | hj | hj
    · have he := slope_product hi hj
      have hp : 0 < (u i).im * -(u j).im := mul_pos hi (neg_pos.mpr hj)
      rcases lt_or_ge i j with hij | hij
      · have hs : slope (u j) ≤ slope (u i) := ho hij.le
        have hd : 0 ≤ bracket (u j) (u i) := he.symm ▸ mul_nonneg (sub_nonneg.mpr hs) hp.le
        rcases hd.eq_or_lt with h | h
        · simp [← h]
        · simp [hi,hj,hj.le,h,show i.val < j.val from hij]
      · have hs : slope (u i) ≤ slope (u j) := ho hij
        have hd : bracket (u j) (u i) ≤ 0 :=
          he.symm ▸ mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hs) hp.le
        simp [not_lt.mpr hd,show ¬ i.val < j.val from not_lt.mpr hij]
    · simp [bracket, hj, hc j hj]
    · simp [not_lt.mpr hj.le,not_le.mpr hj]
  · simp [hi]

theorem cut_as_word (u : Fin N → ℂ) (hc : AvoidsCut u) :
    ∃ e : Equiv.Perm (Fin N), cutMass u = form (letter ∘ u ∘ e) (u ∘ e) := by
  let e := Tuple.sortDesc (slope ∘ u)
  have ho : Antitone (slope ∘ (u ∘ e)) := Tuple.antitone_sortDesc (slope ∘ u)
  have hc' : AvoidsCut (u ∘ e) := fun i => hc (e i)
  refine ⟨e,?_⟩
  calc
    cutMass u = ∑ i, ∑ j, cutTerm (u (e i)) (u (e j)) := by
      rw [cutMass, ← Equiv.sum_comp e (fun i => ∑ j, cutTerm (u i) (u j))]
      exact sum_congr rfl fun i _ => (Equiv.sum_comp e (fun j => cutTerm (u (e i)) (u j))).symm
    _ = _ := sum_congr rfl fun i _ => sum_congr rfl fun j _ => ordered_term hc' ho i j

theorem cut_bound {u : Fin N → ℂ} (hc : AvoidsCut u) (hu : Normal u) (hN : 3 ≤ N) :
    cutMass u ≤ Real.sqrt ((best N:ℝ)/N) ∧
    (cutMass u = Real.sqrt ((best N:ℝ)/N) → ThreeCopies (List.ofFn u)) := by
  obtain ⟨e,he⟩ := cut_as_word u hc
  rw [he]
  obtain ⟨hb,heq⟩ := word_bound (letter ∘ u ∘ e) (hu.perm e) hN
  refine ⟨hb,fun h => ?_⟩
  obtain ⟨a,b,c,x,y,z,ha,hb',hc',hl,hp⟩ := heq h
  exact ⟨a,b,c,x,y,z,ha,hb',hc',hl,(e.ofFn_comp_perm u).symm.trans hp⟩

end
end Gale
