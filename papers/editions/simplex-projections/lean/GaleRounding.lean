module

public import GaleGap

@[expose] public section

/-!
# Integer rounding for three groups

The exact product is kept until the final comparison. The estimate uses the
integer remainder bound rather than a comparison of approximate roots.
-/

namespace Gale

def best (N : ℕ) : ℕ := (N/3) * ((N+1)/3) * ((N+2)/3)

def Balanced (l : List ℕ) : Prop := ∀ i ∈ l, ∀ j ∈ l, i ≤ j+1

theorem best_pos {N : ℕ} (hN : 3 ≤ N) : 0 < best N := by
  unfold best
  exact Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)

theorem balanced_value {a b c : ℕ} (h : Balanced [a,b,c]) :
    a*b*c = best (a+b+c) := by
  simp [Balanced] at h
  let x := (a+b+c)/3
  let y := (a+b+c+1)/3
  let z := (a+b+c+2)/3
  have hr : (a = x ∧ b = y ∧ c = z) ∨ (a = x ∧ b = z ∧ c = y) ∨
      (a = y ∧ b = x ∧ c = z) ∨ (a = y ∧ b = z ∧ c = x) ∨
      (a = z ∧ b = x ∧ c = y) ∨ (a = z ∧ b = y ∧ c = x) := by
    dsimp [x,y,z]
    omega
  change a*b*c = x*y*z
  rcases hr with h | h | h | h | h | h <;>
    rw [h.1, h.2.1, h.2.2] <;> ring

private theorem unbalanced_step {a b c : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (h : ¬ Balanced [a,b,c]) :
    ∃ x y z, 0 < x ∧ 0 < y ∧ 0 < z ∧ x+y+z = a+b+c ∧
      x^2+y^2+z^2 < a^2+b^2+c^2 ∧ a*b*c < x*y*z := by
  have step (u v w : ℕ) (hw : 0 < w) (hv : u+1 < v)
      (eh : u+v+w = a+b+c) (es : u^2+v^2+w^2 = a^2+b^2+c^2)
      (ep : u*v*w = a*b*c) :
      ∃ x y z, 0 < x ∧ 0 < y ∧ 0 < z ∧ x+y+z = a+b+c ∧
        x^2+y^2+z^2 < a^2+b^2+c^2 ∧ a*b*c < x*y*z := by
    cases v with
    | zero => omega
    | succ v =>
      refine ⟨u+1,v,w,by omega,by omega,hw,by omega,?_,?_⟩
      · rw [← es]
        linarith only [show u < v by omega]
      · rw [← ep]
        apply Nat.mul_lt_mul_of_pos_right _ hw
        linarith only [show u < v by omega]
  simp [Balanced] at h
  have h' : a+1 < b ∨ a+1 < c ∨ b+1 < a ∨ b+1 < c ∨ c+1 < a ∨ c+1 < b := by omega
  rcases h' with e | e | e | e | e | e
  · exact step a b c hc e rfl rfl rfl
  · exact step a c b hb e (by ring) (by ring) (by ring)
  · exact step b a c hc e (by ring) (by ring) (by ring)
  · exact step b c a ha e (by ring) (by ring) (by ring)
  · exact step c a b hb e (by ring) (by ring) (by ring)
  · exact step c b a ha e (by ring) (by ring) (by ring)

/-- Product maximization with strictness away from balanced triples. -/
theorem triple_best (a b c : ℕ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    a*b*c ≤ best (a+b+c) ∧ (a*b*c = best (a+b+c) ↔ Balanced [a,b,c]) := by
  generalize he : a^2+b^2+c^2 = m
  induction m using Nat.strong_induction_on generalizing a b c with
  | ind m ih =>
    by_cases h : Balanced [a,b,c]
    · exact ⟨(balanced_value h).le, fun _ => h, fun _ => balanced_value h⟩
    obtain ⟨x,y,z,hx,hy,hz,hs,hd,hp⟩ := unbalanced_step ha hb hc h
    have hlt := hp.trans_le (ih _ (hd.trans_eq he) x y z hx hy hz rfl).1
    rw [hs] at hlt
    exact ⟨hlt.le, fun e => (hlt.ne e).elim, fun hb' => (h hb').elim⟩

theorem remainder_le (N : ℕ) : (N:ℝ)^3 ≤ 27*(best N:ℝ)+3*N+2 := by
  let k := N/3
  have he : N = k+k+k ∨ N = k+k+k+1 ∨ N = k+k+k+2 := by
    dsimp [k]
    omega
  unfold best
  rcases he with h | h | h
  · have h₁ : (N+1)/3 = k := by omega
    have h₂ : (N+2)/3 = k := by omega
    rw [h₁, h₂]
    change (N:ℝ)^3 ≤ 27*((k*k*k:ℕ):ℝ)+3*N+2
    rw [h]
    push_cast
    linarith only [Nat.cast_nonneg (α := ℝ) k]
  · have h₁ : (N+1)/3 = k := by omega
    have h₂ : (N+2)/3 = k+1 := by omega
    rw [h₁, h₂]
    change (N:ℝ)^3 ≤ 27*((k*k*(k+1):ℕ):ℝ)+3*N+2
    rw [h]
    push_cast
    linarith
  · have h₁ : (N+1)/3 = k+1 := by omega
    have h₂ : (N+2)/3 = k+1 := by omega
    rw [h₁, h₂]
    change (N:ℝ)^3 ≤ 27*((k*(k+1)*(k+1):ℕ):ℝ)+3*N+2
    rw [h]
    push_cast
    exact le_of_eq (by ring)

/-- A proposed violation gives a total in the domain of the reduction and
a squared excess no larger than 10/3 times the squared spectral parameter. -/
theorem small_total {N : ℕ} (hN : 6 ≤ N) {t : ℝ}
    (h : (best N:ℝ)*t^2 ≤ N) :
    N*t ≤ 107/20 ∧ ((N:ℝ)*t)^2 ≤ 27+(10/3)*t^2 := by
  have hn : (6:ℝ) ≤ N := by exact_mod_cast hN
  have he : ((N:ℝ)*t)^2 ≤ 27+(10/3)*t^2 := by
    apply le_of_mul_le_mul_left _ (show (0:ℝ) < N by linarith only [hn])
    linarith only [mul_le_mul_of_nonneg_right (remainder_le N) (sq_nonneg t), h,
      mul_le_mul_of_nonneg_right hn (sq_nonneg t)]
  refine ⟨?_, he⟩
  by_contra! hlt
  have hsq : (107/20:ℝ)^2 < (N*t)^2 := by
    linarith only [hlt, sq_nonneg (N*t-(107/20:ℝ))]
  by_cases h8 : 8 ≤ N
  · have h₈ : (8:ℝ) ≤ N := by exact_mod_cast h8
    have hm : (64:ℝ) ≤ (N:ℝ)^2 := by linarith only [h₈, sq_nonneg ((N:ℝ)-8)]
    linarith only [hsq, he, mul_le_mul_of_nonneg_right hm (sq_nonneg t)]
  · have h' : N = 6 ∨ N = 7 := by omega
    rcases h' with rfl | rfl <;> norm_num [best] at h hsq <;> linarith only [h, hsq]

end Gale
