# Ordered Gamma rows through degree thirteen

**Theorem.** For each integer threshold \(j\ge2\), an ordered set-partition row by number of blocks of size at least \(j\) has only simple negative roots whenever its degree \(d=\lfloor n/j\rfloor\) is at most thirteen. The same holds uniformly for all these rows on an open interval of Gamma shapes containing \(\kappa=1\).

The new degrees are eleven, twelve and thirteen. The [previous result through degree ten](../../row-cones-and-runner-thresholds/ordered/full-nine-ten.md) supplies the lower strips. For the three new strips the proof handles all large thresholds by two rational boxes per strip, then checks the finite complement in the original mark.

## Scaled coefficients

Let \(R_{n,j}(t)\) be the row and \(L_j(z)=\sum_{r\ge j}z^r/r!\). The sequence-of-blocks formula is
\[
 R_{n,j}(1+\zeta)/n!=[z^n](2-e^z-\zeta L_j(z))^{-1}.
\]
Set \(\rho=\log 2\), \(m_k=n-kj\), and \(U_j(z)=\sum_{r\ge0}j!z^r/(j+r)!\). Substitute \(\zeta=-y(2\rho)j!/(j\rho^j)\) and multiply the row by \((2\rho)\rho^n/n!\). The result is \(P(y)=\sum_{k=0}^d b_k(-y)^k/k!\), where
\[
 b_k=j^{-k}\sum_{r\ge0}[w^r]U_j(\rho w)^k\cdot k!B_{k,m_k-r},
 \qquad B_{k,m}=(2\rho)^{k+1}[w^m](2-e^{\rho w})^{-k-1},
\]
with \(B_{k,m}=0\) for \(m<0\). Define
\[
 Q_k(m;\rho)=\sum_{\ell=0}^k c_{k,\ell}\rho^{k-\ell}\prod_{i=1}^{\ell}(m+i),
 \qquad \sum_\ell c_{k,\ell}u^\ell=\prod_{i=1}^k(u+i).
\]
The [pole identity](../../../phase-ten/ordered/ordered-cubics.md#explicit-single-pole-bounds) bounds its approximation to \(k!B_{k,m}\), for \(m\ge1\), by
\[
 |k!B_{k,m}-Q_k(m;\rho)|\le \frac{10}{3}\left(\frac7{62}\right)^{m+1}Q_k(m;\rho),
 \qquad k!B_{k,m}\le\frac{251}{250}Q_k(m;\rho).
\]
The first bound uses \(2\zeta(m+1)\le10/3\), including \(m=1\). For \(m=0\) the exact coefficient is \(k!(2\rho)^{k+1}\). For \(m\ge0\), each product in \(Q_k\) uses the smallest \(\ell\) factors from \(m+1,\ldots,m+k\). Replacing it by the corresponding subset product bounds \(Q_k\) by \(\prod_{i=1}^k(m+(1+\rho)i)\), which is at most \((m+c(k+1))^k\), with \(c=(1+\rho)/2<17/20\).

## Rational coefficient enclosures

In a degree strip put \(v=1/j\), \(f=(n-dj)/j\), \(Z_k=d-k+f+17(k+1)v/20\). For \(j\ge J\), the parameters \((f,Jv)\) lie in the unit square. Retain shift indices \(r\le7\) and use the rational
\[
 \rho_0=2\sum_{i=0}^{53}\frac{1}{(2i+1)3^{2i+1}},\qquad
 0<\rho-\rho_0<3^{-109}.
\]
Let \(M_k\) be the finite approximation to \(b_k\), replacing \(k!B_{k,m_k-r}\) by \(Q_k(m_k-r;\rho_0)\) and using \(\rho_0\) also in the shift weight. In scaled variables the pole factor is the polynomial
\[
 \sum_{\ell=0}^k c_{k,\ell}\rho_0^{k-\ell} v^{k-\ell}
             \prod_{i=1}^\ell(d-k+f+(i-r)v).
\]
For the weight of a shift \(r\), partition \(r\) into the positive shift indices contributed by the \(k\) factors. A shift index \(q\) contributes \((\rho_0 v)^q/\prod_{u=1}^q(1+uv)\). For a fixed \(u\), at most \(\lfloor r/u\rfloor\) of the indices are at least \(u\). Therefore one common positive denominator of all the \(M_k\) is
\[
 D(v)=\prod_{u=1}^7(1+uv)^{\lfloor7/u\rfloor}.
\]

The checker adds three errors around \(M_k\).

- The replacement of \(\rho\) by \(\rho_0\) costs less than \(10^{-27}\). At \(69/100\le\rho\le7/10\), the sum of the absolute weights is at most two. The absolute pole polynomial in scaled variables is at most \(\prod_{i=1}^k(d+2+iv)\le(2d+2)^d\). Each term has a power of \(\rho\) of degree at most \(d+7\), so its derivative contributes a factor bounded by \((d+7)/(69/100)\). Thus the derivative of the finite approximation is bounded by \(60(2d+2)^d<10^{22}\). Multiplying by the series remainder proves the claimed cost.
- At \(r\ge8\) the total weight is at most \(2\binom{k+7}{8}(7v/10)^8\) for \(k\ge1\), from the ratio of the terms in \((1-7vw/10)^{-k}\). Each viable scaled pole coefficient is at most \((251/250)Z_k^k\). This follows from the positive-residual bound and from the direct check on the factorial at zero. At \(k=0\) all shifts are zero.
- For retained shifts at \(k<d\), the residual is at least \(J-7\). The relative pole error is below \(10^{-35}\), so the total scaled error is at most \(2\cdot10^{-35}Z_k^k\). For \(k=d\), let \(C_d=(17(d+1)/20)^d\). For positive residual \(m\), the error bound divided by \(v^d\) is at most \((10/3)(7/62)^{m+1}(m+17(d+1)/20)^d\). It decreases for \(m\ge1\), because the successive power ratio is at most \(e^{6/5}<4\). Its value at \(m=1\) is less than \(C_d\). At residual zero both quantities are positive and at most \(C_d\). At residual \(-a\), \(1\le a\le7\), the pole polynomial has magnitude at most \(\prod_{i=1}^d(a-1+7i/10)\le(6+7(d+1)/20)^d\le C_d\); the rising product vanishes once it includes zero. The retained pole error is thus at most \(2C_d v^d\).

The resulting bounds have the form \(D(M_k-E_k)\le D b_k\le D(M_k+E_k)\) with polynomial endpoints in \((f,Jv)\).

## Real roots from alternating signs

The checker converts the directed coefficient bounds to the Bernstein basis with rational arithmetic. It rounds lower coefficients down on a lattice of denominator \(2^{120}\) and preserves the lower bounds under dyadic subdivision. For each half-square obtained by splitting at \(f=1/2\), it proposes \(d-2\) ascending rational values of \(y\) from the box center, then checks that every Bernstein coefficient of the directed signed sum is positive. The target signs are \((-1)^i\) at the successive probes \(i=1,\ldots,d-2\). The floating-point calculation supplies candidate probes. The acceptance signs hold on the entire boxes by integer arithmetic.

For the two exterior sign changes, the checker proves \(b_k\le(6/5)Z_k^k\) for all \(k\) and \(b_k\ge(7/8)Z_k^k\) for \(k<d\). The upper estimate multiplies the uniform pole upper bound by \((1-7/(10J))^{-k}\). For the lower estimate retain the shift zero. Center \(Q_k(m;\rho_0)\) at \(m+(1+\rho_0)(k+1)/2\). The first coefficient is one and the second vanishes. Divide the absolute lower coefficients by the corresponding powers of \(J+(1+\rho_0)(k+1)/2\); add a Bernoulli bound for recentering at \(m+17(k+1)/20\) and the relative pole error. Their total is less than \(1/8\). Replacing \(\rho_0\) by \(\rho\) in the uncentered polynomial increases its value at this positive residual, so the lower estimate applies to the exact pole. At \(k=0\) the pole estimate alone suffices.

Let \(A_k=b_k/k!\) and \(y_*=2A_{d-1}/(3A_d)\). With \(\Delta=1-17/(20J)\) we have \(Z_{d-1}-Z_d\ge\Delta\) and \(Z_{d-2}\le Z_{d-1}+1\). The ratio \(A_{d-2}A_d/A_{d-1}^2\) is bounded by
\[
 \frac{d-1}{d}\left(\frac{6/5}{7/8}\right)^2
      (1+1/z)^{d-2}(1-\Delta/z)^d,
 \qquad z=2+17d/(20J).
\]
This uses the largest possible \(Z_{d-1}\), because the function of \(z\) in the bound is increasing for \(z>\Delta\) when \(d\Delta>d-2\). The bound is below \(2/9\), so the last three terms of \(P\) have sign \((-1)^{d-1}\) at \(y_*\). The same coefficient estimates give the stated lower bound on \(y_*\) by substituting the largest possible \(Z_d\) in \((1+\Delta/Z_d)^{d-1}/Z_d\). For every \(y\ge E\), the degree \(d-3\) term outweighs all smaller terms of opposite sign. This comparison uses \(Z_{d-3}\ge3\) in that term and \(Z_k\le d-k+1+17(k+1)/(20J)\) in the smaller terms. The rational checks establish \(y_*>E\) and place the \(d-2\) interior probes below \(E\).

| Degree | Large thresholds \(J\) | Exterior bound \(E\) | Rational boxes | Finite rows for \(5\le j<J\) |
| --- | ---: | ---: | ---: | ---: |
| 11 | 48 | 1400 | 2 | 1118 |
| 12 | 48 | 2400 | 2 | 1118 |
| 13 | 65 | 4000 | 2 | 2070 |

The signs at zero, the interior probes, \(y_*\), and infinity exhaust the degree. Since the original mark has a positive constant and nonnegative coefficients, its roots are strictly negative. For the finite complement the [integer recurrence and signed Sturm routine](../../../phase-ten/ordered/check_small_ordered_quartics.py) count the distinct negative roots in the original mark, through ranks 563, 610 and 895 respectively. At degree thirteen the initial replay completed cutoffs \(5\le j\le47\) before its timeout. The continuation checked the 952 rows at \(48\le j\le64\). It also repeated all the analytic checks with the \(10/3\) pole bound and recorded the rational probes. The thresholds \(j=2,3,4\) follow from [Schubr's theorem](../../../phase-nine/ordered/schubr-audit.md). [Exact checker](check_next_strips.py) · [Initial replay](../verification/phase20-replay.log) · [Continuation](../verification/phase20-continuation.log)

Apply the [uniform all-shape proportional theorem](../../../phase-ten/ordered/all-shapes-proportional.md) with \(\delta=1/14\). It covers every sufficiently large \(n\) at all positive shapes whenever \(d\le13\). In the finite complement, the roots at \(\kappa=1\) are simple and negative. Continuity preserves one root in each disjoint conjugation-invariant disk contained in the negative half-plane. They remain real by conjugation, and the finite intersection of the shape intervals gives one common open interval. Its width is existential.
