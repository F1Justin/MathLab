# Kernel-checked component and the outstanding large-row target

Date: 2026-12-01. Toolchain: Lean 4.35.0, with the MathLab formal project at
base commit 529dca03680f98aca20f9e06b7ee059aa4e2dc5b.

## What has been proved in the kernel

HeightFourPositivity.lean proves sixteen cubic coefficient inequalities on
0 ≤ s ≤ 1 and then the four height-four group-numerator inequalities for all
real m ≥ 0. Each cubic is expressed in the Bernstein basis on the two halves
of the unit interval. The identities are proved by ring, and positivity is
proved in ordered-field arithmetic. The generated proof does not invoke
native_decide.

The four public conclusions are:

- MathLab.PhaseEight.HeightFour.numerator_0_pos
- MathLab.PhaseEight.HeightFour.numerator_1_pos
- MathLab.PhaseEight.HeightFour.numerator_2_pos
- MathLab.PhaseEight.HeightFour.numerator_3_pos

The actual build and axiom output are recorded in height4-build.log. All four
conclusions depend only on propext, Classical.choice, and Quot.sound. The
proof-generator is ../verification/generate_lean_height4.py; its output is
checked by Lean rather than trusted as an axiom.

This formal component is used in the Schubert proof at H=4 and n≥7. The
Jacobi/Motzkin identification, the n=5,6 base-node argument, and the full
Schubert real-rootedness statement remain in the mathematical proof and
exact rational checker. This file's axiom report does not certify those
additional steps.

## Reproduce

From the repository root, install the toolchain declared by formal/lean-toolchain
and obtain its mathlib dependencies. Then run:

~~~sh
cd formal
lake env lean ../research/phase-eight/lean/HeightFourPositivity.lean
~~~

For an output module, Lean needs a source root containing that file:

~~~sh
lake env lean --root=.. \
  -o ../research/phase-eight/lean/HeightFourPositivity.olean \
  ../research/phase-eight/lean/HeightFourPositivity.lean
~~~

The recorded invocation exited successfully and printed the four axiom lists.
The optional compiled object is a local build artifact and is excluded from
version control.

## Bounded probes of the original partition arithmetic

KernelProbe32.lean, KernelProbe64.lean, and KernelProbe128.lean prove
PartitionCounterexample.rowFails n = false using decide +kernel. These are
small recurrence-computation probes, not counterexample certificates. Their
actual axiom lists are [propext, Quot.sound]; kernel-benchmark.json records
exit codes, timings and output.

To reproduce:

~~~sh
cd formal
lake build +MathLab.PartitionCounterexample.Arithmetic
cd ..
python research/phase-eight/verification/benchmark_kernel.py
~~~

The script resolves lake from PATH. Alternatively set MATHLAB_LAKE to the
absolute executable path. It limits each bounded probe to thirty seconds.

## Exact outstanding obligation

The threshold-nine row 18,420 counterexample has not been converted here from
its original native evaluation into a complete pure-kernel theorem. Nor has
the combinatorial count of set partitions been formally identified with the
existing integer recurrence. The original full-row target therefore remains
open within this research package.

A reusable next certificate should separate three obligations:

1. Formalize the weighted combinatorial recurrence and its polynomial semantics.
2. Prove soundness of rational/dyadic interval evaluation and coefficient extraction.
3. Feed a compact outward-rounded certificate into that proved evaluator.

The current Gamma certificate makes this architecture especially useful: the
same soundness lemmas could certify both one unordered row and a continuous
shape interval. Its complex-analytic error estimates still need formal proofs;
they are not arithmetic assertions that can simply be handed to decide.
