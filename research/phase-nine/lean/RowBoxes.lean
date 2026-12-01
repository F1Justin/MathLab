import PartitionBridge
import RoundedBoxes
import MathLab.PartitionCounterexample.Horner
import Mathlib.Tactic.FieldSimp

/-! Scaled integer intervals for every threshold-nine coefficient. A row uses
one outward division after accumulating the nonnegative integer recurrence.
The Horner evaluation applies a signed rational mark and simultaneously
encloses the actual value and its first two derivatives. -/
namespace MathLab.PhaseNine.Rows

open MathLab.PhaseNine MathLab.PhaseNine.Partitions PartitionCounterexample Polynomial

def weight (w : ℕ) (b : Box) : Box := ⟨(w:ℤ)*b.lo,(w:ℤ)*b.hi⟩

theorem weight_sound {b : Box} {x : ℝ} (h : b.Contains x) (w : ℕ) :
    (weight w b).Contains (w*x) := by
  constructor
  · simpa [weight] using mul_le_mul_of_nonneg_left h.1 (Nat.cast_nonneg w (α:=ℝ))
  · simpa [weight] using mul_le_mul_of_nonneg_left h.2 (Nat.cast_nonneg w (α:=ℝ))

def sumBoxes (n : ℕ) (f : ℕ → Box) : Box :=
  ⟨∑ h ∈ Finset.range n, (f h).lo, ∑ h ∈ Finset.range n, (f h).hi⟩

theorem sum_sound {f : ℕ → Box} {x : ℕ → ℝ} {n : ℕ}
    (h : ∀ i ∈ Finset.range n, (f i).Contains (x i)) :
    (sumBoxes n f).Contains (∑ i ∈ Finset.range n, x i) := by
  constructor
  · simpa [sumBoxes] using Finset.sum_le_sum (fun i hi => (h i hi).1)
  · simpa [sumBoxes] using Finset.sum_le_sum (fun i hi => (h i hi).2)

def select {T : Type*} (f : ℕ → ℕ → T) (zero : T) (m k h : ℕ) : T :=
  if 9 ≤ h+1 then if k = 0 then zero else f (m-h) (k-1) else f (m-h) k

def step (E base : ℕ → ℕ) (B : ℕ → ℕ → Box) (m k : ℕ) : Box :=
  ((weight (k * 2^(E m-base m)) (B m k)).add
    (sumBoxes 9 fun h => weight (m.choose h * 2^(E (m-h)-base m))
      (select B (.point 0) m k h))).roundDiv (2^(E (m+1)-base m))

noncomputable def c (n k : ℕ) := coefficient n 9 k

noncomputable def scaled (E : ℕ → ℕ) (n k : ℕ) : ℝ := (c n k:ℝ)/(2:ℝ)^E n

private theorem shift {x : ℝ} {i d : ℕ} (hi : d ≤ i) (w : ℕ) :
    ((w*2^(i-d) : ℕ):ℝ)*(x/2^i) = (w:ℝ)*x/2^d := by
  have he : (2:ℝ)^i = 2^(i-d)*2^d := by rw [← pow_add, Nat.sub_add_cancel hi]
  push_cast
  rw [he]
  field_simp

private theorem divide_shift {x : ℝ} {i d : ℕ} (hi : d ≤ i) :
    (x/2^d)/((2^(i-d) : ℤ):ℝ) = x/2^i := by
  have he : (2:ℝ)^i = 2^d*2^(i-d) := by rw [← pow_add, Nat.add_sub_of_le hi]
  push_cast
  rw [he, div_div]

private theorem selected_sound {E : ℕ → ℕ} {B : ℕ → ℕ → Box} {m k h : ℕ}
    (hp : ∀ z, (B (m-h) z).Contains (scaled E (m-h) z)) :
    (select B (.point 0) m k h).Contains
      (((select c 0 m k h : ℕ):ℝ)/(2:ℝ)^E (m-h)) := by
  unfold select
  split
  · split
    · simpa using Box.point_sound 0
    · exact hp _
  · exact hp _

theorem step_sound {E base : ℕ → ℕ} {B : ℕ → ℕ → Box} (m k : ℕ)
    (hnew : base m ≤ E (m+1))
    (hold : ∀ h < 9, base m ≤ E (m-h))
    (hp : ∀ h < 9, ∀ l, (B (m-h) l).Contains (scaled E (m-h) l)) :
    (step E base B m k).Contains (scaled E (m+1) k) := by
  have hd0 : base m ≤ E m := by simpa using hold 0 (by decide)
  have hb0 : (B m k).Contains (scaled E m k) := by simpa using hp 0 (by decide) k
  have first := weight_sound hb0 (k*2^(E m-base m))
  simp only [scaled, shift hd0] at first
  have more := sum_sound (n:=9)
    (f:= fun h => weight (m.choose h *2^(E (m-h)-base m)) (select B (.point 0) m k h))
    (x:= fun h => (m.choose h:ℝ)*(select c 0 m k h:ℕ)/2^base m) (by
      intro h hh
      have hl := Finset.mem_range.mp hh
      have z := weight_sound (selected_sound (hp h hl) (k:=k))
          (m.choose h * 2^(E (m-h)-base m))
      simpa only [shift (hold h hl)] using z)
  have comb := Box.add_sound first more
  have hc : (c (m+1) k : ℝ) =
      (k:ℝ)*(c m k:ℝ) + ∑ h ∈ Finset.range 9, (m.choose h:ℝ)*(select c 0 m k h:ℕ) := by
    exact_mod_cast (by simpa only [c, select, Nat.mul_comm (coefficient m 9 k) k] using
      binomial_recurrence m 9 k (by decide))
  simp only [div_eq_mul_inv, ← Finset.sum_mul, ← add_mul, ← hc] at comb
  rw [← div_eq_mul_inv] at comb
  have z := Box.roundDiv_sound comb (q:=2^(E (m+1)-base m)) (by positivity)
  simpa only [step, scaled, divide_shift hnew] using z

/-- Any tape that encloses its row-zero values and every outward step
encloses the genuine labelled coefficient in all rows, for all exponents. -/
theorem tape_sound {E base : ℕ → ℕ} {B : ℕ → ℕ → Box}
    (hnew : ∀ m, base m ≤ E (m+1)) (hold : ∀ m, ∀ h < 9, base m ≤ E (m-h))
    (h0 : ∀ k, (B 0 k).Contains (scaled E 0 k))
    (hstep : ∀ m k, (B (m+1) k).lo ≤ (step E base B m k).lo ∧
                     (step E base B m k).hi ≤ (B (m+1) k).hi)
    (n k : ℕ) : (B n k).Contains (scaled E n k) := by
  induction n using Nat.strong_induction_on generalizing k with
  | h n ih =>
    cases n with
    | zero => exact h0 k
    | succ m =>
      have hs := step_sound m k (hnew m) (hold m)
        (fun h _ l => ih (m-h) (by omega) l)
      have low : (((B (m+1) k).lo:ℤ):ℝ) ≤ (step E base B m k).lo := by
        exact_mod_cast (hstep m k).1
      have high : (((step E base B m k).hi:ℤ):ℝ) ≤ (B (m+1) k).hi := by
        exact_mod_cast (hstep m k).2
      exact ⟨low.trans hs.1, hs.2.trans high⟩

def encloses (outside inside : Box) : Bool :=
  decide (outside.lo ≤ inside.lo ∧ inside.hi ≤ outside.hi)

def checkRow (E base : ℕ → ℕ) (B : ℕ → ℕ → Box) (m : ℕ) : Bool :=
  (List.range ((m+1)/9+1)).all fun k => encloses (B (m+1) k) (step E base B m k)

def checkBlock (E base : ℕ → ℕ) (B : ℕ → ℕ → Box) (start len : ℕ) : Bool :=
  (List.range len).all fun i => checkRow E base B (start+i)

/-- Compilable segment checks can be composed across row boundaries. The
input accessor must supply the nine old rows needed by the first step. -/
theorem row_of_checked_block {E base : ℕ → ℕ} {B : ℕ → ℕ → Box} {start len i : ℕ}
    (h : checkBlock E base B start len = true) (hi : i < len) :
    checkRow E base B (start+i) = true :=
  List.all_eq_true.mp h i (List.mem_range.mpr hi)

/-- Only entries inside the true degree bound are tested. An accessor that
returns the zero box above each stored row meets the last hypothesis. -/
theorem checked_prefix {E base : ℕ → ℕ} {B : ℕ → ℕ → Box} (target : ℕ)
    (hnew : ∀ m < target, base m ≤ E (m+1))
    (hold : ∀ m < target, ∀ h < 9, base m ≤ E (m-h))
    (hscale : E 0 = 0) (hstart : (B 0 0).Contains 1)
    (rows : ∀ m < target, checkRow E base B m = true)
    (outside : ∀ n ≤ target, ∀ k, n/9 < k → (B n k).Contains 0)
    (n : ℕ) (hn : n ≤ target) (k : ℕ) : (B n k).Contains (scaled E n k) := by
  induction n using Nat.strong_induction_on generalizing k with
  | h n ih =>
    by_cases hk : n/9 < k
    · have hz := coefficient_vanish n 9 k (by omega)
      simpa [scaled, c, hz] using outside n hn k hk
    · cases n with
      | zero =>
        have h : k = 0 := by omega
        subst k
        simpa [scaled, c, hscale, coefficient_initial] using hstart
      | succ m =>
        have hm : m < target := by omega
        have hc := List.all_eq_true.mp (rows m hm) k (List.mem_range.mpr (by omega))
        have hw : (B (m+1) k).lo ≤ (step E base B m k).lo ∧
                    (step E base B m k).hi ≤ (B (m+1) k).hi := of_decide_eq_true hc
        have hs := step_sound m k (hnew m hm) (hold m hm)
          (fun h _ l => ih (m-h) (by omega) (by omega) l)
        have low : (((B (m+1) k).lo:ℤ):ℝ) ≤ (step E base B m k).lo := by exact_mod_cast hw.1
        have high : (((step E base B m k).hi:ℤ):ℝ) ≤ (B (m+1) k).hi := by exact_mod_cast hw.2
        exact ⟨low.trans hs.1, hs.2.trans high⟩

structure JetBoxes where
  value : Box
  first : Box
  second : Box
  deriving Repr

def markMul (p q : ℤ) (b : Box) := (b.mul (.point p)).roundDiv q

private theorem markMul_sound {p q : ℤ} {b : Box} {x : ℝ} (hq : 0 < q)
    (hb : b.Contains x) : (markMul p q b).Contains ((p:ℝ)/(q:ℝ)*x) := by
  have h := Box.roundDiv_sound (Box.mul_sound hb (Box.point_sound p)) hq
  rw [show (p:ℝ)/(q:ℝ)*x = (x*(p:ℝ))/(q:ℝ) by ring]
  exact h

def jetAt (p q : ℤ) : List Box → JetBoxes
  | [] => ⟨.point 0, .point 0, .point 0⟩
  | a :: as =>
    let u := jetAt p q as
    ⟨a.add (markMul p q u.value), u.value.add (markMul p q u.first),
      (weight 2 u.first).add (markMul p q u.second)⟩

theorem jetAt_sound {p q : ℤ} (hq : 0 < q) {D : ℝ} {bs : List Box} {cs : List ℕ}
    (hb : List.Forall₂ (fun b (z : ℕ) => b.Contains (z/D)) bs cs) :
    let t := (p:ℝ)/(q:ℝ)
    ((jetAt p q bs).value.Contains ((polynomial cs).eval t / D)) ∧
    ((jetAt p q bs).first.Contains ((polynomial cs).derivative.eval t / D)) ∧
    ((jetAt p q bs).second.Contains ((polynomial cs).derivative.derivative.eval t / D)) := by
  induction hb with
  | nil => simp [polynomial, jetAt, Box.Contains, Box.point]
  | cons ha _ ih =>
    obtain ⟨v,d,h⟩ := ih
    simp only [jetAt, polynomial, derivative_add, derivative_C, derivative_mul,
      derivative_X, zero_add, one_mul, eval_add, eval_C, eval_mul, eval_X]
    refine ⟨?_, ?_, ?_⟩
    · convert Box.add_sound ha (markMul_sound (p:=p) hq v) using 1
      ring
    · convert Box.add_sound v (markMul_sound (p:=p) hq d) using 1
      ring
    · convert Box.add_sound (weight_sound d 2) (markMul_sound (p:=p) hq h) using 1
      push_cast
      ring

theorem not_splits_of_jet {p q : ℤ} (hq : 0 < q) {D : ℝ} (hD : 0 < D)
    {bs : List Box} {cs : List ℕ}
    (hb : List.Forall₂ (fun b (z : ℕ) => b.Contains (z/D)) bs cs)
    (ok : fails (jetAt p q bs).value (jetAt p q bs).first (jetAt p q bs).second = true) :
    ¬ (polynomial cs).Splits := by
  obtain ⟨v,d,h⟩ := jetAt_sound (p:=p) hq hb
  have bad := fails_sound v d h ok
  rw [div_pow, div_mul_div_comm, ← pow_two] at bad
  have strict := (div_lt_div_iff_of_pos_right (sq_pos_of_pos hD)).mp bad
  intro hs
  exact (not_lt_of_ge (sub_nonneg.mp (RealZeroTests.laguerre_nonneg _ hs _))) strict

private theorem mapped_boxes {f : ℕ → Box} {g : ℕ → ℕ} {D : ℝ}
    (hb : ∀ k, (f k).Contains ((g k:ℝ)/D)) (indices : List ℕ) :
    List.Forall₂ (fun b (z : ℕ) => b.Contains (z/D)) (indices.map f) (indices.map g) := by
  induction indices with
  | nil => exact .nil
  | cons k _ ih => exact .cons (hb k) ih

/-- The final row test uses its semantic scale and has no assumptions about
the behavior of the polynomial at sample points between rational marks. -/
theorem row_not_splits {n : ℕ} {E : ℕ → ℕ} {B : ℕ → ℕ → Box} {p q : ℤ} (hq : 0 < q)
    (hb : ∀ k, (B n k).Contains (scaled E n k))
    (ok : let u := jetAt p q ((List.range (n/9+1)).map (B n))
          fails u.value u.first u.second = true) :
    ¬ (polynomial (coefficients n)).Splits := by
  rw [executable_labelled_counts]
  apply not_splits_of_jet hq (D:=(2:ℝ)^E n) (by positivity) _ ok
  exact mapped_boxes hb _

#print axioms step_sound
#print axioms tape_sound
#print axioms checked_prefix
#print axioms jetAt_sound
#print axioms row_not_splits
end MathLab.PhaseNine.Rows
