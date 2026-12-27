module

public import Mathlib.Analysis.Convex.Hull
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Matrix.Basic
public import Mathlib.Data.Fintype.Prod
public import Mathlib.Data.Fin.Tuple.Basic

@[expose] public section

/-! A cutting direction in a Gale plane singles out pairs of omitted vertices. -/

noncomputable section
namespace Gale

variable {ι : Type*} {d : ℕ}

/-- Augmented vertex columns with the constant coordinate first. -/
def aug (p : ι → Fin d → ℝ) : Matrix (Fin (d+1)) ι ℝ :=
  Matrix.of (Fin.cons (fun _ => (1 : ℝ)) (fun r i => p i r))

@[simp]
theorem aug_zero (p : ι → Fin d → ℝ) (i : ι) : aug p 0 i = 1 := by
  simp [aug]

@[simp]
theorem aug_succ (p : ι → Fin d → ℝ) (i : ι) (r : Fin d) :
    aug p r.succ i = p i r := by
  simp [aug]

/-- Remaining labels when a pair of labels is omitted. -/
def keep (q : ι × ι) : Set ι := {k | k ≠ q.1 ∧ k ≠ q.2}

def cell (p : ι → Fin d → ℝ) (q : ι × ι) : Set (Fin d → ℝ) :=
  convexHull ℝ (p '' keep q)

/-- Pairs whose open positive cone contains the positive horizontal axis. -/
def cuttingPairs [Fintype ι] (a b : ι → ℝ) : Finset (ι × ι) :=
  Finset.univ.filter fun q => 0 < b q.1 ∧ b q.2 < 0 ∧
    0 < b q.1 * a q.2 - a q.1 * b q.2

@[simp]
theorem mem_cuttingPairs [Fintype ι] {a b : ι → ℝ} {q : ι × ι} :
    q ∈ cuttingPairs a b ↔ 0 < b q.1 ∧ b q.2 < 0 ∧
      0 < b q.1 * a q.2 - a q.1 * b q.2 := by
  simp [cuttingPairs]

end Gale
end
