module

public import Erdos66.RemotePlanes

/-! The two properties of raw decoding needed by the tests in §4.3. -/

@[expose] public section
open Finset
open scoped Classical
noncomputable section

namespace Erdos66.Remote

structure Decoder (F : Type*) [Field F] (q : ℕ) where
  π : ℕ → Planes F
  H : Finset (Planes F)
  K : ℕ
  borrow : ∀ x < q, ∀ y < q, ∃ h ∈ H, π (x+y) - π y - h = π x
  size : ∀ a : Planes F, ((range q).filter (fun x ↦ π x = a)).card ≤ K

end Erdos66.Remote
