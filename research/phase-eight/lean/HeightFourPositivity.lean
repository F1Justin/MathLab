import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! Exact positivity of all four H=4 group numerators for every real n≥7.
Generated from height4-certificate.json. Every identity is checked by ring;
every sign follows from ordered-field arithmetic. No native_decide is used.
This file certifies the algebraic positivity component; the Motzkin/Jacobi
reduction and ranks 5,6 are proved in the accompanying mathematical note. -/

namespace MathLab.PhaseEight.HeightFour

def coefficient_0_0 (s : ℝ) : ℝ := (918) * s ^ 0 + (25038) * s ^ 1 + (-82446) * s ^ 2 + (90090) * s ^ 3

theorem coefficient_0_0_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_0_0 s := by
  unfold coefficient_0_0
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((918) * s ^ 0 + (25038) * s ^ 1 + (-82446) * s ^ 2 + (90090) * s ^ 3) - (918) := by
      rw [show ((918) * s ^ 0 + (25038) * s ^ 1 + (-82446) * s ^ 2 + (90090) * s ^ 3) - (918) = (12519) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + ((8853 / 2 : ℝ)) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + ((12675 / 4 : ℝ)) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((918) * s ^ 0 + (25038) * s ^ 1 + (-82446) * s ^ 2 + (90090) * s ^ 3) - ((16347 / 4 : ℝ)) := by
      rw [show ((918) * s ^ 0 + (25038) * s ^ 1 + (-82446) * s ^ 2 + (90090) * s ^ 3) - ((16347 / 4 : ℝ)) = ((20319 / 4 : ℝ)) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + ((93327 / 4 : ℝ)) * (2 * s - 1) ^ 2 * (2 - 2 * s) ^ 1 + ((118053 / 4 : ℝ)) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_0_1 (s : ℝ) : ℝ := (732) * s ^ 0 + (11572) * s ^ 1 + (-37436) * s ^ 2 + (42252) * s ^ 3

theorem coefficient_0_1_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_0_1 s := by
  unfold coefficient_0_1
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((732) * s ^ 0 + (11572) * s ^ 1 + (-37436) * s ^ 2 + (42252) * s ^ 3) - (732) := by
      rw [show ((732) * s ^ 0 + (11572) * s ^ 1 + (-37436) * s ^ 2 + (42252) * s ^ 3) - (732) = (5786) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (2213) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + ((3417 / 2 : ℝ)) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((732) * s ^ 0 + (11572) * s ^ 1 + (-37436) * s ^ 2 + (42252) * s ^ 3) - ((4881 / 2 : ℝ)) := by
      rw [show ((732) * s ^ 0 + (11572) * s ^ 1 + (-37436) * s ^ 2 + (42252) * s ^ 3) - ((4881 / 2 : ℝ)) = ((5825 / 2 : ℝ)) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + ((24621 / 2 : ℝ)) * (2 * s - 1) ^ 2 * (2 - 2 * s) ^ 1 + ((29359 / 2 : ℝ)) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_0_2 (s : ℝ) : ℝ := (168) * s ^ 0 + (1788) * s ^ 1 + (-5628) * s ^ 2 + (6552) * s ^ 3

theorem coefficient_0_2_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_0_2 s := by
  unfold coefficient_0_2
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((168) * s ^ 0 + (1788) * s ^ 1 + (-5628) * s ^ 2 + (6552) * s ^ 3) - (168) := by
      rw [show ((168) * s ^ 0 + (1788) * s ^ 1 + (-5628) * s ^ 2 + (6552) * s ^ 3) - (168) = (894) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (381) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + (306) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((168) * s ^ 0 + (1788) * s ^ 1 + (-5628) * s ^ 2 + (6552) * s ^ 3) - (474) := by
      rw [show ((168) * s ^ 0 + (1788) * s ^ 1 + (-5628) * s ^ 2 + (6552) * s ^ 3) - (474) = (537) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (2124) * (2 * s - 1) ^ 2 * (2 - 2 * s) ^ 1 + (2406) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_0_3 (s : ℝ) : ℝ := (12) * s ^ 0 + (92) * s ^ 1 + (-280) * s ^ 2 + (336) * s ^ 3

theorem coefficient_0_3_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_0_3 s := by
  unfold coefficient_0_3
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((12) * s ^ 0 + (92) * s ^ 1 + (-280) * s ^ 2 + (336) * s ^ 3) - (12) := by
      rw [show ((12) * s ^ 0 + (92) * s ^ 1 + (-280) * s ^ 2 + (336) * s ^ 3) - (12) = (46) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (22) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + (18) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((12) * s ^ 0 + (92) * s ^ 1 + (-280) * s ^ 2 + (336) * s ^ 3) - (30) := by
      rw [show ((12) * s ^ 0 + (92) * s ^ 1 + (-280) * s ^ 2 + (336) * s ^ 3) - (30) = (32) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (120) * (2 * s - 1) ^ 2 * (2 - 2 * s) ^ 1 + (130) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def numerator_0 (m s : ℝ) : ℝ := m ^ 0 * coefficient_0_0 s + m ^ 1 * coefficient_0_1 s + m ^ 2 * coefficient_0_2 s + m ^ 3 * coefficient_0_3 s

theorem numerator_0_pos (m s : ℝ) (hm : 0 ≤ m) (hs : 0 ≤ s) (ht : s ≤ 1) :
    0 < numerator_0 m s := by
  have h0 := coefficient_0_0_pos s hs ht
  have h1 := coefficient_0_1_pos s hs ht
  have h2 := coefficient_0_2_pos s hs ht
  have h3 := coefficient_0_3_pos s hs ht
  unfold numerator_0
  positivity

#print axioms numerator_0_pos

def coefficient_1_0 (s : ℝ) : ℝ := (3990) * s ^ 0 + (14562) * s ^ 1 + (-42822) * s ^ 2 + (30030) * s ^ 3

theorem coefficient_1_0_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_1_0 s := by
  unfold coefficient_1_0
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((3990) * s ^ 0 + (14562) * s ^ 1 + (-42822) * s ^ 2 + (30030) * s ^ 3) - (3990) := by
      rw [show ((3990) * s ^ 0 + (14562) * s ^ 1 + (-42822) * s ^ 2 + (30030) * s ^ 3) - (3990) = (7281) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + ((7713 / 2 : ℝ)) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + ((1317 / 4 : ℝ)) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((3990) * s ^ 0 + (14562) * s ^ 1 + (-42822) * s ^ 2 + (30030) * s ^ 3) - (2592) := by
      rw [show ((3990) * s ^ 0 + (14562) * s ^ 1 + (-42822) * s ^ 2 + (30030) * s ^ 3) - (2592) = ((6909 / 4 : ℝ)) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + (2313) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (3168) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_1_1 (s : ℝ) : ℝ := (2684) * s ^ 0 + (6528) * s ^ 1 + (-19744) * s ^ 2 + (14084) * s ^ 3

theorem coefficient_1_1_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_1_1 s := by
  unfold coefficient_1_1
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((2684) * s ^ 0 + (6528) * s ^ 1 + (-19744) * s ^ 2 + (14084) * s ^ 3) - (2684) := by
      rw [show ((2684) * s ^ 0 + (6528) * s ^ 1 + (-19744) * s ^ 2 + (14084) * s ^ 3) - (2684) = (3264) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (1592) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + ((177 / 2 : ℝ)) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((2684) * s ^ 0 + (6528) * s ^ 1 + (-19744) * s ^ 2 + (14084) * s ^ 3) - ((6010 / 3 : ℝ)) := by
      rw [show ((2684) * s ^ 0 + (6528) * s ^ 1 + (-19744) * s ^ 2 + (14084) * s ^ 3) - ((6010 / 3 : ℝ)) = ((4615 / 6 : ℝ)) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + (981) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + ((4646 / 3 : ℝ)) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_1_2 (s : ℝ) : ℝ := (576) * s ^ 0 + (972) * s ^ 1 + (-3012) * s ^ 2 + (2184) * s ^ 3

theorem coefficient_1_2_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_1_2 s := by
  unfold coefficient_1_2
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((576) * s ^ 0 + (972) * s ^ 1 + (-3012) * s ^ 2 + (2184) * s ^ 3) - (576) := by
      rw [show ((576) * s ^ 0 + (972) * s ^ 1 + (-3012) * s ^ 2 + (2184) * s ^ 3) - (576) = (486) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (219) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + (6) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((576) * s ^ 0 + (972) * s ^ 1 + (-3012) * s ^ 2 + (2184) * s ^ 3) - (470) := by
      rw [show ((576) * s ^ 0 + (972) * s ^ 1 + (-3012) * s ^ 2 + (2184) * s ^ 3) - (470) = (112) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + (135) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (250) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_1_3 (s : ℝ) : ℝ := (40) * s ^ 0 + (48) * s ^ 1 + (-152) * s ^ 2 + (112) * s ^ 3

theorem coefficient_1_3_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_1_3 s := by
  unfold coefficient_1_3
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((40) * s ^ 0 + (48) * s ^ 1 + (-152) * s ^ 2 + (112) * s ^ 3) - (40) := by
      rw [show ((40) * s ^ 0 + (48) * s ^ 1 + (-152) * s ^ 2 + (112) * s ^ 3) - (40) = (24) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (10) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((40) * s ^ 0 + (48) * s ^ 1 + (-152) * s ^ 2 + (112) * s ^ 3) - ((104 / 3 : ℝ)) := by
      rw [show ((40) * s ^ 0 + (48) * s ^ 1 + (-152) * s ^ 2 + (112) * s ^ 3) - ((104 / 3 : ℝ)) = ((16 / 3 : ℝ)) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + (6) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + ((40 / 3 : ℝ)) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def numerator_1 (m s : ℝ) : ℝ := m ^ 0 * coefficient_1_0 s + m ^ 1 * coefficient_1_1 s + m ^ 2 * coefficient_1_2 s + m ^ 3 * coefficient_1_3 s

theorem numerator_1_pos (m s : ℝ) (hm : 0 ≤ m) (hs : 0 ≤ s) (ht : s ≤ 1) :
    0 < numerator_1 m s := by
  have h0 := coefficient_1_0_pos s hs ht
  have h1 := coefficient_1_1_pos s hs ht
  have h2 := coefficient_1_2_pos s hs ht
  have h3 := coefficient_1_3_pos s hs ht
  unfold numerator_1
  positivity

#print axioms numerator_1_pos

def coefficient_2_0 (s : ℝ) : ℝ := (2073) * s ^ 0 + (39885) * s ^ 1 + (-93093) * s ^ 2 + (66495) * s ^ 3

theorem coefficient_2_0_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_2_0 s := by
  unfold coefficient_2_0
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((2073) * s ^ 0 + (39885) * s ^ 1 + (-93093) * s ^ 2 + (66495) * s ^ 3) - (2073) := by
      rw [show ((2073) * s ^ 0 + (39885) * s ^ 1 + (-93093) * s ^ 2 + (66495) * s ^ 3) - (2073) = ((39885 / 2 : ℝ)) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + ((66447 / 4 : ℝ)) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + ((39849 / 8 : ℝ)) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((2073) * s ^ 0 + (39885) * s ^ 1 + (-93093) * s ^ 2 + (66495) * s ^ 3) - (6496) := by
      rw [show ((2073) * s ^ 0 + (39885) * s ^ 1 + (-93093) * s ^ 2 + (66495) * s ^ 3) - (6496) = ((4465 / 8 : ℝ)) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + (6) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (8864) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_2_1 (s : ℝ) : ℝ := (1616) * s ^ 0 + (19350) * s ^ 1 + (-43000) * s ^ 2 + (31186) * s ^ 3

theorem coefficient_2_1_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_2_1 s := by
  unfold coefficient_2_1
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((1616) * s ^ 0 + (19350) * s ^ 1 + (-43000) * s ^ 2 + (31186) * s ^ 3) - (1616) := by
      rw [show ((1616) * s ^ 0 + (19350) * s ^ 1 + (-43000) * s ^ 2 + (31186) * s ^ 3) - (1616) = (9675) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (8600) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + ((11293 / 4 : ℝ)) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((1616) * s ^ 0 + (19350) * s ^ 1 + (-43000) * s ^ 2 + (31186) * s ^ 3) - ((26375 / 6 : ℝ)) := by
      rw [show ((1616) * s ^ 0 + (19350) * s ^ 1 + (-43000) * s ^ 2 + (31186) * s ^ 3) - ((26375 / 6 : ℝ)) = ((521 / 12 : ℝ)) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + ((1629 / 2 : ℝ)) * (2 * s - 1) ^ 2 * (2 - 2 * s) ^ 1 + ((28537 / 6 : ℝ)) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_2_2 (s : ℝ) : ℝ := (378) * s ^ 0 + (3132) * s ^ 1 + (-6570) * s ^ 2 + (4836) * s ^ 3

theorem coefficient_2_2_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_2_2 s := by
  unfold coefficient_2_2
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((378) * s ^ 0 + (3132) * s ^ 1 + (-6570) * s ^ 2 + (4836) * s ^ 3) - (378) := by
      rw [show ((378) * s ^ 0 + (3132) * s ^ 1 + (-6570) * s ^ 2 + (4836) * s ^ 3) - (378) = (1566) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + ((2979 / 2 : ℝ)) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + (528) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((378) * s ^ 0 + (3132) * s ^ 1 + (-6570) * s ^ 2 + (4836) * s ^ 3) - (906) := by
      rw [show ((378) * s ^ 0 + (3132) * s ^ 1 + (-6570) * s ^ 2 + (4836) * s ^ 3) - (906) = ((189 / 2 : ℝ)) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (360) * (2 * s - 1) ^ 2 * (2 - 2 * s) ^ 1 + (870) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_2_3 (s : ℝ) : ℝ := (28) * s ^ 0 + (168) * s ^ 1 + (-332) * s ^ 2 + (248) * s ^ 3

theorem coefficient_2_3_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_2_3 s := by
  unfold coefficient_2_3
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((28) * s ^ 0 + (168) * s ^ 1 + (-332) * s ^ 2 + (248) * s ^ 3) - (28) := by
      rw [show ((28) * s ^ 0 + (168) * s ^ 1 + (-332) * s ^ 2 + (248) * s ^ 3) - (28) = (84) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (85) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + (32) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((28) * s ^ 0 + (168) * s ^ 1 + (-332) * s ^ 2 + (248) * s ^ 3) - (60) := by
      rw [show ((28) * s ^ 0 + (168) * s ^ 1 + (-332) * s ^ 2 + (248) * s ^ 3) - (60) = (11) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (32) * (2 * s - 1) ^ 2 * (2 - 2 * s) ^ 1 + (52) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def numerator_2 (m s : ℝ) : ℝ := m ^ 0 * coefficient_2_0 s + m ^ 1 * coefficient_2_1 s + m ^ 2 * coefficient_2_2 s + m ^ 3 * coefficient_2_3 s

theorem numerator_2_pos (m s : ℝ) (hm : 0 ≤ m) (hs : 0 ≤ s) (ht : s ≤ 1) :
    0 < numerator_2 m s := by
  have h0 := coefficient_2_0_pos s hs ht
  have h1 := coefficient_2_1_pos s hs ht
  have h2 := coefficient_2_2_pos s hs ht
  have h3 := coefficient_2_3_pos s hs ht
  unfold numerator_2
  positivity

#print axioms numerator_2_pos

def coefficient_3_0 (s : ℝ) : ℝ := (1155) * s ^ 0 + (11187) * s ^ 1 + (-27807) * s ^ 2 + (19305) * s ^ 3

theorem coefficient_3_0_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_3_0 s := by
  unfold coefficient_3_0
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((1155) * s ^ 0 + (11187) * s ^ 1 + (-27807) * s ^ 2 + (19305) * s ^ 3) - (1155) := by
      rw [show ((1155) * s ^ 0 + (11187) * s ^ 1 + (-27807) * s ^ 2 + (19305) * s ^ 3) - (1155) = ((11187 / 2 : ℝ)) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + ((16941 / 4 : ℝ)) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + ((8439 / 8 : ℝ)) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((1155) * s ^ 0 + (11187) * s ^ 1 + (-27807) * s ^ 2 + (19305) * s ^ 3) - (1592) := by
      rw [show ((1155) * s ^ 0 + (11187) * s ^ 1 + (-27807) * s ^ 2 + (19305) * s ^ 3) - (1592) = ((4943 / 8 : ℝ)) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + (783) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (2248) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_3_1 (s : ℝ) : ℝ := (884) * s ^ 0 + (5314) * s ^ 1 + (-12884) * s ^ 2 + (9054) * s ^ 3

theorem coefficient_3_1_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_3_1 s := by
  unfold coefficient_3_1
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((884) * s ^ 0 + (5314) * s ^ 1 + (-12884) * s ^ 2 + (9054) * s ^ 3) - (884) := by
      rw [show ((884) * s ^ 0 + (5314) * s ^ 1 + (-12884) * s ^ 2 + (9054) * s ^ 3) - (884) = (2657) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (2093) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + ((2271 / 4 : ℝ)) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((884) * s ^ 0 + (5314) * s ^ 1 + (-12884) * s ^ 2 + (9054) * s ^ 3) - (1250) := by
      rw [show ((884) * s ^ 0 + (5314) * s ^ 1 + (-12884) * s ^ 2 + (9054) * s ^ 3) - (1250) = ((807 / 4 : ℝ)) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + ((431 / 2 : ℝ)) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (1118) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_3_2 (s : ℝ) : ℝ := (210) * s ^ 0 + (840) * s ^ 1 + (-1974) * s ^ 2 + (1404) * s ^ 3

theorem coefficient_3_2_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_3_2 s := by
  unfold coefficient_3_2
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((210) * s ^ 0 + (840) * s ^ 1 + (-1974) * s ^ 2 + (1404) * s ^ 3) - (210) := by
      rw [show ((210) * s ^ 0 + (840) * s ^ 1 + (-1974) * s ^ 2 + (1404) * s ^ 3) - (210) = (420) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + ((693 / 2 : ℝ)) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + (102) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((210) * s ^ 0 + (840) * s ^ 1 + (-1974) * s ^ 2 + (1404) * s ^ 3) - (296) := by
      rw [show ((210) * s ^ 0 + (840) * s ^ 1 + (-1974) * s ^ 2 + (1404) * s ^ 3) - (296) = (16) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + ((15 / 2 : ℝ)) * (2 * s - 1) ^ 1 * (2 - 2 * s) ^ 2 + (184) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def coefficient_3_3 (s : ℝ) : ℝ := (16) * s ^ 0 + (44) * s ^ 1 + (-100) * s ^ 2 + (72) * s ^ 3

theorem coefficient_3_3_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < coefficient_3_3 s := by
  unfold coefficient_3_3
  by_cases half : s ≤ 1 / 2
  · have hu : 0 ≤ (2 * s) := by linarith
    have hv : 0 ≤ (1 - 2 * s) := by linarith
    have h : 0 ≤ ((16) * s ^ 0 + (44) * s ^ 1 + (-100) * s ^ 2 + (72) * s ^ 3) - (16) := by
      rw [show ((16) * s ^ 0 + (44) * s ^ 1 + (-100) * s ^ 2 + (72) * s ^ 3) - (16) = (22) * (2 * s) ^ 1 * (1 - 2 * s) ^ 2 + (19) * (2 * s) ^ 2 * (1 - 2 * s) ^ 1 + (6) * (2 * s) ^ 3 * (1 - 2 * s) ^ 0 by ring]
      positivity
    linarith
  · have hu : 0 ≤ (2 * s - 1) := by linarith
    have hv : 0 ≤ (2 - 2 * s) := by linarith
    have h : 0 ≤ ((16) * s ^ 0 + (44) * s ^ 1 + (-100) * s ^ 2 + (72) * s ^ 3) - ((65 / 3 : ℝ)) := by
      rw [show ((16) * s ^ 0 + (44) * s ^ 1 + (-100) * s ^ 2 + (72) * s ^ 3) - ((65 / 3 : ℝ)) = ((1 / 3 : ℝ)) * (2 * s - 1) ^ 0 * (2 - 2 * s) ^ 3 + (1) * (2 * s - 1) ^ 2 * (2 - 2 * s) ^ 1 + ((31 / 3 : ℝ)) * (2 * s - 1) ^ 3 * (2 - 2 * s) ^ 0 by ring]
      positivity
    linarith

def numerator_3 (m s : ℝ) : ℝ := m ^ 0 * coefficient_3_0 s + m ^ 1 * coefficient_3_1 s + m ^ 2 * coefficient_3_2 s + m ^ 3 * coefficient_3_3 s

theorem numerator_3_pos (m s : ℝ) (hm : 0 ≤ m) (hs : 0 ≤ s) (ht : s ≤ 1) :
    0 < numerator_3 m s := by
  have h0 := coefficient_3_0_pos s hs ht
  have h1 := coefficient_3_1_pos s hs ht
  have h2 := coefficient_3_2_pos s hs ht
  have h3 := coefficient_3_3_pos s hs ht
  unfold numerator_3
  positivity

#print axioms numerator_3_pos

end MathLab.PhaseEight.HeightFour
