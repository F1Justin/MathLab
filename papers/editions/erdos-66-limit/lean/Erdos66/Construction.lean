module

public import Erdos66.DigitsFinite
public import Erdos66.RemoteFactory
public import Erdos66.ExperimentLimit

/-! The finite digit and a simultaneous assignment to the whole schedule. -/

@[expose] public section
noncomputable section
open Finset Filter Real
open scoped Classical Topology
namespace Erdos66

/-- The digit works for every sufficiently large integer modulus, with
one choice of threshold before the prescribed family of tests. -/
theorem finite_digit : Digit.FiniteInput := Digit.wordInput.finiteInput

/-- The construction has no input involving an accuracy, horizon, or target. -/
theorem grids (c : ℝ) : ∃ B A, Timing c B ∧ Prepared B A :=
  schedule_exists finite_digit c

end Erdos66
