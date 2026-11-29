import MathLab.PartitionCounterexample.Checked
import MathLab.PartitionCounterexample.Horner
import MathLab.PartitionCounterexample.Recurrence

namespace PartitionCounterexample

/-- Row 18517 of the threshold-nine large-block partition polynomials cannot
split into real linear factors. There is no finite-sweep premise. -/
theorem row18517_not_splits : ¬ (polynomial (coefficients 18517)).Splits :=
  not_splits_of_fails 18517 row18517_fails

/-- The same failure for any presentation of the labelled coefficient rows
through their initial condition and ordinary binomial recurrence. -/
theorem row18517_not_splits_of_recurrence (C : ℕ → Row) (h0 : C 0 = #[1])
    (hs : ∀ m, C (m+1) = ((List.range ((m+1)/9+1)).map (coefficientStep m (history C m))).toArray) :
    ¬ (polynomial (C 18517).toList).Splits := by
  rw [← coefficients_of_recurrence C h0 hs 18517]
  exact row18517_not_splits

#print axioms row18517_not_splits
#print axioms row18517_not_splits_of_recurrence
end PartitionCounterexample
