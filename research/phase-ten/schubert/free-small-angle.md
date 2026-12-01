# All heights in a fixed angular interval of the free model

**Theorem.** For every \(0\le\theta\le1/1000\), all \(3\le H\le K\) and every structurally present free double-column group at \(r=\cos\theta\), the mixed quotient is strictly positive. The empty group increases strictly whenever its second height increases beyond its first. Each individual contribution in a nonempty original short mask is positive. This interval is independent of both heights.

Write \(u=\sin\theta\), \(g(s)=2J_1(s)/s\), \(A_j=P_j^{(1,1)}(r)/(j+1)\), and \(S_H=\sum_{j=1}^H A_j U_{j-1}(r)/r\). For a fixed shorter height \(H\ge1\), adding the last possible row \(k>H\) to the second column gives the empty increment
\[
 r u\theta\,\Delta_k=
   \theta\sum_{j=1}^H A_j\sin(j\theta)
       +\sin Y\left[X A_k-\theta\sum_{j=1}^H A_j A_{k-j}\right],
 \qquad X=H\theta,\quad Y=k\theta .
\]
There is a uniform error bound
\[
 \left|r u\theta\,\Delta_k-
  \left\{\int_0^Xg(s)\sin s\,ds+
       \sin Y\left[Xg(Y)-\int_0^X g(s)g(Y-s)\,ds\right]\right|<56\theta .
                                                                    \tag{1}
\]
The expression in braces is the derivative \(\partial_Y E(X,Y)\) of the [free Bessel triangle](../../phase-nine/schubert/double-proportional.md). It exceeds \(9/100\) whenever \(1\le X\le Y\). On \(1\le X\le Y\le25\), the checked lower bound exceeds \(0.22075\). For \(Y\ge25,\ 1\le X\le3\), the analytical lower bound there is \(1/5-6/Y^{3/2}-6/(Y-3)^{3/2}>9/100\); for \(Y\ge25,\ X\ge3\), it is \(11/10-2/\sqrt{Y}-57/Y^{3/2}>9/100\). It follows from (1) that \(\Delta_k>0\) for \(X\ge1\).

For \(X\le1\) the [semicircle covariance bound](angular-two-cut.md) gives each empty pair the lower bound \([A_jU_{j-1}-j/2]/r\). For \(j=1\) we have \(A_1U_0=r>1/2\). For \(j\ge2\), \(A_j\ge1-j(j+3)\theta^2/8\ge11/16\) and \(U_{j-1}/j\ge5/6\); their product exceeds \(1/2\). Thus all increments are again positive. Since \(Q^*_{\varnothing,H,H}=Q^*_{\varnothing,H-1,H}\), starting at \(Q^*_{\varnothing,1,1}=0\) and using the same increments proves strict positivity at every nonempty diagonal and then every higher second height.

## Uniformity of the finite-to-Bessel error

Put \(M_j=j+3/2\), \(T=(\theta/u)^{3/2}\), and \(e_j=|A_j-g(j\theta)|\). The [forward Jacobi comparison](../../phase-nine/schubert/sturm-transfer.md) gives
\[
 |A_j/T-g(M_j\theta)|\le\min(\theta/M_j,\theta^2/2),\qquad
 1\le T\le1+\theta^2 .
\]
The following three bounds suffice:
\[
    \theta\sum_{j\ge0} e_j<11\theta,\qquad
    \sup_{j\ge0}(j\theta)e_j<3\theta,\qquad
    \sup_{j\ge0}e_j<0.57\theta .                                   \tag{2}
\]
For the sum, split at \(J=\lceil10^4\theta^{-3}\rceil\). Through \(J\) the phase shift costs at most \(2\theta\int_0^\infty|g'|<10\theta\), since the intervals \([j\theta,(j+3/2)\theta]\) overlap at most twice. The factor \(T-1\) costs less than \(6\theta^2\), using \(\theta\sum_{j\ge0}|g(M_j\theta)|\le\int|g|+\theta\int|g'|<6\). The remaining contribution is at most \((1+\theta^2)\theta^2[1+\log(J+1)]<0.04\theta\). For the tail, \(|A_j|\le12(1+ju)^{-3/2}\) and \(|g(j\theta)|\le2(j\theta)^{-3/2}\), so \(\theta\sum_{j>J}e_j<0.29\theta\) by integral comparison and \(u>0.999\theta\). These bounds prove the first inequality. For the second, \(j\theta\) times the unshifted comparison error is at most \((1+\theta^2)\theta^2\). The scaled phase shift costs at most \((3/2)\sqrt3\,\theta\): for \(x=j\theta<3\) use \(x\|g'\|_\infty\le9/8\), and for \(x\ge3\) use \(x|g'(v)|\le3/\sqrt{x}\) at \(v\ge x\). The remaining amplitude correction costs at most \(3\theta^2\). The last bound in (2) follows from \(\|g'\|_\infty\le3/8\), the \(\theta^2/2\) unshifted estimate and \(T-1\le\theta^2\). All Bessel envelopes and the bounds \(\int|g|,\int|g'|<5\) are proved in the [single-column prefix estimate](../../phase-nine/schubert/large-rank-theorem.md).

Each right-end rectangle quadrature for a differentiable integrand has error at most \(\theta\) times the integral of its absolute derivative. The first integral in (1) thus costs at most \(10\theta\) for quadrature and \(11\theta\) for replacing \(A_j\) by \(g(j\theta)\). The coefficient \(X(A_k-g(Y))\) costs at most \(3\theta\), since \(X\le Y\). The convolution quadrature costs at most \(10\theta\), and replacing the two factors costs at most \(22\theta\), since \(|A_j|,|g|\le1\) and each sum of errors is bounded by (2). This proves (1) over the entire infinite triangle.

## Decorated groups

For \(F_{j,S}\) in the three original nonempty masks, write \(m_S=1,2,1\). Uniformly in every admissible \(j\),
\[
          |F_{j,S}/(m_Su)-g'(j\theta)|<3\theta .                      \tag{3}
\]
For the first mask the [differentiated forward comparison](../../phase-nine/schubert/sturm-transfer.md) expresses \(D_{j,1}/(uT)\) as
\[
  \frac{j+1/2}{j+2}h'_{j-1}((j+1/2)\theta)
    +\frac{T'/T}{j+2}h_{j-1}((j+1/2)\theta).
\]
Here \(|h'_{j-1}-g'|\le\theta/(j+1/2)\) at the common argument, \(|T'/T|\le\theta,\ |h_{j-1}|\le1\). The argument shift costs at most \(\theta/8\), and replacing the rational prefactor by 1 costs at most \(3\theta/8\) by \(|g'(j\theta)|\le j\theta/4\). Including \(T-1\) gives a first-mask error less than \(2\theta\). The formulas \(D_{j,2}=D_{j,1}+rD_{j-1,1}+u^2 A_{j-2}/4\) and \(D_{j,12}=D_{j,1}+u^2 A_{j-2}/4\), with \(\|g''\|_\infty\le1/4\), give (3).

At \(x=j\theta,y=k\theta\), the limiting normalized pair
\[
   1+g'(y)\sin y+g'(x)[\sin x-g(y-x)\sin y]
\]
is at least \(1/64\) by the [free pointwise inequality](../../phase-nine/schubert/double-proportional.md). Its exact counterpart uses \(C_S/m_S,\ F_{i,S}/(m_S u), A_{k-j}\), and multiplies the nonconstant terms by \(1/r\). Equations (2) and (3) bound the difference by \(10\theta\): replacing the two marked factors costs at most \(9\theta/r\), replacing \(A_{k-j}\) costs at most \((3/8)(0.57)\theta/r\), and \(|1-r|,\ |1-C_S/m_S|\) are at most \(\theta^2/2,\ 5\theta^2/4\). Hence every individual admissible decorated pair is positive. At \(\theta=0\) each normalized contribution equals 1 by the free endpoint evaluation, with the empty unnormalized contribution equal to \(j\).
