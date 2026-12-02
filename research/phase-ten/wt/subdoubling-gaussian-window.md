# A full WT construction with exponent strictly above half the first singularity height

Let \(W\) be the canonical even ramp root, \(A=W*W\), and \(\rho\) the height of its first Fourier singularities. There is a constant \(\eta>\rho/2\) such that at every sufficiently large window radius \(R\) a bounded real even window \(V\) of mass one and energy \(4/3\), supported in \([-R,R]\), satisfies \(V*V\ge0\) on the whole line and
\[
 \varepsilon=\|V*V-A\|_1+\|V*V-A\|_\infty\asymp e^{-\eta R},
 \qquad T=\int_1^\infty t(V*V)(t)\,dt\asymp R e^{-\eta R}.
\]
A compact deterministic symmetric table satisfies both WT covers at product excess \(\Delta\asymp R e^{-\eta R}\), with declared radius \(O(R)\). The construction gives \(\eta>\rho/2+1/(4\cdot10^{11})\). The order for this window follows from the lower bound \(4T/3\) for every table.

Consequently at every sufficiently large core radius \(s\) the mass-normalized hard cutoff \(b_s\) has a full WT repair within \(O(s^{-3/2}e^{-\rho s})\) in \(L^1\) and \(L^2\), supported in \([-\beta s,\beta s]\) with \(\beta=2-1/(3\cdot10^{11})\). The previous [endpoint repair](optimal-cutoff-repair.md) uses the support ratio two. The [single-Laplace lower bound](single-laplace-exponent.md) forces exponential growth at tilt \(\rho\) for these improved repairs.

## Three pieces of the window

Set \(H=5/4,\ u_0=11/10,\ u_1=6/5\), and take the constants \(r,\lambda_0,\sigma,C\) from the [exterior interpolation lemma](exterior-cut-interpolation.md) for these two \(u\)'s. Decrease \(r\) to lie in \((0,1/8)\). For a fixed sufficiently small \(d>0\) set
\[
 B=2-d,\qquad \gamma=\rho(1-d/4),\qquad
 v=\frac{(B-H)^2}{2(\rho+d)},\qquad
 \lambda=16d,\qquad p=e^{-\gamma a}.
 \tag{1}
\]
All these constants are independent of the large parameter \(a\). Write
\[
 \begin{split}
 C_a&=b_a+E_a,\\
 G_a&=\frac{\mathbf1_{[-Ha,Ha]}}{2Ha}*\varphi_{va},\qquad
 P_a=G_a\mathbf1_{[-Ba,Ba]},\qquad J_a=C_a+pP_a,\\
 I(t)&=(|t|-H)_+^2/(2v),\qquad
 D(t)=(t-2H)_+^2/(4v)\quad(t\ge0).
 \end{split}
\]
Here \(\varphi_{va}\) is the centered Gaussian density of variance \(va\). For \(\lambda\le\lambda_0\) the real even correction \(E_a\) is supported on \(u_0a\le |x|\le u_1a\), has \(L^1+L^2\) norm at most \(e^{-(\rho+\sigma)a}\) and positive tilt variation at most \(e^{C\lambda a}\). The canonical tail estimate gives
\[
 \|C_a-W\|_1+\|C_a-W\|_2=O(\delta_a),\qquad
 \delta_a=a^{-3/2}e^{-\rho a},\qquad
 \int e^{\rho t}|W(t)|\,dt<\infty.                                      \tag{2}
\]
We first prove \(J_a*J_a\ge0\).

## Gaussian bounds

Throughout any fixed compact interval of \(\xi\), the interval integral defining \(G_a\) gives
\[
 c a^{-3/2}e^{-aI(\xi)}\le G_a(\xi a)\le C a^{-1/2}e^{-aI(\xi)}.
 \tag{3}
\]
For the lower bound take a physical subinterval of length one in the plateau nearest to \(\xi a\). Moving by one changes the Gaussian exponent there by \(O(1)\). The upper bound holds on the whole line. Globally \(G_a\le1/(2Ha)\). Integrating two copies of (3) within one unit of the midpoint gives, uniformly on \(0\le\xi\le B+u_1\),
\[
                 (P_a*P_a)(\xi a)\ge c a^{-3}e^{-aD(\xi)}.             \tag{4}
\]
Both arguments stay inside the cutoff by a fixed multiple of \(a\), since \(u_1<B\).

For all real \(u\) one has the one-sided absolute estimate
\[
 (W*\varphi_{va})(ua)\ge-Ce^{-18va}.
 \tag{5}
\]
Furthermore for \(|u|\le6v\) the left side is at least \(c a^{-1/2}\exp(-a u^2/(2v))-Ce^{-18va}\). To prove both assertions take \(u\ge0\) by evenness. In the Fourier integral of \(g=\widehat W\) times the Gaussian and \(e^{iua z}\), move only the segment \(|\operatorname{Re}z|\le6\) to height \(s=\min(u/v,6)\). The rectangle is zero-free: a nonzero root of \(e^w=1+w\) with \(w=x+iy,\ 0<y\le2\pi\), would require \(\sin y>0,\ x=\log(y/\sin y)>0,\ x=y\cot y-1<0\). The zero at 0 is removable in the ramp transform. The root \(g\) is bounded in the closed rectangle and positive at \(is\), since its square there is the strictly positive Laplace transform of \(A\). Both real-frequency tails have size \(O(e^{-18va})\); on the vertical sides the additional factor is \(\exp[a(vt^2/2-ut)]\le1\) for \(0\le t\le s\). When \(u\le6v\), Gaussian integration on the shifted segment gives
\[
 \frac{e^{-au^2/(2v)}}{\sqrt{2\pi va}}\{g(iu/v)+O(a^{-1/2})\}.
\]
The error in braces is uniform by bounded first derivatives. When \(u>6v\), the top segment is \(O(e^{-a(6u-18v)})=O(e^{-18va})\). This also gives (5) uniformly at arbitrarily large lags.

The canonical height obeys \(2<\rho<2.1\); the [first-zero analysis](../../phase-nine/wt/strict-loss.md) gives its location. At \(d=0\) one has \(v=9/(32\rho)\), so take \(d\) small enough that \(0.13<v<0.15\), \(18v>\rho+1/10\). Convolving (5) with the plateau probability gives \(W*G_a\ge-Ce^{-18va}\) everywhere. There is also the following lower bound uniform for \(0\le\xi\le2\):
\[
 (W*G_a)(\xi a)\ge c a^{-3/2}e^{-aI(\xi)}-Ce^{-18va}.                \tag{6}
\]
Indeed \(I(2)\to\rho\). We may arrange \(I(2)<\rho+1/20<18v\), so the nearest interval of physical length one in the plateau has \(|\xi-t/a|\le6v\) with a uniform margin. There (5) supplies the positive term, and on the rest of the plateau it supplies its global lower bound. For \(\xi\) in \([1/4,1/2]\) an entire interval of length \(\sqrt a\) lies within distance \(\sqrt a\) of the observation point in the plateau. The first lower bound in (6) then improves to \(c/a\).

## Signs through the critical lag

Since \(I(B)=\rho+d\), (3) and (2) give the following global bound:
\[
 \left\|C_a*P_a-W*G_a\right\|_\infty
 \le \|C_a-W\|_1\|P_a\|_\infty
     +\|W\|_1\|G_a-P_a\|_\infty
 \le C\big(\delta_a/a+e^{-(\rho+d)a}\big).
 \tag{7}
\]
For \(0\le\xi\le2H\), the right side of (7) times \(p\), the negative term \(p e^{-18va}\) in (5), and the quantity \(\delta_a^2\) are all \(o(p^2a^{-3})\). This holds for every fixed \(d>0\) as in (1). By (4), an arbitrarily small fixed fraction of \(p^2P_a*P_a\) absorbs their sum.

For \(0\le\xi\le H\), (2) gives \(C_a*C_a\ge A-O(\delta_a)\) everywhere by Cauchy–Schwarz. In (6) one has \(I(\xi)=0\). Thus \(2p(W*G_a)\) dominates any negative part, by (7). On \([1/4,1/2]\) it leaves \((J_a*J_a)(\xi a)\ge c p/a\).

For \(H\le\xi\le2H\), \(A(\xi a)=0\) at large \(a\). The exact identity is
\[
 C_a*C_a=2W*C_a-A+(C_a-W)*(C_a-W).
\]
The last term is bounded in absolute value by \(O(\delta_a^2)\). On the support of \(C_a\) one has \(\xi-t/a\ge H-u_1>0\). The canonical tail bound and the tilted norms above therefore give
\[
 |(W*C_a)(\xi a)|\le C'e^{-(\rho\xi-C\lambda)a}.
 \tag{8}
\]
On \(|\xi-2|\le r\) the exterior interpolation improves this to
\[
                 |(W*C_a)(\xi a)|\le e^{-(\rho\xi+\lambda)a}.         \tag{9}
\]

To compare the exponents, let \(I_0\) be \(I\) at \(d=0\). On \([H,2]\) the concave function \(M(\xi)=\rho(\xi-1)-I_0(\xi)\) takes the endpoint values \(\rho(H-1)\) and 0. Hence \(M(\xi)\ge(\rho/3)(2-\xi)\). Also
\[
       0\le I(\xi)-I_0(\xi)\le I(2)-\rho\le8d\qquad(H\le\xi\le2);
\]
indeed \(I(2)=(\rho+d)(1-4d/3)^{-2}\) has derivative less than 7 throughout \(0\le d\le10^{-3}\), using \(\rho<2.1\). After fixing \(r,C\), take \(d\) small enough for the interpolation lemma and for \((16C+8)d<\rho r/6\), in addition to the preceding requirements. Explicitly its parameter appendix verifies \(r=10^{-6}, C=10,\lambda=16\cdot10^{-11}\). The choice \(d=10^{-11}\) gives \(0.13<v<0.15\), \(18v>\rho+1/10\), \(I(2)\le\rho+8d<\rho+1/20\), and \((16C+8)d=168\cdot10^{-11}<\rho r/6\). All comparisons below have a strictly positive margin independent of \(a\).

* On \(H\le\xi\le 2-r\), one has \(\gamma+I(\xi)<\rho\xi-C\lambda\) by the lower bound on \(M\). The positive term in (6) times \(p\) absorbs (8).
* On \(2-r\le\xi\le2\), one has \(\gamma+I(\xi)<\rho\xi+16d\), since \(M\ge0\) and the increase of \(I\) is at most \(8d\). The same positive term absorbs (9).
* On \(2\le\xi\le2+r\), the exponent \(\rho\xi+\lambda>2\gamma\) in (9) suffices for (4) alone.
* On \(2+r\le\xi\le2H\), the exponent \(\rho\xi-C\lambda>2\gamma\) in (8) again suffices for (4).

This proves all the asserted signs up to \(2Ha\), including \(\xi=B\), at which the Gaussian shoulder was truncated. In particular the truncation error in (7) stays smaller than the positive square even when the untruncated mixed term is exponentially small.

## The remaining lags

For \(2H\le\xi\le B+u_1\), one has \(C_a*C_a(\xi a)=0\), since \(u_1<H\). Legendre's quadratic inequality
\[
                I(w)\ge \rho(w-H)-v\rho^2/2 \qquad(w\in\mathbb R)
\]
and \(\int e^{\rho t}|b_a(t)|dt=O(1)\) yield
\[
 |(b_a*P_a)(\xi a)|\le C\exp\{-a[\rho(\xi-H)-v\rho^2/2]\}.
 \tag{10}
\]
The concave function \(F(\xi)=\rho(\xi-H)-v\rho^2/2-\gamma-D(\xi)\) is strictly positive on the larger interval \([5/2,16/5]\). At its left endpoint it is at least \(2/4-(0.15)(2.1)^2/2>0\). At its right endpoint it is at least
\[
 2(16/5-5/4-1)-(0.15)(2.1)^2/2-(0.7)^2/(4\cdot0.13)>0.
\]
Thus \(p\) times (10) is exponentially smaller than (4) times \(p^2\) throughout the interval. For the other piece use its unweighted \(L^1\) bound and (3):
\[
              |(E_a*P_a)(\xi a)|
              \le C\exp[-a(\rho+\sigma+I(\xi-u_1))].
\]
Here \(\xi-u_1-H\ge\xi-2H\ge0\), so \(I(\xi-u_1)\ge2D(\xi)\). This mixed term with its factor \(p\) is also absorbed by (4). For \(\xi>B+u_1\) only \(p^2P_a*P_a\) remains. Evenness proves \(J_a*J_a\ge0\) everywhere.

## Normalization, covers and sharp-size repair

By (2), \(\|P_a\|_1+\|P_a\|_2=O(1)\), and \(\|J_a-W\|_1+\|J_a-W\|_2=O(p)\). The mass of \(J_a\) is \(1+O(p)\). Divide by this mass and smooth by an even nonnegative compact smooth probability density, taking its support radius at most \(p\) and small enough to change the window by at most \(p\) in each norm. The result is bounded and the square remains nonnegative. The square still has density at least \(c'p/a\) on, for example, \([a/3,2a/5]\): its smoothing kernel is a nonnegative probability supported in \([-2p,2p]\), and the unsmoothed density has this lower bound throughout \([a/4,a/2]\).

Apply the mass-preserving dilation to make energy exactly \(4/3\). Its factor is \(1+O(p)\) by the \(L^2\) estimate. The canonical root is Lipschitz under dilation in both \(L^1\) and \(L^2\), as proved in the [normalization argument](optimal-cutoff-repair.md). Thus \(\|V-W\|_1+\|V-W\|_2=O(p)\), and the final radius is at most \(Ba+O(ap)+O(p)\). The macroscopic interval with square density \(\gg p/a\) still has length \(\gg a\) at distance \(\gg a\) from the origin. It follows that \(\varepsilon\gg p\), \(T\gg ap\). Young's inequality, Cauchy–Schwarz and \(T\le 2R\varepsilon\) give the matching upper bounds. For the table apply the [general first-moment theorem](../../phase-nine/wt/moment-cost.md) with \(q=\lceil\gamma a/\log 2\rceil\). Its uniform \(L^1\)-window bound follows from the estimate against \(W\). It gives the declared radius \(3R+q+1\), both covers, and \(4T/3\le\Delta\le C(\varepsilon+T+2^{-q})=O(ap)\).

Take \(a=(R-1)/B\) and \(\eta=\gamma/B\). The positive \(d\) in (1) yields
\[
              \frac{\gamma}{B}-\frac{\rho}{2}
                   =\frac{\rho d}{4(2-d)}>\frac{d}{4}.
\]
For the repair at a specified core radius \(s\), instead choose \(a=(\rho s+\tfrac32\log s)/\gamma\). Then \(p=\delta_s\) and \(\|W-b_s\|_1+\|W-b_s\|_2=O(\delta_s)\). The final support radius divided by \(s\) has limsup at most \(B\rho/\gamma=2-d/(2(1-d/4))<2-d/2\), so \(\beta=2-d/3\) works. The known negative dip for every \(b_s\) gives a matching lower \(L^2\) bound \(\gg\delta_s\) for all repairs. The value of the optimum exponential rate, and the smallest support ratio over unrestricted repairs, remain open.
