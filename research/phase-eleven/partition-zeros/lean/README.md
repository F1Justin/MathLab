# The threshold-nine prefix in Lean

[Range.lean](Range.lean) proves that for every \(0\le n<101\) the
original threshold-nine row splits over the reals, with distinct,
strictly negative roots. Constant rows have no roots. This uses
[the original integer recurrence](../../../../formal/MathLab/PartitionCounterexample/Arithmetic.lean)
and [its polynomial](../../../../formal/MathLab/PartitionCounterexample/Horner.lean).
The connection to labelled partitions is in
[PartitionBridge.lean](../../../phase-nine/lean/PartitionBridge.lean)
under `executable_labelled_counts`.

## A certificate for any row

Write \(p(X)=e(X^2)+Xo(X^2)\) and put
\(q(X)=e(-X)^2+Xo(-X)^2\). The crucial identity is
\[
                     p(X)p(-X)=q(-X^2).
\]
If every complex zero of \(q\) is real, nonzero and simple, a zero \(z\)
of \(p\) has real square. A purely imaginary nonzero \(z\) would also
make \(-z\) a zero by conjugation, contradicting simplicity on
differentiating the identity. The same derivative test excludes a
multiple zero of \(p\). [Graeffe.lean](Graeffe.lean) iterates this
argument. [SplitBack.lean](SplitBack.lean) also transfers splitting:
factor the pullback of each linear factor over the complex numbers,
then descend the roots of \(p\) to the reals.

For a terminal polynomial \(\sum_{i=0}^d c_iX^i\), assume
\(c_i>0\) through degree \(d\) and \(c_{i+1}^2>4c_i c_{i+2}\)
for \(0\le i\le d-2\). [Kurtz.lean](Kurtz.lean) proves alternating
signs at zero and \(-2c_{i-1}/c_i\), \(1\le i\le d\).
[Terminal.lean](Terminal.lean) converts those signs to simple negative
roots. The interval argument adapts
[PartitionClassification.lean](../../../phase-three/PartitionClassification.lean).
The strict coefficient criterion is classical
([Kurtz](https://doi.org/10.1080/00029890.1992.11995845),
[Handelman, p. 6](https://arxiv.org/pdf/1009.6022#page=6)).
This formalizes the method of the [classification paper](../../../../papers/editions/large-blocks/large-blocks.tex),
using rational probes in place of geometric means.

* `Kurtz.splits_certificate` takes the identities at all steps of a
  finite chain and the terminal inequalities.
* `Kurtz.simple_negative_certificate` additionally assumes nonnegative
  starting coefficients with positive constant term.
* `Kurtz.first_failure` takes a failing endpoint and a certificate for
  each earlier row. The chain lengths may vary.

## What has been discharged

[PrefixData.lean](PrefixData.lean) evaluates the integer test using
`decide +kernel` on rows 0 through 35. These rows require no squaring.
The general list test in [Prefix.lean](Prefix.lean) proves soundness
for an arbitrary interval where the check succeeds.
`PartitionCounterexample.Prefix.first_failure_18420` still takes two
arguments. The existing [row 18420 theorem](../../../phase-ten/lean/Row18420PureKernel.lean)
has the type of the first argument. The second requires real splitting
for every \(36\le n<18420\).

[Rounded.lean](Rounded.lean) now proves the soundness of the
[rounded chain](Rounded-notes.md) and applies it to row 36 with
a nondegenerate initial interval. The exponent is chosen separately
for each coefficient and each iteration. There is no assumed bound
on mantissa size. The [next range](Range.lean) uses the same rule
with parameter 48 and the following numbers of signed squarings.

| Rows | Steps |
| --- | --- |
| 37 through 42 | 0 |
| 43 through 62 | 1 |
| 63 through 100 | 2 |

The kernel checks these schedules. Their optimality is not required.
The combined theorem is `PartitionCounterexample.Rounded.initial_rows`.
The new `Rounded.first_failure_18420` takes the same endpoint
and only requires the remaining prefix \(101\le n<18420\).
The paper covers this prefix by Arb interval computations. The
historical summaries do not supply the kernel terms. Re-evaluating
the initial recurrence separately for each row and using a quadratic
number of product slots for each squaring make this implementation
expensive at large degrees.

## Reproduction

Use Lean 4.35.0 with the packages pinned by the formal project. Run
`bash verify_chain.sh` then `bash verify_prefix.sh` in the same disposable
working directory containing these sources. Set `MATHLAB_LEAN_ROOT`
to the parent of `lean-4.35.0-linux/` and `formal/` (or override the
executable with `MATHLAB_LEAN`). Set `MATHLAB_PARTITION_SOURCE` to the
directory of the three project sources if running outside this tree.
The [chain](../verification/chain.log) and [prefix](../verification/prefix.log)
receipts record the hashes and axiom reports. The prefix run recompiles
Arithmetic, RealZeroTests and Horner from source. It does not rebuild
the large endpoint theorem.

Next run `bash verify_rounded.sh` then `bash verify_range.sh`.
Copy [RoundedBoxes.lean](../../../phase-nine/lean/RoundedBoxes.lean)
to the working directory or set `MATHLAB_BOX_SOURCE` to its path.
The [rounded](../verification/rounded.log) and [range](../verification/range.log)
receipts report each file digest and the axioms of the checked theorems.
