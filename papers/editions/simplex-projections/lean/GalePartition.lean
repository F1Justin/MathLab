module

public import GaleTriangle

@[expose] public section

/-!
# The balanced partitions of the labels

Using finite sets rather than an assignment to numbered colours makes the
coordinate-sum characterization of the equality spaces explicit.
-/

namespace Gale
open Complex Finset

noncomputable section

variable {N d : ℕ} {S T U : Finset (Fin N)} {u : Fin N → ℂ} {x y z : ℂ}

/-- Three nonempty disjoint blocks covering all labels, of sizes differing
by at most one. -/
structure BalancedPartition (S T U : Finset (Fin N)) : Prop where
  cover : S ∪ T ∪ U = univ
  st : Disjoint S T
  su : Disjoint S U
  tu : Disjoint T U
  posS : 0 < S.card
  posT : 0 < T.card
  posU : 0 < U.card
  balance : Balanced [S.card,T.card,U.card]

/-- The three coordinate sums defining the plane. -/
def BlockSums (S T U : Finset (Fin N)) (v : Fin N → ℝ) : Prop :=
  (∑ i ∈ S, v i) = 0 ∧ (∑ i ∈ T, v i) = 0 ∧ (∑ i ∈ U, v i) = 0

def OnBlock (u : Fin N → ℂ) (S : Finset (Fin N)) (x : ℂ) : Prop := ∀ i ∈ S, u i = x

theorem BalancedPartition.sum (h : BalancedPartition S T U) (f : Fin N → ℝ) :
    ∑ i, f i = (∑ i ∈ S, f i) + (∑ i ∈ T, f i) + (∑ i ∈ U, f i) := by
  rw [← h.cover, sum_union (disjoint_union_left.mpr ⟨h.su,h.tu⟩), sum_union h.st]

theorem BalancedPartition.tally (h : BalancedPartition S T U)
    (hs : OnBlock u S x) (ht : OnBlock u T y) (hu : OnBlock u U z) :
    Tally u S.card T.card U.card x y z := by
  intro f
  rw [h.sum, sum_congr (s₂ := S) (g := fun _ => f x) rfl (fun i hi => by rw [hs i hi]),
    sum_congr (s₂ := T) (g := fun _ => f y) rfl (fun i hi => by rw [ht i hi]),
    sum_congr (s₂ := U) (g := fun _ => f z) rfl (fun i hi => by rw [hu i hi])]
  simp only [sum_const, nsmul_eq_mul]

theorem OnBlock.sum_mul (h : OnBlock u S x) (v : Fin N → ℝ) (f : ℂ → ℝ) :
    ∑ i ∈ S, v i * f (u i) = (∑ i ∈ S, v i) * f x := by
  rw [Finset.sum_mul]
  exact sum_congr rfl fun i hi => by rw [h i hi]

theorem OnBlock.cut (h : OnBlock u S x) (hc : AvoidsCut u) (hs : 0 < S.card)
    (hx : x ≠ 0) : x.im ≠ 0 := by
  obtain ⟨i,hi⟩ := card_pos.mp hs
  have h₀ := hc i
  rw [h i hi] at h₀
  exact fun e => hx (Complex.ext (h₀ e) e)

theorem Triangle.nonzero_atoms {A B C : ℝ} (h : Triangle A B C x y z) :
    x ≠ 0 ∧ y ≠ 0 ∧ z ≠ 0 := by
  refine ⟨fun e => h.nonzero (by simp [e,bracket]),fun e => h.nonzero (by simp [e,bracket]),?_⟩
  intro e
  have he := h.yz
  apply (mul_ne_zero h.posA.ne' h.nonzero)
  rw [← he,e]
  simp [bracket]

theorem FiberFrame.blocks_of_copies {p : Fin N → Fin d → ℝ} {a b : Fin N → ℝ}
    (hf : FiberFrame p a b) (hp : ThreeCopies (List.ofFn (columns a b))) :
    ∃ S T U, BalancedPartition S T U ∧
      ∃ x y z, OnBlock (columns a b) S x ∧ OnBlock (columns a b) T y ∧
        OnBlock (columns a b) U z := by
  classical
  obtain ⟨A,B,C,x,y,z,ha,hb,hc,hl,hperm⟩ := hp
  let u := columns a b
  let block := fun w : ℂ => univ.filter (fun i => u i = w)
  have ht : Tally u A B C x y z := tally_of_perm hperm
  obtain ⟨hxy,hyz,hzx⟩ := (hf.triangle ht ha hb hc).distinct
  have hd (w v : ℂ) (hne : w ≠ v) : Disjoint (block w) (block v) := by
    rw [disjoint_left]
    intro i hi hj
    exact hne (((mem_filter.mp hi).2).symm.trans (mem_filter.mp hj).2)
  have hfilt (w : ℂ) : OnBlock u (block w) w := fun _ hi => (mem_filter.mp hi).2
  have count (w : ℂ) : ((block w).card : ℝ) =
      (A:ℝ) * (if x=w then 1 else 0) + (B:ℝ) * (if y=w then 1 else 0) +
        (C:ℝ) * (if z=w then 1 else 0) := by
    rw [← ht (fun w' => if w' = w then 1 else 0)]
    simp [block]
  have hA : (block x).card = A := by
    have he := count x
    simp [hxy.symm,hzx] at he
    exact he
  have hB : (block y).card = B := by
    have he := count y
    simp [hxy,hyz.symm] at he
    exact he
  have hC : (block z).card = C := by
    have he := count z
    simp [hzx.symm,hyz] at he
    exact he
  refine ⟨block x,block y,block z,⟨?_,hd x y hxy, hd x z hzx.symm, hd y z hyz,
      by rwa [hA],by rwa [hB],by rwa [hC],by rwa [hA,hB,hC]⟩,x,y,z,hfilt _,hfilt _,hfilt _⟩
  apply eq_univ_of_card
  rw [card_union_of_disjoint (disjoint_union_left.mpr ⟨hd x z hzx.symm,hd y z hyz⟩),
    card_union_of_disjoint (hd x y hxy),hA,hB,hC,Fintype.card_fin]
  exact ht.size.symm

end
end Gale
