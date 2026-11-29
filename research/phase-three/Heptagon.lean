import Std

/-! Coordinate certificates for the heptagonal direction graph.
    Input vectors are the coordinates of (1-ξ^6) times the complex point. -/
namespace Heptagon

def turn : List Int → List Int
  | [a,b,c,d,e,f,g,h,i,j,k,l] =>
    [-l,a-l,b,c+l,d+l,e,f-l,g,h+l,i+l,j,k-l]
  | _ => []

def seeds : List (List Int) :=
  [[1,0,0,0,0,0,-1,0,0,0,0,0],
   [0,0,0,0,0,-1,0,0,1,0,-1,0],
   [-1,0,0,2,1,-1,-1,0,1,1,-1,-1]]

def orbit : Nat → List Int → List (List Int)
  | 0, _ => []
  | n+1, v => v :: orbit n (turn v)

def steps : List (List Int) := seeds.flatMap (orbit 42)

def dot : List Int → List Int → Int
  | a :: w, b :: x => a*b + dot w x
  | _, _ => 0

def weightsSix : List Int := [4,0,4,1,4,4,0,2,0,3,0,2]
def weightsCircle : List Int := [-11,2,9,-3,-10,2,9,-13,18,2,-2,15]
def weightsFive : List Int := [2,0,1,0,4,1,1,4,0,4,2,0]

def observedSteps : List (List Int) := (seeds.take 2).flatMap (orbit 42) ++
  (List.range 14).map (fun i => (orbit 42 seeds[2]!)[3*i]!)

private theorem certified : steps.all (fun d =>
    decide (dot weightsSix d % 6 ≠ 0 ∧
            5 ≤ dot weightsCircle d % 28 ∧ dot weightsCircle d % 28 ≤ 23)) = true := by
  decide

theorem dot_translate (w x y : List Int) (h : x.length = y.length) :
    dot w (List.zipWith (·+·) x y) = dot w x + dot w y := by
  induction w generalizing x y with
  | nil => simp [dot]
  | cons a w ih =>
    cases x <;> cases y <;> simp_all [dot, List.zipWith, Int.mul_add] <;> omega

def color (m : Int) (w x : List Int) : Int := dot w x % m

theorem observed_five (x d : List Int) (h : x.length = d.length) (hd : d ∈ observedSteps) :
    color 5 weightsFive (List.zipWith (·+·) x d) ≠ color 5 weightsFive x := by
  have cert : observedSteps.all (fun v => decide (dot weightsFive v % 5 ≠ 0)) = true := by decide
  have hs := of_decide_eq_true ((List.all_eq_true.mp cert) d hd)
  unfold color
  rw [dot_translate _ _ _ h]
  omega

theorem proper_six (x d : List Int) (h : x.length = d.length) (hd : d ∈ steps) :
    color 6 weightsSix (List.zipWith (·+·) x d) ≠ color 6 weightsSix x := by
  have hs := of_decide_eq_true ((List.all_eq_true.mp certified) d hd)
  unfold color
  rw [dot_translate _ _ _ h]
  omega

theorem circular_edge (x d : List Int) (h : x.length = d.length) (hd : d ∈ steps) :
    let gap := (color 28 weightsCircle (List.zipWith (·+·) x d) - color 28 weightsCircle x) % 28
    5 ≤ gap ∧ gap ≤ 23 := by
  have hs := of_decide_eq_true ((List.all_eq_true.mp certified) d hd)
  simp only [color, dot_translate _ _ _ h]
  omega

#print axioms proper_six
#print axioms observed_five
#print axioms circular_edge
end Heptagon
