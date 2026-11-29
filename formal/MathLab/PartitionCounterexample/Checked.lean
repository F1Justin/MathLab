import MathLab.PartitionCounterexample.Arithmetic

namespace PartitionCounterexample

/-- The exact integer comparison from the published row. Evaluating the
recurrence at this size uses Lean's native decision procedure. -/
theorem row18517_fails : rowFails 18517 = true := by native_decide

#print axioms row18517_fails
end PartitionCounterexample
