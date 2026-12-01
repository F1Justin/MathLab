import MultiplierChecks
import ConvolutionPackets

namespace MathLab.PhaseTen.Packets

/-- The left-associated evaluation order matches the emitted row certificates.
The leading summand is kept directly, including when it is the only one. -/
def sumTerms (f : Nat → Int) : Nat → Int
  | 0 => 0
  | 1 => f 0
  | n+2 => sumTerms f (n+1) + f (n+1)

def familyDiagonal (b : Nat) (k v : Nat → Int) : Int :=
  sumTerms (fun i => k i * v (b-i)) (min (b+1) 23)

def previousDiagonal (b : Nat) (k v : Nat → Int) : Int :=
  match b with
  | 0 => 0
  | b+1 => familyDiagonal b k v

def acceptedAt (b : Nat) (ps : Nat → Packet) (ks : Nat → List Int) : Bool :=
  let k := fun i => encode (ks i)
  let a := fun i => encode ((ks i).map fun x => Int.ofNat x.natAbs)
  let p := fun i => encode (ps i).center
  let r := fun i => encode (ps i).radius
  checkBlock b (ps b) (familyDiagonal b k p) (previousDiagonal b k p)
    (familyDiagonal b a r) (previousDiagonal b a r)

end MathLab.PhaseTen.Packets
