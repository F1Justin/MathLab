import Prefix
import RoundedBoxes
import Mathlib.Algebra.BigOperators.NatAntidiagonal

/-! Integer enclosures for a signed Graeffe chain. Each coefficient has
its own binary exponent. Only the difference of exponents is used by the
integer checker. The exact polynomial iterates live in the proof. -/
namespace PartitionCounterexample.Rounded
open Polynomial MathLab.PhaseNine

/-! The signed convolution follows from the same polynomial identity
used for descent through a Graeffe step. -/

theorem parts (p : ℝ[X]) :
    ∃ e o : ℝ[X], p = e.comp (X^2) + X * o.comp (X^2) := by
  refine Polynomial.induction_on' p ?_ ?_
  · intro a b ha hb
    obtain ⟨e, o, he⟩ := ha
    obtain ⟨f, g, hf⟩ := hb
    refine ⟨e+f, o+g, ?_⟩
    rw [he, hf, add_comp, add_comp]
    ring
  · intro n a
    rw [← C_mul_X_pow_eq_monomial]
    rcases (show n = 2*(n/2) ∨ n = 2*(n/2)+1 by omega) with h | h
    · refine ⟨C a * X^(n/2), 0, ?_⟩
      rw [mul_comp, C_comp, pow_comp, X_comp, zero_comp, mul_zero,
        add_zero, ← pow_mul, ← h]
    · refine ⟨0, C a * X^(n/2), ?_⟩
      rw [zero_comp, zero_add, mul_comp, C_comp, pow_comp, X_comp, ← pow_mul]
      have he : (X : ℝ[X])^n = X^(2*(n/2)) * X := by rw [← pow_succ, ← h]
      rw [he]
      ring

theorem step_exists (p : ℝ[X]) : ∃ q, Graeffe.Step p q := by
  obtain ⟨e, o, h⟩ := parts p
  exact ⟨_, Graeffe.step_of_parts e o h rfl⟩

theorem coeff_neg_pow (p : ℝ[X]) (m : ℕ) (hm : 0 < m) (i : ℕ) :
    (p.comp (-(X^m))).coeff (m*i) = (-1:ℝ)^i * p.coeff i := by
  refine Polynomial.induction_on' p ?_ ?_
  · intro a b ha hb
    rw [add_comp, coeff_add, coeff_add, ha, hb, mul_add]
  · intro n a
    rw [← C_mul_X_pow_eq_monomial, mul_comp, C_comp, pow_comp, X_comp,
      show -(X^m : ℝ[X]) = C (-1) * X^m by simp, mul_pow, ← map_pow,
      ← pow_mul, ← mul_assoc, ← map_mul, coeff_C_mul, coeff_C_mul,
      coeff_X_pow, coeff_X_pow]
    by_cases h : n = i
    · subst n
      simp [mul_comm]
    · have h' : m*n ≠ m*i := fun hmn => h (Nat.eq_of_mul_eq_mul_left hm hmn)
      simp [Ne.symm h, Ne.symm h']

theorem step_coeff {p q : ℝ[X]} (h : Graeffe.Step p q) (k : ℕ) :
    q.coeff k = (-1:ℝ)^k * ∑ i ∈ Finset.range (2*k+1),
      p.coeff i * ((-1:ℝ)^(2*k-i) * p.coeff (2*k-i)) := by
  unfold Graeffe.Step at h
  have he := congrArg (fun r : ℝ[X] => r.coeff (2*k)) h
  change (p * p.comp (-X)).coeff (2*k) = (q.comp (-(X^2))).coeff (2*k) at he
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun i j => p.coeff i * (p.comp (-X)).coeff j) (2*k),
    coeff_neg_pow q 2 (by decide) k] at he
  have hx (j : ℕ) : (p.comp (-X)).coeff j = (-1:ℝ)^j * p.coeff j := by
    simpa using coeff_neg_pow p 1 (by decide) j
  simp only [hx] at he
  rw [he, Kurtz.sign_cancel]

theorem step_degree {p q : ℝ[X]} {d : ℕ} (h : Graeffe.Step p q)
    (hd : p.natDegree ≤ d) : q.natDegree ≤ d := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro k hk
  rw [step_coeff h]
  apply mul_eq_zero_of_right
  apply Finset.sum_eq_zero
  intro i _
  by_cases hi : d < i
  · rw [coeff_eq_zero_of_natDegree_lt (hd.trans_lt hi), zero_mul]
  · rw [coeff_eq_zero_of_natDegree_lt (show p.natDegree < 2*k-i by omega),
      mul_zero, mul_zero]

/-! A cell (b,e) encloses 2^e times the integer interval b. -/

structure Cell where
  b : Box
  e : ℕ

def Cell.Contains (a : Cell) (x : ℝ) : Prop := a.b.Contains (x / 2^a.e)

def rebase (b : Box) (e s : ℕ) : Box :=
  if e ≤ s then b.roundDiv (2^(s-e))
  else b.mul (Box.point (2^(e-s)))

theorem rebase_sound {b : Box} {x : ℝ} {e : ℕ}
    (h : b.Contains (x / 2^e)) (s : ℕ) :
    (rebase b e s).Contains (x / 2^s) := by
  unfold rebase
  split
  next he =>
    have hu := Box.roundDiv_sound h (show (0:ℤ) < 2^(s-e) from pow_pos zero_lt_two _)
    push_cast at hu
    rw [← div_mul_eq_div_div, ← pow_add, Nat.add_sub_of_le he] at hu
    exact hu
  next he =>
    have hu := Box.mul_sound h (Box.point_sound (2^(e-s)))
    push_cast at hu
    have hp : (2:ℝ)^e = 2^s * 2^(e-s) := by
      rw [← pow_add, Nat.add_sub_of_le (by omega : s ≤ e)]
    rw [hp, div_mul_eq_div_div, div_mul_cancel₀ _ (by positivity)] at hu
    exact hu

def productAt (a b : Cell) (s : ℕ) : Box :=
  rebase (a.b.mul b.b) (a.e + b.e) s

theorem productAt_sound {a b : Cell} {x y : ℝ}
    (ha : a.Contains x) (hb : b.Contains y) (s : ℕ) :
    (productAt a b s).Contains (x*y / 2^s) := by
  unfold Cell.Contains at ha hb
  have h := Box.mul_sound ha hb
  rw [div_mul_div_comm, ← pow_add] at h
  exact rebase_sound h s

def signed (j : ℕ) (b : Box) : Box := if j % 2 = 0 then b else b.neg

theorem signed_sound {b : Box} {x : ℝ} (h : b.Contains x) (j : ℕ) :
    (signed j b).Contains ((-1:ℝ)^j * x) := by
  have hp : (-1:ℝ)^j = (-1:ℝ)^(j%2) := by
    calc
      _ = (-1:ℝ)^(j%2+2*(j/2)) := by rw [Nat.mod_add_div]
      _ = _ := by rw [pow_add, pow_mul]; norm_num
  rw [hp, signed]
  split
  next hj => simpa [hj] using h
  next hj => simpa [show j%2 = 1 by omega] using Box.neg_sound h

def accumulate (f : ℕ → Box) : ℕ → Box
  | 0 => Box.point 0
  | n+1 => (accumulate f n).add (f n)

theorem accumulate_sound {f : ℕ → Box} {v : ℕ → ℝ} {s : ℕ}
    (h : ∀ i, (f i).Contains (v i / 2^s)) (n : ℕ) :
    (accumulate f n).Contains ((∑ i ∈ Finset.range n, v i) / 2^s) := by
  induction n with
  | zero => simpa [accumulate] using Box.point_sound 0
  | succ n ih =>
    rw [accumulate, Finset.sum_range_succ, add_div]
    exact Box.add_sound ih (h n)

abbrev Tape := List Cell

def atIndex (a : Tape) (i : ℕ) : Cell := (a[i]?).getD ⟨Box.point 0, 0⟩

def tabulate (d : ℕ) (f : ℕ → Cell) : Tape :=
  List.ofFn fun i : Fin (d+1) => f i.val

def Encloses (a : Tape) (p : ℝ[X]) (d : ℕ) : Prop :=
  p.natDegree ≤ d ∧ ∀ i, (atIndex a i).Contains (p.coeff i)

theorem tabulate_sound {d : ℕ} {f : ℕ → Cell} {p : ℝ[X]}
    (hd : p.natDegree ≤ d) (h : ∀ i, (f i).Contains (p.coeff i)) :
    Encloses (tabulate d f) p d := by
  refine ⟨hd, ?_⟩
  intro i
  by_cases hi : i < d+1
  · have ht : i < (tabulate d f).length := by simpa [tabulate] using hi
    rw [atIndex, List.getElem?_eq_getElem ht]
    simpa only [tabulate, Option.getD, List.getElem_ofFn] using h i
  · have ht : (tabulate d f).length ≤ i := by simpa [tabulate] using Nat.le_of_not_lt hi
    rw [atIndex, List.getElem?_eq_none ht,
      coeff_eq_zero_of_natDegree_lt (show p.natDegree < i by omega)]
    simp [Cell.Contains, Box.point, Box.Contains]

def diagonal (a : Tape) (k s : ℕ) : Cell :=
  ⟨signed k (accumulate (fun i =>
      signed (2*k-i) (productAt (atIndex a i) (atIndex a (2*k-i)) s)) (2*k+1)), s⟩

theorem diagonal_sound {a : Tape} {d : ℕ} {p q : ℝ[X]}
    (ha : Encloses a p d) (h : Graeffe.Step p q) (k s : ℕ) :
    (diagonal a k s).Contains (q.coeff k) := by
  unfold Cell.Contains diagonal
  dsimp only
  rw [step_coeff h, mul_div_assoc]
  apply signed_sound
  apply accumulate_sound
  intro i
  have hu := signed_sound (productAt_sound (ha.2 i) (ha.2 (2*k-i)) s) (2*k-i)
  rw [← mul_div_assoc, mul_left_comm] at hu
  exact hu

/-- Use the upper endpoint of the middle coefficient to choose a shift.
An inaccurate estimate can cost precision but cannot validate a false gap. -/
def target (bits : ℕ) (a : Cell) : ℕ :=
  2 * (a.e + a.b.hi.natAbs.log2) - bits

def advance (d : ℕ) (a : Tape) (bits : ℕ) : Tape :=
  tabulate d fun k => diagonal a k (target bits (atIndex a k))

theorem advance_sound {a : Tape} {d : ℕ} {p q : ℝ[X]}
    (ha : Encloses a p d) (h : Graeffe.Step p q) (bits : ℕ) :
    Encloses (advance d a bits) q d :=
  tabulate_sound (step_degree h ha.1) (fun i => diagonal_sound ha h i _)

def run (d : ℕ) (a : Tape) (bits : List ℕ) : Tape := bits.foldl (advance d) a

theorem run_sound {d : ℕ} (p : ℕ → ℝ[X])
    (steps : ∀ k, Graeffe.Step (p k) (p (k+1)))
    (bits : List ℕ) (k : ℕ) {a : Tape} (ha : Encloses a (p k) d) :
    Encloses (run d a bits) (p (k + bits.length)) d := by
  induction bits generalizing k a with
  | nil => exact ha
  | cons b bs ih =>
    rw [List.length_cons, show k + (bs.length + 1) = k + 1 + bs.length by omega]
    exact ih (k+1) (advance_sound ha (steps k) b)

/-! Compare the two products at the exponent of the middle square.
The strict comparison is performed only on integer endpoints. -/

def gap (a b c : Cell) : Bool :=
  decide (((Box.point 4).mul (productAt a c (b.e+b.e))).hi < (b.b.mul b.b).lo)

theorem gap_sound {a b c : Cell} {x y z : ℝ} (ha : a.Contains x)
    (hb : b.Contains y) (hc : c.Contains z) (h : gap a b c = true) :
    4*x*z < y^2 := by
  have hZ : ((Box.point 4).mul (productAt a c (b.e+b.e))).hi < (b.b.mul b.b).lo :=
    of_decide_eq_true h
  have hR : (((Box.point 4).mul (productAt a c (b.e+b.e))).hi : ℝ) < (b.b.mul b.b).lo :=
    by exact_mod_cast hZ
  have h4 : (Box.point 4).Contains (4:ℝ) := by simpa using Box.point_sound 4
  have hu := Box.mul_sound h4 (productAt_sound ha hc (b.e+b.e))
  unfold Cell.Contains at hb
  have hl := Box.mul_sound hb hb
  rw [← mul_div_assoc, ← mul_assoc] at hu
  rw [div_mul_div_comm, ← pow_add, ← pow_two] at hl
  exact (div_lt_div_iff_of_pos_right (show (0:ℝ) < 2^(b.e+b.e) from
    pow_pos zero_lt_two _)).mp (hu.2.trans_lt (hR.trans_le hl.1))

def terminal (a : Tape) (d : ℕ) : Bool :=
  (List.range (d+1)).all (fun i => decide (0 < (atIndex a i).b.lo)) &&
  (List.range (d-1)).all (fun i => gap (atIndex a i) (atIndex a (i+1)) (atIndex a (i+2)))

theorem terminal_sound {a : Tape} {p : ℝ[X]} {d : ℕ}
    (ha : Encloses a p d) (h : terminal a d = true) : Kurtz.Strict p.coeff p.natDegree := by
  simp only [terminal, Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at h
  have hd := ha.1
  constructor
  · intro i hi
    have hZ : 0 < (atIndex a i).b.lo := h.1 i (List.mem_range.mpr (by omega))
    have hR : (0:ℝ) < (atIndex a i).b.lo := by exact_mod_cast hZ
    have hp := hR.trans_le (ha.2 i).1
    have hu := (lt_div_iff₀ (show (0:ℝ) < 2^(atIndex a i).e from
      pow_pos zero_lt_two _)).mp hp
    simpa only [zero_mul] using hu
  · intro i hi
    exact gap_sound (ha.2 i) (ha.2 (i+1)) (ha.2 (i+2))
      (h.2 i (List.mem_range.mpr (by omega)))

noncomputable def chain (p : ℝ[X]) : ℕ → ℝ[X]
  | 0 => p
  | k+1 => Classical.choose (step_exists (chain p k))

theorem chain_step (p : ℝ[X]) (k : ℕ) : Graeffe.Step (chain p k) (chain p (k+1)) :=
  Classical.choose_spec (step_exists (chain p k))

theorem certificate {a : Tape} {p : ℝ[X]} {d : ℕ} (bits : List ℕ)
    (ha : Encloses a p d) (h : terminal (run d a bits) d = true)
    (hc : ∀ i, 0 ≤ p.coeff i) (h0 : 0 < p.coeff 0) :
    p.Splits ∧ p.roots.Nodup ∧ ∀ r ∈ p.roots, r < 0 := by
  have hlast := run_sound (chain p) (chain_step p) bits 0 ha
  rw [Nat.zero_add] at hlast
  exact Kurtz.simple_negative_certificate (chain p) bits.length
    (fun k _ => chain_step p k) (terminal_sound hlast h) hc h0

/-! Start from the original integer polynomial, rounding independently at
each index. The schedule can be chosen separately for each partition row. -/

def initialCell (keep v : ℕ) : Cell :=
  let s := v.log2 - keep
  ⟨(Box.point v).roundDiv (2^s), s⟩

theorem initialCell_sound (keep v : ℕ) : (initialCell keep v).Contains (v:ℝ) := by
  have h := Box.roundDiv_sound (Box.point_sound v)
    (show (0:ℤ) < 2^(v.log2-keep) from pow_pos zero_lt_two _)
  push_cast at h
  exact h

def initial (cs : List ℕ) (keep : ℕ) : Tape :=
  tabulate (cs.length-1) fun i => initialCell keep (Prefix.entry cs i)

theorem initial_sound (cs : List ℕ) (keep : ℕ) :
    Encloses (initial cs keep) (polynomial cs) (cs.length-1) := by
  apply tabulate_sound (Prefix.degree_bound cs)
  intro i
  rw [Prefix.coeff_entry]
  exact initialCell_sound keep _

def check (cs : List ℕ) (keep : ℕ) (bits : List ℕ) : Bool :=
  decide (0 < Prefix.entry cs 0) &&
  terminal (run (cs.length-1) (initial cs keep) bits) (cs.length-1)

theorem check_sound {cs : List ℕ} {keep : ℕ} {bits : List ℕ}
    (h : check cs keep bits = true) :
    let p := polynomial cs
    p.Splits ∧ p.roots.Nodup ∧ ∀ r ∈ p.roots, r < 0 := by
  simp only [check, Bool.and_eq_true, decide_eq_true_eq] at h
  refine certificate bits (initial_sound cs keep) h.2 ?_ ?_
  · intro i
    rw [Prefix.coeff_entry]
    exact Nat.cast_nonneg _
  · rw [Prefix.coeff_entry]
    exact_mod_cast h.1

def checkRows (start count keep : ℕ) (bits : ℕ → List ℕ) : Bool :=
  (List.range count).all fun i => check (coefficients (start+i)) keep (bits (start+i))

theorem checkRows_sound {start count keep : ℕ} {bits : ℕ → List ℕ}
    (h : checkRows start count keep bits = true)
    (n : ℕ) (lo : start ≤ n) (hi : n < start+count) :
    let p := polynomial (coefficients n)
    p.Splits ∧ p.roots.Nodup ∧ ∀ r ∈ p.roots, r < 0 := by
  unfold checkRows at h
  have hn := List.all_eq_true.mp h (n-start) (List.mem_range.mpr (by omega))
  rw [Nat.add_sub_of_le lo] at hn
  exact check_sound hn

set_option maxRecDepth 100000 in
set_option maxHeartbeats 10000000 in
/-- One squaring with a 32-bit target. The original constant term already
needs a strict enclosure, so this test exercises outward rounding. -/
theorem row36_check :
    let c := atIndex (initial (coefficients 36) 32) 0
    c.b.lo < c.b.hi ∧ checkRows 36 1 32 (fun _ => [32]) = true := by
  decide +kernel

theorem row36 :
    let p := polynomial (coefficients 36)
    p.Splits ∧ p.roots.Nodup ∧ ∀ r ∈ p.roots, r < 0 :=
  checkRows_sound row36_check.2 36 le_rfl (by decide)

#print axioms step_coeff
#print axioms rebase_sound
#print axioms advance_sound
#print axioms run_sound
#print axioms terminal_sound
#print axioms certificate
#print axioms check_sound
#print axioms checkRows_sound
#print axioms row36_check
#print axioms row36
end PartitionCounterexample.Rounded
