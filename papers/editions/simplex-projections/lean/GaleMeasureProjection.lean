module

public import GaleMeasureCells
public import GaleMeasureKernel
public import GaleFiber
public import GaleMinor

@[expose] public section

/-! Projected volume as a sum over a transverse cutting direction. -/

open MeasureTheory Set

namespace Gale

variable {d : ℕ} {ι : Type*} [Fintype ι] {p : ι → Fin d → ℝ} {a b : ι → ℝ}

theorem volume_frame (hf : FiberFrame p a b) (hk : FiberKernel p a b)
    (hcut : ∀ i, b i = 0 → a i = 0) :
    (d.factorial : ℝ) * volume.real (convexHull ℝ (range p)) =
      Real.sqrt (d+3 : ℝ) * ∑ q ∈ cuttingPairs a b, (b q.1 * a q.2 - a q.1 * b q.2) :=
  volume_cuttingPairs hf.card (fiber_cover hf hcut)
    (fun _ hq _ hr _ => fiber_inter hk hq hr)
    (fun _ hq => cell_det hf hq)

/-- The frame determines its fiber kernel. Only the choice of cutting direction remains. -/
theorem FiberFrame.volume_eq (hf : FiberFrame p a b) (hcut : ∀ i, b i = 0 → a i = 0) :
    (d.factorial : ℝ) * volume.real (convexHull ℝ (range p)) =
      Real.sqrt (d+3 : ℝ) * ∑ q ∈ cuttingPairs a b, (b q.1 * a q.2 - a q.1 * b q.2) :=
  volume_frame hf hf.kernel hcut

end Gale
