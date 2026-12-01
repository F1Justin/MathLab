import TapeFacts
import EndpointPackets

namespace MathLab.PhaseTen.Packets

/-- Outside the 23 stored multiplier words both factors of a diagonal
are evaluated with the declared zero extension. -/
def longWord (v : Nat → Int) (i : Nat) : Int := if i < 23 then v i else 0

def squareDiagonal (b : Nat) (v : Nat → Int) : Int :=
  sumTerms (fun i => longWord v i * longWord v (b-i)) (min (b+1) 23)

def previousSquare (b : Nat) (v : Nat → Int) : Int :=
  match b with
  | 0 => 0
  | b+1 => squareDiagonal b v

def checkedSquare (b : Nat) (ss us : Nat → List Int) : Bool :=
  squareBlock (ss b) (squareDiagonal b (fun i => encodePositive (us i)))
    (previousSquare b (fun i => encodePositive (us i)))

end MathLab.PhaseTen.Packets
