# A uniform exterior moment bound with the interior error as a parameter

In the notation of the [fixed-band and compact-test estimates](band-limited-moment.md), there exist \(c,C,e_0>0\) and \(R_0<\infty\) such that for every real even integrable window of support radius \(R\ge R_0\),
\[
 e=\int_{-1}^1|B-A|\le e_0
 \quad\Longrightarrow\quad
 \int_1^{2R}x|B(x)|\,dx\ \ge\ cR^{-1/2}\exp(-\rho R-C R\sqrt e).             \tag{1}
\]
In particular the sharp absolute-moment scale \(R^{-1/2}e^{-\rho R}\) is forced whenever \(R^2e\) stays bounded. For the signed relaxation the phase-eight hard cutoff attains that scale. For every complete normalized WT witness the same lower scale holds for its cost, by the stability and slack bounds in the linked proof.

When \(B\ge0\), positivity of the compact averaging filter gives the stronger exponential estimate \(T\ge e^{-(\rho-d)R}\) for all sufficiently small fixed interior error, with an existential \(d>0\). [Strict exterior loss](strict-exterior-loss.md)

Write \(T\) for the moment on the left. It suffices to assume \(T\le R^{-1/2}e^{-\rho R}\). Fix \(h>\rho\) below the next Fourier zero height and \(b\in(0,\rho/h)\). On \(0\le\operatorname{Im}z\le h\) the transform \(C_R(z)=\int_{-bR}^{bR}B(x)e^{-izx}\,dx\) satisfies
\[
 |C_R-\widehat A|\le e^h e+2e^{hbR}T\le C\xi,\qquad
                   \xi=e+e^{-aR},
\]
with \(0<a<\rho-hb\). On the fixed disks near the nearest two zeros, its first two derivative differences are also \(O(\xi)\), since the exterior derivatives cost at most \((bR)^2\). For a sufficiently small fixed \(c_0>0\) take \(M=c_0/\sqrt\xi\); by decreasing \(e_0\) and increasing \(R_0\), \(M\) exceeds any required fixed constant. The ramp bound \(|\widehat A(z)|\ge c_1(1+|\operatorname{Re}z|)^{-2}\) off the two disks gives exactly two zeros of \(C_R\) on \([-M,M]+i[0,h]\) at \(z_R=u+iv\) and \(-\overline {z_R}=-u+iv\). Both are simple, \(|u-y|+|v-\rho|\le C\xi\), and square-root jumps have uniformly nonzero leading coefficients. On the real base the positive branch \(g_R=\sqrt{C_R}\) satisfies \(g_R(x)\ge c(1+|x|)^{-1}\). The absolute real difference of squares is \(\le 2T/(bR)=o(e^{-aR})\). Hence a single sign makes \(|s\widehat V(x)-g_R(x)|\le C(1+|x|)T/R\) throughout this interval. Also \(\sup_{\mathbb R}|\widehat V|\le C\) by the \(L^1\) bound for \(B\).

Choose an even nonnegative smooth probability density \(\psi\) of fixed compact support radius \(b_0\), small enough that \(|\widehat\psi|\) is bounded below near the two roots. Set
\[
 F_M(z)=\frac{\sin(z/M)}{z/M},\quad N=\lceil KR\rceil,\qquad
 p_R(z)=(z+\overline {z_R})\widehat\psi(z)F_M(z)^N ,
 \qquad t=R+b_0+N/M+1 .
\]
The transform \(F_M\) corresponds to the uniform probability density on \([-1/M,1/M]\). Thus the inverse transform of \(p_R\) is supported in \([-b_0-N/M,b_0+N/M]\), including after differentiation by the linear factor. It follows that \(\int\widehat V(x)p_R(x)e^{itx}\,dx=0\). There is a fixed \(q<1\) which bounds \(|F_M(x)|\) on \(|x|\ge M\) and \(|F_M(\pm M+is)|\) for \(0\le s\le h\) once \(M\) is large. Indeed \(\sup_{|x|\ge1}|\sin x/x|<1\), and the two vertical segments have normalized heights at most \(h/M\). Take \(K\) large enough that \(-K\log q>h+1\). Since \(|F_M(x)|\le1\) on the line and \((1+|x|)^2\widehat\psi(x)\) is integrable, the preceding real comparison gives
\[
    \left|\int_{-M}^M g_R(x)p_R(x)e^{itx}\,dx\right|
                        \le C T/R+Cq^N .                              \tag{2}
\]

Deform the integral to height \(h\) with the same two vertical slits. The top contributes \(O(e^{-h R})\) because \(|F_M(x+is)|\le e^{s/M}\) and \(t\ge R+N/M\). The two sides contribute \(O(q^N)\), using uniform strip decay of \(\widehat\psi\). Let \(A_R=\widehat\psi(z_R)F_M(z_R)^N\). On any fixed compact region containing both slits, the branch of \(\log F_M\) near zero satisfies \(|\log F_M(z)|+|(\log F_M)'(z)|\le C/M^2\) by the Taylor series of the sinc function. In particular \(|A_R|\ge c e^{-C N/M^2}\). On the first slit the multiplier ratio \(F_M(z_R+is)^N/F_M(z_R)^N\) is \(\exp(L_R(s))\), with \(|L_R(s)|\le C(N/M^2)s\).

The leading integrand on this slit, after removing the fixed factor \(A_R e^{itz_R}\), is \(d_R s^{1/2}e^{-ts}\) on a short initial segment, with \(c\le|d_R|\le C\). The coefficient includes the factor \(z_R+\overline {z_R}=2u\). The ordinary jump expansion and the fixed smooth multiplier contribute a relative \(O(s)\). The sinc ratio adds a relative error bounded by \(C(N/M^2)s\exp(C(N/M^2)s)\). For large enough fixed lower bound on \(M\), \(C N/M^2\le t/2\). Integration using \(\int_0^\infty s^j e^{-ts}\,ds=\Gamma(j+1)t^{-j-1}\) shows that the absolute error divided by \(t^{-3/2}\) is \(O(t^{-1}+N/(tM^2))\). This is as small as desired by increasing \(R_0\) and decreasing \(e_0\). The rest of the slit is exponentially smaller since \(t-C N/M^2\ge t/2\).

The initial multiplier modulus before the linear factor at the other slit equals \(|A_R|\), by evenness and real symmetry of \(\widehat\psi\) and \(F_M\). Its linear factor vanishes there, so integration of the other jump costs \(O(|A_R|e^{-vt}t^{-5/2})\) by the same estimate with \(e^{-ts/2}\). The first slit consequently gives an absolute lower bound \(c|A_R|e^{-vt}t^{-3/2}\) up to the side and top terms. Finally
\[
  vt+C N/M^2\le \rho R+C'+C'R\sqrt{\xi}
                 \le \rho R+C''+C''R\sqrt e,\qquad R\le t\le C R.
\]
Here \(v=\rho+O(\xi)\) and \(R e^{-aR/2}\) is bounded. Upon further decreasing \(e_0\), this exponential rate stays strictly below \(h\). Both contour errors and \(q^N\) in (2) are therefore absorbed uniformly. Multiplying (2) by \(R\) proves (1).
