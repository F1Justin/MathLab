import Row18420DotProducts
import SquareMeaning
import BackwardsDot

namespace MathLab.PhaseTen.Square
open Finset MathLab.PhaseTen.Packets MathLab.PhaseTen.BlockConvolution MathLab.PhaseTen.Actual

private theorem center_val (h j : ℕ) (hh : h<288) (hj : j<64) :
    (actualTape h).center[j]?.getD 0 = p (h*64+j) := by
  have t := tape_entries length centers (fun b => (row_sizes b).1) h j
  change j < length at hj
  rw [if_pos hj,centers,if_pos hh] at t
  exact t

private theorem center_size (h : ℕ) (hh : h<288) : (actualTape h).center.length=64 :=
  (within_entries _ (lists_ok h hh)).1

private theorem back_value (b j : ℕ) (hb : b<46) (hj : j<64) :
    (lastCenters b)[j]?.getD 0=p (18420-(b*64+j)) := by
  have hcur : 287-b<288 := by omega
  have hprev : 286-b<288 := by omega
  rw [lastCenters,back_entry _ _ (center_size _ hcur) (center_size _ hprev) _ hj]
  by_cases h : j<53
  · rw [if_pos h,center_val _ _ hcur (by omega)]
    congr 1
    omega
  · rw [if_neg h,center_val _ _ hprev (by omega)]
    congr 1
    omega

theorem value_exact : finalP=p 18420 := by
  have val := center_val 287 52 (by decide) (by decide)
  exact val

theorem first_exact : finalD=convolution u p 18420 := by
  rw [finalDEq, sumTerms_eq_range]
  apply sum_compact_dots 64 23 18420 markTape lastCenters u p
  · intro b hb
    exact (good_lengths _ _ _ (allInputPackets b hb)).2
  · intro b _ j hj
    have h := tape_entries length markTape (fun b => (input_sizes b).2) b j
    change j < length at hj
    rw [if_pos hj] at h
    exact h
  · exact fun b hb j hj => back_value b j (by omega) hj
  · decide
  · exact fun i hi => (outside_input i (by omega)).2

private theorem square_size' (v : List ℤ) (x y : ℤ) (ok : squareBlock v x y = true) :
    v.length=length := by
  simp only [squareBlock,Bool.and_eq_true,beq_iff_eq] at ok
  exact ok.1.1

private theorem after_square (n : ℕ) (hn : 46*64≤n) : convolution u u n=0 := by
  unfold convolution
  apply sum_eq_zero
  intro i _
  by_cases h : 23≤i/64
  · rw [(outside_input i h).2,zero_mul]
  · rw [(outside_input (n-i) (by omega)).2,mul_zero]

theorem second_exact : finalH=convolution u (convolution u p) 18420 := by
  rw [finalHEq,sumTerms_eq_range,← convolution_assoc]
  apply sum_compact_dots 64 46 18420 squareTape lastCenters (convolution u u) p
  · intro b hb
    exact square_size' _ _ _ (allSquarePackets b hb)
  · exact fun b hb j hj => square_entry b j hb hj
  · exact fun b hb j hj => back_value b j hb hj
  · decide
  · exact after_square

#print axioms value_exact
#print axioms first_exact
#print axioms second_exact
end MathLab.PhaseTen.Square
