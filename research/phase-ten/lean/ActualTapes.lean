import Row18420AllPackets
import Row18420AllInputs
import TapeFacts
import MultiplierMeaning

namespace MathLab.PhaseTen.Actual
open Packets BlockConvolution

def centers (h : ℕ) : List ℤ := if h<288 then (actualTape h).center else []
def radii (h : ℕ) : List ℤ := if h<288 then (actualTape h).radius else []
def p := tape length centers
def r := tape length radii
def k := tape length kernelTape
def u := tape length markTape

theorem lists_ok (b : ℕ) (hb : b<288) : within (actualTape b) = true :=
  accepted_within _ _ _ (allRowPackets b hb)

theorem row_sizes (h : ℕ) : (centers h).length≤length ∧ (radii h).length≤length := by
  by_cases hh : h<288
  · obtain ⟨hc,hr,_,_⟩ := within_entries _ (lists_ok h hh)
    simp only [centers,radii,if_pos hh,hc,hr,le_refl,and_self]
  · simp [centers,radii,hh]

theorem center_entries (h : ℕ) : ∀ z ∈ centers h, z.natAbs ≤ 2^7050 := by
  by_cases hh : h<288
  · rw [centers,if_pos hh]
    intro z hz
    have t := (within_entries _ (lists_ok h hh)).2.2.1 z hz
    exact t.le.trans_eq (by rw [Nat.shiftLeft_eq, Nat.one_mul])
  · simp [centers,hh]

theorem radius_entries (h : ℕ) : ∀ z ∈ radii h, 0≤z ∧ z.natAbs≤2^6900 := by
  by_cases hh : h<288
  · rw [radii,if_pos hh]
    intro z hz
    obtain ⟨hn,ht⟩ := (within_entries _ (lists_ok h hh)).2.2.2 z hz
    exact ⟨hn,ht.le.trans_eq (by rw [Nat.shiftLeft_eq, Nat.one_mul])⟩
  · simp [radii,hh]

theorem caps (i : ℕ) : (p i).natAbs≤2^7050 ∧ (r i).natAbs≤2^6900 :=
  ⟨tape_cap centers length _ center_entries i,
   tape_cap radii length _ (fun h z hz => (radius_entries h z hz).2) i⟩

theorem absent_kernel (b : ℕ) (hb : 23≤b) : kernelTape b = [] ∧ markTape b=[] := by
  obtain ⟨s,rfl⟩ := Nat.exists_eq_add_of_le hb
  rw [Nat.add_comm 23 s]
  exact ⟨rfl,rfl⟩

theorem input_sizes (h : ℕ) : (kernelTape h).length≤length ∧ (markTape h).length≤length := by
  by_cases hh : h<23
  · obtain ⟨hk,hu⟩ := good_lengths _ _ _ (allInputPackets h hh)
    rw [hk,hu]
    decide
  · obtain ⟨hk,hu⟩ := absent_kernel h (by omega)
    simp [hk,hu]

theorem input_at (s : ℕ) (hb : s/64<23) : Input.entry s (k s) (u s) = true := by
  have hi := Nat.mod_lt s (by decide : 0<64)
  have t := good_entry _ _ _ (allInputPackets (s/64) hb) (s%64) hi
  rw [show s/64*64+s%64=s by omega] at t
  exact t

theorem outside_input (s : ℕ) (hs : 23≤s/64) : k s=0 ∧ u s=0 := by
  obtain ⟨hk,hu⟩ := absent_kernel _ hs
  change ((kernelTape (s/64))[s%64]?).getD 0=0 ∧ ((markTape (s/64))[s%64]?).getD 0=0
  simp [hk,hu]

theorem rounded (s : ℕ) :
    |Input.exactK s-(k s:ℝ)| ≤ 1 ∧ |Input.exactU s-(u s:ℝ)| ≤ 1 := by
  by_cases hs : s/64<23
  · exact Input.entry_sound _ _ _ (input_at _ hs)
  · obtain ⟨hk,hu⟩ := outside_input s (by omega)
    simpa [hk,hu] using Input.tail_sound s (by omega)

theorem kernel_cap (s : ℕ) : (k s).natAbs ≤ 2^7720 := by
  by_cases hs : s/64<23
  · have h := input_at s hs
    simp only [Input.entry, Bool.and_eq_true, decide_eq_true_eq] at h
    exact h.2.le.trans_eq (by rw [Nat.shiftLeft_eq, Nat.one_mul])
  · rw [(outside_input s (by omega)).1]
    exact Nat.zero_le _

#print axioms caps
#print axioms rounded
#print axioms kernel_cap
end MathLab.PhaseTen.Actual
