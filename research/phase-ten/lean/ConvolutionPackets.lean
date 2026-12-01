/-! Signed polynomial evaluation in base 2^15104. Each input block contains
64 consecutive coefficients. The central 64 lanes of a pair of adjacent
block diagonals give the actual convolution, including both overlaps. -/
namespace MathLab.PhaseTen.Packets

set_option exponentiation.threshold 3100000

def width : Nat := 15104
def length : Nat := 64
def radix : Int := Int.ofNat (1 <<< width)
def pitch : Int := Int.ofNat (1 <<< (width*length))
def scale : Int := Int.ofNat (1 <<< 7700)
def defectLimit : Int := Int.ofNat (1 <<< 7735)
def encode (xs : List Int) : Int := xs.foldr (fun z acc => z + radix*acc) 0
def indexed (start : Nat) (xs : List Int) : Int :=
  encode ((xs.zipIdx start).map fun (z,i) => (i : Int)*z)

/-- One high bit in each of n consecutive lanes. -/
def bits (n : Nat) : Nat :=
  (((1 <<< (width*n))-1) / ((1 <<< width)-1)) <<< (width-1)

def ones (n : Nat) : Int := Int.ofNat (((1 <<< (width*n))-1) / ((1 <<< width)-1))

/-- On a polynomial with coefficients of absolute value below half the
radix, adding half the radix to every lane turns nonnegativity into a bit. -/
def middleNonneg (value : Int) (start count : Nat) : Bool :=
  let padded := (value + Int.ofNat (bits (3*length))).toNat
  let mask := bits count <<< (width*(length+start))
  (padded &&& mask) == mask

/-- An input block padded with zeroes. The sum of its coefficients evaluated
at the radix is a signed integer even when individual entries change sign. -/
structure Packet where
  center : List Int
  radius : List Int

def within (p : Packet) : Bool :=
  p.center.length == length && p.radius.length == length &&
  p.center.all (fun x => x.natAbs < 1 <<< 7050) &&
  p.radius.all (fun x => 0 ≤ x && x.natAbs < 1 <<< 6900)

def checkBlock (b : Nat) (p : Packet) (centerDiagonal prevCenterDiagonal
    radiusDiagonal prevRadiusDiagonal : Int) : Bool :=
  let count := min length (18421-b*length)
  let first := if b=0 then 1 else 0
  let c := pitch*(scale*indexed (b*length) p.center-centerDiagonal)-prevCenterDiagonal
  let e := pitch*(scale*indexed (b*length) p.radius-radiusDiagonal)-prevRadiusDiagonal
  let cap := pitch*(defectLimit-1)*ones length
  within p && middleNonneg (cap+c) first (count-first) &&
    middleNonneg (cap-c) first (count-first) &&
    middleNonneg (e-pitch*(2*defectLimit)*ones length) first (count-first)

end MathLab.PhaseTen.Packets
