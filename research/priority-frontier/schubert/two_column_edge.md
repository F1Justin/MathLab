# Two macroscopic Schubert columns and a change of the first Jacobi sign test

For all sufficiently large \(n\), every two-column Schubert board of rank \(n\) with column heights
\[
               n/4\le h_1\le h_2<n,\qquad h_2\ge499n/500
\]
has \(n\) simple, strictly negative \(Z\)-zeros. Both heights vary with \(n\), and the shorter one may occupy any proportion of the rank above one quarter. The onset is uniform over the two heights. The assertion uses the [Motzkin–rook model](https://www.symmetricfunctions.com/schubertMatroidZ.htm) with unit weights. The same conclusion holds along sequences with positive column weights \(w_1,w_2\) satisfying \(n\min(w_1,w_2)\to\infty\).

There is a reason to replace the extreme nodes of the usual one-column interlacer. For \(h_1=\lfloor n/4\rfloor,\ h_2=n-1\), the transformed polynomial has **two** roots between the largest zero of \(A_n'\) and \(1\) for every sufficiently large \(n\), and two more in the reflected interval. Here \(A_n=P_n^{(1,1)}/(n+1)\). Already at rank \(42\), the board of heights \(10,41\) has \(42\) simple real roots but \(A_{42}'\) fails to interlace them. The [checker](check_two_column_edge.py) gives both an exact rational finite example and the interval certificates for the asymptotic theorem.

## A limit at the ends

Write \(x=(1+t)/(1-t)=\cos\phi\), \(F_n=Z(t)/(1-t)^n\), and \(g(c)=2J_1(c)/c\), \(g(0)=1\). Take height ratios tending to \(a,b\), respectively. At \(\phi=c/n\), uniformly on compact real \(c\)-intervals,
\[
 \frac{F_n(\cos(c/n))}{n^2}\longrightarrow
 I(a,b;c)=\int_{0}^{a}\int_{s}^{b} K(c;s,t)\,dt\,ds,
\]
where
\[
 K(c;s,t)=g(c)-g(cs)g(c(1-s))-g(ct)g(c(1-t))
                   +g(cs)g(c(t-s))g(c(1-t)).
\]
Indeed only the placements of two rooks contribute on this scale. At times \(i<k\), inclusion–exclusion of zero-height visits gives \(A_n-A_i A_{n-i}-A_k A_{n-k}+A_i A_{k-i} A_{n-k}\); the row choices satisfy \(i\le h_1,\ k\le h_2\). The [Gegenbauer integral](rook_jacobi.md#boundary-polynomials-for-a-fixed-board-and-an-explicit-mixed-height-theorem) is \(A_l(\cos\phi)=\mathbb E(\cos\phi+iU\sin\phi)^l\), where \(U\) has the semicircle probability density on \([-1,1]\) and characteristic function \(g\). Hence \(A_l(\cos(c/n))=g(cl/n)+o(1)\) uniformly for \(0\le l\le n\). Taking the Riemann sum proves the limit. For weights as above divide by \(n^2w_1w_2\); the lower placement sizes are again negligible. In particular \(|g^{(m)}|\le1\) on the real line for all \(m\ge0\).

As \(c\to0\), direct expansion of \(g(c)=1-c^2/8+O(c^4)\) gives
\[
 I(a,b;c)=-\frac{c^2}{4}\int_0^a\int_s^b s(1-t)\,dt\,ds+O(c^4).
\]
The integral is bounded below by a positive constant throughout the stated range. One fixed sufficiently small \(c_0>0\) therefore gives a strictly negative edge test. The endpoint \(F_n(1)=1\) has positive sign.

Let \(c_k\) be the \(k\)-th positive zero of \(J_2\), so \(g'(c_k)=0\). We claim
\[
                (-1)^k I(a,b;c_k)>0\qquad(k\ge2) .                \tag{1}
\]
Also \(I(1/4,1;c_1)>0\). The latter sign is opposite to that of \(g(c_1)\).

## The full-height edge integral

First take \(b=1\). The convolution identity \((g*g)(c)=-4g'(c)\) on \(c\ge0\) follows from the power series: in the ordinary power convolution the coefficient of \(c^{2m+1}/(2m+1)!\) is \((-1/4)^m\sum_{i=0}^m C_iC_{m-i}=(-1/4)^m C_{m+1}\), with \(C_i=(2i)!/[i!(i+1)!]\). Integrating the last term of \(K\) in \(t\) first uses this identity on the interval of length \(1-s\). The other two products combine with weights \(1\) for \(s\le a\) and \(a\) for \(s>a\). At a zero \(c=c_k\), the full integral \(\int_0^1g(cs)g(c(1-s))ds\) vanishes. Consequently
\[
 I(a,1;c)=(a-a^2/2)g(c)
 -\frac{1-a}{c}\int_0^{ac}g(y)g(c-y)\,dy
 -\frac4{c^2}\int_0^{ac}g(y)g'(c-y)\,dy .                       \tag{2}
\]

Here are estimates that settle all \(c_k\ge500\). We have
\[
 |g(y)|\le\min(1,3y^{-3/2}),\qquad |g'(y)|\le\min(1,6y^{-3/2}).
\]
For \(g\) at \(y\ge2\) and \(g'=-2J_2/y\) at \(y\ge3\), use \(Y_\nu=\sqrt y\,J_\nu(y)\), \(q_\nu=1-(\nu^2-1/4)/y^2\). Its energy \(Y_\nu'^2+q_\nu Y_\nu^2\) increases to \(2/\pi\) by the differential equation and the [large-argument Bessel expansion](https://dlmf.nist.gov/10.17). Below these ranges the characteristic-function bounds suffice. At \(c=c_k\ge4\) the order-one energy is \((1+3/(2c^2))\,c J_1(c)^2\). Its value at two exceeds \(1/2\), since \(q_1(2)=13/16\) and \(J_1(2)>0.57\). It follows that \(|g(c)|>1.3c^{-3/2}\). The sign of \(g(c_k)\) is \((-1)^k\) by the interlacing of positive Bessel zeros.

The integrals of the two displayed majorants on the positive half-line are less than \(6.25\) and \(10\). In a two-factor convolution at least one argument is \(\ge c/2\), so the absolute integrals in (2) are bounded by \(107c^{-3/2}\) and \(192c^{-3/2}\), respectively. Thus for \(a\ge1/4\), \(c=c_k\ge500\),
\[
 (-1)^k c^{3/2} I(a,1;c)>
 (7/32)\cdot1.3-\frac{3\cdot107}{4c}-\frac{4\cdot192}{c^2}>0.12 .
\]

For the remaining 158 critical points the checker encloses the \(k\)-th \(J_2\) zero in \(((k+1/2)\pi,(k+3/4)\pi)\) by the two signs and 72 bisections. The 159th exceeds 500. No zeros are skipped: the regular solution \(\sqrt y\,J_2(y)\) starts positive and vanishes at zero, and its potential is strictly below one. Sturm comparison, or the initial Wronskian with \(\sin y\), gives a first zero beyond \(\pi\) and consecutive spacings greater than \(\pi\); successive brackets span only \(1.25\pi\). In (2) the checker uses composite Simpson quadrature at each \(a=j/1024\) between \(1/4\) and \(1\). With panel width \(d\), each half-step is \(d/2\); the absolute quadrature error of either raw integral is at most \(16ac(d/2)^4/180\), since the fourth derivative of either product has absolute value at most 16. Outward-rounded Arb arithmetic gives
\[
 \begin{aligned}
 (-1)^k c_k^{3/2} I(j/1024,1;c_k)&>0.1&& (2\le k\le158,\ 256\le j\le1024),\\
 c_1^{3/2} I(1/4,1;c_1)&>0.05.&&
 \end{aligned}
\]
For every \(c>0\) the integrand obeys \(|K(c;s,t)|\le36c^{-3/2}\): in each product one of the arguments is at least \(c/2\) or \(c/3\), respectively. Replacing a mesh value by a nearest \(a\) changes \(c^{3/2} I\) by at most \(36/2048\); shortening the taller column from proportion one to \(b\ge499/500\), with \(a\le b\), costs at most \(36/500\). The sum is less than \(0.1\). This proves (1) throughout the closed parameter region.

## Completing the degree count

Order the interior extrema of \(A_n(\cos\phi)\) by increasing angle. For each fixed index \(k\), their angles satisfy \(n\phi_{n,k}\to c_k\). This is the [Mehler–Heine limit](https://dlmf.nist.gov/18.11#ii) for \(P_{n-1}^{(2,2)}\), a positive constant multiple of \(A_n'\); its limiting function is a positive constant times \(J_2(c)/c^2\) and its positive zeros are simple. Thus (1) gives the sign \((-1)^k\) at every fixed right-side extremum with \(k\ge2\), uniformly over the allowed heights by compactness. If the extremum index from both endpoints tends to infinity, then \(n\sin\phi\to\infty\) by Sturm comparison as in the [bounded-rook proof](bounded_rook_density.md). The average of each nonempty cut product has absolute size \(O((1+n\sin\phi)^{-3/2}/(h_1\sin\phi))\), whereas \(|A_n|\gg(1+n\sin\phi)^{-3/2}\) at such an extremum. Therefore the full polynomial has the sign of \(A_n\) there. This estimate applies to all placement sizes; it is independent of the individual column weights. Taking subsequences now gives correct signs simultaneously at every interior extremum except possibly the first and last. Reflection uses \(F_n(-x)=(-1)^n F_n(x)\).

Replace the first angular test by \(c_0/n\) and the last by \(\pi-c_0/n\), with \(0<c_0<c_1\) chosen above. The new tests have signs \(-1\) and \((-1)^{n-1}\), and all \(n+1\) test points including the endpoints alternate. The polynomial has degree \(n\); this proves simplicity and strict negativity of all original \(t\)-zeros. For \(a=1/4,b=1\) the positive sign at the **old** first extremum, together with \(F_n(1)>0\) and the negative replacement sign between them, forces two of those simple roots above the old extremum. The same holds at the other end.

In the finite example the exact checker expands the Jacobi recurrence and all permissible placements. On \([993034374,993034375]/10^9\), \(A_{42}'\) changes sign, \(A_{42}<0\), and the transformed board polynomial is positive. Exact rational real-root isolation gives 42 simple roots in \((-1,1)\). Hence the failure of the derivative interlacer already occurs for an actual finite Schubert shape, while every zero of that shape remains real.
