module

public import PhaseIdentity
public import Mathlib.Data.Finset.Lattice.Fold
public import Mathlib.Algebra.BigOperators.GroupWithZero.Finset

@[expose] public section

/-!
# Independence polynomial and its homogenization

All stability predicates below are nonvanishing conditions on actual
finite sums. The degree used to homogenize is the maximum cardinality
of an independent subset, including zero for an empty ground set.
-/

noncomputable section
open Finset
open scoped ComplexConjugate
namespace InducedPaths

variable {V ι R : Type*}

def rank (G : SimpleGraph V) (W : Finset V) : ℕ := (choices G W).sup card

theorem card_le_rank {G : SimpleGraph V} {A W : Finset V} (ha : A ∈ choices G W) :
    A.card ≤ rank G W := Finset.le_sup (f := card) ha

def homSum [CommSemiring R] (G : SimpleGraph V) (W : Finset V) (z : R) (w : V → R) : R :=
  ∑ A ∈ choices G W, z ^ (rank G W - A.card) * weight w A

theorem homSum_one [CommSemiring R] (G : SimpleGraph V) (W : Finset V) (w : V → R) :
    homSum G W 1 w = indSum G W w := by
  simp [homSum, indSum]

theorem homSum_div (G : SimpleGraph V) (W : Finset V) {z : ℂ} (hz : z ≠ 0) (w : V → ℂ) :
    homSum G W z w = z ^ rank G W * indSum G W (fun v => w v / z) := by
  unfold homSum indSum
  rw [mul_sum]
  refine sum_congr rfl ?_
  intro A hA
  unfold weight
  rw [prod_div_distrib, prod_const, mul_div_assoc', eq_div_iff (pow_ne_zero _ hz)]
  rw [mul_right_comm, ← pow_add, Nat.sub_add_cancel (card_le_rank hA)]

theorem indSum_map {S : Type*} [CommSemiring R] [CommSemiring S]
    (φ : R →+* S) (G : SimpleGraph V) (W : Finset V) (w : V → R) :
    φ (indSum G W w) = indSum G W (fun x => φ (w x)) := by
  simp only [indSum, weight, map_sum, map_prod]

theorem homSum_map {S : Type*} [CommSemiring R] [CommSemiring S]
    (φ : R →+* S) (G : SimpleGraph V) (W : Finset V) (z : R) (w : V → R) :
    φ (homSum G W z w) = homSum G W (φ z) (fun x => φ (w x)) := by
  simp only [homSum, weight, map_sum, map_prod, map_mul, map_pow]

theorem indSum_congr [CommSemiring R] (G : SimpleGraph V) (W : Finset V)
    {w u : V → R} (h : ∀ x ∈ W, w x = u x) :
    indSum G W w = indSum G W u := by
  exact sum_congr rfl (fun _ ha => prod_congr rfl (fun x hx => h x ((mem_choices.mp ha).1 hx)))

theorem indSum_on [CommSemiring R] (G : SimpleGraph V) {P W : Finset V} (hp : P ⊆ W)
    (w : V → R) (hz : ∀ x ∈ W, x ∉ P → w x = 0) : indSum G W w = indSum G P w := by
  symm
  apply sum_subset
  · intro A ha
    obtain ⟨h, hf⟩ := mem_choices.mp ha
    exact mem_choices.mpr ⟨Subset.trans h hp, hf⟩
  · intro A ha hnot
    obtain ⟨h, hf⟩ := mem_choices.mp ha
    have hn : ¬ A ⊆ P := fun h' => hnot (mem_choices.mpr ⟨h', hf⟩)
    obtain ⟨x, hx, hxp⟩ := not_subset.mp hn
    exact prod_eq_zero hx (hz _ (h hx) hxp)

def cValue [Fintype ι] (L : ι → ℝ) (X : ι → ℂ) : ℂ := ∑ i, (L i : ℂ) * X i

theorem cValue_re [Fintype ι] (L : ι → ℝ) (X : ι → ℂ) :
    (cValue L X).re = value L (fun i => (X i).re) := by
  simp [cValue, value, Complex.re_sum]

theorem cValue_im [Fintype ι] (L : ι → ℝ) (X : ι → ℂ) :
    (cValue L X).im = value L (fun i => (X i).im) := by
  simp [cValue, value, Complex.im_sum]

theorem value_pos [Fintype ι] {L Y : ι → ℝ} (hL : NonnegativeForm L)
    (hY : ∀ i, 0 < Y i) : 0 < value L Y := by
  have h : ∃ i, 0 < L i := by
    by_contra hn
    exact hL.2 (funext (fun i => le_antisymm (le_of_not_gt
      (fun hi => hn ⟨i, hi⟩)) (hL.1 i)))
  obtain ⟨i, hi⟩ := h
  exact sum_pos' (fun j _ => mul_nonneg (hL.1 j) (hY j).le)
    ⟨i, mem_univ _, mul_pos hi (hY i)⟩

theorem cValue_upper [Fintype ι] {L : ι → ℝ} (hL : NonnegativeForm L)
    {X : ι → ℂ} (hX : ∀ i, 0 < (X i).im) : 0 < (cValue L X).im := by
  rw [cValue_im]
  exact value_pos hL hX

def AllPositive (b : V → ℝ) : Prop := ∀ v, 0 < b v

variable [Fintype V]

/-- All signed vertex rescalings have no nonreal zero. -/
def SignedRoots (G : SimpleGraph V) (s : V → ℝ) : Prop :=
  ∀ b : V → ℝ, AllPositive b → ∀ t : ℂ, t.im ≠ 0 →
    indSum G univ (fun v => ((b v * s v : ℝ) : ℂ) * t) ≠ 0

variable [Fintype ι]

/-- The universal inhomogeneous stability assertion (2). -/
def StableI (G : SimpleGraph V) (L : V → ι → ℝ) : Prop :=
  ∀ b : V → ℝ, AllPositive b → ∀ X : ι → ℂ, (∀ i, 0 < (X i).im) →
    indSum G univ (fun v => (b v : ℂ) * cValue (L v) X) ≠ 0

/-- The universal homogeneous stability assertion (1). -/
def StableF (G : SimpleGraph V) (L : V → ι → ℝ) : Prop :=
  ∀ b : V → ℝ, AllPositive b → ∀ z : ℂ, 0 < z.im →
    ∀ X : ι → ℂ, (∀ i, 0 < (X i).im) →
    homSum G univ z (fun v => (b v : ℂ) * cValue (L v) X) ≠ 0

end InducedPaths
