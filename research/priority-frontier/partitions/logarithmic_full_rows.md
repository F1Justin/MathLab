# Real zeros for all block thresholds above a power of the logarithm

For a set partition of \([n]\), mark each block of cardinality at least \(j\) by one factor of \(t\), and let \(P_{n,j}(t)\) be the sum of these weights. There are absolute constants \(A>0\) and \(N\) such that whenever
\[
              n\ge N,\qquad A(\log n)^{3/2}\le j\le n,
\]
all \(\lfloor n/j\rfloor\) zeros of \(P_{n,j}\) are simple and strictly negative. Both constants are existential. Here \(\log\) denotes the natural logarithm.

**Proof.** If the assertion fails, for every positive integer \(h\) take a failing pair with \(n\ge h\) and \(j\ge h(\log n)^{3/2}\). Along these pairs \(j/(\log n)^{3/2}\to\infty\). By the [positive-power theorem](all_power_thresholds.md) with exponent \(1/3\), eventually \(j<n^{1/3}\) on this sequence. In particular \(j=o(\sqrt n)\). Set \(D=\lfloor n/j\rfloor\) and \(d_0=n(1+W(n))/j^2\), where \(W(n)e^{W(n)}=n\). Then \(d_0\to\infty\), and \(d_0\sim n\log n/j^2\).

In the translated coordinate \(x=t-1\), order the \(D\) roots by complex modulus, counting multiplicity and breaking ties arbitrarily. If a row fails, choose an index \(k\) of a multiple or nonreal root. This choice exhausts the ways to fail because the constant coefficient of \(P_{n,j}\) is positive and all its coefficients are nonnegative. Pass to a subsequence on which \(k/d_0\) is bounded or tends to infinity.

In the bounded case choose a fixed \(C\) larger than that bound. The [inner Lambert saddle theorem](lambert_inner_circles.md), in its \(\sigma=1\) form, gives at least the first \(\lfloor C d_0\rfloor\) roots simple and real, with their complex-modulus ranks counted exactly. This contradicts the choice of \(k\).

In the unbounded case, \((k-1)j^2/(n\log n)\to\infty\) also. The [outer coefficient-circle theorem](logarithmic_outer_circles.md) supplies a zero-free circle enclosing exactly \(k-1\) roots and another enclosing exactly \(k\). For \(k=D\) use any circle beyond the entire zero set for the latter count. Both circles are centered at \(x=0\). The annulus between them contains the root of rank \(k\), with total multiplicity one. As the polynomial has real coefficients, a nonreal root would bring its conjugate into the same annulus. This exhausts the cases and proves the theorem. \(\square\)

The [fixed-threshold result](fixed_threshold_rows.md) covers each fixed \(j\ge4\) with an onset depending on \(j\). The two results leave the possibility of failures with unbounded \(j<A(\log n)^{3/2}\). The underlying question and the previously established cases are described in [Alexandersson's problem catalog](https://www.symmetricfunctions.com/realRootedOpenProblems.htm).
