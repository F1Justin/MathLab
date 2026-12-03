# The exterior moment detects the first ramp singularity at height \(\rho\)

Let \(V\) be real, even and integrable, supported in \([-R,R]\), and put \(B=V*V\). The ramp autocorrelation \(A\) is supported in \([-1,1]\). Use
\[
 e=\int_{-1}^1|B-A|,\qquad T=\int_1^{2R}x|B(x)|\,dx .
\]
The first two upper-half-plane zeros of \(\widehat A\) are simple at \(\pm y+i\rho\), \(y>0\), with a positive gap to the next height. On any bounded horizontal strip, \(\widehat A(z)=4/z^2+O(|\operatorname{Re}z|^{-3})\) as \(|\operatorname{Re}z|\to\infty\). On the real line it is strictly positive. These are the [phase-eight ramp Fourier estimates](../../../../../package3/research/phase-eight/wt/ramp-root.md). The Fourier transform uses \(e^{-izx}\).

A frequency cutoff formed by repeated compact box convolutions gives the uniform bound \(T\ge c R^{-1/2}e^{-\rho R-C R\sqrt e}\). It recovers the sharp polynomial factor whenever \(R^2e\) stays bounded. [Adaptive frequency estimate](adaptive-band-moment.md)

1. For every \(d>0\) there exist \(e_d>0\) and \(R_d\) such that \(e\le e_d\) and \(R\ge R_d\) imply \(T\ge e^{-(\rho+d)R}\). In particular every sequence with \(e\to0\) and \(R\to\infty\) satisfies \(\limsup(-\log T)/R\le\rho\).
2. For each fixed \(\kappa>0\) there exist \(c_\kappa>0,R_\kappa\) such that
\[
          e\le e^{-\kappa R},\quad R\ge R_\kappa
          \quad\Longrightarrow\quad T\ge c_\kappa R^{-1/2} e^{-\rho R}.             \tag{1}
\]
The phase-eight hard cutoff, with mass normalization, satisfies \(e=O(e^{-\rho R}R^{-3/2})\) and \(T=O(e^{-\rho R}R^{-1/2})\). Thus (1) has the optimal polynomial and exponential factors in the signed-autocorrelation relaxation, for every \(0<\kappa\le\rho\).
3. Every normalized complete single-even WT witness of window support radius \(R\) and product excess \(\Delta\) satisfies
\[
                        \Delta\ge c R^{-1/2}e^{-\rho R}\qquad(R\ge R_0).              \tag{2}
\]
This includes random and asymmetric tables. For the declared width \(v\) in this normalization, \(\liminf_{\Delta\to0}v/\log(1/\Delta)\ge2/\rho\).

## A fixed real frequency interval

Fix a height \(h>\rho\) below the next zero height. Take \(d\) small, \(k=1+\lambda>1\) with \(k\rho<\rho+d/4\), and then \(\sigma>0\) and \(M>3y+2\) so that
\[
       2\sigma h<k,\qquad \lambda^2/(4\sigma)>\rho+2d,
                    \qquad \sigma M^2>\rho+2d .
\]
Larger \(d\) follows from a smaller one. Write \(C(z)=\int_{-1}^1 B(x)e^{-izx}\,dx\). On the fixed strip \(0\le\operatorname{Im}z\le h\), \(|C-\widehat A|\le e^h e\). For \(e\le e_d\) sufficiently small, Rouché's theorem and the positive minimum of \(|\widehat A|\) off two disjoint small disks imply that the only zeros of \(C\) in the rectangle \([y-M-1,y+M+1]+i[0,h]\) are a simple pair \(\pm u+iv\). Here \(|u-y|+|v-\rho|=O(e)\), by division by the corresponding simple zero factor of \(\widehat A\). The symmetry follows from the real, even central density. On the real base of the rectangle \(C\) is positive, with a uniform positive lower bound. Let \(g=\sqrt C\) be the positive real branch, continued up the rectangle with two vertical slits from its zeros to the top. It has a uniform upper bound there since \(|g|=\sqrt{|C|}\).

It is enough to treat small \(T\); throughout this proof the case \(T\ge t_d\) for any fixed \(t_d>0\) follows by increasing \(R_d\). On the real interval \(I=[u-M,u+M]\) one has \(|\widehat V^2-C|\le2T\), so there is a single sign \(s\in\{1,-1\}\) with \(\sup_I|s\widehat V-g|\le C_M T\). On the whole real line \(|\widehat V|\le\sqrt{\|B\|_1}\le C\). The entire function \(e^{iRz}\widehat V(z)\) is bounded on the upper half-plane by \(\|V\|_1\), and its boundary modulus is at most \(C\). The maximum principle for bounded holomorphic functions on a half-plane therefore gives the uniform estimate \(|\widehat V(x+ib)|\le C e^{Rb}\) for every \(b\ge0\).

Pair \(g\) on \(I\) with \(D_R(z)=\exp(ikRz-\sigma R(z-u)^2)\). On extending \(\widehat V D_R\) to the full real line one loses \(O(R^{-1/2}e^{-\sigma M^2R})\). Moving that full-line integral to height \(\lambda/(2\sigma)\) costs at most \(C R^{-1/2}e^{-\lambda^2 R/(4\sigma)}\), by the preceding entire-function bound and Gaussian integration. Consequently
\[
  \left|\int_I g(x)D_R(x)\,dx\right|
   \le C_M R^{-1/2}\big(T+e^{-\sigma M^2 R}+e^{-\lambda^2 R/(4\sigma)}\big).       \tag{3}
\]

Set \(l(b)=kb-\sigma b^2\), strictly increasing on \([0,h]\). On the upward contour deformation the top contributes \(O(e^{-l(h)R})\) and the two sides contribute \(O(e^{-\sigma M^2R})\). The jump of \(g\) along \(z=u+i(v+t)\) is \(d_B t^{1/2}+O(t^{3/2})\) near \(t=0\), with \(0<c\le |d_B|\le C\) uniformly. In fact \(C(z)/(z-u-iv)\) has bounded derivative and modulus bounded away from zero on a fixed disk about that root, by the integral derivative bounds for \(C-\widehat A\) and the separation of the two simple zeros. The same estimates apply at the other root. Along the first slit the test is exactly \(e^{ikRu}e^{-R l(v+t)}\). On a short fixed segment,
\[
 \int_0^{h-v} t^{1/2} e^{-R(l(v+t)-l(v))}\,dt
       =R^{-3/2}\big(\Gamma(3/2)/(k-2\sigma v)^{3/2}+O(1/R)\big).
\]
For this identity the substitution \(s=l(v+t)-l(v)\) has a uniformly smooth inverse with derivative bounded above and away from zero. The slit beyond the short segment contributes exponentially less. The slit at \(-u+iv\) carries the additional Gaussian modulus factor \(e^{-4\sigma u^2R}\). Since \(l(h)-l(v)\) has a uniform positive lower bound and \(l(v)<\rho+d/2\), the left side of (3) is at least \(cR^{-3/2}e^{-l(v)R}\) for every sufficiently large \(R\). Comparison in (3) proves assertion 1.

## A compact test and an expanding frequency interval

For (1) it suffices to consider \(T\le R^{-1/2}e^{-\rho R}\). Fix \(b\in(0,\rho/h)\) and take \(R\) large with \(bR>1\). Enlarge the central transform to
\[
                C_R(z)=\int_{-bR}^{bR}B(x)e^{-izx}\,dx .
\]
On \(0\le\operatorname{Im}z\le h\) one has \(\left|C_R-\widehat A\right|\le e^h e+2e^{hbR}T\le C e^{-aR}\) for some \(a=a(\kappa,h,b)>0\). On fixed neighborhoods of the two ramp zeros the first two derivatives satisfy exponentially small bounds after decreasing \(a\), because differentiating the exterior integral costs at most \((bR)^2\). Let \(M=e^{aR/4}\), decreasing \(a\) once for all such estimates. On the rectangle \([-M,M]+i[0,h]\) the complement of two fixed zero disks satisfies \(|\widehat A(z)|\ge c(1+|\operatorname{Re}z|)^{-2}\). Thus the central transform has exactly the two simple zeros \(z_R=u+iv,\ -\overline{z_R}=-u+iv\), with \(|u-y|+|v-\rho|\le C e^{-aR}\). Its positive real root \(g_R\) is analytic on the same rectangle with the two upper slits, and \(|g_R|\le C\). For a consistent sign on the real base,
\[
 |s\widehat V(x)-g_R(x)|\le C(1+|x|)\frac{T}{bR},
       \qquad |x|\le M .                                                       \tag{4}
\]
Indeed the real difference of squares is at most \(2T/(bR)\), and \(g_R(x)\ge c(1+|x|)^{-1}\). The latter bound and the exponentially smaller difference of squares prevent \(\widehat V\) changing sign on the interval.

Choose a fixed nonnegative smooth probability density \(\psi\) supported in \([-b_0,b_0]\) with \(b_0\) small enough that \(\widehat\psi\) is bounded away from zero near both ramp zeros. Use the multiplier \(m_R(z)=(z+\overline {z_R})\widehat\psi(z)\). Its inverse Fourier transform is supported in \([-b_0,b_0]\), and on \(0\le\operatorname{Im}z\le h\) its absolute value is \(O_N((1+|\operatorname{Re}z|)^{-N})\) for every fixed \(N\), uniformly in \(R\), by repeated integration by parts. Take \(t=R+b_0+1\). Then \(\int_{\mathbb R}\widehat V(x)m_R(x)e^{itx}\,dx=0\) by convolution support and Fourier inversion. The real bound on \(\widehat V\), (4), and an absolutely integrable \((1+|x|)m_R(x)\) imply
\[
          \left|\int_{-M}^M g_R(x)m_R(x)e^{itx}\,dx\right|
                      \le C T/R+C_N M^{-N}.                              \tag{5}
\]

Move this integral to height \(h\). The horizontal and vertical parts are \(O(e^{-ht}+C_N M^{-N})\), using the multiplier decay. The jump at \(z_R\) times \(m_R\) is \(d_R s^{1/2}+O(s^{3/2})\) on a short initial segment \(z=z_R+is\), with constants uniform and \(|d_R|\ge c>0\), since \(|m_R(z_R)|=2u|\widehat\psi(z_R)|\). Its contribution has magnitude at least \(c e^{-vt}t^{-3/2}\) by the Gamma integral, with error \(O(e^{-vt}t^{-5/2})\). The other slit contributes \(O(e^{-vt}t^{-5/2})\) because \(m_R(-\overline{z_R})=0\). The two remaining slit segments are exponentially smaller by their fixed greater height. Choose a fixed \(N\) with \(Na/4>h\). Since \(|v-\rho|R=o(1)\), the left side of (5) is at least \(c e^{-\rho R}R^{-3/2}\). This proves (1). The mass-normalized signed hard cutoff has total autocorrelation error \(O(e^{-\rho R}R^{-3/2})\) by the phase-eight upper bound. Its support gives \(T\le 2R\|B-A\|_1\), proving the stated sharpness.

For (2), small product excess gives \(e\le55\sqrt\Delta\) by normalized WT stability and \(T\le3\Delta/4\) by the [exterior first-moment slack bound](../../phase-nine/wt/moment-cost.md). If \(\Delta>R^{-1/2}e^{-\rho R}\) the cost estimate holds immediately. Otherwise \(e\le e^{-\rho R/3}\) for all sufficiently large \(R\), so (1) with \(\kappa=\rho/3\) yields (2). A bounded window radius precludes vanishing cost by (2) at any larger fixed radius; the support radius is at most the normalized declared half-width. Taking logarithms proves the width consequence. The optimal rate in the subclass with nonnegative \(B\) and full covers remains open.
