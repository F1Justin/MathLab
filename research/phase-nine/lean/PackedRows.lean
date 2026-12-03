import MathLab.PartitionCounterexample.Arithmetic

/-! Exact finite calculations with a guarded base-`2^width` packing. See
`PackedDigits.lean` for the algebraic projection and rounding theorems. -/
namespace MathLab.PhaseNine.PackedRows

structure Endpoints where
  lo : Nat
  hi : Nat
  deriving Inhabited, DecidableEq

def repeatMask (digit width : Nat) : Nat → Nat
  | 0 => digit
  | k+1 => let m := repeatMask digit width k
           m ||| (m <<< (width*2^k))

def stripes (width levels : Nat) : Array Nat :=
  Array.ofFn (n:=levels) fun i =>
    let block := width*2^i.val
    repeatMask (((1<<<block)-1)<<<block) (2*block) (levels-1-i.val)

def multiplyIndexSucc (v : Nat) (masks : Array Nat) (used : Nat) : Nat := Id.run do
  let mut ans := v
  for i in [:used] do
    ans := ans + ((v &&& masks[i]!) <<< i)
  return ans

/-- The kernel recomputes the packet from row zero. A failed guard returns
`none`. The carry bound covers all nine coefficients and the upward bias.
The guard mask tests all digits above the retained payload after rounding. -/
def row (n bits width levels payload : Nat) : Option Endpoints := Id.run do
  if n/9 ≥ 2^levels || payload = 0 || payload > width then return none
  let masks := stripes width levels
  let rep := repeatMask 1 width levels
  let unit := 1 <<< width
  let largest := (1 <<< payload)-1
  let mask := rep*largest
  let mut ring := (Array.replicate 10 ((0:Nat), (⟨0,0⟩:Endpoints))).set! 0 (0,⟨1,1⟩)
  let mut factorial := 1
  for m in [:n] do
    factorial := factorial*(m+1)
    let current := ring[m%10]!
    let e := max current.1 (factorial.log2+1-3*(m+1)-bits)
    let base := (ring[(m-min m 8)%10]!).1
    let used := min levels ((m/9).log2+1)
    let mut a := (multiplyIndexSucc current.2.lo masks used) <<< (current.1-base)
    let mut b := (multiplyIndexSucc current.2.hi masks used) <<< (current.1-base)
    let mut maxWeight := (m/9+1) <<< (current.1-base)
    for j in [1:min 8 m+1] do
      let old := ring[(m-j)%10]!
      let c := PartitionCounterexample.binomial m j
      let align := old.1-base
      maxWeight := maxWeight+(c <<< align)
      let offset := align+(if j==8 then width else 0)
      a := a+((old.2.lo*c) <<< offset)
      b := b+((old.2.hi*c) <<< offset)
    let shift := e-base
    let bias := (1 <<< shift)-1
    if payload+shift > width || maxWeight*largest+bias ≥ unit then return none
    let biased := b+rep*bias
    let guardMask := rep*(unit-(1 <<< (payload+shift)))
    if (biased &&& guardMask) != 0 then return none
    let lo := (a >>> shift) &&& mask
    let hi := (biased >>> shift) &&& mask
    ring := ring.set! ((m+1)%10) (e,⟨lo,hi⟩)
  return some (ring[n%10]!).2

def ofDigits (width : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => x + ((ofDigits width xs) <<< width)

end MathLab.PhaseNine.PackedRows
