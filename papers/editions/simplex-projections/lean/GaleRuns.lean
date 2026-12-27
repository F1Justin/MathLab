module

public import GaleSpectral

@[expose] public section

/-!
# Reducing the two shear updates to a weighted odd cycle

At a stationary point a label equals i*t times one of the two current
coordinates and is then subtracted from the other. The endpoint interchanges
the coordinates. Runs can meet across the cut, in which case the initial
run is moved to the end with the coordinates interchanged.
-/

namespace Gale

open Complex

noncomputable def turn (t : ℝ) (z : ℂ) : ℂ := I * (t:ℂ) * z

/-- A word of single-label shear updates, with their actual labels retained. -/
inductive Scan (t : ℝ) : List ℂ → ℂ → ℂ → ℂ → ℂ → Prop
  | nil (x y : ℂ) : Scan t [] x y x y
  | left {l x y p q} : Scan t l (x-turn t y) y p q →
      Scan t (turn t y :: l) x y p q
  | right {l x y p q} : Scan t l x (y-turn t x) p q →
      Scan t (turn t x :: l) x y p q

/-- Alternating blocks, starting by updating the first coordinate. -/
inductive Runs (t : ℝ) : List ℕ → List ℂ → ℂ → ℂ → ℂ → ℂ → Prop
  | nil (x y : ℂ) : Runs t [] [] x y x y
  | cons {b : ℕ} {B l x y p q} : 0 < b → Runs t B l y (x-(b:ℂ)*turn t y) q p →
      Runs t (b::B) (List.replicate b (turn t y) ++ l) x y p q

variable {t : ℝ} {B : List ℕ} {l : List ℂ} {x y p q : ℂ}

theorem Runs.size (h : Runs t B l x y p q) : l.length = B.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]

theorem Runs.weights (h : Runs t B l x y p q) : ∀ b ∈ B, 0 < b := by
  induction h with
  | nil => simp
  | cons hb _ ih => simpa using And.intro hb ih

theorem Runs.zero_start (h : Runs t B l x y p q) (hx : x = 0) (hy : y = 0) :
    ∀ w ∈ l, w = 0 := by
  induction h with
  | nil => simp
  | cons _ _ ih =>
    intro w hw
    rcases List.mem_append.mp hw with hr | hl
    · obtain ⟨_,hw'⟩ := List.mem_replicate.mp hr
      simpa [hy, turn] using hw'
    · exact ih hy (by simp [hx, hy, turn]) w hl

theorem Scan.compress (h : Scan t l x y p q) :
    ∃ B, Runs t B l x y p q ∨ Runs t B l y x q p := by
  induction h with
  | nil => exact ⟨[], .inl (.nil _ _)⟩
  | @left l x y p q _ ih =>
    obtain ⟨B,hB|hB⟩ := ih
    · cases hB with
      | nil =>
        refine ⟨[1], .inl ?_⟩
        have step := (Runs.cons (t := t) (x := x) (y := y) (b := 1)
          (by decide) (Runs.nil (t := t) y (x-((1:ℕ):ℂ)*turn t y)))
        simpa using step
      | @cons b B l _ _ _ _ hb hr =>
        refine ⟨(b+1)::B, .inl ?_⟩
        have he : x-((b+1:ℕ):ℂ)*turn t y = x-turn t y-(b:ℂ)*turn t y := by
          push_cast
          ring
        rw [← he] at hr
        simpa only [List.replicate_succ, List.cons_append] using
          (Runs.cons (b := b+1) (by omega) hr)
    · refine ⟨1::B, .inl ?_⟩
      have hr : Runs t B l y (x-((1:ℕ):ℂ)*turn t y) q p := by simpa using hB
      exact Runs.cons (b := 1) (by decide) hr
  | @right l x y p q _ ih =>
    obtain ⟨B,hB|hB⟩ := ih
    · refine ⟨1::B, .inr ?_⟩
      have hr : Runs t B l x (y-((1:ℕ):ℂ)*turn t x) p q := by simpa using hB
      exact Runs.cons (b := 1) (by decide) hr
    · cases hB with
      | nil =>
        refine ⟨[1], .inr ?_⟩
        have step := (Runs.cons (t := t) (x := y) (y := x) (b := 1)
          (by decide) (Runs.nil (t := t) x (y-((1:ℕ):ℂ)*turn t x)))
        simpa using step
      | @cons b B l _ _ _ _ hb hr =>
        refine ⟨(b+1)::B, .inr ?_⟩
        have he : y-((b+1:ℕ):ℂ)*turn t x = y-turn t x-(b:ℂ)*turn t x := by
          push_cast
          ring
        rw [← he] at hr
        simpa only [List.replicate_succ, List.cons_append] using
          (Runs.cons (b := b+1) (by omega) hr)

private def extendLast (k : ℕ) : List ℕ → List ℕ
  | [] => []
  | [b] => [b+k]
  | b :: c :: B => b :: extendLast k (c::B)

private theorem extendLast_length (k : ℕ) (B : List ℕ) :
    (extendLast k B).length = B.length := by
  induction B with
  | nil => rfl
  | cons b B ih =>
    cases B with
    | nil => rfl
    | cons c B => rw [extendLast, List.length_cons, ih]; rfl

private theorem Runs.extend (h : Runs t B l x y p q) (k : ℕ) (hn : B ≠ []) :
    (B.length % 2 = 1 →
      Runs t (extendLast k B) (l ++ List.replicate k (turn t q)) x y
        (p-(k:ℂ)*turn t q) q) ∧
    (B.length % 2 = 0 →
      Runs t (extendLast k B) (l ++ List.replicate k (turn t p)) x y
        p (q-(k:ℂ)*turn t p)) := by
  induction h with
  | nil => exact (hn rfl).elim
  | @cons b B l x y p q hb hr ih =>
    cases B with
    | nil =>
      cases hr
      refine ⟨fun _ => ?_, by simp⟩
      rw [List.append_nil, ← List.replicate_add, extendLast]
      rw [← List.append_nil (List.replicate (b+k) (turn t y))]
      apply Runs.cons (by omega)
      have he : x-(b:ℂ)*turn t y-(k:ℂ)*turn t y = x-((b+k:ℕ):ℂ)*turn t y := by
        push_cast
        ring
      rw [he]
      exact Runs.nil _ _
    | cons c B =>
      obtain ⟨ho,he⟩ := ih (by simp)
      constructor
      · intro hodd
        rw [extendLast, List.append_assoc]
        apply Runs.cons hb
        exact he (by simp only [List.length_cons] at hodd ⊢; omega)
      · intro heven
        rw [extendLast, List.append_assoc]
        apply Runs.cons hb
        exact ho (by simp only [List.length_cons] at heven ⊢; omega)

private theorem Runs.odd_cut (h : Runs t B l x y y x) (hn : l ≠ []) :
    ∃ C L u v, C.length % 2 = 1 ∧ List.Perm l L ∧ Runs t C L u v v u := by
  by_cases ho : B.length % 2 = 1
  · exact ⟨B,l,x,y,ho,List.Perm.refl _,h⟩
  cases h with
  | nil => exact (hn rfl).elim
  | @cons b B l _ _ _ _ hb hr =>
    have he : B.length % 2 = 1 := by rw [List.length_cons] at ho; omega
    have hh := (hr.extend b (by intro h; rw [h] at he; simp at he)).1 he
    exact ⟨extendLast b B, _, _, _, by rwa [extendLast_length], List.perm_append_comm, hh⟩

theorem Scan.odd_cut (h : Scan t l x y y x) (hn : l ≠ []) :
    ∃ C L u v, C.length % 2 = 1 ∧ List.Perm l L ∧ Runs t C L u v v u := by
  obtain ⟨B,hr|hr⟩ := h.compress
  · exact hr.odd_cut hn
  · exact hr.odd_cut hn

end Gale
