# Every fixed multiple of the square-root ordinary insertion

Fix \(j\ge4,\ r=j-1,\ K>0\). There are \(c_{j,K}>0,\ N_{j,K}\) such that
\[
 n\ge N_{j,K},\quad r\le e\le c_{j,K}n,\quad 0<\eta\le1,\quad
 \eta(e+1)^r\le K n^{r-1/2}
 \quad\Longrightarrow\quad U_{n-r,e-r,\eta}\prec U_{n,e,\eta}.
 \tag{1}
\]
Both rows have simple negative roots and each upper root moves strictly right with activity. For threshold four at full activity, every fixed \(M\) is allowed in \(e\le M n^{5/6}\) at sufficiently large rank. For general \(r\) the exponent is \(1-1/(2r)\). At this scale the analytic coefficient amplitude produces a finite complex linear tilt of the circular Gaussian. At the real fold its first derivative is removed by comparison with a different **integer** ordinary rank.

Take the same contradiction and first-loss sequence as in the [translated Airy theorem](translated-airy-activity.md). Thus \(e=o(n)\), \(k_n=\eta(e+1)^r/n^{r-1}\le K\sqrt n\), and the exterior theorem permits restriction to \(u=-t\le Cn\). Bounded \(k_n\) was proved previously; otherwise take \(k_n\to\infty\), so \(e\gg n^{(r-1)/r}\) and \(\sqrt n/e\to0\). All estimates below hold also for smaller activities on the same path.

## The finite-tilt Gamma amplitude

Use the [exact Gamma formula](polynomial-ordinary-activity.md) \(M(w)=\mathbb E J(w(n/T)^r)\), \(T\sim\mathrm{Gamma}(n+1,1)\), where \(J=\prod(1+c_iw)\), \(\sum c_i=1,\ \max c_i=O_j(1/e)\). On every disk \(|w|\le A\sqrt n\) with \(A\) fixed,
\[
 \frac{M(w)}{J(w)}
    =\exp\!\left(\frac{\xi(w)^2}{2n}\right)+o_A(1),\qquad
          \xi(w)=-rw(\log J)'(w).
 \tag{2}
\]
Indeed \((\log J)'=1+O_A(\sqrt n/e)\), \((\log J)''=O_A(1/e)\) on any fixed multiple of this disk. Write \(s=T/n-1\). On \(|s|\le n^{-2/5}\) Taylor expansion of the analytic logarithm along the radial segment gives \(\xi(w)s+O_A(\sqrt n\, s^2)\) for the log ratio of the integrand to \(J(w)\), uniformly including the complex disk. The absolute expectation of \(e^{2|\xi||s|}\) stays bounded by the two Gamma moment-generating functions at arguments \(O_A(\sqrt n)\) in the \(s\)-variable. Therefore the local replacement costs \(o_A(1)\). Where \(T\ge n/2\), the actual log ratio is bounded in absolute value by \(C_A\sqrt n|s|\), using the same derivative bound on the larger disk; by Cauchy–Schwarz, the event \(|s|>n^{-2/5}\) contributes \(o_A(1)\), since its probability tends to zero. At \(T<n/2\) the [termwise Gamma shape shift](../verification/polynomial-ordinary-activity-review.md) gives \(e^{-cn+o(n)}\), also after division by \(J(w)\). For the remaining unrestricted mean the exact complex Gamma formula is \(e^{-\xi}(1-\xi/n)^{-(n+1)}=\exp(\xi^2/(2n)+O_A(n^{-1/2}))\), proving (2).

The leading exponential and its reciprocal have bounded modulus here. On a larger disk the small relative error gives an analytic logarithm of \(M/J\) bounded by \(O_A(1)\). Cauchy then bounds its first two derivatives on the smaller disk by \(O_A(n^{-1/2}),O_A(n^{-1})\). In particular, uniformly there,
\[
 (\log M)'=1+o(1),\qquad
 (\log M)''=O_A(1/e+1/n),\qquad
 H'=(w M'/M)'=1+o(1).
 \tag{3}
\]
As before \(\Im H(w)=(1+o(1))\Im w\) by conjugation. Positive real values \(M(-b)\) in this disk follow from zero-freeness and \(M(0)=1\).

## A continuous right cut and an integer contour rank

Write \(h(z)=zS'(z),\ D(z)=zT_j'(z)\). At real ordinary rank \(v\) let \(a(v)\) be its large real fold radius. The critical marking and fold equation have exact real formulas
\[
       v=h(a)-D(a)h'(a)/D'(a),\qquad
       u_*(v)= h'(a)/D'(a).
 \tag{4}
\]
They follow by differentiating \((h(z)-v)/D(z)\). Here \(D/D'=1+O_j(1/a)\) with derivative \(O_j(1/a^2)\) from the exponential and its polynomial remainder. The first right side in (4) thus has derivative asymptotic to \(h'(a)\asymp a^{r-1}\). This gives a smooth branch \(a(v)\asymp v^{1/r},\ a'(v)=O(a/v)\) and \((\log u_*)'(v)=O(a/v)\). The usual fold scales are \(L\asymp a^{r-2},\ \delta\asymp L^{-1/3},\ \Delta/u_*\asymp L^{-2/3}\).

Define \(A_\eta(v)=\eta\binom er a(v)^r/n^r\), and choose the real \(v\) by
\[
                        v=n-r H(-A_\eta(v)).
 \tag{5}
\]
For \(0\le v-n\le C_{j,K}\sqrt n\), \(A_\eta(v)=O_{j,K}(\sqrt n)\), its derivative in \(v\) is \(O_{j,K}(n^{-1/2})\), and \(H(-A_\eta(v))=-A_\eta(v)(1+o(1))\) by (3). With a sufficiently large fixed upper constant the right side maps this interval into itself, with derivative \(o(1)\). The contraction gives a unique solution continuous in activity, starting at \(n\). Choose an integer \(N\) nearest to \(v\) and set \(m=N-n,\ a=a(N)\). Then
\[
               m+r H(-A_\eta(N))=O(1),\qquad
               |u_*(N)-u_*(v)|/\Delta_N
                   =O\big((a/n)L^{2/3}\big)=o(1).                    \tag{6}
\]
The actual right cut will be the continuous \(u_*(v)\), even when the auxiliary integer changes. No saddle estimate for a noninteger coefficient is needed.

On a coefficient contour of reference rank \(N\) and radius \(R\), multiply the original amplitude \(B(z/R)=M(-\beta(z/R)^r)\) by \((z/R)^m\), with \(\beta=\eta\binom er(1+u)R^r/n^r\). Restoring the positive constant \(R^m\) gives exactly the original coefficient integral of rank \(n\). For its activity insertion, fix this \(m\) when calculating at a given physical point: the original derivative inserts \(H(-\beta(z/R)^r)\), independently of the choice of representation. One may subtract any real multiple of the scalar integral at a zero. The ordinary bounds apply for \(N/n\to1\), so all argument disks required below have fixed radius times \(\sqrt n\).

## A finite complex shift in the two circular Gaussians

Write \(D_0(z)=(z/R)^m B(z/R)\). At the true upper circular saddle \(z_+=Re^{iq}\) and its conjugate, normalize by \(|D_0(z_+)|\). Use the same centered fraction
\[
      \frac{H(-\beta(z/R)^r)-\Re H(-\beta e^{irq})}{\beta\sin(rq)}
\]
as in the [polynomial insertion theorem](polynomial-ordinary-activity.md). By (3) its values are \(-i(1+o(1))\) and its conjugate. On a bounded arclength displacement \(l\) on each circle its change is \(O(l/y)\), \(y=\Im z_+\). Compact radii have curvature scale \(B_0=n\) and growing radii \(B_0=\Lambda\) with \(R\sqrt{\Lambda}\gg\sqrt n,\ y\asymp1\). In either case \(R\sqrt{B_0}\gg\sqrt n\); on the compact family \(R,y\) are bounded below.

On the circle \(z=z_+\exp(il/R)\), the first arclength derivative of \(\log(D_0(z)/D_0(z_+))\) has modulus \(O((m+\beta)/R)\). Its second derivative is bounded by \(C(\beta+\beta^2/e+\beta^2/n)/R^2\) by (3), since the monomial's logarithm is linear in arclength. Consequently after \(l=x/\sqrt{B_0}\) the scalar ratio equals \(\exp(\chi x+o(1))\) uniformly on bounded \(x\)-sets, where \(\chi\) is complex and uniformly bounded. On the fixed arclength neighborhood its modulus is bounded by \(e^{C_{j,C,K}|x|}\). Gaussian domination and the ordinary cubic phase error give the complex Gaussian with this linear tilt. If \(A_0\) is its normalized negative second-derivative coefficient (\(\Re A_0\ge c_j,\ |A_0|\le C_j\), with compact-family constants also allowed), division by the ordinary complex Gaussian yields exactly \(\exp(\chi^2/(2A_0))\). Its modulus and its reciprocal are uniformly bounded. The centered fraction has vanishing mean change under the tilted Gaussian by its \(O(l/y)\) bound. Thus the leading pair again consists of two orthogonal components of one nonzero complex number whose modulus is bounded below, even when \(\beta\) is a nonzero multiple of \(\sqrt n\).

On circular arcs \(|(z/R)^m|=1\). The [angle-dependent separated losses](translated-airy-activity.md) apply unchanged with \(k_n=O(\sqrt n)\). To check their exponents, \(\beta/((1+u)R^{r-1})=O(k_n n^{1/r-1})=o(1)\). Beyond fixed angles \(\beta=o((1+u)R^{r-1})\) absorbs the global amplitude. Through height \(2\pi\), \(\beta/R=o(\Lambda)\): for \(b\le s/2,\ b\Lambda\gg n\); for \(b\ge s/2,\ b\Lambda\gg b^{r-1}\gg\sqrt n\). The central circular comparison and its separated-arc estimates therefore hold on both growing and compact circles.

## The folded Gaussians and Airy integral after recentering

On the remaining vertical or tilted contours \(R\asymp a,\ L\asymp a^{r-2}\). Their saddles have \(z_+=a+O(1)+iy\), bounded \(y\); close to the turning point \(z_+=a+iy+O(y^2)\). Their physical markings are \(u=O(L e^{-a})\). The logarithmic derivative of the combined amplitude at any nearby \(z\) is
\[
     (\log D_0)'(z)
       =\frac{m+rH(-\eta\binom er (1+u)z^r/n^r)}{z}.
\]
For \(|z-a|\le C_Y\), equations (3) and (6) bound it by
\[
       C_Y/a+C_Y\beta|z-a|/a^2 .
 \tag{7}
\]
The exponentially small \(u\)-term is absorbed in \(C_Y/a\). From the upper peak through an arclength displacement \(l\) on its bounded tilted segment the absolute log change is at most
\[
       C_Y\big(l/a+\beta y l/a^2+\beta l^2/a^2\big)
 \tag{8}
\]
for small \(y\); for \(y\) bounded below, use the same estimate with a larger constant. The coefficient of \(l\sqrt{Ly}\) in (8) tends to zero uniformly on \(Ly^3\ge1\): the second term contributes at most \(C\beta\sqrt y/(a^2\sqrt L)=O(1/a)\) since \(a\sqrt L\asymp\sqrt n\). The coefficient of \(Ly l^2\) is at most \(C\beta/(a^2 L^{2/3})=o(1)\). Thus the full scalar variation is \(o(1)\) in Gaussian mean, using a fixed fraction of the Gaussian majorant to dominate its exponential. Its saddle phase can be arbitrary because the two normalized insertions share it. The centered fraction still changes by \(O(l/y)\), whose Gaussian mean is \(O((Ly^3)^{-1/2})\) with the same domination. Ordinary cubic errors obey this same bound. A fixed large Airy cutoff then excludes a common zero on all folded Gaussian contours.

On the bounded Airy disk take \(R=a,\ z=a+\delta w\), with physical \(u=u_*(N)+\xi\Delta_N\). Integrating (7) from \(a\) gives scalar ratio \(D_0(z)/D_0(a)=1+o(1)\) uniformly on bounded \(w\)-sets, since \(\delta/a+\beta\delta^2/a^2=o(1)\). In the centered fraction subtract \(H(-\beta)\) and divide by \(\beta\delta/a\). Equation (3) gives the usual limiting insertion \(-r w\). On the central vertical segment with height \(v_1\) the log ratio is bounded by \(C[(|v_1|+\delta)/a+\beta(|v_1|+\delta)^2/a^2]\); its coefficient of \((v_1/\delta)^2\) tends to zero, so the Airy majorant remains integrable, also after multiplication by \(1+|v_1|/\delta\). The two integral limits are \(\operatorname{Ai}(-\xi)\) and \(r(d/d\xi)\operatorname{Ai}(-\xi)\).

For completeness, on bounded-height separated pieces of either fold contour the log-ratio cost is \(O_Y(1+\beta/a^2)=o(L)\) by (7). On the closing circle its radius differs from \(R\) by \(O_Y(1)\), so the monomial costs at most \(\exp(O_Y(m/a))\) relative to the peak, with \(m/a=O(\sqrt L)=o(L)\). This is absorbed already at the join. The small-angle \(c n\phi^2\) loss and large-angle \(c a^{r-1}\) loss absorb the original \(B\) as in the translated proof, since \(\beta a/n=o(1)\). All centered global factors are polynomial on their respective sides of the cutoff.

The Airy interval through the Gaussian cutoff contains the continuous right cut \(u_*(v)\) at coordinate \(o(1)\) by (6); if necessary extend its lower endpoint to \(\xi=-1\). The normalized scalar there tends uniformly to \(\operatorname{Ai}(0)>0\) throughout the activity path. At zero activity this is the ordinary cut and additional roots enter from the exterior. Thus the upper polynomial keeps zero roots on its inner side before first loss. The Airy pair has no common zero on the bounded interval. Together with the two Gaussian tests and the exterior theorem this excludes every first loss. The interlacing and velocity conclusions now follow from the eligible-block deletion identity.
