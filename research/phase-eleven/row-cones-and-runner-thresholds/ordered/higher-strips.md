# Sign certificates for the ninth and tenth ordered strips

**Theorem.** Every ordered row with \(9j\le n<10j\) and \(j\ge160\) has nine simple negative zeros. Every ordered row with \(10j\le n<11j\) and \(j\ge256\) has ten simple negative zeros. The rows in these two proved ranges also share an open interval of Gamma shapes containing \(\kappa=1\) on which the same root counts hold.

Use the mark translated from \(t\) to \(1+v\). For \(d=\lfloor n/j\rfloor\), the argument checks the degree-\(d\) polynomial at \(d-2\) bounded negative probes and puts the last two roots on either side of an extreme coefficient probe. The larger ranges proved here are subsumed by the [full two-strip theorem](full-nine-ten.md), which uses stronger envelopes and a first-block replay. Thresholds \(2,3,4\) use [Schubr's theorem](../../../phase-nine/ordered/schubr-audit.md).

## Retaining one more coefficient of the pole polynomial

Keep \(\rho=\log 2,\ c=(1+\rho)/2,\ m_k=n-kj,\ M=m_2+3c,\ u=(j-c)/M,\ z_k=1+(2-k)u\) from the [eighth strip](../../wide-board-interlacing/ordered/octics.md). For the normalized coefficient \(b_k=k!a_k/M^k\), the probe polynomial is \(P(y)=\sum_{k=0}^d b_k(-y)^k/k!\). Write \(M_k=m_k+c(k+1)=Mz_k\). Use the positive shift representation \(a_k=\mathbb E B_{k,m_k-S_k}\), with \(\mathbb E S_k\le k\mu\) and \(\mu=q/(1-q)^2\) for \(q=(7/10)/(j+1)\).

The exact [pole polynomial](../../ordered/ordered-sextics.md) is
\[
 Q_k(s)=\sum_{\ell=0}^k[X^\ell]\!\prod_{i=1}^k(X+i)
                 \,\rho^{k-\ell}(s+1)\cdots(s+\ell).
\]
It is bounded above by \((s+c(k+1))^k\). Expanding \(\prod_i(s+(1+\rho)i)\) gives an upper bound term by term, since the product of any \(\ell\) distinct factors \(s+i\) is at least the product of the smallest \(\ell\). The arithmetic–geometric mean inequality gives the stated upper bound.

For the lower bound retain its three highest coefficients. The first two match \((s+c(k+1))^k\). The difference in the coefficient of \(s^{k-2}\) is
\[
                  D_k=\binom{k+1}{3}\frac{1+6\rho+\rho^2}{4}.
\]
Indeed only \(\ell=k,k-1,k-2\) can contribute to this coefficient. In order, they give \(e_2(1,\ldots,k)\), \(\rho\,e_1(1,\ldots,k)e_1(1,\ldots,k-1)\), and \(\rho^2e_2(1,\ldots,k)\). Subtracting their sum from \(\binom{k}{2}c^2(k+1)^2\) gives the formula above. With \(C_k=(57/40)\binom{k+1}{3}\) and \(E_k=\binom{k}{3}(17(k+1)/20)^3\), Taylor's theorem in the shift \(c(k+1)\) and positivity of the discarded coefficients give
\[
 Q_k(s)\ge
     (s+c(k+1))^k-C_k(s+c(k+1))^{k-2}-E_k(s+c(k+1))^{k-3}.
\]
Drop the \(E_k\) term at \(k=2\).

The pole multipliers are within \(\epsilon=10^{-10}\) of one when \(s\ge10\), by \((5/2)(7/62)^{11}<10^{-10}\) in the [pole sum](../../../phase-ten/ordered/ordered-cubics.md). For \(1\le s\le9\) they are at most \(251/250\). For \(k<d\) and \(m_k\ge j\), replacing \(s=m_k-S_k\) by \(m_k\) in the upper bound and tangent-bound losses gives
\[
\begin{aligned}
 1-\epsilon&\le b_0\le1+\epsilon,\qquad
 b_1\ge(1-\epsilon)(z_1-2\mu/M),\\
 b_k&\ge(1-\epsilon)\bigl(z_k^k-k^2\mu z_k^{k-1}/M
       -C_k z_k^{k-2}/M^2-E_k z_k^{k-3}/M^3\bigr) &&(2\le k<d),\\
 b_k&\le(1+\epsilon)z_k^k &&(1\le k<d).
\end{aligned}
\]
At small residual \(s\le9\) the linear loss in \(S_k\) makes the lower envelope nonpositive, using \(\max(k,2)(m_k-9)\ge M_k\). The upper estimates there are less than \(M_k^k\), including the explicit \(k!(2\rho)^{k+1}\) at zero. For \(k=d\), use \(0<b_d\le(251/250)z_d^d\), as \(d!(7/5)^{d+1}<(5(d+1)/6)^d\).

## The probes and the finite replay

For each rational interval for \(u\), construct a signed lower envelope of \(P(y)\) using the corresponding adverse bounds at each term. The top term may be discarded if it reinforces the desired sign. A numerical search proposes \(d-2\) rational abscissae, with alternating target signs starting at negative. The interval is certified only when every proposed signed lower envelope has strictly positive rational Bernstein coefficients on it. Otherwise the interval is bisected. The initial interval is \([(J-17/20)/((d-1)J+31/20),1/(d-2)]\), where \(J\) is the stated analytic cutoff for \(j\). With endpoints \(u_0,u_1\), the exact directed arithmetic used the coefficients of \((1+z)^d\) times the envelope at \(u=(u_0+u_1z)/(1+z)\). These are the Bernstein coefficients multiplied by positive binomial factors. The checks pass on two intervals at degree nine and four at degree ten. The full rational probe lists, dyadic indices, and positive directed margins are recorded in [the analytic certificate](../verification/ordered-nine-ten-analytic.json).

At \(y_*=(d/2)b_{d-1}/b_d=M a_{d-1}/(2a_d)\), the sum of the last three terms has sign \((-1)^{d-1}\), since \(a_{d-2}a_d/a_{d-1}^2<1/4\). The checker verifies this ratio and \(y_*>5000\) from the left endpoint and \(b_{d-1}>(7/8)z_{d-1}^{d-1}\). The ratio of the monomials is decreasing in \(u\), and the lower bound on \(y_*\) is increasing. For the remaining terms the \(d-3\) coefficient dominates all of opposite sign on \(y\ge5000\). This is a rational inequality after dividing by \(y^{d-4}\), using \(b_{d-3}>(7/8)(3/(d-2))^{d-3}\) and the upper bounds on the opposite coefficients. The signs at \(0\), the bounded probes, \(y_*\), and infinity then exhaust the degree.

For finite cutoffs the exact formal power series at \(\kappa=1\) and an integer Sturm calculation certify the translated rows. At two cutoffs an independent first-block recurrence compares every translated coefficient before the root count. [Certificate and replay](check_higher_strips.py)

For the shape consequence take \(\delta=1/11\) in the [all-shape proportional theorem](../../../phase-ten/ordered/all-shapes-proportional.md). Every admitted row satisfies \(j\ge\delta n\), so above its finite onset all shapes already have the required root count. The coefficients of each of the remaining finitely many rows depend continuously on \(\kappa>0\). Their zeros at \(\kappa=1\) are simple and negative, hence persist in disjoint conjugation-invariant disks throughout some open shape interval around one. Intersecting these intervals gives the uniform interval asserted above. The argument gives existence of its width.
