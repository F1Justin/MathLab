module

public import PathDeletion
public import ContinuousFamilies

@[expose] public section

/-!
# Tuning the two halves of a forbidden path

The constant terms are prescribed by a single positive parameter t.
The endpoints have negative activity -ratio m t, all other vertices
have activity t². Hence the two half paths vanish together at zero,
but removing one more vertex gives equal, nonzero constants.
-/

noncomputable section
open Polynomial Finset
namespace InducedPaths

def continuant (u x : ℝ) : ℕ → ℝ
  | 0 => 1
  | 1 => 1 + u
  | n + 2 => continuant u x (n+1) + x * continuant u x n

def base (x : ℝ) : ℕ → ℝ
  | 0 => 1
  | 1 => 1
  | n + 2 => base x (n+1) + x * base x n

theorem base_pos {x : ℝ} (hx : 0 ≤ x) (n : ℕ) : 0 < base x n := by
  induction n using Nat.twoStepInduction with
  | zero => exact zero_lt_one
  | one => exact zero_lt_one
  | more n h k =>
    rw [base]
    exact add_pos_of_pos_of_nonneg k (mul_nonneg hx h.le)

theorem base_cont (n : ℕ) : Continuous (fun x => base x n) := by
  induction n using Nat.twoStepInduction with
  | zero => exact continuous_const
  | one => exact continuous_const
  | more n h k =>
    simp only [base]
    exact k.add (continuous_id.mul h)

@[simp] theorem base_zero (n : ℕ) : base 0 n = 1 := by
  induction n using Nat.twoStepInduction with
  | zero => rfl
  | one => rfl
  | more n _ k => rw [base, k, zero_mul, add_zero]

theorem continuant_base (u x : ℝ) (m : ℕ) :
    continuant u x (m+1) = base x (m+1) + u * base x m := by
  induction m using Nat.twoStepInduction with
  | zero => simp [continuant, base]
  | one => simp [continuant, base]; ring
  | more m h k =>
    rw [continuant, k, h]
    have e₁ : base x (m+2+1) = base x (m+2) + x * base x (m+1) := by rw [base]
    have e₂ : base x (m+2) = base x (m+1) + x * base x m := by rw [base]
    rw [e₁, e₂]
    ring

theorem continuant_previous {x u : ℝ} (hx : 0 < x) (m : ℕ)
    (h : continuant u x (m+1) = 0) : continuant u x m ≠ 0 := by
  induction m with
  | zero => exact one_ne_zero
  | succ m ih =>
    intro hz
    rw [continuant, hz, zero_add] at h
    exact mul_ne_zero hx.ne' (ih hz) h

def ratio (m : ℕ) (t : ℝ) := base (t^2) (m+1) / base (t^2) m

theorem ratio_pos (m : ℕ) (t : ℝ) : 0 < ratio m t :=
  div_pos (base_pos (sq_nonneg _) _) (base_pos (sq_nonneg _) _)

theorem ratio_cont (m : ℕ) : Continuous (ratio m) := by
  have hsq : Continuous (fun t : ℝ => t^2) := continuous_id.pow _
  exact ((base_cont (m+1)).comp hsq).div ((base_cont m).comp hsq)
    (fun t => (base_pos (sq_nonneg t) m).ne')

@[simp] theorem ratio_zero (m : ℕ) : ratio m 0 = 1 := by simp [ratio]

theorem ratio_root (m : ℕ) (t : ℝ) : continuant (-(ratio m t)) (t^2) (m+1) = 0 := by
  rw [continuant_base, ratio, neg_mul, div_mul_cancel₀ _ (base_pos (sq_nonneg _) _).ne',
    add_neg_cancel]

variable {V : Type*} {G : SimpleGraph V} {p : ℕ → V} {n m : ℕ}

theorem Induced.initial (hp : Induced G p n) {k : ℕ} (hk : k ≤ n) : Induced G p k :=
  ⟨fun i j hi hj => hp.1 i j (hi.trans hk) (hj.trans hk),
    fun i j hi hj => hp.2 i j (hi.trans hk) (hj.trans hk)⟩

variable [DecidableEq V]

theorem Induced.front_constant (hp : Induced G p n) (w : V → ℝ[X])
    (k : ℕ) (hk : k ≤ n+1) {u x : ℝ} (he : (w (p 0)).coeff 0 = u)
    (hi : ∀ i, 0 < i → i < k → (w (p i)).coeff 0 = x) :
    (indSum G (front p k) w).coeff 0 = continuant u x k := by
  induction k using Nat.twoStepInduction with
  | zero => simp [indSum_empty, continuant]
  | one =>
    rw [front_one, indSum_singleton, coeff_add, he]
    simp [continuant]
  | more k h h' =>
    rw [(hp.initial (show k+1 ≤ n by omega)).end_recurrence, coeff_add, mul_coeff_zero,
      hi (k+1) (by omega) (by omega), h' (by omega) (fun _ hh hk' => hi _ hh (by omega)),
      h (by omega) (fun _ hh hk' => hi _ hh (by omega)), continuant]

/-- Prescribing the first two rows of coefficients of an affine activity. -/
def tuned (p : ℕ → V) (m : ℕ) (a : V → ℝ) (t : ℝ) (v : V) : ℝ :=
  if v = p 0 ∨ v = p (2*m+2) then -(ratio m t) / a v else t^2 / a v

theorem tuned_cont (p : ℕ → V) (m : ℕ) (a : V → ℝ) (v : V) :
    Continuous (fun t => tuned p m a t v) := by
  unfold tuned
  by_cases h : v = p 0 ∨ v = p (2*m+2)
  · simp only [ite_eq_left h]
    exact (ratio_cont m).neg.div_const _
  · simp only [ite_eq_right h]
    exact (continuous_id.pow _).div_const _

def activities (p : ℕ → V) (m : ℕ) (a d : V → ℝ) (t : ℝ) : V → ℝ[X] :=
  scaled (tuned p m a t) (fun v => linePoly (a v) (d v))

theorem activities_cont (G : SimpleGraph V) (p : ℕ → V) (m : ℕ) (a d : V → ℝ)
    (W : Finset V) : CoeffCont (fun t => indSum G W (activities p m a d t)) :=
  coeffCont_indSum G W _ (fun v => (coeffCont_C (tuned_cont p m a v)).mul
    (coeffCont_const (linePoly (a v) (d v))))

/-- Row assumptions in a half path, listed from its true endpoint. -/
structure HalfData (G : SimpleGraph V) (p : ℕ → V) (m : ℕ) (a d : V → ℝ) : Prop where
  path : Induced G p (2*m+2)
  left : a (p 0) < 0
  slope : 0 < d (p 0)
  inside : ∀ i, 0 < i → i < 2*m+2 → 0 < a (p i)

variable {a d : V → ℝ}

theorem HalfData.constants (h : HalfData G p m a d) (t : ℝ) {k : ℕ} (hk : k ≤ m+1) :
    (indSum G (front p k) (activities p m a d t)).coeff 0 =
      continuant (-ratio m t) (t^2) k := by
  apply h.path.front_constant _ k (by omega)
  · simp only [activities, scaled, coeff_C_mul, linePoly_zero, tuned]
    exact div_mul_cancel₀ _ h.left.ne
  · intro i hi hi'
    have hn : ¬(p i = p 0 ∨ p i = p (2*m+2)) := by
      rintro (he | he)
      · have := h.path.1 i 0 (by omega) (by omega) he
        omega
      · have := h.path.1 i (2*m+2) (by omega) le_rfl he
        omega
    simp only [activities, scaled, coeff_C_mul, linePoly_zero, tuned, ite_eq_right hn]
    exact div_mul_cancel₀ _ (h.inside i hi (by omega)).ne'

theorem HalfData.derivative_zero (h : HalfData G p m a d) :
    0 < (indSum G (front p (m+1)) (activities p m a d 0)).coeff 1 := by
  have hsub : ({p 0} : Finset V) ⊆ front p (m+1) :=
    singleton_subset_iff.mpr (mem_front.mpr ⟨0, by omega, rfl⟩)
  have hz (x : V) (hx : x ∈ front p (m+1)) (hne : x ∉ ({p 0} : Finset V)) :
      activities p m a d 0 x = 0 := by
    obtain ⟨i, hi, rfl⟩ := mem_front.mp hx
    have hn : ¬(p i = p 0 ∨ p i = p (2*m+2)) := by
      rintro (he | he)
      · exact hne (mem_singleton.mpr he)
      · have := h.path.1 i (2*m+2) (by omega) le_rfl he
        omega
    simp [activities, scaled, tuned, hn]
  rw [indSum_on G hsub _ hz, indSum_singleton, coeff_add]
  have ha : 0 < -(ratio m 0) / a (p 0) :=
    div_pos_of_neg_of_neg (neg_neg_of_pos (ratio_pos _ _)) h.left
  simpa [activities, scaled, tuned, coeff_C_mul, coeff_one] using mul_pos ha h.slope

end InducedPaths
