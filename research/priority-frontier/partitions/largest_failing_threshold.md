# The largest failing block threshold is asymptotic to one half times the three-halves power of the logarithm

Let \(P_{n,j}(t)\) enumerate unrestricted set partitions of \([n]\) by the number of blocks with size at least \(j\). Define
\[
 J(n)=\max\bigl(\{j\in\{2,\dots,n\}:P_{n,j}\text{ has a nonreal zero}\}\cup\{0\}\bigr).
\]
Then
\[
                         J(n)\sim \tfrac12 W(n)^{3/2}
                              \sim \tfrac12(\log n)^{3/2} .
\]
Here \(W(n)e^{W(n)}=n\). More precisely, for every \(\epsilon>0\), all thresholds \(j\ge(1/2+\epsilon)W(n)^{3/2}\) in every sufficiently large row give only simple negative roots. For every fixed \(0<b<1/2\), there is an explicit form of a sequence \(j(n)\sim bW(n)^{3/2}\) for which every sufficiently large row has at least \(c_b n/W(n)^2\) nonreal roots for some \(c_b>0\). The theorem locates the largest failure to leading order and permits both outcomes below this envelope.

**Upper bound.** Suppose there are infinitely many pairs violating the simple-root assertion for a fixed \(\epsilon>0\). Select such a sequence with \(n\to\infty\) and write \(R=W(n)\). By the [uniform large-threshold theorem](logarithmic_full_rows.md), after passage to a subsequence we may take \(j/R^{3/2}\to b\) finite with \(b\ge1/2+\epsilon\). Set \(d=n(1+R)/j^2\sim n/(b^2R^2)\), so \(d\to\infty\).

Use the shifted variable \(x=t-1\). The constant coefficient of \(P_{n,j}(t)\) is positive and all coefficients are nonnegative. Thus a failure supplies a multiple or nonreal root. Choose its rank \(k\) by complex modulus in \(x\), counting multiplicity. Along a further subsequence either \(k/d\) is bounded or \(k/d\to\infty\). In the first case the [critical inner theorem](critical_lambert_inner.md) says all the first \(Cd\) roots are simple and real for any fixed \(C\) larger than the bound. In the second, both \(k\) and \(k-1\) satisfy the rank hypotheses of the [sharp outer-circle theorem](sharp_outer_circles.md), since \(R\sim\log n\). Their circles enclose exactly the indicated numbers. At the final rank use a circle enclosing the entire polynomial for the upper count. The annulus containing the chosen root has total multiplicity one, so the root is simple and real by complex conjugation. Both cases contradict the assumption. This proves the uniform upper bound.

**Lower bound.** For any fixed \(0<b<1/2\) the [critical counterexample theorem](critical_variational_counterexample.md) supplies \(\alpha_b\in(1/2,1)\) so that
\[
           j(n)=\left\lfloor R\bigl(\lfloor b\sqrt R\rfloor+\alpha_b\bigr)\right\rfloor
\]
has the stated number of nonreal roots for every sufficiently large \(n\). Hence \(\liminf J(n)/R^{3/2}\ge b\) for every \(b<1/2\), while the upper bound gives \(\limsup J(n)/R^{3/2}\le1/2\). This proves the claim. \(\square\)

At \(j/R^{3/2}\to1/2\) the critical inner theorem still controls every fixed multiple of the inner rank scale \(d\). The signs of arbitrary rows in the narrower transition around the largest failing threshold require a finer estimate. A separate [finite certificate at \((800000,17)\)](finite_alias_counterexample.md) answers the [original all-parameter conjecture](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) at specified integers.
