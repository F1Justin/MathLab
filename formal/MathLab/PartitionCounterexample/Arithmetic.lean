import Init

/-! Exact coefficients for the threshold-nine large-block partition polynomial.
Rows are stored in ascending order. The nine entries in the rolling window are
the previous nine rows, from oldest to newest. -/
namespace PartitionCounterexample

/-- The multiplicative recurrence for the binomial coefficient. Only k ≤ 8 is used. -/
def binomial (m : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => binomial m k * (m - k) / (k + 1)

abbrev Row := Array Nat

/-- If a new element joins an already large block, the coefficient with k
marks acquires k copies. Otherwise its block contains h old elements,
with h ≤ 8. At h = 8 the block acquires a new mark. -/
def nextRow (m : Nat) (rows : Array Row) : Row := Id.run do
  let a := rows[8]!
  let b := rows[7]!
  let c := rows[6]!
  let d := rows[5]!
  let e := rows[4]!
  let f := rows[3]!
  let g := rows[2]!
  let h := rows[1]!
  let i := rows[0]!
  let b2 := binomial m 2
  let b3 := binomial m 3
  let b4 := binomial m 4
  let b5 := binomial m 5
  let b6 := binomial m 6
  let b7 := binomial m 7
  let b8 := binomial m 8
  let size := (m + 1) / 9 + 1
  let mut out := Array.emptyWithCapacity size
  for k in [:size] do
    let newMark := if k == 0 then 0 else b8 * i.getD (k - 1) 0
    out := out.push ((k + 1) * a.getD k 0 + m * b.getD k 0 + b2 * c.getD k 0 +
      b3 * d.getD k 0 + b4 * e.getD k 0 + b5 * f.getD k 0 +
      b6 * g.getD k 0 + b7 * h.getD k 0 + newMark)
  return out

def initialRows : Array Row := (Array.replicate 8 #[]).push #[1]

def window : Nat → Array Row
  | 0 => initialRows
  | m + 1 =>
    let w := window m
    (w.extract 1 9).push (nextRow m w)

def coefficients (n : Nat) : List Nat := ((window n)[8]!).toList

/-- Numerators of the value and its first two derivatives at -1/2, over
one common positive denominator. In a Horner step f = c + X g. -/
structure Jet where
  den : Nat
  value : Int
  first : Int
  second : Int
deriving Repr

def jet : List Nat → Jet
  | [] => ⟨1, 0, 0, 0⟩
  | c :: cs =>
    let t := jet cs
    ⟨2 * t.den, 2 * (t.den : Int) * (c : Int) - t.value,
      2 * t.value - t.first, 4 * t.first - t.second⟩

def rowFails (n : Nat) : Bool :=
  let t := jet (coefficients n)
  decide (5 * t.first ^ 2 < t.value * t.second)

end PartitionCounterexample
