import MathLab.PartitionCounterexample.Arithmetic
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000
namespace PhaseEightKernelProbe
theorem row_test : PartitionCounterexample.rowFails 128 = false := by decide +kernel
#print axioms row_test
end PhaseEightKernelProbe
