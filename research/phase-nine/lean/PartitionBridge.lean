import Mathlib.Data.Finset.Powerset
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import MathLab.PartitionCounterexample.Recurrence

/-! Labelled set partitions as genuine families of disjoint nonempty blocks.
The distinguished block containing a new label can be removed or reinserted.
Large-block counts are preserved with the exact indicated change. -/
namespace MathLab.PhaseNine.Partitions

variable {α : Type*} [DecidableEq α]
abbrev Family (α : Type*) := Finset (Finset α)

def IsPartition (P : Family α) (s : Finset α) : Prop :=
  (∀ b ∈ P, b.Nonempty ∧ b ⊆ s) ∧
  (∀ x ∈ s, ∃! b, b ∈ P ∧ x ∈ b)

def marks (j : ℕ) (P : Family α) : ℕ := (P.filter fun b => j ≤ b.card).card

theorem erase_block {P : Family α} {s b : Finset α} (h : IsPartition P s) (hb : b ∈ P) :
    IsPartition (P.erase b) (s \ b) := by
  constructor
  · intro c hc
    obtain ⟨hne, hmem⟩ := Finset.mem_erase.mp hc
    refine ⟨(h.1 c hmem).1, ?_⟩
    intro x hx
    have xs := (h.1 c hmem).2 hx
    exact Finset.mem_sdiff.mpr ⟨xs, fun xb =>
      hne ((h.2 x xs).unique ⟨hmem, hx⟩ ⟨hb, xb⟩)⟩
  · intro x hx
    obtain ⟨xs, hn⟩ := Finset.mem_sdiff.mp hx
    obtain ⟨c, ⟨hc, xc⟩, hu⟩ := h.2 x xs
    refine ⟨c, ⟨Finset.mem_erase.mpr ⟨?_, hc⟩, xc⟩, ?_⟩
    · intro e
      exact hn (e ▸ xc)
    · intro d hd
      exact hu d ⟨(Finset.mem_erase.mp hd.1).2, hd.2⟩

theorem add_block {P : Family α} {s b : Finset α} (h : IsPartition P s)
    (hb : b.Nonempty) (hd : Disjoint s b) : IsPartition (insert b P) (s ∪ b) := by
  constructor
  · intro c hc
    rcases Finset.mem_insert.mp hc with rfl | hm
    · exact ⟨hb, fun _ hx => Finset.mem_union_right _ hx⟩
    · exact ⟨(h.1 c hm).1, fun _ hx => Finset.mem_union_left _ ((h.1 c hm).2 hx)⟩
  · intro x hx
    rcases Finset.mem_union.mp hx with xs | xb
    · obtain ⟨c, ⟨hc, xc⟩, hu⟩ := h.2 x xs
      refine ⟨c, ⟨Finset.mem_insert_of_mem hc, xc⟩, ?_⟩
      intro d hd'
      rcases Finset.mem_insert.mp hd'.1 with rfl | hm
      · exact (Finset.disjoint_left.mp hd xs hd'.2).elim
      · exact hu d ⟨hm, hd'.2⟩
    · refine ⟨b, ⟨Finset.mem_insert_self .., xb⟩, ?_⟩
      intro d hd'
      rcases Finset.mem_insert.mp hd'.1 with e | hm
      · exact e
      · exact (Finset.disjoint_left.mp hd ((h.1 d hm).2 hd'.2) xb).elim

private theorem sdiff_add {s b : Finset α} {a : α} (hn : a ∉ s) :
    insert a s \ insert a b = s \ b := by
  ext x
  by_cases xa : x = a <;> simp_all

private theorem sdiff_union_companions {s b : Finset α} {a : α} (hb : b ⊆ s) :
    (s \ b) ∪ insert a b = insert a s := by
  ext x
  simp only [Finset.mem_union, Finset.mem_sdiff, Finset.mem_insert]
  by_cases h : x ∈ b
  · have xs := hb h
    simp [h, xs]
  · simp [h, or_comm]

private theorem outside_block {P : Family α} {s b : Finset α} {a : α}
    (ha : a ∉ s) (h : IsPartition P (s \ b)) : insert a b ∉ P := by
  intro hmem
  exact ha (Finset.mem_sdiff.mp ((h.1 _ hmem).2 (Finset.mem_insert_self ..))).1

theorem add_companions {P : Family α} {s b : Finset α} {a : α}
    (ha : a ∉ s) (hb : b ⊆ s) (h : IsPartition P (s \ b)) :
    IsPartition (insert (insert a b) P) (insert a s) := by
  rw [← sdiff_union_companions hb]
  apply add_block h (Finset.insert_nonempty ..)
  apply Finset.disjoint_left.mpr
  intro x hx hi
  obtain ⟨xs, xb⟩ := Finset.mem_sdiff.mp hx
  rcases Finset.mem_insert.mp hi with rfl | hi'
  · exact ha xs
  · exact xb hi'

theorem marks_insert (j : ℕ) {P : Family α} {b : Finset α} (h : b ∉ P) :
    marks j (insert b P) = marks j P + (if j ≤ b.card then 1 else 0) := by
  rw [marks, Finset.filter_insert]
  by_cases hj : j ≤ b.card <;> simp [hj, marks, h]

/-- The fiber over a prescribed companion set, with the actual number of
marked blocks tracked on both sides. -/
def blockFiberEquiv {s b : Finset α} {a : α} (ha : a ∉ s) (hb : b ⊆ s) (j k : ℕ) :
    {P : Family α // IsPartition P (s \ b) ∧ marks j P = k} ≃
    {Q : Family α // IsPartition Q (insert a s) ∧ insert a b ∈ Q ∧
      marks j Q = k + (if j ≤ b.card+1 then 1 else 0)} := by
  have ab : a ∉ b := fun h => ha (hb h)
  refine {
    toFun := fun p => ⟨insert (insert a b) p.1, add_companions ha hb p.2.1,
      Finset.mem_insert_self .., ?_⟩
    invFun := fun q => ⟨q.1.erase (insert a b), ?_, ?_⟩
    left_inv := fun p => Subtype.ext (Finset.erase_insert (outside_block ha p.2.1))
    right_inv := fun q => Subtype.ext (Finset.insert_erase q.2.2.1) }
  · rw [marks_insert j (outside_block ha p.2.1), p.2.2,
        Finset.card_insert_of_notMem ab]
  · simpa only [sdiff_add ha] using erase_block q.2.1 q.2.2.1
  · have e := marks_insert j (Finset.notMem_erase (insert a b) q.1)
    rw [Finset.insert_erase q.2.2.1, Finset.card_insert_of_notMem ab, q.2.2.2] at e
    exact (Nat.add_right_cancel e).symm

theorem blockFiber_card {s b : Finset α} {a : α} (ha : a ∉ s) (hb : b ⊆ s) (j k : ℕ) :
    Nat.card {P : Family α // IsPartition P (s \ b) ∧ marks j P = k} =
    Nat.card {Q : Family α // IsPartition Q (insert a s) ∧ insert a b ∈ Q ∧
      marks j Q = k + (if j ≤ b.card+1 then 1 else 0)} :=
  Nat.card_congr (blockFiberEquiv ha hb j k)

abbrev Counted (s : Finset α) (j k : ℕ) :=
  {P : Family α // IsPartition P s ∧ marks j P = k}

noncomputable instance instCountedFintype (s : Finset α) (j k : ℕ) :
    Fintype (Counted s j k) := by
  classical
  let t := s.powerset.powerset.filter fun P => IsPartition P s ∧ marks j P = k
  apply Fintype.ofFinset t
  intro x
  change x ∈ t ↔ IsPartition x s ∧ marks j x = k
  simp only [t, Finset.mem_filter, Finset.mem_powerset, and_iff_right_iff_imp]
  intro hx b hb
  exact Finset.mem_powerset.mpr ((hx.1.1 b hb).2)

private theorem addToRemainder {t b : Finset α} (h : Disjoint t b)
    (x : Finset α) (hx : x = t ∪ b) : x \ b = t := by
  subst x
  ext u
  simp only [Finset.mem_sdiff, Finset.mem_union]
  constructor
  · intro hu
    exact hu.1.resolve_right hu.2
  · intro hu
    exact ⟨Or.inl hu, fun he => Finset.disjoint_left.mp h hu he⟩

private def attachMarked {t b : Finset α} (hb : b.Nonempty) (hd : Disjoint t b)
    (j k : ℕ) (hj : j ≤ b.card) :
    {P : Family α // IsPartition P t ∧ marks j P + 1 = k} ≃
    {Q : Family α // IsPartition Q (t ∪ b) ∧ b ∈ Q ∧ marks j Q = k} := by
  have fresh : ∀ P : Family α, IsPartition P t → b ∉ P := by
    intro P hp hmem
    obtain ⟨u, hu⟩ := hb
    exact Finset.disjoint_left.mp hd ((hp.1 b hmem).2 hu) hu
  refine {
    toFun := fun p => ⟨insert b p.1, add_block p.2.1 hb hd, Finset.mem_insert_self .., ?_⟩
    invFun := fun q => ⟨q.1.erase b, ?_, ?_⟩
    left_inv := fun p => Subtype.ext (Finset.erase_insert (fresh _ p.2.1))
    right_inv := fun q => Subtype.ext (Finset.insert_erase q.2.2.1) }
  · simpa only [marks_insert j (fresh _ p.2.1), ite_eq_left hj] using p.2.2
  · simpa only [addToRemainder hd _ rfl] using erase_block q.2.1 q.2.2.1
  · have h := marks_insert j (Finset.notMem_erase b q.1)
    rw [Finset.insert_erase q.2.2.1, ite_eq_left hj, q.2.2.2] at h
    exact h.symm

/-- Insert the new label into an old marked block. Specifying the old block
identifies the same marked-block count before and after insertion. -/
def growLargeFiber {s b : Finset α} {a : α} (ha : a ∉ s) (hb : b ⊆ s)
    (j k : ℕ) (hj : 0 < j) (hl : j ≤ b.card) :
    {P : Family α // IsPartition P s ∧ b ∈ P ∧ marks j P = k} ≃
    {Q : Family α // IsPartition Q (insert a s) ∧ insert a b ∈ Q ∧ marks j Q = k} := by
  have ab : a ∉ b := fun h => ha (hb h)
  have bn : b.Nonempty := Finset.card_pos.mp (lt_of_lt_of_le hj hl)
  have hd : Disjoint (s \ b) b := Finset.disjoint_left.mpr
    (fun _ h => (Finset.mem_sdiff.mp h).2)
  have hd' : Disjoint (s \ b) (insert a b) := by
    apply Finset.disjoint_left.mpr
    intro x hx hi
    obtain ⟨xs, xb⟩ := Finset.mem_sdiff.mp hx
    rcases Finset.mem_insert.mp hi with rfl | hi'
    · exact ha xs
    · exact xb hi'
  have union_old : (s \ b) ∪ b = s := by
    ext x
    simp only [Finset.mem_union, Finset.mem_sdiff]
    by_cases h : x ∈ b
    · simp [h, hb h]
    · simp [h]
  have hl' : j ≤ (insert a b).card := by
    rw [Finset.card_insert_of_notMem ab]
    omega
  simpa only [union_old, sdiff_union_companions hb] using
    (attachMarked bn hd j k hl).symm.trans
      (attachMarked (Finset.insert_nonempty ..) hd' j k hl')

def largeBlocks (j : ℕ) (P : Family α) := P.filter fun b => j ≤ b.card

private def interchange (s : Finset α) (j k : ℕ) :
    ((p : Counted s j k) × ↥(largeBlocks j p.1)) ≃
    ((b : ↥(s.powerset.filter fun b => j ≤ b.card)) ×
      {P : Family α // IsPartition P s ∧ b.1 ∈ P ∧ marks j P = k}) where
  toFun
    | ⟨p, b⟩ => by
      obtain ⟨hb, hl⟩ := Finset.mem_filter.mp b.2
      exact ⟨⟨b.1, Finset.mem_filter.mpr
        ⟨Finset.mem_powerset.mpr ((p.2.1.1 _ hb).2), hl⟩⟩, ⟨p.1, p.2.1, hb, p.2.2⟩⟩
  invFun
    | ⟨b, p⟩ => ⟨⟨p.1, p.2.1, p.2.2.2⟩,
        ⟨b.1, Finset.mem_filter.mpr ⟨p.2.2.1, (Finset.mem_filter.mp b.2).2⟩⟩⟩
  left_inv := by rintro ⟨⟨p, hp⟩, ⟨b, hb⟩⟩; rfl
  right_inv := by rintro ⟨⟨b, hb⟩, ⟨p, hp⟩⟩; rfl

/-- The complete contribution from joining an already large block has k
choices for each old partition with k large blocks. -/
theorem large_branch_card {s : Finset α} {a : α} (ha : a ∉ s) (j k : ℕ) (hj : 0 < j) :
    Nat.card ((b : ↥(s.powerset.filter fun b => j ≤ b.card)) ×
      {Q : Family α // IsPartition Q (insert a s) ∧ insert a b.1 ∈ Q ∧ marks j Q = k}) =
    Nat.card (Counted s j k) * k := by
  classical
  let e := (interchange s j k).trans (Equiv.sigmaCongrRight fun b =>
    growLargeFiber ha (Finset.mem_powerset.mp (Finset.mem_filter.mp b.2).1)
      j k hj (Finset.mem_filter.mp b.2).2)
  rw [← Nat.card_congr e, Nat.card_sigma]
  calc
    (∑ p : Counted s j k, Nat.card ↥(largeBlocks j p.1)) = ∑ _ : Counted s j k, k := by
      apply Finset.sum_congr rfl
      intro p _
      rw [Nat.card_eq_fintype_card, Fintype.card_coe]
      exact p.2.2
    _ = _ := by simp [Nat.card_eq_fintype_card]

abbrev Fiber (s : Finset α) (a : α) (b : Finset α) (j k : ℕ) :=
  {Q : Family α // IsPartition Q (insert a s) ∧ insert a b ∈ Q ∧ marks j Q = k}

private noncomputable instance instFiniteFiber (s : Finset α) (a : α) (b : Finset α)
    (j k : ℕ) : Finite (Fiber s a b j k) := by
  let f : Fiber s a b j k → Counted (insert a s) j k :=
    fun q => ⟨q.1, q.2.1, q.2.2.2⟩
  exact Finite.of_injective f (fun _ _ he =>
    Subtype.ext (congrArg (fun p : Counted (insert a s) j k => p.1) he))

/-- Each partition has a unique companion set, since the new label lies
in exactly one of its blocks. -/
noncomputable def forgetCompanions {s : Finset α} {a : α} (ha : a ∉ s) (j k : ℕ) :
    ((b : ↥s.powerset) × Fiber s a b.1 j k) ≃ Counted (insert a s) j k := by
  let f : ((b : ↥s.powerset) × Fiber s a b.1 j k) → Counted (insert a s) j k :=
    fun ⟨_, q⟩ => ⟨q.1, q.2.1, q.2.2.2⟩
  apply Equiv.ofBijective f
  constructor
  · rintro ⟨b,p⟩ ⟨c,q⟩ h
    have ep : p.1 = q.1 := congrArg Subtype.val h
    have hbp : insert a b.1 ∈ q.1 := ep ▸ p.2.2.1
    have eb := (q.2.1.2 a (Finset.mem_insert_self ..)).unique
      ⟨hbp, Finset.mem_insert_self ..⟩ ⟨q.2.2.1, Finset.mem_insert_self ..⟩
    have e := congrArg (fun x : Finset α => x.erase a) eb
    have ab : a ∉ b.1 := fun h' => ha ((Finset.mem_powerset.mp b.2) h')
    have ac : a ∉ c.1 := fun h' => ha ((Finset.mem_powerset.mp c.2) h')
    simp only [Finset.erase_insert ab, Finset.erase_insert ac] at e
    have bc : b = c := Subtype.ext e
    subst c
    exact Sigma.ext rfl (heq_of_eq (Subtype.ext ep))
  · intro q
    obtain ⟨B, ⟨hB, aB⟩, _⟩ := q.2.1.2 a (Finset.mem_insert_self ..)
    have subset : B.erase a ⊆ s := by
      intro x hx
      obtain ⟨xn, xm⟩ := Finset.mem_erase.mp hx
      exact (Finset.mem_insert.mp ((q.2.1.1 _ hB).2 xm)).resolve_left xn
    refine ⟨⟨⟨B.erase a, Finset.mem_powerset.mpr subset⟩,
             ⟨q.1, q.2.1, ?_, q.2.2⟩⟩, rfl⟩
    simpa only [Finset.insert_erase aB] using hB

theorem fiber_count {s b : Finset α} {a : α} (ha : a ∉ s) (hb : b ⊆ s)
    (j k : ℕ) :
    Nat.card (Fiber s a b j k) =
      if j ≤ b.card+1 then
        if k = 0 then 0 else Nat.card (Counted (s \ b) j (k-1))
      else Nat.card (Counted (s \ b) j k) := by
  split
  · rename_i hj
    cases k with
    | zero =>
      simp only [ite_true]
      have ab : a ∉ b := fun h => ha (hb h)
      have empty : IsEmpty (Fiber s a b j 0) := ⟨fun q => by
        have e := marks_insert j (Finset.notMem_erase (insert a b) q.1)
        rw [Finset.insert_erase q.2.2.1, Finset.card_insert_of_notMem ab,
            ite_eq_left hj, q.2.2.2] at e
        omega⟩
      exact Nat.card_of_isEmpty
    | succ k =>
      simpa only [hj, ite_true, Nat.succ_eq_add_one, Nat.add_sub_cancel,
        Nat.add_one_ne_zero, ite_false] using (blockFiber_card ha hb j k).symm
  · rename_i hj
    simpa only [hj, ite_false, Nat.add_zero] using (blockFiber_card ha hb j k).symm

/-- Full labelled-set recurrence, with companion sets explicit. Its large
branch is k times the old row. The only mark gained in the finite remaining
sum occurs at exactly j-1 companions. -/
theorem labelled_set_recurrence {s : Finset α} {a : α} (ha : a ∉ s) (j k : ℕ)
    (hj : 0 < j) :
    Nat.card (Counted (insert a s) j k) = Nat.card (Counted s j k) * k +
      ∑ b ∈ s.powerset.filter (fun b => b.card < j),
        (if j ≤ b.card+1 then
           if k = 0 then 0 else Nat.card (Counted (s \ b) j (k-1))
         else Nat.card (Counted (s \ b) j k)) := by
  classical
  have total := Nat.card_congr (forgetCompanions ha j k)
  rw [Nat.card_sigma, Finset.sum_coe_sort _ (fun b => Nat.card (Fiber s a b j k))] at total
  have large := large_branch_card ha j k hj
  change Nat.card ((b : ↥(s.powerset.filter fun b => j ≤ b.card)) × Fiber s a b.1 j k) = _ at large
  rw [Nat.card_sigma, Finset.sum_coe_sort _ (fun b => Nat.card (Fiber s a b j k))] at large
  let f := fun b : Finset α => Nat.card (Fiber s a b j k)
  have two := Finset.sum_filter_add_sum_filter_not s.powerset (fun b => j ≤ b.card) f
  rw [← total, ← two, large]
  congr 1
  simp only [not_le]
  apply Finset.sum_congr rfl
  intro b hb
  exact fiber_count ha (Finset.mem_powerset.mp (Finset.mem_filter.mp hb).1) j k

private structure BijectionOn (s t : Finset ℕ) where
  f : ℕ → ℕ
  g : ℕ → ℕ
  fg : ∀ x ∈ s, f x ∈ t
  gf : ∀ y ∈ t, g y ∈ s
  left : ∀ x ∈ s, g (f x) = x
  right : ∀ y ∈ t, f (g y) = y

private def BijectionOn.inv {s t : Finset ℕ} (d : BijectionOn s t) :
    BijectionOn t s := ⟨d.g, d.f, d.gf, d.fg, d.right, d.left⟩

private theorem BijectionOn.blockInv {s t b : Finset ℕ} (d : BijectionOn s t) (hb : b ⊆ s) :
    (b.image d.f).image d.g = b := by
  rw [Finset.image_image]
  calc
    _ = b.image id := Finset.image_congr (fun x hx => d.left x (hb hx))
    _ = _ := Finset.image_id ..

private theorem BijectionOn.blockCard {s t b : Finset ℕ} (d : BijectionOn s t) (hb : b ⊆ s) :
    (b.image d.f).card = b.card := by
  apply Finset.card_image_of_injOn
  intro x hx y hy he
  simpa only [d.left x (hb hx), d.left y (hb hy)] using congrArg d.g he

private theorem BijectionOn.familyInv {s t : Finset ℕ} {P : Family ℕ} (d : BijectionOn s t)
    (hp : IsPartition P s) : (P.image (Finset.image d.f)).image (Finset.image d.g) = P := by
  rw [Finset.image_image]
  calc
    _ = P.image id := Finset.image_congr (fun b hb => d.blockInv ((hp.1 b hb).2))
    _ = _ := Finset.image_id ..

private theorem BijectionOn.partition {s t : Finset ℕ} {P : Family ℕ} (d : BijectionOn s t)
    (hp : IsPartition P s) : IsPartition (P.image (Finset.image d.f)) t := by
  constructor
  · intro b hb
    obtain ⟨c, hc, rfl⟩ := Finset.mem_image.mp hb
    refine ⟨(hp.1 c hc).1.image _, ?_⟩
    intro y hy
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hy
    exact d.fg x ((hp.1 c hc).2 hx)
  · intro y hy
    obtain ⟨c, ⟨hc, xc⟩, hu⟩ := hp.2 (d.g y) (d.gf y hy)
    refine ⟨c.image d.f, ⟨Finset.mem_image_of_mem _ hc, ?_⟩, ?_⟩
    · exact Finset.mem_image.mpr ⟨d.g y, xc, d.right y hy⟩
    · intro b hb
      obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hb.1
      obtain ⟨x, hxe, fxy⟩ := Finset.mem_image.mp hb.2
      have xe : d.g y = x := fxy ▸ d.left x ((hp.1 e he).2 hxe)
      exact congrArg (Finset.image d.f) (hu e ⟨he, xe.symm ▸ hxe⟩)

private theorem BijectionOn.markCount {s t : Finset ℕ} {P : Family ℕ} (d : BijectionOn s t)
    (hp : IsPartition P s) (j : ℕ) : marks j (P.image (Finset.image d.f)) = marks j P := by
  unfold marks
  rw [Finset.filter_image, Finset.card_image_of_injOn]
  · congr 1
    apply Finset.filter_congr
    intro b hb
    rw [d.blockCard ((hp.1 b hb).2)]
  · intro b hb c hc he
    have h₁ := d.blockInv ((hp.1 b (Finset.mem_filter.mp hb).1).2)
    have h₂ := d.blockInv ((hp.1 c (Finset.mem_filter.mp hc).1).2)
    simpa only [h₁, h₂] using congrArg (Finset.image d.g) he

theorem count_relabel {s t : Finset ℕ} (h : s.card = t.card) (j k : ℕ) :
    Nat.card (Counted s j k) = Nat.card (Counted t j k) := by
  classical
  let e := Finset.equivOfCardEq h
  let f := fun x => if hx : x ∈ s then (e ⟨x,hx⟩).1 else 0
  let g := fun y => if hy : y ∈ t then (e.symm ⟨y,hy⟩).1 else 0
  let d : BijectionOn s t := {
    f := f, g := g
    fg := fun x hx => by simpa only [f, dite_eq_left hx] using (e ⟨x,hx⟩).2
    gf := fun y hy => by simpa only [g, dite_eq_left hy] using (e.symm ⟨y,hy⟩).2
    left := fun x hx => by simp [f, g, hx, (e ⟨x,hx⟩).2]
    right := fun y hy => by simp [f, g, hy, (e.symm ⟨y,hy⟩).2] }
  apply Nat.card_congr
  exact {
    toFun := fun p => ⟨p.1.image (Finset.image d.f), d.partition p.2.1, (d.markCount p.2.1 j).trans p.2.2⟩
    invFun := fun q => ⟨q.1.image (Finset.image d.g), d.inv.partition q.2.1, (d.inv.markCount q.2.1 j).trans q.2.2⟩
    left_inv := fun p => Subtype.ext (d.familyInv p.2.1)
    right_inv := fun q => Subtype.ext (d.inv.familyInv q.2.1) }

/-- The coefficient in the labelled-partition definition. -/
noncomputable def coefficient (m j k : ℕ) := Nat.card (Counted (Finset.range m) j k)

/-- Number of companion sets of fixed size, independently of mark counts. -/
theorem sum_sizes (s : Finset ℕ) (j : ℕ) (f : ℕ → ℕ) :
    (∑ b ∈ s.powerset.filter (fun b => b.card < j), f b.card) =
    ∑ h ∈ Finset.range j, s.card.choose h * f h := by
  classical
  let S := s.powerset.filter fun b => b.card < j
  have ht : ∀ b ∈ S, b.card ∈ Finset.range j := fun _ h =>
    Finset.mem_range.mpr (Finset.mem_filter.mp h).2
  rw [← Finset.sum_fiberwise_of_maps_to ht (fun b => f b.card)]
  apply Finset.sum_congr rfl
  intro h hh
  have hh' := Finset.mem_range.mp hh
  have fibers : S.filter (fun b => b.card = h) = Finset.powersetCard h s := by
    ext b
    simp only [S, Finset.mem_filter, Finset.mem_powerset, Finset.mem_powersetCard]
    aesop
  calc
    _ = ∑ b ∈ S.filter (fun b => b.card = h), f h := by
      apply Finset.sum_congr rfl
      intro b hb
      rw [(Finset.mem_filter.mp hb).2]
    _ = _ := by simp [fibers, Finset.card_powersetCard]

theorem binomial_recurrence (m j k : ℕ) (hj : 0 < j) :
    coefficient (m+1) j k = coefficient m j k * k +
      ∑ h ∈ Finset.range j, m.choose h *
        (if j ≤ h+1 then if k = 0 then 0 else coefficient (m-h) j (k-1)
         else coefficient (m-h) j k) := by
  classical
  let s := Finset.range m
  let f := fun h => if j ≤ h+1 then if k = 0 then 0 else coefficient (m-h) j (k-1)
                    else coefficient (m-h) j k
  have hm : m ∉ s := by simp [s]
  have hrec := labelled_set_recurrence hm j k hj
  change Nat.card (Counted (Finset.range (m+1)) j k) = _
  rw [Finset.range_add_one]
  change Nat.card (Counted (insert m s) j k) = Nat.card (Counted s j k) * k +
    ∑ h ∈ Finset.range j, m.choose h * f h
  rw [hrec]
  congr 1
  calc
    _ = ∑ b ∈ s.powerset.filter (fun b => b.card < j), f b.card := by
      apply Finset.sum_congr rfl
      intro b hb
      have sub := Finset.mem_powerset.mp (Finset.mem_filter.mp hb).1
      have er : (s \ b).card = (Finset.range (m-b.card)).card := by
        simp [Finset.card_sdiff_of_subset sub, s]
      simp only [f, coefficient, count_relabel er]
    _ = _ := by simpa only [s, Finset.card_range] using sum_sizes s j f

theorem marks_bound {s : Finset α} {P : Family α} (h : IsPartition P s) (j : ℕ) :
    marks j P * j ≤ s.card := by
  classical
  let S := P.filter fun b => j ≤ b.card
  have disj : (↑S : Set (Finset α)).PairwiseDisjoint id := by
    intro b hb c hc ne
    apply Finset.disjoint_left.mpr
    intro x xb xc
    have bm := (Finset.mem_filter.mp hb).1
    have cm := (Finset.mem_filter.mp hc).1
    exact ne ((h.2 x ((h.1 b bm).2 xb)).unique ⟨bm, xb⟩ ⟨cm, xc⟩)
  have sub : S.biUnion id ⊆ s := by
    intro x hx
    obtain ⟨b, hb, hxb⟩ := Finset.mem_biUnion.mp hx
    exact (h.1 b (Finset.mem_filter.mp hb).1).2 hxb
  calc
    _ = ∑ _ ∈ S, j := by simp [S, marks]
    _ ≤ ∑ b ∈ S, b.card := Finset.sum_le_sum (fun b hb => (Finset.mem_filter.mp hb).2)
    _ = (S.biUnion id).card := (Finset.card_biUnion disj).symm
    _ ≤ _ := Finset.card_le_card sub

theorem coefficient_vanish (m j k : ℕ) (h : m < k*j) : coefficient m j k = 0 := by
  have empty : IsEmpty (Counted (Finset.range m) j k) := ⟨fun p => by
    have key := marks_bound p.2.1 j
    rw [p.2.2, Finset.card_range] at key
    omega⟩
  exact Nat.card_of_isEmpty

private def emptyPartition (j : ℕ) : Counted (Finset.range 0) j 0 := by
  refine ⟨∅, ?_, ?_⟩
  · simp [IsPartition]
  · simp [marks]

theorem coefficient_initial (j : ℕ) : coefficient 0 j 0 = 1 := by
  have unique (p : Counted (Finset.range 0) j 0) : p.1 = ∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro b hb
    obtain ⟨x, hx⟩ := (p.2.1.1 b hb).1
    have hm := (p.2.1.1 b hb).2 hx
    simp at hm
  let e : Counted (Finset.range 0) j 0 ≃ Unit := {
    toFun := fun _ => .unit
    invFun := fun _ => emptyPartition j
    left_inv := fun p => Subtype.ext ((unique _).trans (unique p).symm)
    right_inv := by intro x; cases x; rfl }
  change Nat.card (Counted (Finset.range 0) j 0) = 1
  rw [Nat.card_congr e]
  simp

open PartitionCounterexample

noncomputable def semanticRow (m : ℕ) : Row :=
  ((List.range (m/9+1)).map (coefficient m 9)).toArray

private theorem semantic_get (m k : ℕ) : (semanticRow m).getD k 0 = coefficient m 9 k := by
  by_cases hk : k < m/9+1
  · simp [semanticRow, Array.getD, hk]
  · have hh : m < k*9 := by omega
    simp [semanticRow, Array.getD, hk, coefficient_vanish m 9 k hh]

private theorem history_read (m h k : ℕ) (hh : h ≤ 8) :
    ((history semanticRow m)[8-h]!).getD k 0 =
      if h ≤ m then coefficient (m-h) 9 k else 0 := by
  have hi : 8-h < 9 := by omega
  have he : 8 ≤ m+(8-h) ↔ h ≤ m := by omega
  have hv : m+(8-h)-8 = m-h := by omega
  by_cases hc : h ≤ m
  · simpa [history, hi, he, hc, hv] using semantic_get (m-h) k
  · simp [history, hi, he, hc, Array.getD]

private theorem history_choose (m h k : ℕ) (hh : h ≤ 8) :
    m.choose h * ((history semanticRow m)[8-h]!).getD k 0 =
      m.choose h * coefficient (m-h) 9 k := by
  rw [history_read m h k hh]
  by_cases hl : h ≤ m
  · simp [hl]
  · simp [hl, Nat.choose_eq_zero_of_lt (Nat.lt_of_not_ge hl)]

private theorem coefficient_step_entry (m k : ℕ) :
    coefficient (m+1) 9 k = coefficientStep m (history semanticRow m) k := by
  have h0 : ((history semanticRow m)[8]!).getD k 0 = coefficient m 9 k := by
    simpa only [Nat.sub_zero, Nat.zero_le, ite_true] using history_read m 0 k (by decide)
  have h1 := history_choose m 1 k (by decide)
  have h2 := history_choose m 2 k (by decide)
  have h3 := history_choose m 3 k (by decide)
  have h4 := history_choose m 4 k (by decide)
  have h5 := history_choose m 5 k (by decide)
  have h6 := history_choose m 6 k (by decide)
  have h7 := history_choose m 7 k (by decide)
  have h8 := history_choose m 8 (k-1) (by decide)
  simp only [Nat.reduceSub, Nat.choose_one_right] at h1 h2 h3 h4 h5 h6 h7 h8
  unfold coefficientStep
  rw [h0, h1, h2, h3, h4, h5, h6, h7, h8]
  have hr := binomial_recurrence m 9 k (by decide)
  by_cases hk : k = 0
  · subst k
    simpa [Finset.sum_range_succ, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using hr
  · simpa [Finset.sum_range_succ, hk, Nat.add_mul, Nat.mul_comm, Nat.add_assoc,
        Nat.add_comm, Nat.add_left_comm] using hr

/-- The original nine-row integer program counts labelled set partitions
of {0,...,n-1} with exactly k blocks of size at least nine, at every row. -/
theorem executable_labelled_counts (n : ℕ) :
    coefficients n = (List.range (n/9+1)).map (coefficient n 9) := by
  have h0 : semanticRow 0 = #[1] := by simp [semanticRow, coefficient_initial]
  have hs (m : ℕ) : semanticRow (m+1) =
      ((List.range ((m+1)/9+1)).map (coefficientStep m (history semanticRow m))).toArray := by
    unfold semanticRow
    apply congrArg List.toArray
    apply List.map_congr_left
    intro k _
    exact coefficient_step_entry m k
  simpa [semanticRow] using coefficients_of_recurrence semanticRow h0 hs n

#print axioms blockFiber_card
#print axioms large_branch_card
#print axioms labelled_set_recurrence
#print axioms binomial_recurrence
#print axioms executable_labelled_counts

end MathLab.PhaseNine.Partitions
