# Ordered set partitions with nine or ten possible large blocks

**Theorem.** For every integer \(j\ge2\) and \(d=\lfloor n/j\rfloor\in\{9,10\}\), the ordered set-partition row by number of blocks of size at least \(j\) has \(d\) simple negative roots. Consequently every ordered row of degree at most ten has simple negative roots. One open interval of positive Gamma shapes containing \(\kappa=1\) works simultaneously for all these rows.

## Centered coefficient bounds

Use the [scaled translated mark](../../ordered/ordered-sextics.md) \(P(y)=\sum_{k=0}^d b_k(-y)^k/k!\). Write \(\rho=\log 2\), \(c=(1+\rho)/2\), \(m_k=n-kj\), \(M=m_2+3c\), \(u=(j-c)/M\), and \(z_k=1+(2-k)u\), so \(Mz_k=m_k+c(k+1)\). For \(j\ge J=65\), put
\[
 B=J-\frac{17}{20},\qquad \theta=\frac{B}{j-c},\qquad x=\frac{u\theta}{B}=\frac1M .
\]
The rectangle
\[
 \frac{B}{(d-1)J+31/20}\le u\le\frac{1}{d-2},
 \qquad 0\le\theta\le1
\]
contains all the parameter pairs. Its lower \(u\) endpoint follows from \(n\le(d+1)j-1\) and \(c<17/20\), since \((j-17/20)/((d-1)j+31/20)\) increases with \(j\). All \(z_k\) are nonnegative on the rectangle.

Let \(Q_k(s)\) denote the [pole polynomial](higher-strips.md#retaining-one-more-coefficient-of-the-pole-polynomial). The coefficientwise inequality \(Q_k(s)\le(s+c(k+1))^k\) follows by replacing the product of the smallest \(\ell\) factors \(s+i\) by each \(\ell\)-subset product in \(\prod_{i=1}^k(s+(1+\rho)i)\), then applying the elementary symmetric-mean inequality to the constants \((1+\rho)i\). It also bounds \(Q_k'\) and \(Q_k''\) by the corresponding derivatives. Define \(C_{ki}\) by
\[
 Q_k(T-c(k+1))=\sum_{i=0}^k C_{ki}T^{k-i}.
\]
The leading coefficient is one and the next coefficient vanishes. In the rational coefficients \(\widetilde C_{ki}\), replace \(\rho\) throughout by
\[
 \rho_0=2\sum_{\ell=0}^{36}\frac{1}{(2\ell+1)3^{2\ell+1}} .
\]
The series remainder is less than \(3^{-75}\). On \(69/100\le\rho\le7/10\), each coefficient and its derivative in \(\rho\) can be bounded using at most ten terms. In each term, the elementary symmetric coefficient is at most \(10!\) and the centered product has at most nine affine constants of magnitude at most nine. In coefficient \(\ell^1\) norm the product is thus bounded by \(10^9\), and its derivative by \(9\cdot5\cdot10^8\). Differentiating the remaining power of \(\rho\) costs at most nine. These give a derivative bound \(10^{20}\) and hence \(|C_{ki}-\widetilde C_{ki}|<10^{-12}\) for \(k<d\). Set
\[
 F_k(z,x)=\sum_{i=0}^k\widetilde C_{ki}z^{k-i}x^i .
\]

For the convolution of the pole with the cutoff tail, \(b_k=x^k k!\,\mathbb{E}B_{k,m_k-S_k}\). Here \(S_k\) is a sum of \(k\) independent nonnegative shifts with one-variable generating function \(U_j(\rho w)/U_j(\rho)\), where \(U_j(y)=\sum_{\ell\ge0}j!y^\ell/(j+\ell)!\). Use \(B_{k,s}=0\) for \(s<0\). With
\[
 A=\frac{7}{10B},\quad
 L=\frac{69(1-A)}{100(J+1)},\quad H=\frac{A}{(1-A)^2},\quad
 V=\frac{A(1+A)}{(1-A)^3},
\]
each shift \(T_1\) satisfies \(L\theta\le\mathbb{E}T_1\le H\theta\) and \(\mathbb{E}T_1^2\le V\theta\). Indeed \(q=\rho/(j+1)\) lies between \(69\theta/(100(J+1))\) and \(A\theta\). The weight at one is at least \(q(1-q)\) and the weights at positive indices are bounded by \(q^\ell\). In particular
\[
 \mathbb{E}S_k^2\le kV\theta+k(k-1)H^2\theta^2,\qquad
 \mathbb{E}2^{S_k}\le (1-7/(5(J+1)))^{-9}<2
\]
for \(k<d\).

For \(m_k-S_k\ge10\), the [pole estimate](../../../phase-ten/ordered/ordered-cubics.md#explicit-single-pole-bounds) approximates \(k!B_{k,m_k-S_k}\) by \(Q_k(m_k-S_k)\) with relative error at most \(10^{-10}\). Taylor expansion at \(m_k\), using the derivative bounds and \(Q_k''\ge0\), gives the linear term \(-S_k Q_k'(m_k)\) and bounds the quadratic remainder by \(S_k^2 k(k-1)(M z_k)^{k-2}/2\). For \(k<d\) we have \(m_k\ge65\). On the exceptional set \(m_k-S_k<10\), the true coefficient is between zero and \(2(Mz_k)^k\), by the pole upper bound \(251/250\) at positive residuals and \(B_{k,0}=(2\rho)^{k+1}\). Also \(\Pr(S_k\ge51)<2^{-50}\) and \(\mathbb{E}[S_k\,1_{S_k\ge51}]<51\cdot2^{-50}\), by the exponential moment. Replacing the truncated moments by the full moments therefore costs at most \((2+9\cdot51/65)2^{-50}(Mz_k)^k\).

Using \(x/z_k\le1/65\) for \(k<d\), the discarded centering errors in the polynomial and its mean-shift term cost less than \(10^{-12} z_k^k\) in total. Indeed their sum divided by \(z_k^k\) is bounded by \(10^{-12}(1+81H/65)\sum_{i\ge2}65^{-i}\). Thus for \(\epsilon=10^{-9}\) we have the two directed polynomial bounds
\[
\begin{aligned}
b_k&\ge F_k(z_k,x)-x k H\theta\,\partial_z F_k(z_k,x)-\epsilon z_k^k,\\
b_k&\le F_k(z_k,x)-x k L\theta\,\partial_z F_k(z_k,x)
 +\frac{x^2 k(k-1) z_k^{k-2}}2
       (kV\theta+k(k-1)H^2\theta^2)+\epsilon z_k^k .
\end{aligned}
\]
The shift term vanishes at \(k=0\), and the curvature term vanishes for \(k=0,1\). At \(k=d\), the bounds \(0<b_d\le(251/250)z_d^d\) hold by the positive-residual pole bound and \(d!(7/5)^{d+1}<(5(d+1)/6)^d\) for residual zero.

## Exhausting the degree

For each dyadic rectangle, choose \(d-2\) ascending rational probes in \((0,5000)\), with alternating desired signs starting at negative. For a desired sign, bound the signed value of \(P\) from below by choosing the corresponding adverse coefficient bound. Substitute \(u=(u_0+u_1s)/(1+s)\) and \(\theta=(\theta_0+\theta_1t)/(1+t)\) and clear by multiplying by \((1+s)^d(1+t)^d\). The coefficient of every monomial in the resulting polynomial has a positive lower bound. The check uses a directed floor at scale \(10^{42}\) on every rational summand and verifies that the rectangles cover the entire parameter rectangle. There are 32 rectangles at degree nine and 35 at degree ten. [Probe tables and margins](../verification/ordered-nine-ten-65-analytic.json) · [Integer-arithmetic replay](check_full_strips.mjs)

To place the last two roots, the same replay verifies \((7/8)z_k^k<b_k\le(1+\epsilon)z_k^k\) for \(k<d\). The lower estimate bounds the absolute centering loss and the linear shift by
\(\sum_{i\ge2}(|\widetilde C_{ki}|+10^{-12})J^{-i}+k^2H/J+\epsilon\) relative to \(z_k^k\). The upper bound uses the coefficientwise pole bound and the exceptional probability. Let \(A_k=b_k/k!\) and
\[
 y_*=\frac{2A_{d-1}}{3A_d}.
\]
The replay verifies \(A_{d-2}A_d/A_{d-1}^2<2/9\) and \(y_*>5000\) using the lower endpoint of \(u\). The ratio bound decreases as \((1+u/z_{d-1})^{d-2}(1-u/z_{d-1})^d\), while the lower bound on \(y_*\) increases as \(z_{d-1}^{d-1}/z_d^d\). At \(y_*\) the last three terms have sign \((-1)^{d-1}\) by the ratio inequality. On \(y\ge5000\), the term of degree \(d-3\) dominates all earlier terms of opposite sign. This is the last rational comparison in the replay and uses the bounds on \(b_k\) at the endpoints for \(u\). The signs at zero, the \(d-2\) bounded probes, \(y_*\), and infinity exhaust the degree. The original mark has positive constant term and nonnegative coefficients, so all its real roots lie strictly below zero.

## Finite cutoffs and Gamma shapes

For each \(5\le j\le64\), the [integer first-block recurrence and Sturm routine](../../../phase-ten/ordered/check_small_ordered_quartics.py) verify all \(j\) rows in each strip. The verification works in the original mark. The initial block of length \(\ell\) supplies \(\binom n\ell t^{[\ell\ge j]}\) times the row on the remaining elements. The Sturm routine rejects repeated roots and counts roots on \((-\infty,0)\). This checks 2,070 rows per degree, up through \(n=703\). Thresholds \(j=2,3,4\) follow from [Schubr's theorem](../../../phase-nine/ordered/schubr-audit.md), and lower degrees follow from the [eighth strip](../../wide-board-interlacing/ordered/octics.md). [Finite replay receipt](../verification/ordered-nine-ten-first-block.log)

For the shape assertion use \(\delta=1/11\) in the [uniform all-shape proportional theorem](../../../phase-ten/ordered/all-shapes-proportional.md). It covers every sufficiently large \(n\) whenever \(d\le10\). Of the remaining rows there are finitely many with \(j\le n\), and each has simple negative roots at \(\kappa=1\). The coefficients vary continuously in \(\kappa>0\), so each root persists in its own conjugation-invariant disk within the negative half-plane. The intersection of their shape intervals gives a common open interval. Its size is existential.
