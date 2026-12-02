# The finite Fourier test on the WT renewal interval

Every nonnegative symmetric single WT window with a complete admissible table satisfies
\[
                       \alpha\beta>\frac89+\frac1{12500}.
\]
The table may be randomized or signed. The rational gap is \(26/5\) times the [previous reflection bound](../verification/renewal-reflection-review.md). It uses the same seven integer Fourier coefficients. The improvement comes from applying the adjoint of the renewal equation directly to the joint Fourier test, including the correlations between its six frequencies.

## Cost applied to a bounded even test

Normalize the window to mass one, actual energy \(4/3\), and center zero. Write \(E=V*V-A\), \(\Delta=\alpha\beta-8/9\). Let \(q\) be any real even bounded test and \(Q\ge\|q\|_\infty\). Write \(V_0g(s)=\int_0^s g(t)dt\) and \(\mathcal S=(I-\mathcal M)(I-V_0)\) on \([0,1]\), using the [exact reflection equation](renewal-reflection-stability.md). In the following \(q\) is restricted to this interval whenever an interval operator acts on it. If \(\Delta\le1/12500\) and
\[
             L\ge\|\mathcal S^*q\|_2,\qquad L\ge Q/20 ,
\]
then
\[
                    \left|\int_{\mathbb R} q E\right|
                               \le L\sqrt{6\Delta}.                       \tag{1}
\]
Indeed \(E=2\mathcal S(F-M)-\mathcal M T\) on \([0,1]\), where the cover surplus and exterior tail satisfy \(\int|F|\le f\), \(0\le T\le D\), \(\|M\|_2\le d\), \(\int_1^\infty E\le D\), and \(2d^2+2f+D\le3\Delta/4\). The column integral of the positive kernel of \(\mathcal M\) is \(1/2\), so \(\|\mathcal M^*q\|_\infty\le Q/2\), \(\|\mathcal S^*q\|_\infty\le3Q\). On using evenness, the two sides together cost at most
\[
   4Ld+12Q f+3QD\le4Ld+6Q(3\Delta/4-2d^2).
\]
The right side is increasing for \(0\le d\le\sqrt{3\Delta/8}\), since \(1/20>6\sqrt{3/(8\cdot12500)}\). This proves (1). The normalized, reflected mean table used to derive the slack inequality has cost at most that of the original table.

## Exact trigonometric Gram integrals

Put \(q_t(y)=\cos(ty)\). The adjoint of the three-term reflection kernel gives
\[
 (\mathcal M^*q_t)(y)=\frac{\sin(t(1-y))}{t}
                    +\frac{\cos(t(1-y))-\cos(ty)}{t^2}.
\]
Applying \(I-V_0^*\) to \(q_t-\mathcal M^*q_t\) yields
\[
 (\mathcal S^*q_t)(y)=a\cos(ty)+b\sin(ty)+z,
\quad
 \begin{aligned}
 a&=1-s/t+(1-2c)/t^2+s/t^3,\\
 b&=(1+c)/t-2s/t^2+(1-c)/t^3,\\
 z&=-s/t+1/t^2-s/t^3,
 \end{aligned}
\]
where \(s=\sin t\), \(c=\cos t\). Its squared norm is
\[
 (a^2+b^2)/2+(a^2-b^2)sc/(2t)+ab s^2/t
                 +2z(as+b(1-c))/t+z^2 .                                \tag{2}
\]
For any linear combination of frequencies \(kh\), all its cross integrals likewise reduce to \(\sin(mh)/(mh)\) and \((1-\cos(mh))/(mh)\) with their exact limits at zero.

## Phase, independent chords and the joint test

Let \(g(t)^2=\widehat A(t)=4[(1-\cos t)^2+(t-\sin t)^2]/t^4\), \(f(t)=\widehat V(t)\). If \(\Delta\le1/12500\), \(f(t)>0\) on \([0,16]\). On \([0,2]\) and \([2,9]\), respectively, the [ramp bounds](../../phase-nine/fourier/separation.md) give \(g\ge25/36\) and \(g\ge16/81\). Both fourth powers exceed \(16/12500\), and the reflection bound gives \(\|E\|_1\le4\sqrt\Delta\). On \([9,16]\), (2) and rational sine and cosine intervals give
\[
  g(t)^4-\frac{6}{12500}\max(1/4,\|\mathcal S^*q_t\|_2^2)
                               \ge 9064327/10^{12}>0 .
\]
Equation (1) now gives positivity of \(f^2\), and \(f(0)=1\) fixes its sign. The rational check uses subintervals of width \(1/64\), Taylor's theorem at \(t/64\), six doublings and the unit Lipschitz bound for sine and cosine on each subinterval.

Use \(h=16/5\) and the [integer vector, tangents and spectral factor](tilted-fourier-separator.md) from the earlier test, with real Fourier weights \(w_0,\ldots,w_6\). At negative weights \(k=1,3,5\), (1) and (2) give
\[
 |f(kh)^2-g(kh)^2|<\eta_k,\qquad
 (\eta_1,\eta_3,\eta_5)=(21/1000,83/5000,161/10000).
\]
Write \(m_k=\sqrt{g(kh)^2-\eta_k}\), \(p_k=\sqrt{g(kh)^2+\eta_k}\). The square-root chord for the positive \(f(kh)\) and the old tangents at even \(k\) give \(\int\phi V\le C+\int K E\), with the odd intercepts \(w_k(m_k+p_k)/2\), slopes \(w_k/(m_k+p_k)\), and \(K\) the resulting six-term cosine polynomial. The rational Gram evaluation gives
\[
 C\le-453754299/40000000000,\quad
 \|\mathcal S^* K\|_2^2\le212788701753/10^{12}<(47/100)^2,
 \quad\|K\|_\infty<1.216.
\]
Equation (1), now applied to the joint polynomial, bounds \(\int\phi V\) above by \(-523336697/(5\cdot10^{11})<0\). This contradicts nonnegativity of the window and of its test \(\phi\). All samples, slope intervals and analytic integral enclosures use rational arithmetic. [Checker](check_reflected_fourier.py) · [Actual constrained run](../verification/reflected-fourier.log)
