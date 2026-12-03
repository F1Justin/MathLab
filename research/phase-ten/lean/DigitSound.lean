import ConvolutionPackets
import PackedDigits

namespace MathLab.PhaseTen.Digits
open MathLab.PhaseNine.Packed MathLab.PhaseTen.Packets

def signed (w : ℕ) (xs : List ℤ) : ℤ :=
  xs.foldr (fun z acc => (2^w : ℤ)*acc+z) 0

def constantWord (w n bias : ℕ) : ℕ :=
  pack w (List.replicate n ()) (fun _ => bias)

theorem constant_pack (w bias : ℕ) {α : Type*} (xs : List α) :
    pack w xs (fun _ => bias) = constantWord w xs.length bias := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change 2^w * pack w xs (fun _ => bias) + bias =
      2^w * constantWord w xs.length bias + bias
    rw [ih]

theorem pad_signed (w bias : ℕ) (xs : List ℤ)
    (guard : ∀ z ∈ xs, 0 ≤ z+(bias : ℤ)) :
    ((pack w xs (fun z => (z+(bias : ℤ)).toNat) : ℕ) : ℤ) =
      signed w xs + (pack w xs (fun _ => bias) : ℕ) := by
  induction xs with
  | nil => rfl
  | cons z xs ih =>
    have hz := Int.toNat_of_nonneg (guard z (List.mem_cons_self ..))
    have ht := ih (fun x hx => guard x (List.mem_cons_of_mem _ hx))
    simp only [pack,List.foldr_cons,signed,Nat.cast_add,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat] at *
    rw [ht,hz]
    ring

/-- A mask whose selected digit is at least the bias forces the signed
coefficient at that index to be nonnegative. All digits are carry free. -/
theorem selected_nonneg (w bias mask : ℕ) (xs : List ℤ)
    (guard : ∀ z ∈ xs, 0 ≤ z+(bias : ℤ) ∧ (z+(bias : ℤ)).toNat < 2^w)
    (i : Fin xs.length) (selected : bias ≤ digit w i mask)
    (test : (signed w xs + (constantWord w xs.length bias : ℕ)).toNat &&& mask = mask) :
    0 ≤ xs.get i := by
  have h := pad_signed w bias xs (fun z hz => (guard z hz).1)
  rw [constant_pack w bias xs] at h
  rw [← h, Int.toNat_natCast] at test
  have eq := congrArg (digit w i) test
  rw [digit_and, digit_pack w xs _ (fun z hz => (guard z hz).2) i] at eq
  have bound : bias ≤ (xs.get i+(bias:ℤ)).toNat := calc
    bias ≤ digit w i mask := selected
    _ = (xs.get i+(bias:ℤ)).toNat &&& digit w i mask := eq.symm
    _ ≤ _ := Nat.and_le_left
  have hz := (guard (xs.get i) (List.get_mem xs i)).1
  omega

def half : ℕ := 1 <<< (width-1)
def maskWord (start count : ℕ) := bits count <<< (width*(length+start))

set_option maxRecDepth 4096
set_option exponentiation.threshold 3100000

private theorem padding192 : constantWord width (3*length) half = bits (3*length) := by
  decide +kernel

private def maskOK (start count : ℕ) :=
  (List.range count).all (fun j => decide (half ≤ digit width (length+start+j) (maskWord start count)))

private theorem actual_masks : maskOK 0 64 = true ∧ maskOK 1 63 = true ∧ maskOK 0 53 = true := by
  decide +kernel

theorem middle_sound (value : ℤ) (xs : List ℤ) (start count j : ℕ)
    (size : xs.length = 3*length) (repr : value = signed width xs)
    (guard : ∀ z ∈ xs, 0 ≤ z+(half : ℤ) ∧ (z+(half : ℤ)).toNat < 2^width)
    (kind : (start=0 ∧ count=64) ∨ (start=1 ∧ count=63) ∨ (start=0 ∧ count=53))
    (hj : j < count) (hi : length+start+j < xs.length)
    (test : middleNonneg value start count = true) :
    0 ≤ xs.get ⟨length+start+j,hi⟩ := by
  have ok : maskOK start count = true := by
    rcases kind with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · exact actual_masks.1
    · exact actual_masks.2.1
    · exact actual_masks.2.2
  have sel := (List.all_eq_true.mp ok) j (List.mem_range.mpr hj)
  apply selected_nonneg width half (maskWord start count) xs guard ⟨_,hi⟩ (of_decide_eq_true sel)
  rw [size,padding192,← repr]
  simpa [middleNonneg,maskWord] using test

#print axioms selected_nonneg
#print axioms middle_sound
end MathLab.PhaseTen.Digits
