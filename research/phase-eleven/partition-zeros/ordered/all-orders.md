# Strict interlacing for ordered set partitions at every threshold

Let \(O_{n,j}(t)\) count lists of nonempty disjoint blocks covering
\([n]\), with one factor of \(t\) for each block of size at least \(j\).
The empty list counts once. With \(X_j(z)=\sum_{h=1}^{j-1}z^h/h!\)
and \(Y_j(z)=e^z-1-X_j(z)\), the first block decomposition gives
\[
 O_{n,j}(t)=n![z^n]\frac1{1-X_j(z)-tY_j(z)} .
\]
In particular all blocks are ordered, including the small ones.

**Theorem.** For every integer \(j\ge2\) and every \(n\ge0\),
\(O_{n,j}\) has \(d_n=\lfloor n/j\rfloor\) simple negative zeros.
Write them in decreasing order as \(x_{n,1},\ldots,x_{n,d_n}\).
For \(1\le e\le j\),
\[
 x_{n+e,i}>x_{n,i}\quad(1\le i\le d_n),\qquad
 x_{n,i}>x_{n+e,i+1}\quad(1\le i<d_{n+e}).
\]
Constants have empty lists. Consequently every window of \(j+1\)
successive rows interlaces strictly in pairs. This window is maximal
even if one discards any finite initial segment of rows.

This proves Alexandersson's ordered conjecture in the
[Symmetric Functions Catalog](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#openProblemsSetPartitions),
including the adjacent-row assertion. The proof is computer assisted.
The constant-size verification in the middle range uses rational
arithmetic. The small-cutoff certificates use integers and rationals
to prove an induction step valid at every row.

## A sign test and its two uses

The coefficients of \(t^i\) are positive exactly for \(0\le i\le d_n\),
as seen by using \(i\) blocks of size \(j\) and singletons. Fix a
negative mark \(t\). In this paragraph write \(C_m=O_{m,j}(t)/m!\).
The sign test at a zero of row \(m\ge j\) is
\[
 C_m=0\quad\Longrightarrow\quad
 C_{m-1}C_{m+e}<0\qquad (1\le e\le j).                    \tag{1}
\]
When the earlier pairs already interlace, at the \(i\)-th zero of row
\(m\) we have \(\operatorname{sgn}C_{m-1}=(-1)^{i-1}\). Thus (1)
puts one zero of row \(m+e\) between zero and the largest old zero
and one in every old gap. If the degree increases, the sign at
minus infinity gives one more. This exhausts the degree, so all
these zeros are simple. Comparisons to constant rows use only
degrees zero and one. This argument works both by induction on the
earlier index of a pair and by induction on the later index.

Two features of the recurrence make (1) accessible. Read backwards
from a zero, the previous \(j\) entries have a common strict sign
by earlier comparisons. Farther back, two changes of sign require
at least \(j\) steps between them, with zeros assigned by counting
the roots strictly to the right of the mark. This constrains the
possible histories at a root. Read forwards at a fixed mark, the
short-block average and the delayed large-block contribution control
how long a run of one sign must last after the first change. The
second approach proves (1) without assuming prior comparisons. The
following arguments implement these alternatives on overlapping
ranges.

## Proof by ranges

* **\(2\le j\le4\).** The full windows are known. See
  [Schubr](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks)
  and Bowen Zuo's results for
  [two](https://github.com/AlexZander-666/ordered-partition-threshold-two/blob/0c6d55f28c4c97cf9f592aabac288054003ae309/paper/main.tex#L33-L42),
  [three](https://github.com/AlexZander-666/ordered-partition-threshold-three/blob/7f510569e73aab7b8d43c826e83fc785ecd6b0b7/paper/main.tex#L46-L63)
  and [four](https://github.com/AlexZander-666/ordered-partition-threshold-four/blob/865e14ff14b41e490ade1950f307d3862aa02f5f/paper/main.tex#L49-L64).
  In particular Zuo's Theorem 1 at four uses the identical first
  block recurrence, the same two degree cases and the same strict
  order after reversing the root lists. For two and three one can
  also specialize the unit-shape results [here](two.md) and
  [here](three-window.md) to shape one.
* **\(5\le j\le16\).** Use the [backward sign proof](ordered-cones.md)
  with \(b=-t/j!\). The earlier rows through \(4j\) and each of
  their \(j\) comparisons are covered by signed Euclidean divisions.
  For every later comparison, failure of (1) would give a feasible
  history at one of the leaves of the sign and parameter subdivisions.
  The equations at two successive powers of the mark have bounded
  remainders from all omitted indices. At every leaf an integer
  combination contradicts the box bounds. The [verifier](cones/verify_cone.py)
  reconstructs these inequalities directly from the recurrence.
* **\(15\le j\le59\).** Use the [finite multiplier proof](ordered-medium.md).
  Write \(X_j(\rho)=1,\ \rho>0\), and multiply the entries by
  \(\rho^m\). Now \(b=-t\rho^j/j!\). The difference of two successive
  weighted sums of entries equals a delayed weighted sum with
  coefficient \(-b\). The argument first controls the mass of
  each new run. It then excludes a first late violation of the
  growth bound by multiplying the recurrence by a finite polynomial.
  The run starting with an exact zero has the extra strict step
  needed for shift \(j\). [Rational checks](check_medium.py) involve
  only the cutoff. There is no row bound in this argument.
* **\(j\ge60\).** In the [large-cutoff proof](ordered-sixty.md) take
  \(\lambda=1\) and \(y=t\rho^j/j!\) with the same \(\rho\). Its
  generating function is obtained by \(z\mapsto\rho z\) in the
  displayed generating function above. Its signed runs exclude a
  common negative zero for each required pair. Continuation from
  the one-step short-block recurrence gives the directed order.
  The [rational bounds](check_sixty.py) are uniform up to infinite
  cutoff.

Each generating-function substitution rescales a row by a positive
factor. The change from \(t\) to the polynomial variable \(y\) has the
same positive slope for every row at fixed cutoff. The auxiliary
quantity \(b\) is the magnitude of a negative mark. The ranges cover every
integer \(j\ge2\). For any \(e\ge j+1\), the rows at \(m=qj-1\) and
\(m+e\) have degrees differing by at least two for every \(q\ge1\).
This proves sharpness. \(\square\)

## Scope and reproducibility

[Schubr](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks)
also obtains eventual windows for fixed and proportional thresholds.
[Zuo](https://github.com/AlexZander-666/ordered-partition-large-blocks/blob/69edf9c331d7f73a16e5b61c1e949685f5baf1a3/bounded-window/README.md)
treats bounded ratios for sufficiently large thresholds.
[ProgramComputer](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/uniform-eventual/README.md)
reports uniform eventual adjacent interlacing. The all-rank conclusion
above uses the low-cutoff theorems and the three explicit ranges.

The local [integer certificate replay](../verification/cones.log),
[multiplier verification](../verification/medium.log) and
[large-cutoff bounds](../verification/sixty.log) are separate.
The low-cutoff literature is cited as mathematical input.
This proof concerns \(\kappa=1\). The passage to other shapes
changes the recurrence coefficients with the row number.
