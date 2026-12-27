module

public import SchubertWitness

@[expose] public section

/-! Adjacent crossings of the five supporting lines, in strict order. -/

noncomputable section
namespace Schubert.Joint

def d (n : ℕ) : ℝ := penalty n (r n)
def e (n : ℕ) : ℝ := 1 - (scale n + d n) / 5
def transition (n : ℕ) : ℝ := (d (n + 2) - d n) / (e (n + 2) - e n)

theorem line (n : ℕ) (q h : ℝ) : cut n q h = q * d n - h * e n := by
  unfold cut barrier e d
  ring

theorem crossing {n : ℕ} (ha : Active n) (hb : Active (n + 2)) :
    e n < e (n + 2) ∧ bonus (n + 2) < transition n ∧ transition n < bonus n ∧
      ∀ t : ℝ, cut (n + 2) 1 t - cut n 1 t = (e (n + 2) - e n) * (transition n - t) := by
  have ha' := (expose ha).2 _ (active_info hb).1 (by omega : n + 2 ≠ n)
  have hb' := (expose hb).2 _ (active_info ha).1 (by omega : n ≠ n + 2)
  have dec : bonus (n + 2) < bonus n := by
    unfold Active at hb
    rcases ha with rfl | rfl | rfl | rfl | rfl <;> first | omega | norm_num [bonus]
  rw [line, line] at ha' hb'
  have rise : 0 < e (n + 2) - e n := by
    apply pos_of_mul_pos_left _ (sub_pos.mpr dec).le
    linarith only [ha', hb']
  refine ⟨sub_pos.mp rise, ?_, ?_, fun t => ?_⟩
  · rw [transition, lt_div_iff₀ rise]
    linarith only [hb']
  · rw [transition, div_lt_iff₀ rise]
    linarith only [ha']
  · rw [line, line, mul_sub, transition, mul_div_cancel₀ _ rise.ne']
    ring

theorem order :
    0 < transition 10 ∧ transition 10 < transition 8 ∧ transition 8 < transition 6 ∧
      transition 6 < transition 4 ∧ transition 4 < 1 := by
  have t4 := crossing (n := 4) (by unfold Active; omega) (by unfold Active; omega)
  have t6 := crossing (n := 6) (by unfold Active; omega) (by unfold Active; omega)
  have t8 := crossing (n := 8) (by unfold Active; omega) (by unfold Active; omega)
  have t10 := crossing (n := 10) (by unfold Active; omega) (by unfold Active; omega)
  exact ⟨t10.2.1, t10.2.2.1.trans t8.2.1, t8.2.2.1.trans t6.2.1,
    t6.2.2.1.trans t4.2.1, t4.2.2.1⟩

end Schubert.Joint
