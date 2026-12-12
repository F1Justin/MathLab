import Rounded
namespace PartitionCounterexample.Rounded

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_37 :
    checkRows 37 6 48 (fun _ => []) = true := by
  decide +kernel
#print axioms segment_37

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_43 :
    checkRows 43 5 48 (fun _ => [48]) = true := by
  decide +kernel
#print axioms segment_43

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_48 :
    checkRows 48 5 48 (fun _ => [48]) = true := by
  decide +kernel
#print axioms segment_48

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_53 :
    checkRows 53 5 48 (fun _ => [48]) = true := by
  decide +kernel
#print axioms segment_53

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_58 :
    checkRows 58 5 48 (fun _ => [48]) = true := by
  decide +kernel
#print axioms segment_58

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_63 :
    checkRows 63 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_63

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_66 :
    checkRows 66 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_66

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_69 :
    checkRows 69 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_69

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_72 :
    checkRows 72 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_72

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_75 :
    checkRows 75 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_75

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_78 :
    checkRows 78 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_78

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_81 :
    checkRows 81 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_81

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_84 :
    checkRows 84 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_84

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_87 :
    checkRows 87 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_87

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_90 :
    checkRows 90 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_90

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_93 :
    checkRows 93 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_93

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_96 :
    checkRows 96 3 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_96

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem segment_99 :
    checkRows 99 2 48 (fun _ => [48, 48]) = true := by
  decide +kernel
#print axioms segment_99

theorem initial_rows (n : ℕ) (hn : n < 101) :
    let p := polynomial (coefficients n)
    p.Splits ∧ p.roots.Nodup ∧ ∀ r ∈ p.roots, r < 0 := by
  rcases lt_or_ge n 36 with h | h
  · exact Prefix.initial_rows n h
  rcases eq_or_lt_of_le h with h | h
  · subst n
    exact row36
  · rcases lt_or_ge n 43 with k | h43
    · exact checkRows_sound segment_37 n h k
    rcases lt_or_ge n 48 with k | h48
    · exact checkRows_sound segment_43 n h43 k
    rcases lt_or_ge n 53 with k | h53
    · exact checkRows_sound segment_48 n h48 k
    rcases lt_or_ge n 58 with k | h58
    · exact checkRows_sound segment_53 n h53 k
    rcases lt_or_ge n 63 with k | h63
    · exact checkRows_sound segment_58 n h58 k
    rcases lt_or_ge n 66 with k | h66
    · exact checkRows_sound segment_63 n h63 k
    rcases lt_or_ge n 69 with k | h69
    · exact checkRows_sound segment_66 n h66 k
    rcases lt_or_ge n 72 with k | h72
    · exact checkRows_sound segment_69 n h69 k
    rcases lt_or_ge n 75 with k | h75
    · exact checkRows_sound segment_72 n h72 k
    rcases lt_or_ge n 78 with k | h78
    · exact checkRows_sound segment_75 n h75 k
    rcases lt_or_ge n 81 with k | h81
    · exact checkRows_sound segment_78 n h78 k
    rcases lt_or_ge n 84 with k | h84
    · exact checkRows_sound segment_81 n h81 k
    rcases lt_or_ge n 87 with k | h87
    · exact checkRows_sound segment_84 n h84 k
    rcases lt_or_ge n 90 with k | h90
    · exact checkRows_sound segment_87 n h87 k
    rcases lt_or_ge n 93 with k | h93
    · exact checkRows_sound segment_90 n h90 k
    rcases lt_or_ge n 96 with k | h96
    · exact checkRows_sound segment_93 n h93 k
    rcases lt_or_ge n 99 with k | h99
    · exact checkRows_sound segment_96 n h96 k
    exact checkRows_sound segment_99 n h99 hn

theorem first_failure_18420
    (endpoint : ¬ (polynomial (coefficients 18420)).Splits)
    (rest : ∀ n, 101 ≤ n → n < 18420 → (polynomial (coefficients n)).Splits) :
    IsLeast {n : ℕ | ¬ (polynomial (coefficients n)).Splits} 18420 := by
  refine Prefix.first_failure_18420 endpoint ?_
  intro n _ hn
  rcases lt_or_ge n 101 with h | h
  · exact (initial_rows n h).1
  · exact rest n h hn

#print axioms initial_rows
#print axioms first_failure_18420
end PartitionCounterexample.Rounded
