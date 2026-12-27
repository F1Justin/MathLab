module

public import InducedRoute

@[expose] public section

/-!
# Proper interval orderings

On a connected vertex set, placing the centre of every induced triple
strictly between its two neighbours already gives the full ordering.
-/

noncomputable section
open Finset
namespace InducedPaths

variable {V : Type*} {G : SimpleGraph V} {W : Finset V} {r : V → ℝ}

def CompleteOn (G : SimpleGraph V) (W : Finset V) : Prop :=
  ∀ x ∈ W, ∀ y ∈ W, x ≠ y → G.Adj x y

def ProperOrderOn (G : SimpleGraph V) (W : Finset V) (r : V → ℝ) : Prop :=
  Set.InjOn r W ∧
  ∀ x ∈ W, ∀ y ∈ W, ∀ z ∈ W, r x < r y → r y < r z → G.Adj x z →
    G.Adj x y ∧ G.Adj y z

def MiddleOn (G : SimpleGraph V) (W : Finset V) (r : V → ℝ) : Prop :=
  Set.InjOn r W ∧
  ∀ x ∈ W, ∀ y ∈ W, ∀ z ∈ W, G.Adj x y → G.Adj y z → x ≠ z → ¬ G.Adj x z →
    Cross (r y) (r x) (r z)

theorem ProperOrderOn.middle (h : ProperOrderOn G W r) : MiddleOn G W r := by
  refine ⟨h.1, ?_⟩
  intro x hx y hy z hz hxy hyz hne hn
  have hab : r x ≠ r y := fun he => hxy.ne (h.1 hx hy he)
  have hac : r x ≠ r z := fun he => hne (h.1 hx hz he)
  have hbc : r y ≠ r z := fun he => hyz.ne (h.1 hy hz he)
  rcases lt_or_gt_of_ne hab with ha | ha <;> rcases lt_or_gt_of_ne hbc with hb | hb
  · exact .inl ⟨ha, hb⟩
  · rcases lt_or_gt_of_ne hac with hc | hc
    · exact (hn (h.2 x hx z hz y hy hc hb hxy).1).elim
    · exact (hn (h.2 z hz x hx y hy hc ha hyz.symm).1.symm).elim
  · rcases lt_or_gt_of_ne hac with hc | hc
    · exact (hn (h.2 y hy x hx z hz ha hc hyz).2).elim
    · exact (hn (h.2 y hy z hz x hx hb hc hxy.symm).2.symm).elim
  · exact .inr ⟨hb, ha⟩

def Rising (f : ℕ → ℝ) (n : ℕ) : Prop :=
  ∀ i j, i < j → j ≤ n → f i < f j

theorem rising_of_steps {n : ℕ} {f : ℕ → ℝ} (h : ∀ i < n, f i < f (i+1)) :
    Rising f n := by
  intro i j hij hj
  induction j with
  | zero => omega
  | succ j ih =>
    rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hij) with rfl | hl
    · exact h _ hj
    · exact (ih hl (by omega)).trans (h _ hj)

private theorem rise_from_first {n : ℕ} {f : ℕ → ℝ}
    (ht : ∀ i, i + 2 ≤ n → Cross (f (i+1)) (f i) (f (i+2)))
    (hf : f 0 < f 1) : Rising f n := by
  apply rising_of_steps
  intro i hi
  induction i with
  | zero => exact hf
  | succ i ih =>
    rcases ht i hi with h | h
    · exact h.2
    · exact ((ih (by omega)).not_ge h.2.le).elim

theorem MiddleOn.monotone (h : MiddleOn G W r) {p : ℕ → V} {n : ℕ}
    (hp : Induced G p n) (hw : ∀ i ≤ n, p i ∈ W) :
    Rising (fun i => r (p i)) n ∨ Rising (fun i => - r (p i)) n := by
  by_cases hn : n = 0
  · exact .inl (fun _ _ _ _ => by omega)
  have ht (i : ℕ) (hi : i+2 ≤ n) :
      Cross (r (p (i+1))) (r (p i)) (r (p (i+2))) := by
    refine h.2 _ (hw i (by omega)) _ (hw (i+1) (by omega)) _ (hw (i+2) hi)
      (hp.step (by omega)) (hp.step (by omega)) ?_ ?_
    · intro he
      have := hp.1 _ _ (by omega) hi he
      omega
    · rw [hp.2 _ _ (by omega) hi]
      omega
  have h₀ : r (p 0) ≠ r (p 1) := fun he =>
    (hp.step (i := 0) (by omega)).ne (h.1 (hw 0 (by omega)) (hw 1 (by omega)) he)
  rcases lt_or_gt_of_ne h₀ with he | he
  · exact .inl (rise_from_first ht he)
  · right
    apply rise_from_first _ (neg_lt_neg he)
    intro i hi
    rcases ht i hi with h' | h'
    · exact .inr ⟨neg_lt_neg h'.2, neg_lt_neg h'.1⟩
    · exact .inl ⟨neg_lt_neg h'.2, neg_lt_neg h'.1⟩

theorem MiddleOn.proper (h : MiddleOn G W r) (hc : Linked G W) :
    ProperOrderOn G W r := by
  refine ⟨h.1, ?_⟩
  intro x hx y hy z hz a b e
  obtain ⟨p, n, hp, hw, hx', hy'⟩ := hc.induced_route hx hy
  subst x y
  have hn : 0 < n := by
    by_contra! hn
    rw [show n = 0 by omega] at a
    exact lt_irrefl _ a
  have hr : Rising (fun i => r (p i)) n := by
    rcases h.monotone hp hw with h' | h'
    · exact h'
    · exact ((neg_lt_neg a).not_ge (h' 0 n hn le_rfl).le).elim
  have last (i : ℕ) (hi : i ≤ n) : G.Adj (p i) z := by
    induction i with
    | zero => exact e
    | succ i ih =>
      have h₁ : r (p i) < r (p (i+1)) := hr _ _ (by omega) hi
      have h₂ : r (p (i+1)) < r z := by
        rcases eq_or_lt_of_le hi with heq | hlt
        · rwa [heq]
        · exact (hr _ _ hlt le_rfl).trans b
      by_contra bad
      have t := h.2 _ (hw _ hi) _ (hw i (by omega)) _ hz
        (hp.step hi).symm (ih (by omega)) (fun he => h₂.ne (congrArg r he)) bad
      rcases t with t | t
      · exact h₁.not_ge t.1.le
      · exact (h₁.trans h₂).not_ge t.1.le
  have ez := last n le_rfl
  refine ⟨?_, ez⟩
  by_contra bad
  have t := h.2 _ hx _ hz _ hy e ez.symm (fun he => a.ne (congrArg r he)) bad
  rcases t with t | t
  · exact b.not_ge t.2.le
  · exact (a.trans b).not_ge t.2.le

theorem proper_iff_middle (hc : Linked G W) :
    ProperOrderOn G W r ↔ MiddleOn G W r :=
  ⟨ProperOrderOn.middle, fun h => h.proper hc⟩

theorem MiddleOn.no_claw (h : MiddleOn G W r) {o x y z : V}
    (ho : o ∈ W) (hx : x ∈ W) (hy : y ∈ W) (hz : z ∈ W)
    (a : G.Adj o x) (b : G.Adj o y) (c : G.Adj o z)
    (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z) :
    G.Adj x y ∨ G.Adj x z ∨ G.Adj y z := by
  by_contra! hf
  have h₁ := h.2 _ hx _ ho _ hy a.symm b hxy hf.1
  have h₂ := h.2 _ hx _ ho _ hz a.symm c hxz hf.2.1
  have h₃ := h.2 _ hy _ ho _ hz b.symm c hyz hf.2.2
  rcases h₁ with h₁ | h₁ <;> rcases h₂ with h₂ | h₂ <;> rcases h₃ with h₃ | h₃ <;>
    linarith


end InducedPaths
