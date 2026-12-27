module

public import GaleFiberFrame
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
public import Mathlib.Tactic.FinCases

@[expose] public section

/-!
# Coordinates of the orthogonal projection and of its Gale plane
-/

namespace Gale

open Module Submodule
open scoped RealInnerProductSpace

noncomputable section

abbrev Ambient (N : ℕ) := EuclideanSpace ℝ (Fin N)

def ones (N : ℕ) : Ambient N := WithLp.toLp 2 fun _ => 1

/-- The ambient translation space of the standard regular simplex. -/
def centered (N : ℕ) : Submodule ℝ (Ambient N) := (ℝ ∙ ones N)ᗮ

variable {N d : ℕ} {H : Submodule ℝ (Ambient N)}

/-- The real coordinates of a row in an ambient subspace. -/
def row (x : H) : Fin N → ℝ := fun i => (x : Ambient N) i

/-- Column i of the d by N matrix of an orthonormal basis. -/
def points (e : OrthonormalBasis (Fin d) ℝ H) (i : Fin N) (k : Fin d) : ℝ := row (e k) i

theorem ambient_inner (x y : Ambient N) : ⟪x,y⟫ = ∑ i, y i * x i := by
  simp only [PiLp.inner_apply, Real.inner_apply, mul_comm]

theorem mem_centered (x : Ambient N) : x ∈ centered N ↔ ∑ i, x i = 0 := by
  rw [centered,mem_orthogonal_singleton_iff_inner_right,ambient_inner]
  simp [ones]

theorem centered_dim (h : 0 < N) : finrank ℝ (centered N) + 1 = N := by
  have hn : ones N ≠ 0 := by
    intro he
    have hh := congrArg (fun w : Ambient N => w ⟨0,h⟩) he
    simp [ones] at hh
  have he := (ℝ ∙ ones N).finrank_add_finrank_orthogonal
  rw [finrank_span_singleton hn,finrank_euclideanSpace_fin] at he
  exact (Nat.add_comm _ _).trans he

/-- The two-dimensional complement inside the zero-sum hyperplane. -/
def galePlane (H : Submodule ℝ (Ambient N)) : Submodule ℝ (Ambient N) := Hᗮ ⊓ centered N

theorem galePlane_dim (hN : N = d+3) (hH : H ≤ centered N) (hd : finrank ℝ H = d) :
    finrank ℝ (galePlane H) = 2 := by
  have hc := centered_dim (show 0 < N by omega)
  exact finrank_add_inf_finrank_orthogonal' hH (by omega)

theorem basis_orthogonal_iff (e : OrthonormalBasis (Fin d) ℝ H) (v : Ambient N) :
    v ∈ Hᗮ ↔ ∀ k, ∑ i, v i * row (e k) i = 0 := by
  rw [← orthogonalProjectionOnto_eq_zero_iff]
  constructor
  · intro h k
    have he : e.repr (H.orthogonalProjectionOnto v) k = 0 := by rw [h,map_zero]; rfl
    rw [e.repr_apply_apply, inner_orthogonalProjectionOnto_eq_of_mem_left,ambient_inner] at he
    exact he
  · intro h
    apply e.repr.injective
    ext k
    rw [e.repr_apply_apply, inner_orthogonalProjectionOnto_eq_of_mem_left,ambient_inner,map_zero]
    exact h k

theorem row_sum (h : H ≤ centered N) (x : H) : ∑ i, row x i = 0 :=
  (mem_centered _).mp (h x.property)

theorem row_dot (e : OrthonormalBasis (Fin d) ℝ H) (k l : Fin d) :
    ∑ i, row (e k) i * row (e l) i = if k = l then 1 else 0 := by
  change (∑ i, (e k : Ambient N) i * (e l : Ambient N) i) = _
  rw [← ambient_inner, real_inner_comm]
  exact e.inner_eq_ite k l

theorem two_row_expansion (e : OrthonormalBasis (Fin 2) ℝ H) (v : H) :
    ∃ s t : ℝ, ∀ i, row v i = row (e 0) i * s + row (e 1) i * t := by
  refine ⟨e.repr v 0,e.repr v 1,fun i => ?_⟩
  have he := e.sum_repr v
  rw [Fin.sum_univ_two] at he
  have h := congrArg (fun w : H => row w i) he
  change e.repr v 0 * row (e 0) i + e.repr v 1 * row (e 1) i = row v i at h
  simpa only [mul_comm (e.repr v 0),mul_comm (e.repr v 1)] using h.symm

theorem rows_frame (hN : N = d+3) (hH : H ≤ centered N)
    (e : OrthonormalBasis (Fin d) ℝ H) (g : OrthonormalBasis (Fin 2) ℝ (galePlane H)) :
    FiberFrame (points e) (row (g 0)) (row (g 1)) := by
  have hg : galePlane H ≤ centered N := inf_le_right
  have ho (j : Fin 2) := (basis_orthogonal_iff e (g j)).mp (g j).property.1
  exact ⟨by rw [Fintype.card_fin,hN],row_sum hg _,row_sum hg _,fun k => row_sum hH (e k),
    by simpa using row_dot g 0 0,by simpa using row_dot g 0 1,by simpa using row_dot g 1 1,
    ho 0,ho 1, row_dot e⟩

theorem rows_kernel (e : OrthonormalBasis (Fin d) ℝ H)
    (g : OrthonormalBasis (Fin 2) ℝ (galePlane H)) :
    FiberKernel (points e) (row (g 0)) (row (g 1)) := by
  intro z hz hp
  let v : Ambient N := WithLp.toLp 2 z
  have hv : v ∈ galePlane H :=
    ⟨(basis_orthogonal_iff e v).mpr hp,(mem_centered v).mpr hz⟩
  exact two_row_expansion g ⟨v,hv⟩

/-- In the centered hyperplane the two Gale rows cut out precisely the
original projection space. -/
theorem rows_null (hH : H ≤ centered N)
    (g : OrthonormalBasis (Fin 2) ℝ (galePlane H)) (v : Ambient N) :
    v ∈ H ↔ (∑ i, v i = 0 ∧ ∑ i, v i * row (g 0) i = 0 ∧ ∑ i, v i * row (g 1) i = 0) := by
  have he : (galePlane H)ᗮ ⊓ centered N = H := orthogonal_inf_orthogonal_inf_of_le hH
  calc
    v ∈ H ↔ v ∈ (galePlane H)ᗮ ⊓ centered N := by rw [he]
    _ ↔ _ := by
      rw [Submodule.mem_inf, basis_orthogonal_iff g, mem_centered]
      constructor
      · rintro ⟨h,h₀⟩
        exact ⟨h₀, h 0, h 1⟩
      · rintro ⟨h₀, ha, hb⟩
        refine ⟨?_, h₀⟩
        intro k
        fin_cases k
        · exact ha
        · exact hb

end
end Gale
