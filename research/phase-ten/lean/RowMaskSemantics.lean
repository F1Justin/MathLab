import ActualTapes
import BlockMaskSound

namespace MathLab.PhaseTen.Actual
open Finset Packets BlockConvolution

def ak (n : ℕ) : ℤ := Int.ofNat (k n).natAbs
private def absRows (h : ℕ) : List ℤ := (kernelTape h).map fun z => Int.ofNat z.natAbs

private theorem abs_tape (n : ℕ) : tape length absRows n = ak n := by
  unfold ak k tape absRows
  rw [List.getElem?_map]
  cases eq : (kernelTape (n/length))[n%length]? <;> rfl

private theorem packet_raw (b : ℕ) (ks rows raw : ℕ → List ℤ)
    (same : ∀ h, h≤b → rows h=raw h) :
    packetDiagonal b 23 ks rows = packetDiagonal b 23 ks raw := by
  unfold packetDiagonal
  apply sum_congr rfl
  intro h _
  rw [same (b-h) (Nat.sub_le ..)]

private theorem previous_raw (b : ℕ) (ks rows raw : ℕ → List ℤ)
    (same : ∀ h, h≤b → rows h=raw h) :
    previousPacketDiagonal b 23 ks rows = previousPacketDiagonal b 23 ks raw := by
  cases b with
  | zero => rfl
  | succ b => exact packet_raw b ks rows raw (fun h hh => same h (Nat.le.step hh))

private theorem emitted_join (b : ℕ) (ks rows raw : ℕ → List ℤ)
    (ksz : ∀ h, (ks h).length≤length) (sz : ∀ h, (rows h).length≤length)
    (empty : ∀ h, 23≤h → ks h=[]) (same : ∀ h, h≤b → rows h=raw h) :
    (joinedPoly length b (tape length ks) (tape length rows)).eval radix =
      pitch*familyDiagonal b (fun h => encode (ks h)) (fun h => encode (raw h)) +
        previousDiagonal b (fun h => encode (ks h)) (fun h => encode (raw h)) := by
  have outside (n : ℕ) (hn : 23*length≤n) : tape length ks n=0 := by
    have hb := (Nat.le_div_iff_mul_le (by decide : 0<length)).mpr hn
    simp only [tape, empty _ hb, List.getElem?_nil, Option.getD_none]
  calc
    _ = radix^length*packetDiagonal b 23 ks rows + previousPacketDiagonal b 23 ks rows :=
      joinedPoly_eval length b 23 _ _ ks rows (tape_entries length ks ksz)
        (tape_entries length rows sz) outside
    _ = _ := by
      rw [← packet_pitch, family_eq_packet, previous_eq_packet,
        packet_raw b ks rows raw same, previous_raw b ks rows raw same]

private theorem row_joins (b : ℕ) (hb : b<288) :
    (joinedPoly length b k p).eval radix =
      pitch*familyDiagonal b (fun h => encode (kernelTape h))
        (fun h => encode (actualTape h).center) +
      previousDiagonal b (fun h => encode (kernelTape h))
        (fun h => encode (actualTape h).center) ∧
    (joinedPoly length b ak r).eval radix =
      pitch*familyDiagonal b (fun h => encode (absRows h))
        (fun h => encode (actualTape h).radius) +
      previousDiagonal b (fun h => encode (absRows h))
        (fun h => encode (actualTape h).radius) := by
  constructor
  · exact emitted_join b kernelTape centers _ (fun h => (input_sizes h).1)
      (fun h => (row_sizes h).1) (fun h hh => (absent_kernel h hh).1)
      (fun h hh => if_pos (show h<288 by omega))
  · rw [← (funext abs_tape : tape length absRows = ak)]
    exact emitted_join b absRows radii _
      (fun h => by simpa only [absRows, List.length_map] using (input_sizes h).1)
      (fun h => (row_sizes h).2)
      (fun h hh => by simp only [absRows, (absent_kernel h hh).1, List.map_nil])
      (fun h hh => if_pos (show h<288 by omega))

#print axioms row_joins

private theorem check_tests (b : ℕ) (q : Packet) (dc pc dr pr : ℤ)
    (ok : checkBlock b q dc pc dr pr=true) :
    let f := if b=0 then 1 else 0
    let n := min length (18421-b*length)-f
    let c := pitch*(scale*indexed (b*length) q.center-dc)-pc
    let e := pitch*(scale*indexed (b*length) q.radius-dr)-pr
    let m := pitch*(defectLimit-1)*ones length
    middleNonneg (m+c) f n=true ∧ middleNonneg (m-c) f n=true ∧
      middleNonneg (e-pitch*(2*defectLimit)*ones length) f n=true := by
  simp only [checkBlock, Bool.and_eq_true] at ok
  exact ⟨ok.1.1.2,ok.1.2,ok.2⟩

private theorem rearrange (P O D S I J C H E G : ℤ) :
    P*((D-1)*O+S*I)-(P*C+H) = P*(D-1)*O+(P*(S*I-C)-H) ∧
    P*((D-1)*O+(-S)*I)+(P*C+H) = P*(D-1)*O-(P*(S*I-C)-H) ∧
    P*((-(2*D))*O+S*J)-(P*E+G) = (P*(S*J-E)-G)-P*(2*D)*O := by
  constructor
  · ring
  constructor <;> ring

private theorem local_limits (n : ℕ) :
    let z := Int.ofNat (1 <<< n)
    (z-1).natAbs≤2^(n+1) ∧ (-(2*z)).natAbs≤2^(n+1) ∧
      z.natAbs≤2^n ∧ (-z).natAbs≤2^n := by
  let z := Int.ofNat (1 <<< n)
  have hz : z.natAbs=2^n := by change (1 <<< n : ℕ)=2^n; simp [Nat.shiftLeft_eq]
  have hs := Int.natAbs_add_le z (-1)
  have h1 : (-1:ℤ).natAbs = 1 := rfl
  rw [hz,h1] at hs
  have pos := Nat.two_pow_pos n
  change (z-1).natAbs≤_ ∧ (-(2*z)).natAbs≤_ ∧ z.natAbs≤_ ∧ (-z).natAbs≤_
  simp only [sub_eq_add_neg, Int.natAbs_neg, Int.natAbs_mul, hz, pow_succ]
  change (z+ -1).natAbs≤2^n*2 ∧ 2*2^n≤2^n*2 ∧ 2^n≤2^n ∧ 2^n≤2^n
  omega

private theorem radius_up : (2:ℕ)^6900 ≤ 2^7050 :=
  Nat.pow_le_pow_right (by decide) (by decide : 6900≤7050)

private theorem compose_masks (q d s x y p r : ℤ)
    (low : 0≤((q-1)+s*d*p)-x) (up : 0≤((q-1)+(-s)*d*p)+x)
    (slack : 0≤(-(2*q)+s*d*r)-y) :
    (s*d*p-x).natAbs<q.toNat ∧ 2*q≤s*d*r-y := by
  apply row_middle_bounds
  · convert low using 1 <;> ring
  · convert up using 1 <;> ring
  · convert slack using 1 <;> ring

#print axioms compose_masks

theorem actual_block_residual (b j : ℕ) (hb : b<288)
    (hj : j<min length (18421-b*length)) (positive : 0<b*length+j) :
    let i := b*length+j
    (scale*(i:ℤ)*p i-convolution k p i).natAbs<defectLimit.toNat ∧
      2*defectLimit ≤ scale*(i:ℤ)*r i-convolution ak r i := by
  let f := if b=0 then 1 else 0
  let count := min length (18421-b*length)-f
  let z := j-f
  have lower : f≤j := by
    dsimp only [f]
    split <;> rename_i h
    · subst b
      simp only [Nat.zero_mul,Nat.zero_add] at positive
      omega
    · omega
  have hz : z<count := by dsimp only [z,count]; omega
  have equal : f+z=j := by dsimp only [z]; omega
  have hl : f+z<length := by rw [equal]; exact hj.trans_le (Nat.min_le_left ..)
  have kind := row_mask_shape b hb
  let dc := familyDiagonal b (fun h => encode (kernelTape h)) (fun h => encode (actualTape h).center)
  let pc := previousDiagonal b (fun h => encode (kernelTape h)) (fun h => encode (actualTape h).center)
  let dr := familyDiagonal b (fun h => encode (absRows h)) (fun h => encode (actualTape h).radius)
  let pr := previousDiagonal b (fun h => encode (absRows h)) (fun h => encode (actualTape h).radius)
  have checks := check_tests b (actualTape b) dc pc dr pr (allRowPackets b hb)
  have cc : centers b=(actualTape b).center := if_pos hb
  have rr : radii b=(actualTape b).radius := if_pos hb
  have hraw := rearrange pitch (ones length) defectLimit scale
    (indexed (b*length) (centers b)) (indexed (b*length) (radii b)) dc pc dr pr
  have jc : (joinedPoly length b k p).eval radix=pitch*dc+pc := (row_joins b hb).1
  have jr : (joinedPoly length b ak r).eval radix=pitch*dr+pr := (row_joins b hb).2
  have low := actual_mask_lane false b f count z hb k p (centers b) (defectLimit-1) scale
    kernel_cap (fun i => (caps i).1) (row_sizes b).1 (center_entries b)
    (fun i hi => by simpa only [p, if_pos hi] using tape_entries length centers (fun v => (row_sizes v).1) b i)
    (local_limits 7735).1 (local_limits 7700).2.2.1 kind hz hl (by
      change middleNonneg (_ - (joinedPoly length b k p).eval radix) f count=true
      rw [jc, hraw.1, cc]
      exact checks.1)
  have up := actual_mask_lane true b f count z hb k p (centers b) (defectLimit-1) (-scale)
    kernel_cap (fun i => (caps i).1) (row_sizes b).1 (center_entries b)
    (fun i hi => by simpa only [p, if_pos hi] using tape_entries length centers (fun v => (row_sizes v).1) b i)
    (local_limits 7735).1 (local_limits 7700).2.2.2 kind hz hl (by
      change middleNonneg (_ + (joinedPoly length b k p).eval radix) f count=true
      rw [jc, hraw.2.1, cc]
      exact checks.2.1)
  have rad := actual_mask_lane false b f count z hb ak r (radii b) (-(2*defectLimit)) scale
    (fun i => kernel_cap i) (fun i => (caps i).2.trans radius_up)
    (row_sizes b).2 (fun t ht => (radius_entries b t ht).2.trans radius_up)
    (fun i hi => by simpa only [r, if_pos hi] using tape_entries length radii (fun v => (row_sizes v).2) b i)
    (local_limits 7735).2.1 (local_limits 7700).2.2.1 kind hz hl (by
      change middleNonneg (_ - (joinedPoly length b ak r).eval radix) f count=true
      rw [jr, hraw.2.2, rr]
      exact checks.2.2)
  dsimp only at low up rad
  rw [equal] at low up rad
  exact compose_masks defectLimit _ scale _ _ _ _ low up rad

/-- Every coefficient with physical index 1 through 18420 has the checked
integer defect and twice-the-limit radius slack on the ordinary tapes. -/
theorem actual_row_residual (i : ℕ) (hi : 0<i) (endIndex : i≤18420) :
    (scale*(i:ℤ)*p i-convolution k p i).natAbs<defectLimit.toNat ∧
      2*defectLimit ≤ scale*(i:ℤ)*r i-convolution ak r i := by
  have bnd : i/64<288 := by omega
  have eq : i/64*64+i%64=i := by omega
  have lane : i%64<min 64 (18421-i/64*64) := by rw [lt_min_iff]; omega
  have out := actual_block_residual (i/64) (i%64) bnd lane (by change 0<i/64*64+i%64; omega)
  change (scale*((i/64*64+i%64 : ℕ):ℤ)*p (i/64*64+i%64)-
    convolution k p (i/64*64+i%64)).natAbs<defectLimit.toNat ∧
    2*defectLimit≤scale*((i/64*64+i%64 : ℕ):ℤ)*r (i/64*64+i%64)-
      convolution ak r (i/64*64+i%64) at out
  rwa [eq] at out

#print axioms actual_block_residual
#print axioms actual_row_residual

end MathLab.PhaseTen.Actual
