import Mathlib.Data.Nat.Bits
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Base-\(2^W\) arithmetic for packing row coefficients into one integer.
The three mechanisms are the index multiplier, digit projection, and
rounding several independent nonnegative lanes in a single right shift. -/
namespace MathLab.PhaseNine.Packed

def pack {α : Type*} (w : ℕ) (xs : List α) (f : α → ℕ) : ℕ :=
  xs.foldr (fun i z => 2^w*z+f i) 0

theorem pack_add {α : Type*} (w : ℕ) (xs : List α) (f g : α → ℕ) :
    pack w xs f + pack w xs g = pack w xs (fun i => f i+g i) := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [pack,List.foldr_cons] at *; rw [← ih]; ring

theorem pack_scale {α : Type*} (w a : ℕ) (xs : List α) (f : α → ℕ) :
    a*pack w xs f = pack w xs (fun i => a*f i) := by
  induction xs with
  | nil => simp [pack]
  | cons x xs ih => simp only [pack,List.foldr_cons] at *; rw [← ih]; ring

private theorem andJoined (w lo a ro b : ℕ) (hl : lo < 2^w) (hr : ro < 2^w) :
    (2^w*a+lo) &&& (2^w*b+ro) = 2^w*(a &&& b)+(lo &&& ro) := by
  apply Nat.eq_of_testBit_eq
  intro t
  have hlr : lo &&& ro < 2^w := lt_of_le_of_lt (Nat.and_le_left ..) hl
  rw [Nat.testBit_and, Nat.testBit_two_pow_mul_add a hl, Nat.testBit_two_pow_mul_add b hr,
      Nat.testBit_two_pow_mul_add (a &&& b) hlr]
  by_cases ht : t < w <;> simp [ht,Nat.testBit_and]

theorem select_lanes {α : Type*} (w : ℕ) (xs : List α) (f : α → ℕ) (keep : α → Bool)
    (bound : ∀ i ∈ xs, f i < 2^w) :
    pack w xs f &&& pack w xs (fun i => if keep i then 2^w-1 else 0) =
    pack w xs (fun i => if keep i then f i else 0) := by
  induction xs with
  | nil => simp [pack]
  | cons x xs ih =>
    have h := bound x (List.mem_cons_self ..)
    have hm : (if keep x then 2^w-1 else 0) < 2^w := by
      have hpos := Nat.two_pow_pos w
      split <;> omega
    simp only [pack, List.foldr_cons] at *
    rw [andJoined w _ _ _ _ h hm, ih (fun i hi => bound i (List.mem_cons_of_mem _ hi))]
    cases ek : keep x <;> simp [Nat.and_two_pow_sub_one_eq_mod, Nat.mod_eq_of_lt h]

private theorem bitSum (k l : ℕ) :
    (∑ b ∈ Finset.range l, if k.testBit b then 2^b else 0) = k%2^l := by
  induction l with
  | zero => simp only [Finset.sum_range_zero, Nat.pow_zero, Nat.mod_one]
  | succ l ih =>
    rw [Finset.sum_range_succ, ih, Nat.mod_pow_succ, Nat.testBit_eq_decide_div_mod_eq]
    have ht := Nat.mod_lt (k/2^l) (by decide : 0<2)
    by_cases h : k/2^l%2=1
    · simp [h]
    · have hz : k/2^l%2=0 := by omega
      simp [hz]

private theorem pack_zero {α : Type*} (w : ℕ) (xs : List α) : pack w xs (fun _ => 0) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change 2^w*pack w xs (fun _ => 0) + 0 = 0
    rw [ih, Nat.mul_zero]

private theorem pack_congr {α : Type*} (w : ℕ) (xs : List α) {f g : α → ℕ}
    (h : ∀ i ∈ xs, f i = g i) : pack w xs f = pack w xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change 2^w*pack w xs f + f x = 2^w*pack w xs g + g x
    rw [h x (List.mem_cons_self ..), ih (fun i hi => h i (List.mem_cons_of_mem _ hi))]

private theorem sum_packed {α : Type*} (w : ℕ) (xs : List α) (l : ℕ)
    (f : ℕ → α → ℕ) :
    (∑ b ∈ Finset.range l, pack w xs (f b)) = pack w xs (fun i => ∑ b ∈ Finset.range l, f b i) := by
  induction l with
  | zero => simp [pack_zero]
  | succ l ih => simp only [Finset.sum_range_succ, ih, pack_add]

/-- A binary decomposition of the block-count index multiplies all
coefficients at once. This is an equality of the whole packed integer. -/
theorem index_multiplier (w l : ℕ) (xs : List ℕ) (f : ℕ → ℕ)
    (hf : ∀ i ∈ xs, f i < 2^w) (hi : ∀ i ∈ xs, i<2^l) :
    (∑ b ∈ Finset.range l, 2^b *
      (pack w xs f &&& pack w xs (fun i => if i.testBit b then 2^w-1 else 0))) =
    pack w xs (fun i => i*f i) := by
  simp only [select_lanes w xs f _ hf, pack_scale, sum_packed]
  apply pack_congr
  intro i him
  calc
    _ = ∑ b ∈ Finset.range l, (if i.testBit b then 2^b else 0)*f i := by
      apply Finset.sum_congr rfl
      intro b _
      cases i.testBit b <;> simp
    _ = _ := by rw [← Finset.sum_mul, bitSum, Nat.mod_eq_of_lt (hi i him)]

def digit (w i x : ℕ) := (x >>> (w*i)) % 2^w

private theorem digit_bit (w i x j : ℕ) :
    (digit w i x).testBit j = (decide (j<w) && x.testBit (w*i+j)) := by
  simp only [digit, Nat.testBit_mod_two_pow, Nat.testBit_shiftRight]

theorem digit_and (w i x m : ℕ) :
    digit w i (x &&& m) = digit w i x &&& digit w i m := by
  apply Nat.eq_of_testBit_eq
  intro j
  simp only [digit_bit, Nat.testBit_and]
  by_cases h : j<w <;> simp [h]

/-- The low payload bits of a lane after a global shift come exclusively
from that same lane whenever its payload and the shift fit in the width. -/
theorem outward_shift (w i x m shift payload : ℕ) (fits : payload+shift≤w)
    (mask : digit w i m = 2^payload-1) :
    digit w i ((x >>> shift) &&& m) = ((digit w i x) >>> shift)%2^payload := by
  rw [digit_and, mask, Nat.and_two_pow_sub_one_eq_mod]
  apply Nat.eq_of_testBit_eq
  intro j
  simp only [Nat.testBit_mod_two_pow, Nat.testBit_shiftRight, digit_bit]
  by_cases h : j < payload
  · have h1 : j<w := by omega
    have h2 : shift+j<w := by omega
    simp [h,h1,h2,Nat.add_comm,Nat.add_assoc]
  · simp [h]

private theorem digit_head (w a x : ℕ) (hx : x < 2^w) :
    digit w 0 (2^w*a+x) = x := by
  simp [digit, Nat.add_mod, Nat.mod_eq_of_lt hx]

private theorem digit_tail (w i a x : ℕ) (hx : x < 2^w) :
    digit w (i+1) (2^w*a+x) = digit w i a := by
  apply Nat.eq_of_testBit_eq
  intro t
  rw [digit_bit, digit_bit, Nat.testBit_two_pow_mul_add a hx]
  have h : ¬ w*(i+1)+t<w := by rw [Nat.mul_succ]; omega
  have e : w*(i+1)+t-w=w*i+t := by rw [Nat.mul_succ]; omega
  simp [h,e]

theorem digit_pack {α : Type*} (w : ℕ) (xs : List α) (f : α → ℕ)
    (hf : ∀ x ∈ xs, f x < 2^w) (i : Fin xs.length) :
    digit w i (pack w xs f) = f (xs.get i) := by
  induction xs with
  | nil => exact Fin.elim0 i
  | cons a xs ih =>
    rcases i with ⟨i,hi⟩
    cases i with
    | zero => exact digit_head w _ _ (hf a (List.mem_cons_self ..))
    | succ i =>
      have hi' : i < xs.length := Nat.lt_of_succ_lt_succ hi
      change digit w (i+1) (2^w*pack w xs f+f a) = f (xs.get ⟨i,hi'⟩)
      rw [digit_tail w i _ _ (hf a (List.mem_cons_self ..))]
      exact ih (fun x hx => hf x (List.mem_cons_of_mem _ hx)) ⟨i,hi'⟩

/-- This one packet sum and mask returns every exact outward-rounded digit.
For floor use `bias=0`. For ceiling use `bias=2^shift-1`. The two hypotheses
are the carry guard before shifting and the absence of payload overflow. -/
theorem rounded_packet {α : Type*} (xs : List α) (w payload shift bias : ℕ)
    (f : α → ℕ) (fits : payload+shift≤w)
    (carry : ∀ x ∈ xs, f x+bias < 2^w)
    (capacity : ∀ x ∈ xs, (f x+bias) >>> shift < 2^payload) (i : Fin xs.length) :
    digit w i (((pack w xs f + bias*pack w xs (fun _ => 1)) >>> shift) &&&
        pack w xs (fun _ => 2^payload-1)) = (f (xs.get i)+bias) >>> shift := by
  have hpow : 2^payload ≤ 2^w := Nat.pow_le_pow_right (by decide) (by omega)
  have hmask : ∀ _x ∈ xs, 2^payload-1 < 2^w := by
    intro x _
    have hpos := Nat.two_pow_pos payload
    omega
  rw [pack_scale,pack_add]
  simp only [Nat.mul_one]
  rw [outward_shift _ _ _ _ _ _ fits (digit_pack w xs _ hmask i), digit_pack w xs _ carry i,
      Nat.mod_eq_of_lt (capacity _ (List.get_mem xs i))]

private theorem high_strip (w q v : ℕ) (fit : q≤w) (bound : v<2^w)
    (zero : v &&& (2^w-2^q) = 0) : v<2^q := by
  have hp : 2^q*2^(w-q)=2^w := by rw [← pow_add, Nat.add_sub_of_le fit]
  have hm : 2^w-2^q=2^q*(2^(w-q)-1)+0 := by simp [Nat.mul_sub, hp]
  have hq := Nat.two_pow_pos q
  have hs : v/2^q < 2^(w-q) := by
    apply (Nat.div_lt_iff_lt_mul hq).mpr
    rwa [Nat.mul_comm, hp]
  have hmod := Nat.mod_lt v hq
  have he := Nat.div_add_mod v (2^q)
  rw [← he, hm, andJoined q _ _ _ _ hmod hq, Nat.and_two_pow_sub_one_eq_mod,
      Nat.mod_eq_of_lt hs, Nat.and_zero, Nat.add_zero] at zero
  have hv : v/2^q=0 := (Nat.mul_eq_zero.mp zero).resolve_left (by omega)
  simp only [hv, Nat.mul_zero, Nat.zero_add] at he
  exact he ▸ hmod

/-- A single zero guard packet certifies every payload bound. -/
theorem guarded_round {α : Type*} (xs : List α) (w payload shift bias : ℕ)
    (f : α → ℕ) (fits : payload+shift≤w)
    (carry : ∀ x ∈ xs, f x+bias < 2^w)
    (zero : pack w xs (fun x => f x+bias) &&&
      pack w xs (fun _ => 2^w-2^(payload+shift)) = 0) (i : Fin xs.length) :
    digit w i (((pack w xs f+bias*pack w xs (fun _ => 1)) >>> shift) &&&
      pack w xs (fun _ => 2^payload-1)) = (f (xs.get i)+bias) >>> shift := by
  apply rounded_packet xs w payload shift bias f fits carry _ i
  intro x hx
  obtain ⟨j,hj⟩ := List.get_of_mem hx
  have hpow := Nat.two_pow_pos (payload+shift)
  have maskBound : ∀ _x ∈ xs, 2^w-2^(payload+shift)<2^w := by
    intro _ _
    have := Nat.two_pow_pos w
    omega
  have z := congrArg (digit w j) zero
  rw [digit_and, digit_pack w xs _ carry j, digit_pack w xs _ maskBound j, hj] at z
  have hl := high_strip w (payload+shift) (f x+bias) fits (carry x hx) (by simpa [digit] using z)
  rw [Nat.shiftRight_eq_div_pow]
  apply (Nat.div_lt_iff_lt_mul (Nat.two_pow_pos shift)).mpr
  rwa [← pow_add]

private theorem pack_append {α : Type*} (w : ℕ) (xs ys : List α) (f : α → ℕ) :
    pack w (xs++ys) f = pack w xs f + 2^(w*xs.length)*pack w ys f := by
  induction xs with
  | nil => simp [pack]
  | cons x xs ih =>
    change 2^w*pack w (xs++ys) f+f x =
      2^w*pack w xs f+f x+2^(w*(xs.length+1))*pack w ys f
    rw [ih,Nat.mul_succ,pow_add]
    ring

private theorem pack_range_succ (w n : ℕ) (f : ℕ → ℕ) :
    pack w (List.range (n+1)) f = pack w (List.range n) f + 2^(w*n)*f n := by
  rw [List.range_succ, pack_append]
  simp [pack]

/-- A one-lane left shift inserts the zero coefficient for an impossible
new marked block. A zero final input lane prevents any top-end loss. -/
theorem mark_shift (w n : ℕ) (f : ℕ → ℕ) (pad : f n=0) :
    2^w*pack w (List.range (n+1)) f =
    pack w (List.range (n+1)) (fun k => if k=0 then 0 else f (k-1)) := by
  have aux : ∀ m, 2^w*pack w (List.range m) f =
      pack w (List.range (m+1)) (fun k => if k=0 then 0 else f (k-1)) := by
    intro m
    induction m with
    | zero => simp [pack]
    | succ m ih =>
      rw [pack_range_succ w (m+1), ← ih, pack_range_succ w m f, Nat.mul_succ, pow_add]
      simp only [Nat.add_eq_zero_iff, Nat.one_ne_zero, and_false, ite_false, Nat.add_sub_cancel]
      ring
  rw [pack_range_succ w n f, pad, Nat.mul_zero, Nat.add_zero]
  exact aux n

def indexedWord (w levels : ℕ) (xs : List ℕ) (f : ℕ → ℕ) :=
  pack w xs f + ∑ b ∈ Finset.range levels, 2^b *
    (pack w xs f &&& pack w xs (fun i => if i.testBit b then 2^w-1 else 0))

def numerator (weight : ℕ → ℕ) (old : ℕ → ℕ → ℕ) (k : ℕ) :=
  weight 0*((k+1)*old 0 k) + (∑ j ∈ Finset.range 7, weight (j+1)*old (j+1) k) +
    weight 8*(if k=0 then 0 else old 8 (k-1))

/-- All nine rows enter their correctly indexed lanes, including the new
marked block from the ninth predecessor. `weight h` already includes its
binomial factor and the exact alignment of the dyadic scales. -/
theorem nine_numerator (w levels n : ℕ) (weight : ℕ → ℕ) (old : ℕ → ℕ → ℕ)
    (input : ∀ i ∈ List.range (n+1), old 0 i < 2^w) (length : n<2^levels)
    (pad : old 8 n = 0) :
    let xs := List.range (n+1)
    weight 0*indexedWord w levels xs (old 0) +
      (∑ j ∈ Finset.range 7, weight (j+1)*pack w xs (old (j+1))) +
      weight 8*(2^w*pack w xs (old 8)) = pack w xs (numerator weight old) := by
  dsimp only
  have indices : ∀ i ∈ List.range (n+1), i<2^levels := by
    intro i hi
    exact lt_of_le_of_lt (Nat.lt_succ_iff.mp (List.mem_range.mp hi)) length
  rw [indexedWord, index_multiplier w levels _ _ input indices, pack_add,
      mark_shift w n _ pad]
  simp only [pack_scale, sum_packed, pack_add]
  apply pack_congr
  intro k _
  unfold numerator
  ring

#print axioms select_lanes
#print axioms index_multiplier
#print axioms outward_shift
#print axioms digit_pack
#print axioms rounded_packet
#print axioms guarded_round
#print axioms nine_numerator
end MathLab.PhaseNine.Packed
