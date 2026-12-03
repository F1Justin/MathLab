# The switching weight at the first critical point for two ordinary columns

Take ordinary column heights \(H,n-1\) at rank \(n\), no other columns, with respective weights \(W=n^3,b\ge0\). Put \(c=j_{2,1}\), the first positive zero of \(J_2\). At the largest critical point of \(A_n=P_n^{(1,1)}/(n+1)\) there is exactly one positive switching weight for all sufficiently large \(n\) along every sequence \(1\le H=o(n)\). It satisfies
\[
                    b_{\rm crit}\sim \frac{c^2(10H+14)}{72n^2}.         \tag{1}
\]
Below it the sign agrees with \(A_n\), and above it the sign is opposite. Thus the [unrestricted-column sufficient bound](distance-weighted-strong-column.md) has the right order \(H/n\) in the remaining column's total cell activity, including when \(H\) grows. At \(H=1\), (1) recovers the leading \(c^2/(3n^2)\) from the [exact hook obstruction](critical-interlacer-activity-barrier.md).

## Two uniform estimates at the largest critical point

Write \(x=\cos\phi,\ u=\sin\phi,\ \rho=1-x\) at this point. The raised Jacobi limit gives \(n\phi\to c\). Let \(g(t)=2J_1(t)/t,\ q(t)=8J_2(t)/t^2\), with removable values one at zero. Uniformly in \(0\le l\le n\),
\[
 A_l(x)=g(cl/n)+o(1),\qquad
 B_l(x)=q(cl/n)+o(1),\qquad B_l=P_l^{(2,2)}/P_l^{(2,2)}(1).
\]
For instance the [ordinary and raised finite dilation estimates](two-cell-interlacer-obstruction.md) have absolute error \(O(\phi^2)\) at the respective shifted arguments \((l+3/2)\phi,(l+5/2)\phi\); the arguments differ from \(cl/n\) uniformly by \(o(1)\). In particular \(A_n\to g(c)<0,\ g'(c)=0,\ n^2\rho\to c^2/2\). The sign of \(g(c)\) follows either from the [verified rational brackets](../verification/bounded-convolution-31-33.log) and their derivative enclosure, or from Bessel interlacing.

Set \(R_i=A_{n-i}/A_n\). At the critical point \(R_0=1,\ R_1=x\). Uniformly for \(1\le i\le H=o(n)\),
\[
 R_i=1-i^2\rho+O(\rho i^3/n+\rho^2 i^4),\quad
 A_i=1-i(i+3)\rho/4+O(\rho^2 i^4).                                    \tag{2}
\]
For the first identity put \(d_i=R_{i-1}-R_i\). The backward recurrence gives \(d_i=(1+\epsilon_i)d_{i-1}+(2+\epsilon_i)\rho R_{i-1}\), \(\epsilon_i=3/(n-i+1)\). While the preceding \(R\)'s are positive they are at most one and \(0<d_i\le3i\rho e^{O(H/n)}\). Their sum is \(O(H^2\rho)=o(1)\), so positivity continues through \(H\). Subtracting \(d_{i-1}+2\rho\) from the recurrence now gives an \(O(\rho i/n+\rho^2 i^2)\) error. Sum once for \(d_i\) and again for \(R_i\), using \(d_1=\rho\). For the second identity the endpoint derivative is \(i(i+3)/4\), and \(\sup_{[-1,1]}|A_i''|\le A_i''(1)=i(i-1)(i+3)(i+4)/24\) by the normalized higher Gegenbauer derivative. This proves (2). In particular
\[
 F_i=A_n-A_i A_{n-i}
    =\frac{c^2g(c)}{8n^2}(5i^2+3i)+o(i^2/n^2),                        \tag{3}
\]
where the supremum of the relative error scale for \(1\le i\le H\) tends to zero.

For the second estimate use the exact finite difference
\[
 A_{l-1}-A_l=\rho A_{l-1}+(l-1)u^2B_{l-2}/4,\qquad l\ge1,
\]
with the last term zero at \(l=1\). As \(q(t)=-4g'(t)/t\), this proves \(n(A_{l-1}-A_l)=-cg'(cl/n)+o(1)\) uniformly for \(1\le l\le n\). Telescoping \(i\) differences for \(i<k\), using the uniform continuity of \(g'\), and using \(n|1-A_i|/i=O(i/n)\) from (2), proves
\[
  \frac{n}{i}(A_iA_{k-i}-A_k)=-cg'(ck/n)+o(1)
                 \qquad(1\le i\le H,\ i<k<n).
\]
Multiplying by \(A_{n-k}\) and taking the Riemann sum gives
\[
 \frac{1}{i}\sum_{k=i+1}^{n-1}(A_iA_{k-i}-A_k)A_{n-k}
    =-\int_0^c g'(t)g(c-t)\,dt+o(1)=-3g(c)+o(1).                     \tag{4}
\]
The missing interval has length at most \(c(H+1)/n=o(1)\), making this uniform in \(i\). For the integral, the Laplace transform of \(g\) is \(L(p)=2(\sqrt{p^2+1}-p)\), so \(L^2=4-4pL\) and \(g*g=-4g'\). Differentiation gives \(g'*g=-4g''-g\). At \(c\) the Bessel equation \(g''+3g'/t+g=0\) and \(g'(c)=0\) give \(g'*g=3g(c)\). This convolution identity sums contributions of both signs across the entire taller column.

## The numerator and slope in the physical board

Let brackets \(\langle\cdot\rangle\) denote the uniform mean over \(1\le i\le H\). Divide the unnormalized row by \(HW\), a positive scalar. Its actual value at \(x\) is \(P+bQ\), with
\[
 \begin{aligned}
 P&=A_n/(HW)+\langle F_i\rangle,\\
 Q&=(HW)^{-1}\sum_{k=1}^{n-1}F_k+
 \left\langle (n-1-i)F_i+
              \sum_{k=i+1}^{n-1}(A_iA_{k-i}-A_k)A_{n-k}\right\rangle.
 \end{aligned}                                                         \tag{5}
\]
Indeed two selected rooks in these columns must have \(i<k\); splitting at the later cut gives the displayed difference. This is the [original finite mixed prefix](../../phase-nine/schubert/two-flag-theorem.md). The single second-column terms obey \(|F_k|\le2\). With \(W=n^3\), the first term in \(P\) is \(o(\langle i^2\rangle/n^2)\) and the first in \(Q\) is \(o(\langle i\rangle)\). The other diagonal term in \(Q\) is \(O(\langle i^2\rangle/n)=o(\langle i\rangle)\). Equations (3)–(5) thus yield
\[
 P=\frac{c^2g(c)}{8n^2}(5\langle i^2\rangle+3\langle i\rangle)(1+o(1)),
 \qquad Q=-3g(c)\langle i\rangle(1+o(1)).
\]
Their signs are strictly negative and strictly positive respectively. The unique positive switch is \(-P/Q\), and \(\langle i^2\rangle/\langle i\rangle=(2H+1)/3\) gives (1). The total weak activity \((n-1)b_{\rm crit}/(1+b_{\rm crit})\) is consequently asymptotic to \(c^2(10H+14)/(72n)\). No conclusion here about a double root of the weighted board is necessary for this loss of the designated ordinary critical-point signs.

The argument also permits any nonnegative profile \(a_i\) in the first column supported at \(i\le H=o(n)\). Put \(S=\sum a_i>0\) and let \(\langle\cdot\rangle_a\) denote its weighted mean. If \(n^2/(S\langle i^2\rangle_a)\to0\), then the same proof gives
\[
 b_{\rm crit}\sim\frac{c^2}{24n^2}
            \left(5\frac{\langle i^2\rangle_a}{\langle i\rangle_a}+3\right).
\]
Indeed \(n/(S\langle i\rangle_a)\le [n^2/(S\langle i^2\rangle_a)]H/n\to0\) as well, so all terms with an unchosen strong column are negligible in (5). This identifies the ratio of the second to the first moment as the boundary distance seen by the critical node.

## Which critical point first loses its sign

For every sequence \(1\le H=o(n)\), at all sufficiently large ranks the reflected pair of outermost ordinary critical points are the **only** critical points vanishing at \(b=b_{\rm crit}\). The entire ordinary critical-point interlacer is strict exactly for \(0\le b<b_{\rm crit}\). The critical row itself may still have simple negative zeros.

To prove this, first consider any sequence of ordinary critical points in the positive half with \(nu\to\infty\), allowing \(x=0\). At \(b=b_{\rm crit}=O(H/n^2)\) the total activity outside the strong column is \(T=O(H/n)=o(1)\). Every compatible light partition function \(Z_i\) is between one and two. In the proof of the [finite perturbation bound](distance-weighted-strong-column.md), the relevant weighted ratio is bounded below by the weighted mean of \(s_i=\min(1,iu)\), since eventually \(H<n/2\). The last half of the first column gives
\[
 \frac{\sum Z_i s_i^2}{\sum Z_i s_i}
     \ge \frac{\sum Z_i s_i}{\sum Z_i}\ge \tfrac18\min(1,Hu).
\]
As \(T/\min(1,Hu)=O(H/n+1/(nu))\to0\), the perturbation preserves the strict ordinary sign at all such nodes. This part applies also to the middle critical point by parity.

If \(nu\) stays bounded, pass to a subsequence. Since \(x\ge0\), \(n\phi\) is bounded. Every limit of \(n\phi\) belongs to the roots \(c_l=j_{2,l}>0\) of \(q\). Each bounded set has only finitely many such indices and there is at most one critical point near any given scaled root for all large \(n\). For clarity, \(A_n'\) is proportional to \(B_{n-1}\), and \(B_{n-1}(\cos(z/n))\to q(z)\) locally uniformly even in complex \(z\). This follows by expanding the normalized Jacobi polynomial in the terminating hypergeometric series with argument \((1-\cos(z/n))/2\), parameters \(-(n-1),n+4,3\). On \(|z|\le R\) each term of index \(k\le n-1\) is dominated by \(C_R^k/[(3)_k k!]\), since the two numerator products are bounded by \(n^k(4n)^k\) for \(n\ge3\). The limiting entire function has simple positive roots, so Rouché on small disjoint circles proves the assertion, also identifying the first root. At any other bounded-index critical point \(c_l>c\), formulas (2)–(5) hold with \(c_l\) in place of \(c\). They only require \(g'(c_l)=0,\ g(c_l)\ne0\); both signs can be reversed together. The unique zero of the normalized affine value there is asymptotic to \(c_l^2(10H+14)/(72n^2)\), strictly above the first. Every other bounded-index node therefore retains the ordinary sign at \(b=b_{\rm crit}\).

These two subsequence arguments exhaust possible violating nodes. At \(b=0\) the one-column theorem is strict at all ordinary critical points. The polynomial there is affine in \(b\), so positivity of its sign-normalized value at zero and at \(b_{\rm crit}\) extends throughout the intervening interval, with only the two outer endpoints of the critical-point list becoming zero at equality. Above it their sign is always reversed by (5). The endpoint values at \(x=\pm1\) fix the sign convention for strict interlacing. This proves the claimed equivalence.

The qualitative equivalence has a uniform neighborhood in aspect ratio: there exist \(\lambda_0>0,N_0\) such that it holds for \(n\ge N_0,\ 1\le H\le\lambda_0 n\), with \(b_{\rm crit}\) given by the exact first-node ratio \(-P/Q\) in (5). Otherwise a sequence of violations with \(n\ge m,\ H/n\le1/m\) would contradict the preceding statement. Formula (1) is the asymptotic for \(H/n\to0\).
