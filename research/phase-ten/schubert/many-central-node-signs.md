# Arbitrarily many height proportions on the actual central spectrum

Put
\[
 L_m=10^6(m+1)^6(16m)^m,\qquad m\ge2 .
\]
Consider \(m\) long columns of heights \(3\le H_1\le\cdots\le H_m<n\), together with any number of columns of heights one and two and arbitrary independent nonnegative weights. If \(H_2\ge L_m\), then at every actual positive Jacobi node \(0<r\le1/2\), every present mixed group for these \(m\) selected columns has its strict outward sign. The same statement holds for all selected subsets on the board. The shortest height is unrestricted; the taller heights can all be equal or can have any successive height ratios. This theorem concerns the central node signs. The full root count for a general list of \(m\) heights additionally uses the upper nodes.

For \(1\le l\le m\) and \(n\ge1000(m+1)^3\), the [central lattice-convolution lemma](finite-central-convolution.md) gives the following explicit absolute bound on the normalized \(l\)-cut term on any region of admissible selected rows cut out by affine inequalities:
\[
                  C_m=10^4(m+1)^6\,4^m.                            \tag{1}
\]
The regions permitted here are intersections of affine half-spaces, including fixed rows placed between the selected rows. To check the constants write \(b=m+1\), choose the first of the \(l+1\) pieces of length at least \((n-v)/(l+1)\), and normalize that piece. All used reverse transitions have Jacobi index \(k\ge n/(2b)\). Their parameters satisfy \(q_k<3b^2/n^2,\ e_k<4b^2/n^2,\ 0\le b_k\le e_k\), so the rotated step error is at most \(8b^2/n^2\). The stretch product is bounded by \(\exp(8b^2/n)<1.01\), the free sine error by \(11b^2 d/n^2\) at reverse index \(d\), and the amplitude by \((2b)^{3/2}\).

For each region the normalized free part before inserting its amplitude is at most \(15b4^m\), including any original mask shifts: use the coordinate-interval derivative bound \(l(P^l+2L P^{l-1})/u\), \(P=3.8,L=1.4\), the angle factor \(1.21\) and the two mask sums bounded by \(2.75\). After the nonnegative amplitude decomposition multiply by \((2b)^{3/2}\). The remaining error, using \(1/r\le2n\), is bounded on one region by
\[
       2.75(22)b^2(2b)^{3/2}\bigl[4.32mP^{m-1}/\sqrt n+2P^m/n\bigr].
\]
This follows from \(d\le2+\sum_i a_i\) and the first absolute moment of the forward Jacobi envelopes. Summing at most \(b\) regions gives less than (1). Permitting different domains for the two original masks separately costs at most \(2C_m\), which we retain in the counting below.

## The empty group

Let \(\mathcal F\) consist of all \(t_1<\cdots<t_m\) with \(1\le t_i\le H_i\). At a Jacobi node the constant empty term vanishes. In the [marked-row inclusion–exclusion](iterated-separated-flags.md), the one-cut terms have positive sign after normalization. Their complete sum is
\[
     \sum_{t=1}^{H_m} W(t)A_t V_t/r,\qquad
     W(t)=|\{T\in\mathcal F:t\in T\}|.
\]
The integer weights are nonincreasing: replacing \(t+1\) by \(t\) on sets that contain only the larger row preserves all upper deadlines and gives an injection into those containing only the smaller row. At \(n\ge15\,000\) every empty prefix \(S_{D,n}\) exceeds \(0.12\), by the [finite central prefix estimate](finite-central-cutoff.md) for \(D\ge3\); at \(D=1,2\) the exact values are \(1\) and \(1+\alpha(5r^2-1)/4\), with \(\alpha=2+3/(n-1)\). Summation by parts thus bounds the complete one-cut sum below by \(0.12 W(1)\).

Set \(t_1=1\) and for each \(i=2,\ldots,m\) choose
\[
                 (i-1)H_i/m<t_i\le i H_i/m .
\]
These integer intervals are disjoint and ordered. Each contains at least \(H_i/(2m)\) choices, since \(H_2\ge4m\). Hence \(W(1)\ge(2m)^{1-m}\prod_{i=2}^m H_i\). For any inclusion–exclusion subset with \(l\ge2\) cuts, fix the \(m-l\) omitted row values. There are at most \(\prod_{i=3}^m H_i\) such assignments since any \(m-l\) factors are bounded by the largest \(m-2\) heights. Once fixed, the constrained rows in the \(l\)-cut term lie in an integer polytope as in (1), without any multiplicity. All these terms together cost at most \(2^{m+1}C_m\prod_{i=3}^m H_i\). The displayed choice of \(L_m\) makes their total smaller than the positive one-cut lower bound. Empty products are one, so the reasoning includes \(m=2\).

## The decorated groups

Keep the row set of each original mask, with \(\max S=s\le2\), as part of every term. First combine the constant drift with the single cut at \(t_1\). At fixed \(t_2,\ldots,t_m\), the sum over \(s<t_1\le D\), \(D=\min(H_1,t_2-1)\), is precisely the actual grouped single-column quotient \(B_{G,D,n}\). It is zero for an absent group and exceeds \(D/16\) through every \(D\ge3\) by the [finite single-prefix margin](finite-central-cutoff.md). For \(D=2\) the sole present original mask is \(\{1\}\) with value \(1+\alpha(r^2-1)/4>0\). For \(D\le1\) the decorated groups are absent. Thus every such tail tuple contributes nonnegatively. Restricting \(t_2,\ldots,t_m\) to the preceding disjoint height intervals gives \(D\ge3\) and \(D\ge H_1/(2m)\). Their contribution alone exceeds
\[
             \frac{H_1}{32m}(2m)^{1-m}\prod_{i=2}^m H_i .
\]

For a single remaining cut at \(t_i,\ i\ge2\), the choices of the omitted rows number at most \(H_1\prod_{i=3}^m H_i\). For two or more cuts the preceding bound \(\prod_{i=3}^m H_i\) still applies. Each specified assignment costs at most \(2C_m\) after summation over the imposed rows. In particular any physical first row at 2 contributes only the first original mask in the combined group. Hence the total remaining absolute error is at most \(2^{m+1} C_m H_1\prod_{i=3}^m H_i\). It is strictly smaller than the preceding drift-plus-first-cut lower bound because \(L_m>32m(2m)^{m-1}2^{m+1}C_m\). This proves the signs.

A subset of at least two physical long columns has second-smallest height at least the original \(H_2\), and \(L_j\le L_m\) for its own size \(j\le m\). Apply the result to that subset, with ties in any fixed physical order; each selected tuple uses its rows in increasing order. One-long and short-only subsets have their established signs. This proves the board-level central assertion.
