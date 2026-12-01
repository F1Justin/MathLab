import PartitionBridge
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace MathLab.PhaseNine.Partitions
open Finset

/-- Distinguish the block containing the last label, now including every block
size explicitly. Summing the mark count turns this formula into a scalar row. -/
theorem full_first_block (m j k : ℕ) :
    coefficient (m+1) j k = ∑ h ∈ range (m+1), m.choose h *
       (if j ≤ h+1 then if k=0 then 0 else coefficient (m-h) j (k-1)
        else coefficient (m-h) j k) := by
  classical
  let s := Finset.range m
  have hm : m ∉ s := by simp [s]
  let f := fun h => if j ≤ h+1 then if k=0 then 0 else coefficient (m-h) j (k-1)
                    else coefficient (m-h) j k
  have total := Nat.card_congr (forgetCompanions hm j k)
  rw [Nat.card_sigma, Finset.sum_coe_sort _ (fun b => Nat.card (Fiber s m b j k))] at total
  change Nat.card (Counted (Finset.range (m+1)) j k) = _
  conv_lhs => rw [Finset.range_add_one]
  change Nat.card (Counted (insert m s) j k) = ∑ h ∈ range (m+1), m.choose h * f h
  have all_sizes : (s.powerset.filter fun b => b.card < m+1) = s.powerset := by
    ext b
    simp only [mem_filter, mem_powerset]
    constructor
    · exact And.left
    · intro sub
      have c := card_le_card sub
      have c' : s.card = m := by simp [s]
      exact ⟨sub, by omega⟩
  rw [← total]
  calc
    _ = ∑ b ∈ s.powerset, f b.card := by
      apply sum_congr rfl
      intro b hb
      have sub := mem_powerset.mp hb
      have er : (s \ b).card = (range (m-b.card)).card := by
        simp [card_sdiff_of_subset sub,s]
      rw [fiber_count hm sub]
      simp only [f,coefficient,count_relabel er]
    _ = _ := by
      have h := sum_sizes s (m+1) f
      rw [all_sizes] at h
      simpa [s] using h

#print axioms full_first_block
end MathLab.PhaseNine.Partitions
