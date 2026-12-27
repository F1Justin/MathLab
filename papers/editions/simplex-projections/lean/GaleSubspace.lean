module

public import GaleAxes

@[expose] public section

/-! An orthonormal frame for an arbitrary projection plane, including a
transverse choice of the Gale axes and the original plane's defining equations. -/

namespace Gale

theorem subspace_frame {N d : ℕ} (H : Submodule ℝ (EuclideanSpace ℝ (Fin N)))
    (hd : Module.finrank ℝ H = d) (hN : N = d+3)
    (h₀ : ∀ v ∈ H, ∑ i, v i = 0) :
    ∃ (B : OrthonormalBasis (Fin d) ℝ H) (a b : Fin N → ℝ),
      FiberFrame (fun i k => (B k : EuclideanSpace ℝ (Fin N)) i) a b ∧
      (∀ i, b i = 0 → a i = 0) ∧
      ∀ v : Fin N → ℝ, WithLp.toLp 2 v ∈ H ↔
        (∑ i, v i = 0) ∧ (∑ i, v i * a i = 0) ∧ (∑ i, v i * b i = 0) := by
  have hH : H ≤ centered N := fun v hv => (mem_centered v).mpr (h₀ v hv)
  let B := (stdOrthonormalBasis ℝ H).reindex (finCongr hd)
  obtain ⟨g,hg⟩ := exists_cut_basis (galePlane H) (galePlane_dim hN hH hd)
  exact ⟨B, row (g 0), row (g 1), rows_frame hN hH B g, hg,
    fun v => rows_null hH g (WithLp.toLp 2 v)⟩

end Gale
