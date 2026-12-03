/-! Rounding checks on the actual integer multipliers. The denominator is
positive, so absolute integer residual at most its size means at most one
unit of error in the corresponding exact real coefficient. -/
namespace MathLab.PhaseTen.Input

def factorial : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*factorial n

def T : Nat := 1 <<< 7700

def entry (s : Nat) (k u : Int) : Bool :=
  let d : Int := Int.ofNat (factorial s)
  let num : Int := Int.ofNat (T*9^s)
  let w : Int := if s<9 then 125000 else -60293
  let loss := 125000*d*k-(s:Int)*w*num
  let uloss := d*u-(if 9≤s then num else 0)
  loss.natAbs ≤ 125000*factorial s && uloss.natAbs ≤ factorial s &&
    0 ≤ u && u.natAbs < 1 <<< 7711 && k.natAbs < 1 <<< 7720

def good (start : Nat) (ks us : List Int) : Bool :=
  ks.length == 64 && us.length == 64 &&
    (((ks.zip us).zipIdx start).all fun ((k,u),s) => entry s k u)

set_option maxRecDepth 4096
theorem tail_start : T*9^1451 ≤ factorial 1450 := by decide +kernel

#print axioms tail_start
end MathLab.PhaseTen.Input
