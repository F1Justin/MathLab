# Adjacent Schubert interlacing for three near-full columns

**Theorem.** There are absolute constants \(\eta>0\) and \(N\) such that the following holds for \(n\ge N\). Take a Schubert board of at most three columns, each of height at least \((1-\eta)n\) and at most \(n-1\). Allow any admissible last-row extension. Give each nonempty selected-column set an arbitrary finite nonnegative weight shared by all its placements and across the two ranks, with the empty weight one. The adjacent \(Z\)-polynomials have simple negative roots and strictly interlace. Their difference \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\) strictly interlaces \(Z_n\).

The height and rank constants are existential. The reduction below yields a finite Bessel convex-hull problem for **any fixed number** of columns as all their height ratios approach one. The angular separation here covers the four groups with zero through three selected columns.

## Full-height masks and their limits

Use the normalized Motzkin coordinate \(x=(1+t)/(1-t)=\cos\theta\) and let \(A_j^{(a)}=P_j^{(a,a)}(x)/P_j^{(a,a)}(1)\). Put \(M(z)=\sum_{j\ge0}A_j^{(1)}z^j\). For rank \(m\) let \(C_{m,k}\) sum the path polynomial over all \(k\) interior marks. The generating polynomial in the mark count is
\[
 \sum_k w^kC_{m,k}=(1+w)^m[z^m]\frac{M-1}{1+wM}
                  =(1+w)^{m+1}[z^m]\frac{M}{1+wM}\quad (m>0).
\]
Indeed each forced return in inclusion–exclusion contributes \(-w\), and each unforced interior time contributes \(1+w\), with positive excursion lengths on either side of the cuts. Summing over their number gives the first formula. By [the power identity for \(M\)](../../full-height-columns/schubert/two-full-columns-row-extension.md), it follows that
\[
 C_{m,k}=\sum_{j=0}^k(-1)^j\binom{m+1}{k-j}\binom{m+j}{j} A_m^{(j+1)} .
\]

Take \(n\theta\to T\in(0,\infty)\), and set \(g_a(T)=a!(2/T)^aJ_a(T)\), \(g=g_1\). The normalized Jacobi integral gives limits \(A_n^{(a)}\to g_a(T)\) and \(n(A_{n+1}^{(a)}-A_n^{(a)})\to T g_a'(T)\) at the same \(x\). In the probability integral, insert the factor \(n(x+i\sin\theta,u-1)\) for the second limit. The binomial coefficient product in the \(j\)-th summand is a polynomial in \(m\) of degree \(k\) with leading coefficient \(\binom{k}{j}/k!\). Thus the old value and \(n\) times its adjacent difference, both divided by \(n^k/k!\), have limiting vector
\[
 (F_k,Y_k),\qquad F_k=\sum_{j=0}^k(-1)^j\binom{k}{j}g_{j+1}(T),\qquad
 Y_k=kF_k+T F_k'.                                                   \tag{1}
\]

These limits persist for a specified set of \(k\) columns with all height ratios tending to one. Among the \(k\)-mark placements the missing ones number \(o(n^k)\). Uniformly when \(n\theta\) is bounded, every individual mark mask has bounded value and its common-placement adjacent difference is \(O(1/n)\). This follows by inclusion–exclusion, since only the last excursion length changes and all normalized Jacobi factors have absolute value at most one. A mask with the extra mark \(n\) has value \(O(1/n)\) as well, because it equals the new value without this mark minus \(x\) times the smaller-rank value without it. The \(O(n^{k-1})\) masks of this kind have vanishing total contribution at the normalization in (1), including in the scaled difference. Thus any admissible extension gives the same limits. Normalizing by the sum of the nonnegative weighted \(n^k/k!\) factors, every subsequential adjacent vector is a convex combination of the relevant vectors in (1).

## The first angular interval

Put \(v=T^2/4\). For \(k\ge1\) the series for \(g_a\) gives
\[
 F_k=\sum_{j\ge1}\frac{(-v)^j}{j!(j-1)!(j+k)(j+k+1)}
     =-v\int_0^1 s^k(1-s)g(T\sqrt{s})\,ds .                           \tag{2}
\]
For the finite difference of the \(j\)-th coefficient, write \((a!)/(a+j)!\) as a beta integral and sum the binomial factors. The constant terms cancel when \(k>0\). The empty group is \(F_0=g\), with the same coefficient formula for \(j\ge1\) when \(k=0\).

For \(0<T\le7/2\), \(g\) is positive. Its alternating series is bounded below by \(1-v/2+v^2/12-v^3/144\), decreasing and positive through \(v=49/16\). Put \(r=-T g'/g\) on this interval and write \(\mathcal D=T\partial_T\). The Bessel equation gives \(\mathcal D r=T^2-2r+r^2\) and \(\mathcal D^2 r=2T^2+(2r-2)\mathcal D r\). Thus \(\mathcal D r\), which is positive near zero, stays positive. The ratio \(g(T\sqrt s)/g(T)\) increases in \(T\) for each \(0\le s<1\), by its logarithmic derivative. Equation (2) implies \(F_k/g<0\) and \(\mathcal D(F_k/g)<0\) for \(k\ge1\). Therefore \(Y_k-(\mathcal Dg/g)F_k<0\) for the nonempty groups, while the expression is zero for the empty group. A convex combination containing a nonempty group cannot have both coordinates zero. The empty vector alone has positive first coordinate. This argument holds for all \(k\).

## The six bounded bands

For \(k=0,1,2,3\), each of the following linear functionals is strictly positive on \((F_k,Y_k)\) throughout its closed interval:

| \(T\) | Functional |
| --- | --- |
| \([3.5,3.9]\) | \(-Y\) |
| \([3.9,4.875]\) | \(-F\) |
| \([4.875,5.25]\) | \(Y-2F\) |
| \([5.25,7.25]\) | \(Y\) |
| \([7.25,8.75]\) | \(F\) |
| \([8.75,9]\) | \(-Y\) |

Use the series (2), with the empty-group constant term where applicable. The multiplier for \(Y_k\) on degree \(j\) is \(k+2j\). Truncate at 24 and express each result in the Bernstein basis on the indicated interval of \(v\). Its smallest rational Bernstein coefficient strictly exceeds the absolute sum bound
\[
        2(2\cdot25+5)(81/4)^{25}/(25!26!)
\]
for the omitted terms. The first omitted term is bounded by half this quantity and consecutive bound ratios are at most \(1/2\). This proves separation on the full continuum of the six bands. [Exact checker](check_three_full_edge.py) · [Guarded output](../verification/schubert-three-full.log)

## All larger angular scales

Set \(X=T^2\) and \(B=Tg'\). Express \(F_k,Y_k\) as rows in \((g,B)\) using \(g_2=-4B/X\), \(g_{a+1}=4a(a+1)(g_a-g_{a-1})/X\), \(\mathcal D g=B\), \(\mathcal D B=-Xg-2B\). Let \(c_k\ge0\) be normalized mixture weights. The determinant of the resulting two rows has the following coefficients in the monomials \(c_i c_j\), with \(u=1/X\):

| \(i,j\) | Coefficient |
| --- | --- |
| \(0,0\) | \(1\) |
| \(0,1\) | \(2-12u\) |
| \(0,2\) | \(2-64u+384u^2\) |
| \(0,3\) | \(2-156u+3744u^2-23040u^3\) |
| \(1,1\) | \(1\) |
| \(1,2\) | \(2-28u\) |
| \(1,3\) | \(2-96u+1536u^2\) |
| \(2,2\) | \(1-16u\) |
| \(2,3\) | \(2-76u+864u^2\) |
| \(3,3\) | \((1-24u)^2\) |

All coefficients are positive for \(0\le u\le1/80\). In the cubic expression the first two terms are positive together and the last two are nonnegative together. Since \((g,B)\ne(0,0)\) for \(T>0\) by uniqueness for the Bessel equation, the mixed vector cannot vanish. This includes every \(T\ge9\).

## Transfer to finite rank

The [localization with bounded column count and positive height ratios](../../angular-localization/schubert/mixed-extreme-interlacing.md#comparing-paths-away-from-the-bounded-angular-scale) puts every possible common root at bounded \(n\sin\theta\). The [endpoint comparison for arbitrary marks](../../endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md) keeps it away from \(n\theta=0\). Parity reduces to \(x\ge0\), and at \(x=0\) the even row is nonzero since all its contributing paths have the same sign and the empty mask contributes. If the asserted constants failed, choose a sequence of such common roots with \(n\to\infty\) and all height ratios tending to one. Its subsequential limiting vector would be a convex combination of the vectors in (1) at some finite positive \(T\). The three angular comparisons exclude the origin from every such convex hull.

At zero nonempty weights the rows are consecutive normalized Jacobi rows and strictly interlace. Increase the weights on a common ray. Their leading coefficients stay positive and the values at \(x=\pm1\) stay fixed. At the first loss of strict interlacing the roots still weakly alternate, requiring a common root, which the preceding argument forbids. The monotone change back to \(t\) proves the negative-root and interlacing conclusions. At an old root, the row difference divided by \(t\) takes the alternating values \(Z_{n+1}(t)/t\). Its degree is at most \(n-1\) because both (Z)-polynomials have leading and constant coefficients one. This proves the strict interlacing for the difference as well.
