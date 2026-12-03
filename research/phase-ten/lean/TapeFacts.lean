import PacketFamily
import BlockPacketEvaluation

namespace MathLab.PhaseTen
open Packets BlockConvolution Finset

theorem sumTerms_eq_range (f : ℕ → ℤ) (m : ℕ) :
    sumTerms f m = ∑ i ∈ range m, f i := by
  induction m with
  | zero => simp [sumTerms]
  | succ m ih =>
    cases m with
    | zero => simp [sumTerms]
    | succ m => rw [sum_range_succ, ← ih]; rfl

theorem family_eq_packet (b : ℕ) (k p : ℕ → List ℤ) :
    familyDiagonal b (fun i => encode (k i)) (fun i => encode (p i)) =
      packetDiagonal b 23 k p := by
  unfold familyDiagonal packetDiagonal
  apply sumTerms_eq_range

theorem previous_eq_packet (b : ℕ) (k p : ℕ → List ℤ) :
    previousDiagonal b (fun i => encode (k i)) (fun i => encode (p i)) =
      previousPacketDiagonal b 23 k p := by
  cases b with
  | zero => rfl
  | succ b => exact family_eq_packet b k p

theorem accepted_within (b : ℕ) (ps : ℕ → Packet) (ks : ℕ → List ℤ)
    (ok : acceptedAt b ps ks = true) : within (ps b) = true := by
  simp only [acceptedAt, checkBlock, Bool.and_eq_true] at ok
  exact ok.1.1.1

theorem within_entries (p : Packet) (ok : within p = true) :
    p.center.length = length ∧ p.radius.length = length ∧
    (∀ z ∈ p.center, z.natAbs < 1 <<< 7050) ∧
    (∀ z ∈ p.radius, 0 ≤ z ∧ z.natAbs < 1 <<< 6900) := by
  simp only [within, Bool.and_eq_true, beq_iff_eq, List.all_eq_true,
    decide_eq_true_eq] at ok
  exact ⟨ok.1.1.1, ok.1.1.2, ok.1.2, ok.2⟩

theorem good_lengths (s : ℕ) (ks us : List ℤ)
    (ok : Input.good s ks us = true) : ks.length=64 ∧ us.length=64 := by
  simp only [Input.good, Bool.and_eq_true, beq_iff_eq] at ok
  exact ok.1

theorem good_entry (start : ℕ) (ks us : List ℤ)
    (ok : Input.good start ks us = true) (i : ℕ) (hi : i < 64) :
    Input.entry (start+i) (ks[i]?.getD 0) (us[i]?.getD 0) = true := by
  obtain ⟨hk,hu⟩ := good_lengths start ks us ok
  have hk' : i < ks.length := hk ▸ hi
  have hu' : i < us.length := hu ▸ hi
  let zs := (ks.zip us).zipIdx start
  have hz : i < zs.length := by simpa [zs, hk, hu] using hi
  have hzmem := List.getElem_mem (l := zs) (n := i) hz
  simp only [Input.good, Bool.and_eq_true, List.all_eq_true] at ok
  have h := ok.2 _ hzmem
  simpa [zs, List.getElem?_eq_getElem hk', List.getElem?_eq_getElem hu',
    Nat.add_comm] using h

theorem tape_cap (v : ℕ → List ℤ) (L C : ℕ)
    (bounds : ∀ h, ∀ z ∈ v h, z.natAbs ≤ C) (n : ℕ) :
    (tape L v n).natAbs ≤ C := by
  unfold tape
  cases eq : (v (n/L))[n%L]? with
  | none => simp
  | some z => exact bounds _ z (List.mem_of_getElem? eq)

#print axioms family_eq_packet
#print axioms within_entries
#print axioms good_entry
end MathLab.PhaseTen
