# For every fixed cutoff, all sufficiently distant Gamma zeros are real

Fix an integer \(j\ge2\). Write
\[
 X(z)=\sum_{k=1}^{j-1}\frac{z^k}{k!},\qquad
 Y(z)=\sum_{k=j}^{\infty}\frac{z^k}{k!},\qquad
 P_n(x)=[z^n]\left(1-\frac{X(z)+xY(z)}{\kappa}\right)^{-a}.
\]
The Gamma partition row, divided by \(n!\), is \(P_n\) at \(a=\kappa\). The following assertions hold uniformly for independent \(a,\kappa\) in any fixed compact positive rectangles.

There are \(0<b<B<\infty\) and \(N\) such that for every \(n\ge N\) all zeros at \(|x|\ge B\) are simple negative reals, and there are no zeros at \(|x|\le b\). Thus **every multiple or nonreal zero, at every sufficiently large order, belongs to one fixed compact annulus**. This applies in particular to cutoff nine at each fixed positive finite shape. It imposes no real-root condition on the remaining bounded zeros.

There is an analytic angular coordinate in the exterior region. For \(t\ge B\), put \(u=(\kappa j!/t)^{1/j}\), \(g=1/\kappa+1/(j+1)\). Let \(\zeta_+(u)\) be the normalized denominator root that starts at \(e^{i\pi/j}\) below, and \(\theta(u)=\arg\zeta_+(u)\) for real \(u\). Then
\[
 \#\{x:P_n(x)=0,\ x\le-t\}
       =\frac n\pi\left(\frac{\pi}{j}-\theta(u)\right)+O(1),
       \qquad t\ge B.                                                   \tag{1}
\]
The error is bounded uniformly even when \(t=t_n\to\infty\). In particular a strictly positive fraction of all high-row roots is simple negative for every fixed finite shape and every fixed cutoff.

For \(n=jm+r,\ 0\le r<j\), list the exterior roots in descending order of magnitude. If \(-\lambda_{j,r,k}\) is the \(k\)th negative zero, in increasing magnitude, of
\[
                  E_{j,r}(s)=\sum_{\ell\ge0}\frac{s^\ell}{(j\ell+r)!},
\]
then for each fixed \(k\)
\[
             \frac{|x_{n,k}^{\rm exterior}|}{n^j}
                 = \frac{\kappa j!}{\lambda_{j,r,k}}
                       \left(\frac gj\right)^j+o(1).                    \tag{2}
\]
The exponent \(a\) is absent from the limit. At the ordered point \(a=\kappa=1\), Schubr already uses a far-left exponential section and proves eventual interlacing of the entire row. Here the exterior statement allows every fixed finite Gamma shape, even when the rest of the row can have complex zeros. [Scope of the ordered result](../../phase-nine/ordered/schubr-audit.md)

## The cluster of \(j\) separated roots

Set \(U(z)=j!z^{-j}Y(z)\), \(U(0)=1\). For complex \(u\) near zero define
\[
 D_u(z)=1-X(uz)/\kappa+z^jU(uz),\qquad
 F_n(u)=[z^n]D_u(z)^{-a}
       =u^n P_n(-\kappa j!/u^j).
\]
At \(u=0\), \(D_0=1+z^j\). Fix a small radius \(u_0>0\). On \(|u|\le4u_0\) the only zeros of \(D_u\) in a fixed disk \(|z|\le 1+\epsilon\) are the \(j\) distinct analytic branches \(\zeta_\omega\) near the solutions of \(\omega^j=-1\). Their angular separation has a fixed positive lower bound. This follows by uniform convergence on the disk and the simple root theorem, for each fixed \(j\) and compact parameter ranges. Decrease \(u_0\) throughout the proof when necessary. Implicit differentiation at \(u=0\) gives
\[
     \zeta_\omega(u)=\omega(1-g\omega u/j+O(u^2)),\qquad
     G_\omega(u)=-\zeta_\omega(u)\partial_zD_u(\zeta_\omega(u)),
     \qquad c_\omega(u)=G_\omega(u)^{-a}=j^{-a}+O(u).                  \tag{3}
\]
Use the analytic logarithm giving \(G_\omega(0)=j\). It is the logarithm selected by the inside branch, as seen on the radius \(z=t\omega\) at \(u=0\).

With \(b_n(a)=(a)_n/n!\), uniformly also for these complex \(u\),
\[
 \frac{F_n(u)}{b_n(a)}
 =\sum_{\omega^j=-1} c_\omega(u)\zeta_\omega(u)^{-n}
       +O\!\left(\frac1n\sum_{\omega^j=-1}|\zeta_\omega(u)|^{-n}\right).
                                                                         \tag{4}
\]
For completeness, factor out all the factors \(1-z/\zeta_\omega\). The remaining analytic cofactor is uniformly nonzero on a slightly smaller disk still containing their common circle. Cut radially from the \(j\) roots to a fixed outer circle, and remove a circle of relative radius \(1/n\) at each root. The slits and their neighborhoods stay separated. Subtract the \(j\) terms \(c_\omega(1-z/\zeta_\omega)^{-a}\). Near any one root the analytic remaining multiplier differs from its endpoint value by \(O(|z/\zeta_\omega-1|)\). The other subtracted singular terms are analytic across this slit and circle and make zero total contribution there. On the small circle the resulting error in the coefficient integral is \(O(n^{a-2}|\zeta_\omega|^{-n})\). On the slit \(z=\zeta_\omega(1+h)\), \(1/n\le h\le C\), the bound follows by integrating \(h^{1-a}e^{-cnh}\); it has the same order even when \(a\ge2\). The outer integral is exponentially smaller. Divide by \(b_n(a)\asymp n^{a-1}\). This proves (4) without a gap between the moduli of the \(j\) roots.

## Bounded scaled distance from infinity

Write \(u=v/n\). On compact complex \(v\)-disks, (3) and (4) give
\[
 \frac{(-1)^m F_n(v/n)}{b_n(a)}
  =j^{1-a}(gv/j)^r E_{j,r}(-(gv/j)^j)+O(1/n).                        \tag{5}
\]
Indeed the sum of \(\omega^{-n}e^{g\omega v/j}\) filters precisely powers congruent to \(r\) modulo \(j\), with alternating signs. The left side has an exact zero of multiplicity \(r\) at zero (zero multiplicity when \(r=0\)), by the positive leading coefficient of \(P_n\). Dividing by \(v^r\) preserves local uniform convergence, by Cauchy's formula on a larger circle.

The section \(E_{j,r}\) has simple negative zeros. One proof takes the \(j\)-sections of \((1+z/M)^M\) and passes to the limit. The [cyclic ordering of the sections](../elementary/mixed-high-sections.md) gives negative zeros and a meromorphic quotient with one sign of imaginary part for any pair, up to the cyclic factor \(s\). Such a quotient can have at most a simple pole at a negative point. A multiple zero would require all the sections to vanish there, contradicting reconstruction of the nonvanishing \(e^z\) at a \(j\)th root. Zero is excluded by the positive constant term. There are infinitely many negative zeros, by the leading conjugate pair in \(\sum_{\omega^j=-1}\omega^{-r}e^{\omega v}\) on the positive real ray. This is also the exponential-section result used in Schubr's Lemma 2.4.

In the sector \(|\arg v|\le\pi/j\) the nonzero zeros of (5)'s limit are consequently positive and simple. Rouché on small disjoint disks locates exactly one actual zero near each limiting one. It is real by conjugation. The compact complement is zero-free. This covers every bounded \(|v|\), with division by \(v^r\) at zero. Uniformity in the shapes follows by using \(gv/j\) as the complex variable, since \(g\) stays bounded away from zero and infinity. Equation (2) now follows from the physical marking. Rotating \(v\) by \(2\pi/j\) gives the very same marking.

## The sector between the fixed-rank and bulk limits

It remains to exclude off-axis zeros at \(L\le n|u|\) and \(|u|\le u_0\), including when \(u\to0\). Work on \(|\arg u|\le\pi/j\). Write \(\zeta_\pm\) for the branches starting at \(e^{\pm i\pi/j}\). From (3), every other branch satisfies
\[
       \log|\zeta_\omega|-\min_\pm\log|\zeta_\pm|\ \ge c |u| .
\]
Indeed the maximum of \(\operatorname{Re}(\omega u)/|u|\) on this sector comes from one of the two displayed vertices, and every other vertex has a uniform gap from the maximum by compactness. The quadratic remainders preserve it. For \(j=2\) there are no other vertices. Furthermore
\[
  \left|\log|\zeta_+/\zeta_-|\right|\ge c|\operatorname{Im}u| .
\]
The holomorphic logarithm of this ratio is purely imaginary at real \(u\); its derivative at zero is \(-2ig\sin(\pi/j)/j\). Integrating the derivative vertically gives the bound uniformly on the small disk.

Choose \(D\) large, then \(L\) sufficiently large compared with \(D\). For \(n|\operatorname{Im}u|\ge D,\ n|u|\ge L\), (4) has exactly one dominant term; the ratio of the other member of the pair is \(O(e^{-cD})\) and the sum of the other branches is \(O(e^{-cL})\). Therefore \(F_n(u)\ne0\) there.

For the strip \(n|\operatorname{Im}u|\le D\), set
\[
 R(u)=\sqrt{\zeta_+\zeta_-},\quad h(u)=\sqrt{c_+c_-},\quad
 \Theta_n(u)=\frac{\log(\zeta_+/\zeta_-)}{2i}
              -\frac{\log(c_+/c_-)}{2in}.
\]
Take both square roots positive and the first angle equal to \(\pi/j\) at zero. All three functions extend analytically through this real interval. On \(|u|\le 2u_0\), \(\Theta_n'\) differs from \(-g\sin(\pi/j)/j\) by at most one quarter of its modulus when \(n\) is large. This implies injectivity and upper and lower Lipschitz bounds by integrating on line segments. On a smaller disk its inverse is defined on disks about each image point of uniformly positive radius, by the same boundary estimate and the argument principle. Multiplication in (4) by \(R(u)^n/(2h(u))\) gives
\[
     \frac{R(u)^n F_n(u)}{2h(u)b_n(a)}
      =\cos(n\Theta_n(u))+O_D(e^{-cn|u|}+1/n).                         \tag{6}
\]
The modulus ratio of the two leading powers is bounded above and below on the strip, which is essential in this step.

At a putative zero with \(n|u|\ge L\), (6) places \(n\Theta_n(u)\) within \(1/8\) of a real cosine zero \(z_k=(k+1/2)\pi\), by \(|\cos(x+iy)|^2=\cos^2x+\sinh^2 y\). The inverse takes the circle \(|n\Theta_n-z_k|=1/4\) to a simple contour about that point, invariant under conjugation because \(\Theta_n\) is real on the axis. On it \(n|\operatorname{Im}u|\) is uniformly bounded, by a constant depending only on the derivative bounds, and \(n|u|\ge L-O(1)\). Formula (6) holds on this contour with its enlarged fixed strip constant. Choose \(L,n\) large enough that the error is below the positive minimum of \(|\cos|\) on these circles. Rouché gives exactly one zero, counted with multiplicity. Reflection makes that zero real and simple. The same argument places one real zero at every cosine mark whose full contour lies inside the range. This proves all exterior assertions on nature and multiplicity, including the overlap with (5).

For the smallest disk about the origin in the *physical marking* \(x\), the denominator at \(x=0\) has one simple dominant positive root \(w_0\) given by \(X(w_0)=\kappa\). Equality in the modulus estimate forces a term of degree one to be positive real and hence forces \(w=w_0\). The other roots are separated, uniformly on a compact shape range; at \(j=2\) the denominator is linear there. On a fixed slightly larger \(z\)-disk the simple isolated root and its nonzero analytic multiplier persist for all sufficiently small complex \(x\). The one-root version of (4) is nonzero uniformly there for large \(n\). This proves the stated annulus confinement.

Finally \(\Theta_n\) is strictly decreasing on the real exterior interval and differs from \(\theta\) by \(O(1/n)\). Counting its cosine marks between \(L/n\) and \(u\) gives \(n(\theta(L/n)-\theta(u))/\pi+O(1)\), by the one-to-one count above with only bounded endpoint losses. The disk \(n|u|\le L\) contains only boundedly many actual roots in the fundamental sector by (5), and \(\theta(L/n)=\pi/j+O(1/n)\). These same bounds handle \(u<L/n\), proving (1). For any fixed sufficiently large \(t\), (3) gives \(\pi/j-\theta(u)>0\); dividing (1) by \(d_n\sim n/j\) yields the asserted positive limiting fraction.
