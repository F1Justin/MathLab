import ConvolutionPackets

namespace MathLab.PhaseTen.Packets

def positiveRadixWidth : Nat := 15872
def encodePositive (xs : List Int) : Int :=
  xs.foldr (fun z acc => z + Int.ofNat (1 <<< positiveRadixWidth)*acc) 0

/-- Coefficients of the square of the nonnegative truncated marking kernel. -/
def squareBlock (target : List Int) (current previous : Int) : Bool :=
  let W := positiveRadixWidth*length
  let pitch := Int.ofNat (1 <<< W)
  let middle := ((previous+pitch*current).toNat >>> W) % (1 <<< W)
  target.length == length && target.all (fun x => 0 ≤ x && x.natAbs < 1 <<< 15510) &&
    (Int.ofNat middle == encodePositive target)

/-- Window of the center tape in descending order, for indices n-h,...,n-h-63.
The division remainder of n=18420 by 64 is 52. -/
def backwards (current previous : Packet) : List Int :=
  (current.center.take 53).reverse ++ (previous.center.drop 53).reverse

def dot (xs ys : List Int) : Int := (xs.zipWith (· * ·) ys).sum

/-- In the common units Q*T², compute worst absolute derivative and the
two negative upper endpoints. The strict integer test implies a negative
Laguerre expression for all points of the three closed intervals. -/
def terminal (p d h : Int) : Bool :=
  let T := scale
  let M := T * Int.ofNat (1 <<< 12)
  let R : Int := Int.ofNat (1 <<< 6900)
  let P : Int := Int.ofNat (1 <<< 7050)
  let v := p*T*T + T*T*R
  let ed := T*18421*(M*R+P)
  let eh := (18421: Int)^2*(M^2*R + 2*M*P)
  let der := Int.ofNat ((T*d).natAbs) + ed
  let curv := h + eh
  v < 0 && curv < 0 && 1000000 * der^2 < 38162 * v * curv

end MathLab.PhaseTen.Packets
