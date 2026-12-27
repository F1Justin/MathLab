module

public import GaleRuns

@[expose] public section

/-!
# The bound for a stationary word
-/

namespace Gale
open Complex

/-- Three possibly repeated values, with prescribed balanced multiplicities.
The rank-two hypothesis will force distinct values in the projection problem. -/
def ThreeCopies (l : List ℂ) : Prop :=
  ∃ a b c : ℕ, ∃ x y z : ℂ, 0 < a ∧ 0 < b ∧ 0 < c ∧ Balanced [a,b,c] ∧
    l.Perm (List.replicate a x ++ List.replicate b y ++ List.replicate c z)

variable {t : ℝ} {B : List ℕ} {l : List ℂ} {x y p q : ℂ}

theorem Runs.sequence (h : Runs t B l x y p q) :
    ∃ z : ℕ → ℂ, z 0 = x ∧ z 1 = y ∧
      (∀ j : ℕ, ∀ hj : j < B.length,
        z (j+2) - z j = -I * (t:ℂ) * (B[j]:ℂ) * z (j+1)) ∧
      (B.length % 2 = 0 → z B.length = p ∧ z (B.length+1) = q) ∧
      (B.length % 2 = 1 → z B.length = q ∧ z (B.length+1) = p) := by
  induction h with
  | nil x y =>
    exact ⟨fun | 0 => x | _+1 => y, rfl, rfl, by simp, fun _ => ⟨rfl,rfl⟩, by simp⟩
  | @cons b B l x y p q _ _ ih =>
    obtain ⟨z,h₀,h₁,hz,he,ho⟩ := ih
    let w : ℕ → ℂ := fun | 0 => x | j+1 => z j
    refine ⟨w,rfl,h₀,?_,?_,?_⟩
    · intro j hj
      cases j with
      | zero =>
        rw [List.getElem_cons_zero]
        change z 1 - x = -I * (t:ℂ) * (b:ℂ) * z 0
        rw [h₀,h₁,turn]
        ring
      | succ j =>
        rw [List.getElem_cons_succ]
        exact hz j (by simpa using hj)
    · intro h
      rw [List.length_cons] at h
      exact ho (by omega)
    · intro h
      rw [List.length_cons] at h
      exact he (by omega)

theorem Runs.triple (h : Runs t B l x y p q)
    (hl : B.length = 3) (hb : Balanced B) : ThreeCopies l := by
  obtain ⟨a,b,c,rfl⟩ : ∃ a b c, B = [a,b,c] := by
    match B with
    | [a,b,c] => exact ⟨a,b,c,rfl⟩
    | [] | [_] | [_,_] | _ :: _ :: _ :: _ :: _ => simp at hl
  cases h with
  | cons ha h =>
    cases h with
    | cons hb' h =>
      cases h with
      | cons hc h =>
        cases h
        rw [List.append_nil, ← List.append_assoc]
        exact ⟨a,b,c,_,_,_,ha,hb',hc,hb,List.Perm.refl _⟩


/-- A nonzero word returning with a coordinate swap automatically has at
least three alternating runs, after choosing a cut between runs. -/
theorem Scan.bound (h : Scan t l x y y x) (ht : 0 < t)
    (hn : ∃ w ∈ l, w ≠ 0) :
    (l.length:ℝ) ≤ best l.length * t^2 ∧
      ((best l.length:ℝ) * t^2 = l.length → ThreeCopies l) := by
  obtain ⟨w,hw,hne⟩ := hn
  obtain ⟨B,L,u,v,ho,hP,hr⟩ := h.odd_cut (List.ne_nil_of_mem hw)
  obtain ⟨z,h₀,h₁,hz,_,ho'⟩ := hr.sequence
  obtain ⟨he,hf⟩ := ho' ho
  have hn : z 0 ≠ 0 ∨ z 1 ≠ 0 := by
    rw [h₀,h₁]
    by_contra! h
    exact hne (hr.zero_start h.1 h.2 w (hP.mem_iff.mp hw))
  have ht' := solution_trace (B := B) (t := t) (z := z) ho
    ⟨hn,he.trans h₀.symm,hf.trans h₁.symm,hz⟩
  have hm : 3 ≤ B.length := by
    by_contra! h
    have hl : B.length = 1 := by omega
    obtain ⟨b,rfl⟩ : ∃ b, B = [b] := by
      match B with
      | [b] => exact ⟨b,rfl⟩
      | [] | _ :: _ :: _ => simp at hl
    have hb := hr.weights b (by simp)
    have hi : t*b = 0 := by simpa [coeffs, tr, transfer, step] using ht'
    exact (show 0 < t*b by positivity).ne' hi
  have hs := hP.length_eq.trans hr.size
  rw [hs]
  obtain ⟨h₁',h₂'⟩ := trace_bound ht hr.weights hm ho ht'
  refine ⟨h₁',?_⟩
  intro e
  obtain ⟨hl,hb⟩ := h₂'.mp e
  obtain ⟨a,b,c,x,y,z,ha,hb',hc,hbal,hp⟩ := hr.triple hl hb
  exact ⟨a,b,c,x,y,z,ha,hb',hc,hbal,hP.trans hp⟩

end Gale
