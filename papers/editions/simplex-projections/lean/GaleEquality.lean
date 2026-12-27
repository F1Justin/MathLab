module

public import GalePartition
public import GaleAttainment

@[expose] public section

/-!
# Equality in the cutting-pair inequality

The plane perpendicular to the constant row and the two Gale rows is a
balanced coordinate-sum plane exactly at equality.
-/

namespace Gale
open Complex Finset

noncomputable section

variable {N d : ℕ} {p : Fin N → Fin d → ℝ} {a b : Fin N → ℝ}
variable {S T U : Finset (Fin N)} {x y z : ℂ}

/-- Orthogonality to the constant row and both Gale rows. -/
def GaleNull (a b v : Fin N → ℝ) : Prop :=
  ∑ i, v i = 0 ∧ ∑ i, v i * a i = 0 ∧ ∑ i, v i * b i = 0

def BalancedKernel (a b : Fin N → ℝ) : Prop :=
  ∃ S T U, BalancedPartition S T U ∧ ∀ v, GaleNull a b v ↔ BlockSums S T U v

theorem FiberFrame.null_iff (hf : FiberFrame p a b) (h : BalancedPartition S T U)
    (hs : OnBlock (columns a b) S x) (ht : OnBlock (columns a b) T y)
    (hu : OnBlock (columns a b) U z) (v : Fin N → ℝ) :
    GaleNull a b v ↔ BlockSums S T U v := by
  have hh := hf.triangle (h.tally hs ht hu) h.posS h.posT h.posU
  change (∑ i, v i = 0 ∧ ∑ i, v i * (columns a b i).re = 0 ∧
      ∑ i, v i * (columns a b i).im = 0) ↔ _
  rw [h.sum v, h.sum (fun i => v i * (columns a b i).re),
    h.sum (fun i => v i * (columns a b i).im),
    hs.sum_mul v Complex.re, ht.sum_mul v Complex.re, hu.sum_mul v Complex.re,
    hs.sum_mul v Complex.im, ht.sum_mul v Complex.im, hu.sum_mul v Complex.im]
  constructor
  · rintro ⟨h₁,h₂,h₃⟩
    exact hh.affine h₁ h₂ h₃
  · rintro ⟨h₁,h₂,h₃⟩
    simp [h₁,h₂,h₃]

private theorem same_columns (h : ∀ v, GaleNull a b v ↔ BlockSums S T U v)
    {i j : Fin N} (hs : i ∈ S ↔ j ∈ S) (ht : i ∈ T ↔ j ∈ T) (hu : i ∈ U ↔ j ∈ U) :
    columns a b i = columns a b j := by
  let v : Fin N → ℝ := fun k => (if k = i then 1 else 0) - (if k = j then 1 else 0)
  have hv : BlockSums S T U v := by
    simp [BlockSums, v, sum_sub_distrib, hs,ht,hu]
  have he (f : Fin N → ℝ) : ∑ k, v k * f k = f i - f j := by
    simp [v, sub_mul, sum_sub_distrib, ite_mul]
  obtain ⟨_,ha,hb⟩ := (h v).mpr hv
  rw [he] at ha hb
  exact Complex.ext (sub_eq_zero.mp ha) (sub_eq_zero.mp hb)

theorem BalancedPartition.columns (hp : BalancedPartition S T U)
    (h : ∀ v, GaleNull a b v ↔ BlockSums S T U v) :
    ∃ x y z, OnBlock (Gale.columns a b) S x ∧ OnBlock (Gale.columns a b) T y ∧
      OnBlock (Gale.columns a b) U z := by
  obtain ⟨i,hi⟩ := card_pos.mp hp.posS
  obtain ⟨j,hj⟩ := card_pos.mp hp.posT
  obtain ⟨k,hk⟩ := card_pos.mp hp.posU
  have agree {A B : Finset (Fin N)} (hd : Disjoint A B) {l m : Fin N}
      (hl : l ∈ A) (hm : m ∈ A) : l ∈ B ↔ m ∈ B := by
    simp [disjoint_left.mp hd hl,disjoint_left.mp hd hm]
  refine ⟨Gale.columns a b i,Gale.columns a b j,Gale.columns a b k,?_,?_,?_⟩
  · exact fun l hl => same_columns h (iff_of_true hl hi) (agree hp.st hl hi) (agree hp.su hl hi)
  · exact fun l hl => same_columns h (agree hp.st.symm hl hj) (iff_of_true hl hj) (agree hp.tu hl hj)
  · exact fun l hl => same_columns h (agree hp.su.symm hl hk) (agree hp.tu.symm hl hk)
      (iff_of_true hl hk)

/-- The exact extremum and the classification of every equality frame. -/
theorem FiberFrame.cut_characterization (hf : FiberFrame p a b)
    (hc : ∀ i, b i = 0 → a i = 0) :
    (∑ q ∈ cuttingPairs a b, (b q.1 * a q.2 - a q.1 * b q.2)) ≤ Real.sqrt ((best N:ℝ)/N) ∧
    ((∑ q ∈ cuttingPairs a b, (b q.1 * a q.2 - a q.1 * b q.2)) =
      Real.sqrt ((best N:ℝ)/N) ↔ BalancedKernel a b) := by
  have hN : 3 ≤ N := by
    have h := hf.card
    rw [Fintype.card_fin] at h
    omega
  have hcut : AvoidsCut (columns a b) := hc
  obtain ⟨hb,he⟩ := cut_bound hcut hf.normal hN
  rw [← mass_eq]
  refine ⟨hb,?_,?_⟩
  · intro h
    obtain ⟨S,T,U,hp,x,y,z,hs,ht,hu⟩ := hf.blocks_of_copies (he h)
    exact ⟨S,T,U,hp,hf.null_iff hp hs ht hu⟩
  · rintro ⟨S,T,U,hp,h⟩
    obtain ⟨x,y,z,hs,ht,hu⟩ := hp.columns h
    have htally := hp.tally hs ht hu
    have htri := hf.triangle htally hp.posS hp.posT hp.posU
    obtain ⟨hx,hy,hz⟩ := htri.nonzero_atoms
    exact triangle_attains htally htri hp.balance (hs.cut hcut hp.posS hx)
      (ht.cut hcut hp.posT hy) (hu.cut hcut hp.posU hz)

end
end Gale
