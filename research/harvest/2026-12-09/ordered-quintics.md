# Ordered large-block partitions of degree five

For every integer \(j\ge2\) and \(5j\le n<6j\), the polynomial
\[
 \sum_{\pi} t^{\#\{B\in\pi:|B|\ge j\}},
\]
where the sum runs over ordered set partitions of \([n]\), has five
distinct negative roots. This is the Gamma shape \(\kappa=1\),
where each unordered partition with \(b\) blocks receives weight \(b!\).

For \(2\le j\le4\), use the Schubr real-rootedness and simplicity
bounds in the underlying proof. For \(j\ge32\), use the published
research note's signed coefficient bounds and five sign changes.
The intermediate strip \(5\le j\le31\) is now closed by 486
exact Sturm counts, one for each pair in \(5j\le n<6j\).
Choosing the first block of an ordered partition gives the
integer recurrence used in the checker. Every Sturm count is five,
and the terminal remainder is nonzero. This establishes simple
roots on the negative axis.

The analytic source and recurrence were already stored in the
phase-ten archive. This edition completes the finite replay.
ProgramComputer independently obtained related ordered-row ranges
using coefficient concentration and Schur bounds, including the first
quintic \(n=5j\). The strip above uses the indicated analytic and
finite evidence for every \(n\) in the strip.

**One interval about shape one.** There exists \(\epsilon>0\) such
that for every \(n,j\) with \(j\ge2\) and \(\lfloor n/j\rfloor\le5\),
the Gamma row with \(1-\epsilon<\kappa<1+\epsilon\) has exactly
\(\lfloor n/j\rfloor\) simple negative roots. Constant rows are
understood to have no roots. The proportional cutoff theorem at
\(\delta=1/6\) covers every \(\kappa>0\) once \(n\) is large.
At the finitely many remaining ranks the ordered rows are simple
negative by the strip theorems. Take disjoint negative isolating
intervals in each row and preserve their endpoint signs by continuity
in \(\kappa\). The minimum of the finitely many shape radii works.

[Original analytic proof](../../phase-ten/ordered/ordered-quintics.md) ·
[Lower degrees](../../phase-ten/ordered/ordered-quartics.md) ·
[Proportional cutoff theorem](../../phase-ten/ordered/all-shapes-proportional.md) ·
[Integer checker](../../phase-ten/ordered/check_small_ordered_quartics.py) ·
[Kanako receipt](kanako-quintics.log) ·
[ProgramComputer’s earlier archive](https://github.com/ProgramComputer/open-math-research/tree/main/topics/ordered-large-blocks)
