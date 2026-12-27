module

public import Laguerre
public import Independence
public import Mathlib.Topology.Order.DenselyOrdered

@[expose] public section

/-!
# Passing a coefficient inequality to an induced subgraph

All perturbations are ordinary real parameters. We need continuity of
individual coefficients, never continuity of an ordering of roots.
-/

noncomputable section
open Polynomial Finset
namespace InducedPaths

def CoeffCont (p : ℝ → ℝ[X]) : Prop :=
  ∀ k : ℕ, Continuous (fun t => (p t).coeff k)

variable {p q : ℝ → ℝ[X]} {V : Type*}

theorem coeffCont_const (a : ℝ[X]) : CoeffCont (fun _ => a) :=
  fun _ => continuous_const

theorem coeffCont_C {f : ℝ → ℝ} (hf : Continuous f) : CoeffCont (fun t => C (f t)) := by
  intro k
  by_cases h : k = 0
  · simpa [h] using hf
  · simp only [coeff_C, ite_eq_right h]
    exact continuous_const

theorem CoeffCont.add (hp : CoeffCont p) (hq : CoeffCont q) :
    CoeffCont (fun t => p t + q t) := by
  intro k
  simp only [coeff_add]
  exact (hp k).add (hq k)

theorem CoeffCont.mul (hp : CoeffCont p) (hq : CoeffCont q) :
    CoeffCont (fun t => p t * q t) := by
  intro k
  simp only [coeff_mul]
  exact continuous_finsetSum _ (fun i _ => (hp i.1).mul (hq i.2))

theorem CoeffCont.pow (hp : CoeffCont p) (n : ℕ) : CoeffCont (fun t => (p t)^n) := by
  induction n with
  | zero => simp only [pow_zero]; exact coeffCont_const _
  | succ n ih =>
    simp only [pow_succ]
    exact ih.mul hp

theorem coeffCont_weight (w : ℝ → V → ℝ[X]) (hw : ∀ v, CoeffCont (fun t => w t v))
    (A : Finset V) : CoeffCont (fun t => weight (w t) A) := by
  classical
  induction A using Finset.induction_on with
  | empty => simp only [weight, prod_empty]; exact coeffCont_const _
  | @insert v A hv ih =>
    simp only [weight, prod_insert hv]
    exact (hw v).mul ih

theorem coeffCont_indSum (G : SimpleGraph V) (W : Finset V)
    (w : ℝ → V → ℝ[X]) (hw : ∀ v, CoeffCont (fun t => w t v)) :
    CoeffCont (fun t => indSum G W (w t)) := by
  intro k
  simp only [indSum, finsetSum_coeff]
  exact continuous_finsetSum _ (fun A _ => coeffCont_weight w hw A k)

theorem coeffCont_homSum (G : SimpleGraph V) (W : Finset V) (hp : CoeffCont p)
    (w : ℝ → V → ℝ[X]) (hw : ∀ v, CoeffCont (fun t => w t v)) :
    CoeffCont (fun t => homSum G W (p t) (w t)) := by
  intro k
  simp only [homSum, finsetSum_coeff]
  exact continuous_finsetSum _ (fun A _ =>
    ((hp.pow (rank G W - A.card)).mul (coeffCont_weight w hw A)) k)

theorem CoeffCont.lag (hp : CoeffCont p) : Continuous (fun t => InducedPaths.lag (p t)) :=
  ((hp 1).pow 2).sub ((continuous_const.mul (hp 0)).mul (hp 2))

theorem CoeffCont.limit_nonneg (hp : CoeffCont p)
    (h : ∀ t, 0 < t → 0 ≤ InducedPaths.lag (p t)) : 0 ≤ InducedPaths.lag (p 0) := by
  have hsub : Set.Ioi (0 : ℝ) ⊆ {t | 0 ≤ InducedPaths.lag (p t)} := fun _ ht => h _ ht
  have hcl := closure_minimal hsub (isClosed_le continuous_const hp.lag)
  rw [closure_Ioi] at hcl
  exact hcl (show (0 : ℝ) ∈ Set.Ici 0 by simp)

theorem simultaneous_positive {f g : ℝ → ℝ} (hf : Continuous f) (hg : Continuous g)
    (hf₀ : 0 < f 0) (hg₀ : 0 < g 0) : ∃ t, 0 < t ∧ 0 < f t ∧ 0 < g t := by
  have hcl : (0 : ℝ) ∈ closure (Set.Ioi (0 : ℝ)) := by simp [closure_Ioi]
  have hzero : Continuous (fun _ : ℝ => (0 : ℝ)) := continuous_const
  have hopen : IsOpen {t | 0 < f t ∧ 0 < g t} :=
    (isOpen_lt hzero hf).inter (isOpen_lt hzero hg)
  obtain ⟨t, ht, ht'⟩ := mem_closure_iff.mp hcl _ hopen ⟨hf₀, hg₀⟩
  exact ⟨t, ht', ht⟩

/-- The activity of one vertex on a real affine line. -/
def linePoly (a d : ℝ) : ℝ[X] := C a + C d * X

@[simp] theorem linePoly_zero (a d : ℝ) : (linePoly a d).coeff 0 = a := by
  simp [linePoly]

@[simp] theorem linePoly_one (a d : ℝ) : (linePoly a d).coeff 1 = d := by
  simp [linePoly, coeff_C, coeff_mul_X]

@[simp] theorem ceval_linePoly (a d : ℝ) (t : ℂ) :
    ceval t (linePoly a d) = a + (d : ℂ) * t := by
  simp [linePoly]

def scaled (b : V → ℝ) (l : V → ℝ[X]) (v : V) := C (b v) * l v

/-- Universal quadratic inequality on all positive rescalings. -/
def LagTest (G : SimpleGraph V) (W : Finset V) (l : V → ℝ[X]) : Prop :=
  ∀ b : V → ℝ, (∀ v ∈ W, 0 < b v) → 0 ≤ lag (indSum G W (scaled b l))

theorem LagTest.restrict {G : SimpleGraph V} {P W : Finset V} {l : V → ℝ[X]}
    (h : LagTest G W l) (hp : P ⊆ W) : LagTest G P l := by
  classical
  intro b hb
  let u : ℝ → V → ℝ := fun t v => if v ∈ P then b v else t
  have hu (v : V) : Continuous (fun t => u t v) := by
    by_cases hv : v ∈ P
    · simp only [u, ite_eq_left hv]
      exact continuous_const
    · simp only [u, ite_eq_right hv]
      exact continuous_id
  have hc := coeffCont_indSum G W (fun t => scaled (u t) l)
    (fun v => (coeffCont_C (hu v)).mul (coeffCont_const (l v)))
  have hnon : 0 ≤ lag (indSum G W (scaled (u 0) l)) := by
    apply hc.limit_nonneg
    intro t ht
    apply h
    intro v _
    by_cases hv : v ∈ P
    · simpa [u, hv] using hb v hv
    · simpa [u, hv] using ht
  have hz (x : V) (_ : x ∈ W) (hn : x ∉ P) : scaled (u 0) l x = 0 := by
    simp [scaled, u, hn]
  rw [indSum_on G hp _ hz] at hnon
  have he : indSum G P (scaled (u 0) l) = indSum G P (scaled b l) :=
    indSum_congr G P (fun x hx => by simp [scaled, u, hx])
  rwa [he] at hnon

end InducedPaths
