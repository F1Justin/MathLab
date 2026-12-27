module

public import Lubell.MirrorLimit
public import Mirror.Estimate

@[expose] public section

/-! Theorem 3. The complement-closed version, with all finite assertions. -/

open Finset
open scoped Classical

namespace Lubell

/-- The lower family lives on the first 2d+1 coordinates. The two
conclusions about its members include the equal-pair case. The theorem
allows any larger ambient ground set. -/
theorem mirror_strong (n d : ℕ) (hd : 1 ≤ d) (h : 2 * d + 1 < n) :
    ∃ A : Family (2 * d + 1),
      (∀ s ∈ A, s.card ≤ d + 1) ∧
      (∀ s ∈ A, ∀ t ∈ A, Odd (s ∩ t).card) ∧
      IsMaxAC (Mirror.double h A) ∧ IsClosed (Mirror.double h A) ∧
      lubell (Mirror.double h A) ≤ mirrorBound n d := by
  have hm : 2 * d + 1 = 2 * d + 1 := rfl
  obtain ⟨D, hD⟩ := Mirror.small_code hm hd n
  refine ⟨Mirror.low D, fun _ hs => Mirror.low_size hm hs,
    fun _ hs _ ht => Mirror.low_odd (Mirror.odd_length hm) hs ht,
    Mirror.double_maximal h (Mirror.odd_length hm) D, Mirror.double_closed h _, ?_⟩
  rw [Mirror.double_weight, mirrorBound]
  exact (mul_le_mul_of_nonneg_left hD (by norm_num : (0 : ℝ) ≤ 2)).trans_eq (by ring)

/-- On at least four points choose the largest odd ground set of size
strictly below n. This formulation plugs directly into `closed_rate`. -/
theorem mirror_construction (n : ℕ) (hn : 4 ≤ n) :
    ∃ A : Family n, IsMaxAC A ∧ IsClosed A ∧ lubell A ≤ mirrorBound n ((n - 2) / 2) := by
  have h : 2 * ((n - 2) / 2) + 1 < n := by omega
  obtain ⟨A, _, _, hmax, hcl, hw⟩ := mirror_strong n ((n - 2) / 2) (by omega) h
  exact ⟨Mirror.double h A, hmax, hcl, hw⟩

end Lubell
