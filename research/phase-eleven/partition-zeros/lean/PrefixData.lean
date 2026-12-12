import MathLab.PartitionCounterexample.Arithmetic

namespace PartitionCounterexample.Prefix

def entry : List Nat → Nat → Nat
  | [], _ => 0
  | c :: _, 0 => c
  | _ :: cs, i+1 => entry cs i

def check (cs : List Nat) : Bool :=
  decide (0 < cs.length) &&
  ((List.range cs.length).all (fun i => decide (0 < entry cs i)) &&
   (List.range (cs.length - 2)).all (fun i =>
     decide (4 * entry cs i * entry cs (i+2) < entry cs (i+1) ^ 2)))

def checkRows (start count : Nat) : Bool :=
  (List.range count).all (fun i => check (coefficients (start + i)))

set_option maxRecDepth 100000 in
set_option maxHeartbeats 10000000 in
theorem initial_check : checkRows 0 36 = true := by decide +kernel

#print axioms initial_check
end PartitionCounterexample.Prefix
