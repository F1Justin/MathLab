# Simple zeros and the sharp interlacing window for Gamma set partitions

For a set partition \(\pi\) let \(B(\pi)\) count its blocks and
\(K_j(\pi)\) count its blocks of size at least \(j\). With the
rising factorial \((a)_b=a(a+1)\cdots(a+b-1)\), put
\[
 R_{n,j}^{(a)}(t)=\sum_{\pi\vdash[n]}\frac{(a)_{B(\pi)}}{a^{B(\pi)}}
                    t^{K_j(\pi)},\qquad R_{0,j}^{(a)}=1.
\]

**Theorem 1.** For all integers \(j\ge2,\ n\ge0\) and all real
\(0<a\le1\), the zeros of \(R_{n,j}^{(a)}\) are simple and negative.
Write them as \(0>r_{n,1}>\cdots>r_{n,d_n}\), \(d_n=\lfloor n/j\rfloor\).
For every \(1\le e\le j\),
\[
 r_{n+e,i}>r_{n,i}\quad(1\le i\le d_n),\qquad
 r_{n,i}>r_{n+e,i+1}\quad(1\le i<d_{n+e}).
\]
The list is empty when \(d_n=0\). The largest window guaranteed
at every starting index consists of \(j+1\) successive rows, even
after discarding any finite prefix.

At \(a=1\) each partition receives weight \(B(\pi)!\). This
orders all blocks and gives the conjecture of
[Alexandersson](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#openProblemsSetPartitions)
as a special case. The proof below also gives a route to that
case independent of the separate [ordered proof](all-orders.md).

## Normalization and sign test

Write
\[
 X_a(z)=\sum_{h=1}^{j-1}a^{h-1}z^h/h!,\qquad
 Y_a(z)=z^j\sum_{l\ge0}\frac{j!(az)^l}{(j+l)!},\qquad
 D_b(z)=1-X_a(z)+bY_a(z).
\]
The exponential formula, or direct expansion by total number of
blocks, gives
\[
 \frac{a^n}{n!}R_{n,j}^{(a)}(t)=[z^n]D_b^{-a},
 \qquad b=-\frac{a^{j-1}t}{j!}.                                    \tag{1}
\]
The nonnegative powers of \(t\) through \(d_n\) have positive
coefficients, as seen by using \(i\) blocks of size \(j\) and
singletons. No larger power occurs.

Throughout the proof we return to the same comparison. At a root
\(t\) of row \(m\ge j\), the value of row \(m-1\) has sign
\((-1)^{i-1}\) if this is the \(i\)-th root from the right and
the preceding pair strictly interlaces in the stated direction.
If the next \(e\)-th row has sign \((-1)^i\) at every such root,
there is a new root to the right of the largest one and in each
old gap. A degree increase gives a final root on the left by the
leading sign. This accounts for the entire degree, giving simplicity
and the required order.

## Proof of Theorem 1

All the component proofs below include their finite checks. There
are two kinds of infinite induction. One starts at the old root
and bounds its possible histories backwards. The other keeps the
mark fixed and proves a lower bound on the length of a run of one
sign. Both use the recurrence obtained from
\(D_b z(D_b^{-a})'+azD_b'D_b^{-a}=0\).

1. **Cutoffs two and three.** Apply the [two-shift theorem](two.md)
   and the [three-shift theorem](three-window.md) with its
   [adjacent comparison](three.md). In their coordinates the
   polynomial variable is \(-b\) in (1). For the small rows
   the arguments use exact elimination. For the other rows they
   compare coefficients at a conjugate pair of singularities,
   retaining the contribution of the third singularity at cutoff
   three.

2. **Cutoffs four through twelve.** Apply the
   [backward history theorem](gamma-cones.md). Through row \(8j\),
   adjacent resultants have no zero on the closed unit shape
   interval in the polynomial normalization
   \(a^{n-1}R_{n,j}^{(a)}(j!y/a^{j-1})\), \(n\ge1\).
   Its boundary at zero is the [circular tiling model](../../../phase-nine/ordered/strong-mixing.md#the-circle-limit).
   At a root of any subsequent old row, including \(m=8j\), the
   [exact common positive interval](gamma-fold.md) bounds \(1/b\).
   Earlier comparisons constrain the signs in the history.
   Integer combinations of recurrence inequalities exclude every
   possible failure of the adjacent sign test. The [delayed comparison](gamma-window.md)
   then gives all shifts, so the induction can continue.

3. **Cutoffs eleven through 199.** Use the
   [interval multiplier theorem](gamma-bridge.md). Choose the
   unique \(\rho>0\) such that \(X_a(\rho)=1\), and put \(x=a\rho\).
   Then \(\sum_{h=1}^{j-1}x^h/h!=a\). The transformation
   \(z\mapsto\rho z\) in (1) replaces the mark \(-b\) by
   \(-b\rho^j\) and multiplies the coefficient by \(\rho^n\).
   The change of parameter covers every \(0<a\le1\), since
   \(0<x<.694\) in this range of cutoffs. On closed cells of the
   \(x\)-interval, finite multipliers exclude a first violation of
   the growth inequality inside a sign run. A run starting with
   a zero entry includes the extra strict step for the last shift. The
   sign test applies by induction on the later row. The [large
   cutoff proof](gamma-medium.md) supplies the common identities
   and notation. All bounds requiring \(j\ge200\) are replaced
   in the interval argument.

4. **Every cutoff from 200.** Take \(\lambda=a\) in the
   [variable-coefficient multiplier theorem](gamma-medium.md),
   with the same \(\rho,x\) and mark \(-b\rho^j\) as above.
   The multiplier now has an explicit formula. Its choices
   separate the initial row, where a normalized coefficient can, as \(a\) decreases to zero,
   approach \(j\), from subsequent sign runs. The proof
   bounds the terminal geometric series uniformly in \(j\).

These ranges cover every integer \(j\ge2\), with two different inductions
at \(11,12\) sharing the recurrence and the common positivity theorem. All changes of polynomial variable from
\(t\) to \(-b\) or \(-b\rho^j\) have a positive slope independent
of the row. Finally \(d_{qj-1+e}-d_{qj-1}\ge2\) for every \(q\ge1\)
and \(e\ge j+1\), excluding any longer uniform window. \(\square\)

## All fixed ranks approach the same edge

**Theorem 2.** Fix \(j\ge2\). In the positive coordinate
\(b=-a^{j-1}t/j!\), the \(i\)-th smallest root magnitude decreases
strictly with \(n\ge ij\) to
\[
 b_*(a)=\max_{z>0}\frac{X_a(z)-1}{Y_a(z)} .
\]
For each fixed \(i\ge1\) this convergence is uniform over
\(0\le a\le1\). At \(a=0\) use the \(i\)-th smallest positive root
of \(C_n(-b)\) from the circular tiling model. In this case
\(b_*(0)=(j-1)^{j-1}/j^j\), by maximizing \((z-1)/z^j\).

*Proof.* For positive \(a\), strict decrease follows from Theorem 1.
At zero use the circular tiling theorem cited above, equivalently
the coefficients of \(-\log D_b\) at \(a=0\), multiplied by \(n!\).
The [common interval theorem](gamma-fold.md) excludes every
\(b\le b_*(a)\) on the nonnegative axis. Fix \(b>b_*(a)\) and count
the root magnitudes strictly below \(b\) in each row. These
integers are nondecreasing. If bounded they would stabilize.
Once the count is \(k\) forever, equality to \(b\) can occur only
at rank \(k+1\), and strict decrease permits this at most once.
Thus stabilization would give eventually constant strict sign
at \(b\), contrary to the infinitely many positive and negative
coefficient values given by the same interval theorem, including
its logarithmic case. The counts therefore tend to infinity.
This proves the asserted limit for each rank.

The normalized row polynomials at positive indices extend
polynomially in \(a\) through zero, with simple roots and fixed
degrees there. Every fixed-rank magnitude is continuous on
\([0,1]\) once that rank exists. The maximizing point in the
formula for \(b_*\) is continuous by the continuous strictly
increasing integral equation (1) of the interval theorem, including
at zero. Hence \(b_*\) is continuous. Dini's theorem gives the
uniform assertion. \(\square\)

## Evidence and scope

The proof is computer assisted. The computations concern finite
prefixes and inequalities that are independent of the row number
once the induction begins. The interval and integer checks do not
use a numerical approximation to any root as a proof of reality.

| Cutoffs | Evidence |
| --- | --- |
| 2 | [Exact bounds and eliminations](../verification/two.log) |
| 3 | [Prefix](../verification/three-window.log) and [bounds](../verification/three-bounds.log) |
| 4–12 | [Prefix](../verification/gamma-start.log), [trees](gamma), [solver-free replay](../verification/gamma-cones.log) |
| 11–199 | [Closed-interval checks](../verification/gamma-bridge.log) |
| 200 and above | [Uniform bounds](../verification/gamma-medium.log) |
| Auxiliary arguments | [Common edge](../verification/gamma-fold.log) and [delayed comparison](../verification/gamma-window.log) |

The [earlier Gamma paper](https://hexagonmath.org/pdf/2612.00306v1#page=2)
contains the circle limit and a small-shape interval at each fixed
cutoff. The [ordered references](all-orders.md#scope-and-reproducibility)
and the [sharp ordered edge](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/sharp-edge.tex#L119-L131)
treat exponent one. At that point ProgramComputer gives the
sharper fixed-rank limit including the constant at order \(n^{-2}\).
There is also a [two-edge result at cutoff two](../../../phase-ten/ordered/quadratic-two-edges.md)
on compact positive shape intervals. The conclusion here includes
strict monotonicity in every row and uniform convergence down to
shape zero. The first transition above shape one is a separate question.
