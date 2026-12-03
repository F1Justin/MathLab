/-! Integer checks for the 79 constant-slope segments of the unordered-row
residual certificate. The represented slope is its numerator divided by 32. -/
namespace MathLab.PhaseNine.Amplification

set_option maxRecDepth 8192

def blocks : List (Nat × Nat) := [
  (1024,1),(512,1),(304,1),(256,1),(232,1),(216,1),(200,1),(184,1),
  (176,2),(168,1),(160,2),(152,2),(144,3),(136,3),(128,5),(120,8),
  (112,10),(104,16),(96,2),(95,3),(94,3),(93,3),(92,3),(91,4),
  (90,4),(89,3),(88,5),(87,4),(86,5),(85,5),(84,6),(83,6),(82,7),
  (81,7),(80,7),(79,9),(78,8),(77,10),(76,11),(75,11),(74,13),
  (73,14),(72,15),(71,16),(70,18),(69,21),(68,22),(67,24),(66,28),
  (65,30),(64,34),(63,38),(62,42),(61,48),(60,54),(59,61),(58,70),
  (57,79),(56,90),(55,104),(54,120),(53,139),(52,161),(51,189),
  (50,222),(49,262),(48,311),(47,371),(46,446),(45,541),(44,658),
  (43,809),(42,1003),(41,1253),(40,1582),(39,2017),(38,2603),(37,3401),
  (36,1325)]

/-- For x=288/a, start with two unweighted copies of the first omitted
term and evaluate B_s = weight_s + x B_(s+1) / s for s=64,...,1. -/
def descend (a : Nat) : Nat → Nat → Nat → Nat × Nat
  | 0, num, den => (num, den)
  | s+1, num, den =>
    let nextDen := (s+1) * a * den
    let weight := if s+1 < 9 then 125000 else 60293
    descend a s (weight * nextDen + 288 * num) nextDen

/-- i >= x B_1/125000 + 1/2, with positive denominators cleared. -/
def coversFirst (a i : Nat) : Bool :=
  match descend a 64 250000 1 with
  | (num, den) =>
    let base := 125000 * a * den
    decide (2 * 288 * num + base ≤ 2 * i * base)

def prefixLength (xs : List (Nat × Nat)) := xs.foldl (fun i v => i+v.2) 0

def validFrom (i previous : Nat) : List (Nat × Nat) → Bool
  | [] => true
  | (a,len)::xs => (0<len && 32≤a && a≤previous) && coversFirst a i &&
      validFrom (i+len) a xs

def piece (k : Nat) : Bool :=
  let previous := ((blocks.take (8*k)).getLast?).getD (1024,0)
  validFrom (1+prefixLength (blocks.take (8*k))) previous.1 ((blocks.drop (8*k)).take 8)

theorem bound0 : piece 0 = true := by decide +kernel
theorem bound1 : piece 1 = true := by decide +kernel
theorem bound2 : piece 2 = true := by decide +kernel
theorem bound3 : piece 3 = true := by decide +kernel
theorem bound4 : piece 4 = true := by decide +kernel
theorem bound5 : piece 5 = true := by decide +kernel
theorem bound6 : piece 6 = true := by decide +kernel
theorem bound7 : piece 7 = true := by decide +kernel
theorem bound8 : piece 8 = true := by decide +kernel
theorem bound9 : piece 9 = true := by decide +kernel

def numeratorProduct : Nat := blocks.foldl (fun p v => p * v.1^v.2) 1

set_option exponentiation.threshold 100000 in
/-- The exact range and the final dyadic cap 2 prod_i(a_i/32) < 2^6839. -/
theorem row18420_product :
    (blocks.length, prefixLength blocks,
     decide (2*numeratorProduct < 2^(6839+5*18420))) = (79,18420,true) := by
  rfl

/-- Every block is nonempty and its first row meets the rational cutoff. -/
theorem row18420_slopes :
    [piece 0,piece 1,piece 2,piece 3,piece 4,piece 5,piece 6,piece 7,piece 8,piece 9] =
    [true,true,true,true,true,true,true,true,true,true] := by
  rw [bound0,bound1,bound2,bound3,bound4,bound5,bound6,bound7,bound8,bound9]

#print axioms row18420_product
#print axioms row18420_slopes
end MathLab.PhaseNine.Amplification
