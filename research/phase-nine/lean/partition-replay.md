# From labelled partitions to integer interval checks

Run the command sequences below **on Kanako inside the resource-limited unit**. The current build entry compiles the dependencies and optionally generates and checks a row tape. See the [research execution rules](../AGENTS.md) and the [single-job launcher](../run_on_kanako.py).

[PartitionBridge.lean](PartitionBridge.lean) starts with a finite family of nonempty subsets of a finite label set. Each label belongs to exactly one block. For any threshold \(j>0\), deleting the block containing the new label identifies its fiber with the partitions on the complement of its companions. If the old block already had at least \(j\) elements, inserting the new label gives exactly \(k\) choices per partition with \(k\) large blocks. A bijection under relabelling makes the other fiber counts depend only on the size of the complement. Counting the companion sets gives the binomial recurrence. The file also proves the empty initial condition and \(j k\le n\) for every nonempty coefficient class. Specializing to nine and handling truncated historical rows yields

~~~lean
executable_labelled_counts (n : ℕ) :
  PartitionCounterexample.coefficients n =
    (List.range (n/9+1)).map (fun k => coefficient n 9 k)
~~~

This includes \(n=18420\). [RowBoxes.lean](RowBoxes.lean) converts a sequence of integer boxes into an enclosure of the same coefficients divided by \(2^{E_n}\). Each step scales the old endpoints to a common exponent, applies the positive binomial weights, and rounds its new lower endpoint down and upper endpoint up once. Only the true degree range is checked. The proof treats every choice of nonnegative common exponent bounded by the nine preceding exponents and the new exponent. Its second-order Horner theorem covers arbitrary integer numerator \(p\) and positive integer denominator \(q\). The terminal Laguerre test implies that the original polynomial does not split over the reals.

[The integer implementation](integer_row.cpp) uses \(h\le\min(m,8)\), combining the \(k\) old choices and the singleton into one \(k+1\) term. The terms \(h>m\) in the Lean sum have zero binomial weight. Out-of-range coefficients represent zero by the proved degree bound. The negative rational multiplier reverses endpoints, exactly as in the general four-corner interval multiplication. The integer implementation stores ten slots including the output so that all nine required previous rows remain available during an update.

The [combinatorial build](partition-bridge-build.log) and [interval build](row-boxes-build.log) report only Lean's standard \(\mathsf{propext}\), \(\mathsf{Classical.choice}\) and \(\mathsf{Quot.sound}\) for all listed theorems. In a checkout with the pinned Lean dependencies, use the following commands from the publication repository.

~~~sh
cd formal
lake build +MathLab.PartitionCounterexample.Recurrence +MathLab.PartitionCounterexample.Horner
mkdir -p /tmp/mathlab-partition-rows
lake env sh -c 'export LEAN_PATH="/tmp/mathlab-partition-rows:$LEAN_PATH"; lean --root=../research/phase-nine/lean -o /tmp/mathlab-partition-rows/PartitionBridge.olean ../research/phase-nine/lean/PartitionBridge.lean && lean --root=../research/phase-nine/lean -o /tmp/mathlab-partition-rows/RoundedBoxes.olean ../research/phase-nine/lean/RoundedBoxes.lean && lean --root=../research/phase-nine/lean -o /tmp/mathlab-partition-rows/RowBoxes.olean ../research/phase-nine/lean/RowBoxes.lean'
python3 ../research/phase-nine/lean/generate_row_replay.py --row 256 --bits 128 --block 32 > /tmp/mathlab-partition-rows/RowReplay256.lean
lake env sh -c 'export LEAN_PATH="/tmp/mathlab-partition-rows:$LEAN_PATH"; lean /tmp/mathlab-partition-rows/RowReplay256.lean'
~~~

The generator emits untrusted integer endpoints and separate kernel decisions for each block. Lean proves enclosure of the actual final row, then checks all six endpoints of its Horner jet at \(-60293/125000\). At rows 48 and 256 the explicit tape checks passed, and the terminal pairs agree with the independent GMP program. Row 256 used eight segments, 763438 bytes of generated Lean source and 104.88 seconds. [Run records, checksums and axiom outputs](segment-results.json)

At row 18420 with precision 3600 the GMP computation visited 18861057 noninitial cells. Summing the binary lengths of both interval endpoints gives 243515673038 bits, approximately 30.44 GB before any compression or framing, with a largest endpoint of 7775 bits. This is a measurement of that explicit representation. Its concrete chain has not been checked in Lean at this row. The integer computation, the general kernel theorems, and the smaller unconditional replays therefore have different coverage.

## Packed coefficient arithmetic

[PackedDigits.lean](PackedDigits.lean) proves the nine-predecessor numerator as a single integer equality. In base \(2^w\), a mask selects all lanes whose index \(k\) has bit \(b\) set. Adding \(2^b\) times these masked words multiplies each coefficient by its own index. Shifting the ninth predecessor left by \(w\) inserts the zero coefficient for a newly marked block. An unused top lane protects this shift. For floor or ceiling rounding at shift \(d\), add respectively zero or \(2^d-1\) in each lane. `guarded_round` proves that a single zero test on the high bits makes the subsequent shift and payload mask return the exact rounded integer in **every** lane. `nine_numerator` and `guarded_round` use only Lean's three standard logical axioms. [Kernel output](packed-digits-build.log)

[PackedRows.lean](PackedRows.lean) uses ten circular storage slots, binary index masks and two whole-row natural numbers. Every step checks a scalar upper bound against the lane width before any carry could cross a lane. A second test rejects any rounded upper endpoint that would lose a payload bit. The kernel recomputed both output packets and compared them with every individual endpoint from the independent Python recurrence. At \(n=256,P=128\) the 7409-byte generated source took 5.93 seconds. At \(n=512,P=192\) the 22941-byte source took 31.44 seconds. Both exact equality theorems print `[propext, Quot.sound]`. The separately proved digit identities cover one full arithmetic update. The imperative loop's complete refinement to `RowBoxes` remains open. The ordinary segmented replay gives the full combinatorial interpretation at its tested rows.

~~~sh
cd formal
lake env sh -c 'export LEAN_PATH="/tmp/mathlab-partition-rows:$LEAN_PATH"; lean --root=../research/phase-nine/lean -o /tmp/mathlab-partition-rows/PackedRows.olean ../research/phase-nine/lean/PackedRows.lean && lean --root=../research/phase-nine/lean -o /tmp/mathlab-partition-rows/PackedDigits.olean ../research/phase-nine/lean/PackedDigits.lean'
python3 -B ../research/phase-nine/lean/generate_packed_replay.py --row 512 --bits 192 > /tmp/mathlab-partition-rows/Guarded512.lean
lake env sh -c 'export LEAN_PATH="/tmp/mathlab-partition-rows:$LEAN_PATH"; lean /tmp/mathlab-partition-rows/Guarded512.lean'
~~~
