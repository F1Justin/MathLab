module

public import GaleTransfer
public import Mathlib.Data.List.MinMax
public import Mathlib.Algebra.BigOperators.Group.List.Basic

@[expose] public section

/-!
# Uniform separation at all odd lengths at least five

No integrality is needed for the reductions. A cut is moved before a minimum,
and the two outside entries are retained even at the final reduction.
-/

namespace Gale

private theorem first_two (l : List ℝ) (hl : 2 ≤ l.length) :
    ∃ x b t, l = x :: b :: t := by
  match l with
  | [] => simp at hl
  | [_] => simp at hl
  | x :: b :: t => exact ⟨x,b,t,rfl⟩

private theorem split_four (l : List ℝ) (hl : 4 ≤ l.length) :
    ∃ y a r b x, l = y :: a :: (r ++ [b,x]) := by
  obtain ⟨x,b,t,ht⟩ := first_two l.reverse (by rw [List.length_reverse]; omega)
  have he : l = t.reverse ++ [b,x] := by simpa using congrArg List.reverse ht
  obtain ⟨y,a,r,hr⟩ := first_two t.reverse (by
    rw [he, List.length_append] at hl
    simp only [List.length_cons, List.length_nil] at hl
    omega)
  exact ⟨y,a,r,b,x,by rw [he, hr]; rfl⟩

private theorem around_min (l : List ℝ) (hl : 5 ≤ l.length) :
    ∃ b x h y a r, h ∈ l ∧ h ≤ x ∧ h ≤ y ∧ h ≤ b ∧ h ≤ a ∧
      (∀ z ∈ r, h ≤ z) ∧ l.length = r.length + 5 ∧
      l.sum = b+x+h+y+a+r.sum ∧ tr l = tr ([b,x,h,y,a] ++ r) := by
  have hl' : 0 < l.length := by omega
  let h := l.minimum_of_length_pos hl'
  have hh : h ∈ l := List.minimum_of_length_pos_mem hl'
  obtain ⟨u,v,he⟩ := List.mem_iff_append.mp hh
  have hrest : ∀ z ∈ v ++ u, h ≤ z := by
    intro z hz
    apply List.minimum_of_length_pos_le_of_mem _ hl'
    rw [he]
    simp only [List.mem_append, List.mem_cons] at hz ⊢
    exact hz.elim (fun f => .inr (.inr f)) (fun f => .inl f)
  have hlen : l.length = (v ++ u).length + 1 := by
    rw [he]
    simp only [List.length_append, List.length_cons]
    omega
  have hsum : l.sum = h + (v ++ u).sum := by
    rw [he]
    simp only [List.sum_append, List.sum_cons]
    ring
  have htr : tr l = tr (h :: (v ++ u)) := by rw [he, tr_rotate]; rfl
  obtain ⟨y,a,r,b,x,hs⟩ := split_four (v ++ u) (by omega)
  rw [hs] at hrest hlen hsum htr
  have hx := hrest x (by simp)
  have hy := hrest y (by simp)
  have hb := hrest b (by simp)
  have ha := hrest a (by simp)
  refine ⟨b,x,h,y,a,r,hh,hx,hy,hb,ha,?_,?_,?_,?_⟩
  · exact fun z hz => hrest z (by simp [hz])
  · simp only [List.length_cons, List.length_append, List.length_nil] at hlen
    omega
  · simp only [List.sum_cons, List.sum_append, List.sum_nil] at hsum
    linarith only [hsum]
  · exact htr.trans (tr_rotate (h :: y :: a :: r) [b,x])

private theorem tail_sum (r : List ℝ) {h : ℝ} (hm : ∀ z ∈ r, h ≤ z) :
    (r.length : ℝ) * h ≤ r.sum := by
  induction r with
  | nil => simp
  | cons z r ih =>
    have hz := hm z (by simp)
    have hr := ih (fun w hw => hm w (List.mem_cons_of_mem _ hw))
    rw [List.length_cons, List.sum_cons, Nat.cast_add, Nat.cast_one]
    linarith only [hz,hr]

private theorem five_gap {b x h y a s p q : ℝ}
    (hh : 0 < h) (hx : h ≤ x) (hy : h ≤ y) (hb : h ≤ b) (ha : h ≤ a)
    (htot : b+x+h+y+a ≤ 107/20)
    (he : s = x+y-h*x*y) (hp : s*p = s*b+y*h) (hq : s*q = s*a+x*h)
    (hp' : 0 < p) (hs : 0 < s) (hq' : 0 < q)
    (ht : p*s*q = p+s+q) : 27+5*h^2 < (b+x+h+y+a)^2 := by
  have hl := last_middle hh hx hy hb ha htot he hp hq hp' hs hq' ht
  have hm : h < s := by linarith only [hl, hx, hy, hb, ha, htot]
  have hdrop : h^2/2 < (b+x+h+y+a)-(p+s+q) := by
    apply lt_of_mul_lt_mul_left _ hs.le
    rw [drop_identity he hp hq]
    exact last_drop hh hx hy he hl hm
  have htr := triple_sum hp' hs hq' ht
  have hlow : 5 < p+s+q := by
    by_contra! hle
    linarith only [htr, mul_le_mul_of_nonneg_left hle (show 0 ≤ p+s+q by positivity), hle]
  linarith only [htr, mul_lt_mul_of_pos_left hdrop (show 0 < p+s+q by positivity),
    mul_lt_mul_of_pos_left hlow (pow_pos hh 2), sq_nonneg ((b+x+h+y+a)-(p+s+q))]

/-- If the transfer has trace zero then the squared total exceeds 27 by
more than five times the squared lower bound on the entries. -/
theorem odd_gap (n : ℕ) (l : List ℝ) (t : ℝ) (ht : 0 < t)
    (hl : l.length = 2*n+5) (hm : ∀ z ∈ l, t ≤ z) (hsum : l.sum ≤ 107/20)
    (hz : tr l = 0) : 27+5*t^2 < l.sum^2 := by
  induction n using Nat.strong_induction_on generalizing l with
  | ind n ih =>
    obtain ⟨b,x,h,y,a,r,hin,hx,hy,hb,ha,hr,hln,htot,htr⟩ := around_min l (by omega)
    have hth := hm h hin
    have hh := ht.trans_le hth
    have hx' := hh.trans_le hx
    have hy' := hh.trans_le hy
    have hrs := tail_sum r hr
    have hr0 : 0 ≤ r.sum := le_trans (by positivity) hrs
    let s := x+y-h*x*y
    have he : s = x+y-h*x*y := rfl
    have hs := middle_pos hh hx hy (by linarith only [htot, hsum, hr0, hb, ha]) he
    let p := b + y*h/s
    let q := a + x*h/s
    have hp : s*p = s*b+y*h := by unfold p; field_simp
    have hq : s*q = s*a+x*h := by unfold q; field_simp
    have hbp : b ≤ p := le_add_of_nonneg_right (by positivity)
    have haq : a ≤ q := le_add_of_nonneg_right (by positivity)
    have hp' := (hh.trans_le hb).trans_le hbp
    have hq' := (hh.trans_le ha).trans_le haq
    have ht' : tr ([p,s,q] ++ r) = 0 := by
      rw [htr, tr_reduce r hs he hp hq] at hz
      exact neg_eq_zero.mp hz
    have hrlen : (r.length = 0) ∨ 2 ≤ r.length := by omega
    rcases hrlen with hrlen | hrlen
    · have hrnil : r = [] := List.length_eq_zero_iff.mp hrlen
      rw [hrnil, List.append_nil, tr_triple] at ht'
      rw [hrnil, List.sum_nil, add_zero] at htot
      have hgap := five_gap hh hx hy hb ha (by linarith only [htot, hsum])
        he hp hq hp' hs hq' (sub_eq_zero.mp ht')
      rw [htot]
      linarith only [hgap, mul_nonneg (sub_nonneg.mpr hth) (add_pos hh ht).le]
    · have hr₂ : 2*h ≤ r.sum := by
        have hr' : (2 : ℝ) ≤ r.length := by exact_mod_cast hrlen
        exact le_trans (mul_le_mul_of_nonneg_right hr' hh.le) hrs
      have hsm := middle_gt_min hh hx hy (by linarith only [htot, hsum, hr₂, hb, ha]) he
      have hdrop : p+s+q < b+x+h+y+a := by
        have hd := drop_identity he hp hq
        have hpz : 0 < h*x*y*(s-h) := mul_pos (by positivity) (sub_pos.mpr hsm)
        have hlt : 0 < (b+x+h+y+a)-(p+s+q) := by
          apply lt_of_mul_lt_mul_left _ hs.le
          rw [mul_zero, hd]
          exact hpz
        exact sub_pos.mp hlt
      have hs' : ([p,s,q] ++ r).sum = p+s+q+r.sum := by
        simp only [List.sum_append, List.sum_cons, List.sum_nil]
        ring
      have hle : ([p,s,q] ++ r).sum < l.sum := by
        linarith only [hs', htot, hdrop]
      have hpos : 0 < ([p,s,q] ++ r).sum := by
        linarith only [hs', hp', hs, hq', hr0]
      have hmin : ∀ z ∈ [p,s,q] ++ r, t ≤ z := by
        intro z hzin
        simp only [List.mem_append, List.mem_cons, List.not_mem_nil, or_false] at hzin
        rcases hzin with (rfl | rfl | rfl) | hrz
        · exact hth.trans (hb.trans hbp)
        · exact hth.trans hsm.le
        · exact hth.trans (ha.trans haq)
        · exact hth.trans (hr z hrz)
      have hlen : ([p,s,q] ++ r).length = 2*(n-1)+5 := by
        simp only [List.length_append, List.length_cons, List.length_nil]
        omega
      have hg := ih (n-1) (by omega) _ hlen hmin (hle.le.trans hsum) ht'
      exact hg.trans (by
        linarith only [mul_pos (sub_pos.mpr hle) (add_pos (hpos.trans hle) hpos)])

end Gale
