module

public import Mirror

@[expose] public section

open Filter Asymptotics
open scoped Topology

namespace Lubell.Mirror

/-- Close the construction argument of the common asymptotic module. -/
theorem limit :
    Tendsto (fun n : ℕ => closedMinWeight n ^ ((1 : ℝ) / n)) atTop
      (𝓝 (1 / Real.sqrt 2)) :=
  closed_rate mirror_construction

theorem asymptotic_upper :
    closedMinWeight =O[atTop] (fun n : ℕ => (n : ℝ) * (2 : ℝ) ^ (-(n : ℝ) / 2)) :=
  closedMinWeight_bigO mirror_construction

#print axioms code_exists
#print axioms code_card
#print axioms hits_exact
#print axioms blocker
#print axioms low_odd
#print axioms low_size
#print axioms double_maximal
#print axioms double_closed
#print axioms double_weight
#print axioms small_code
#print axioms Lubell.mirror_strong
#print axioms Lubell.mirror_construction
#print axioms asymptotic_upper
#print axioms limit

end Lubell.Mirror
