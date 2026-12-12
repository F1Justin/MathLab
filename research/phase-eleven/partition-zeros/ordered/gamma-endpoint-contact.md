# A contact at the finite endpoint and the threshold at exponent one

Fix \(j\ge2\), \(p=j-1\), and \(a,\kappa>0\). Write
\[
 \begin{gathered}
 E(w)=\sum_{h=0}^p w^h/h!,\quad Y(w)=e^w-E(w),\quad K=1+\kappa,\\
 S_t=E+tY,\quad D_t=(K-S_t)/\kappa,\quad
 P_n(t)=[w^n]D_t(w)^{-a}.
 \end{gathered}
\]
Let \(Z_j\) be the shapes with [zero limiting nonreal fraction](gamma-physical.md).
For such a shape use the [single interval theorem](gamma-zero-locus.md).
The principal minimum pair on \(t<t_c\) coalesces at the positive
double root \(x=x_c\) at \(t_c\). Call any other minimum root an
extra root. Write \(B_j^\circ\) for the shapes in \(Z_j\) with an
extra root somewhere on the **open** ray \(t<t_c\). This is a subset
of the finite exceptional set in the single interval theorem.

**Theorem.**

1. Every extra root on the closed ray is simple. At \(t_c\) they
   occur in nonreal conjugate pairs. For \(p=1\) none occur there.
   For \(p\ge2\) each upper extra root there has argument \(>\pi/p\).
2. For every compact \(C\subset Z_j\setminus B_j^\circ\) and compact
   \(I\subset(0,\infty)\), a common \(N(j,C,I)\) gives only simple
   negative zeros in all rows \(n\ge N\), for every
   \((\kappa,a)\in C\times I\). If \(I\subset(1,\infty)\), a common
   floor also gives strict directed interlacing for every pair in
   each window \(n,\ldots,n+j\).
3. At any fixed \(\kappa\in Z_j\) with an extra root at \(t_c\)
   and each fixed \(0<a\le1\), adjacent rows fail even weak
   interlacing on a set of starting indices of positive lower
   density. This local obstruction allows other contacts on the
   open ray.

On the Gamma diagonal \(a=\kappa\), strict windows are therefore
eventual uniformly on each such \(C\). Indeed the
[uniform theorem near one](above-unit.md) at \(a=1\) and part 3
exclude endpoint contacts for \(0<\kappa\le101/100\). For the
diagonal use the [all-row theorem](unit-theorem.md) through one,
the uniform theorem up to \(101/100\), and part 2 on the remaining
compact portion \(\kappa\ge101/100\). Uniformity in part 2 is
relative to the indicated shape set. It imposes no bound on the
first failing row at nearby shapes with positive limiting fraction.

## The extra roots

At a multiple root \(z\) for a real \(t<0\),
\[
 z^p=p!K/(1-t),\qquad S_t''(z)=-pK/z .
\]
These follow by differentiating \(S_t'=S_t-(1-t)w^p/p!\).
Also \(Y(z)\ne0\), since a fixed root has
[nonreal multiple marking](gamma-fixed-exceptions.md#what-a-fixed-pair-can-contribute-on-a-real-interval).
The two roots at \(t+\delta\) then have the form
\[
 z\left(1\pm\sqrt{\frac{2Y(z)}{pKz}\delta}+O(|\delta|)\right).
\]
At a point of the open ray, the principal radius along the real
line changes by \(O(|\delta|)\). For one of the two real signs
of \(\delta\) a square root has nonzero real part, and a competing
radius would decrease by order \(\sqrt{|\delta|}\). This contradicts
minimality of the principal pair.

At the endpoint the principal radius is \(x+O(|\delta|)\) for
real \(\delta<0\). Thus any extra multiple root would satisfy
\(Y(z)/z>0\) real and \(z^p=x^p\). A negative real extra root,
even simple, is excluded by integrating the differential identity
above, since
\[
 S_{t_c}(-x)=e^{-x}\left(1+\frac{(-1)^p(1-t_c)}{p!}
              \int_0^x e^u u^p\,du\right)
 <e^{-x}+K(1-e^{-x})<K .
\]
For \(\Im z>0\) use the [two integral formulas](gamma-fixed-exceptions.md#the-two-integral-formulas).
If \(\Re z\le p\), then
\(Y(z)/z=(z^p/p!)\int_0^1(1-u)^p e^{zu}\,du\)
has positive imaginary part. If \(\Re z>p\), then
\(p!E(z)/z^p\) has negative imaginary part, whereas
\(E(z)=K-t_cY(z)\) has positive imaginary part. Both exclude a
multiple root.

For the angle bound put \(M=x^p/p!\) and
\(G(z)=e^{-z}(E(z)-M)\). All endpoint roots satisfy
\(G(z)=G(x)\) since \(K=(1-t_c)M\). When \(p=1\), a nonreal
upper root \(z\) of modulus \(x\) would satisfy
\(\Im z=e^{\Re z-x}\sin(\Im z)<\Im z\).
For \(p\ge2\), along \(z=xe^{iu}\),
\[
 \frac{dG}{du}
 =2xM e^{-x\cos u}\sin(pu/2)
             \exp\big(i((1+p/2)u-x\sin u)\big).
\]
On \(0<u\le\pi/p\), if \(x\le 1+p/2\), the lifted argument
increases from zero to a value less than \(\pi\). Hence the
imaginary part of \(G\) strictly increases there. If \(x>1+p/2\),
the sign of \(d|G|^2/du\) is the sign of
\[
 \Re\big(e^{-i(1+p/2)u}(E(z)-M)\big)
 =\sum_{h=0}^{p-1}\frac{x^h}{h!}\cos((h-1-p/2)u)
       +2M\sin(pu/2)\sin u .
\]
For \(p\ge3\) the cosines with \(h\ge1\) are nonnegative and
the terms with \(h=0,2\) have nonnegative sum, since \(x^2/2>1\)
and the two cosines sum to \(2\cos(pu/2)\cos u\).
For \(p=2\) the display is
\(1+(x^2-2)\sin^2u+x\cos u>0\). Thus no return to \(G(x)\) is
possible on this arc. This proves part 1.

## Local coordinates and the coefficient contour

Use the angle \(\theta\) of the upper principal root and the
geometric mean \(B\) of the principal pair as in the
[separated fold proof](../../../phase-ten/ordered/large-fixed-shape-small-cutoffs.md#an-exact-count-near-a-separated-quadratic-fold).
Locally \(t=t_c-c\theta^2+O(\theta^4)\), \(c>0\), and \(t,B\)
are even analytic functions, \(B(0)=x\). Write
\[
 \begin{gathered}
 D_{t(\theta)}(B(\theta)z)=Q_\theta(z)H(z,\theta),\\
 Q_\theta(z)=(1-ze^{-i\theta})(1-ze^{i\theta}),\qquad
 H_0=H(1,0)=\frac{pKx}{2\kappa}>0 .
 \end{gathered}
\]
Analytic division gives \(H\) even in \(\theta\). Put
\[
 C_m(\theta)=B(\theta)^m P_m(t(\theta)),\qquad
 b_m(d)=(d)_m/m! .
\]

Fix a base shape in \(Z_j\). On some disk \(|z|\le q\), \(q>1\),
at \(\theta=0\) the only zeros of \(H\) are the normalized extra
roots at the endpoint. For small \(\theta\) they continue as a
finite list \(\rho_l(\theta)\) of separated simple roots, even
analytic in \(\theta\), separated in direction from each other
and from 1. These statements persist for nearby shapes, using
their own endpoint and principal pair, by the implicit function
theorem and Rouché on the boundary. Restrict these shapes to
\(Z_j\). Then \(|\rho_l(\theta)|\ge1\) for small real \(\theta\),
including zero. At the base shape, shrinking the angle disk excludes
all open-ray contacts there by their finiteness. On a sufficiently
small closed annulus of positive angles in that disk, the resulting
strict gaps persist for nearby shapes. In what follows, constants
may be taken uniform on a smaller such neighborhood relative to
\(Z_j\) and on a compact positive exponent interval. The logarithm
of \(H\) near \(z=1\) is taken from the segment from zero, where
at \(\theta=0\) the function is positive.

Take the coefficient contour out to \(|z|=q\) with radial slits
from the extra roots and relative indentations of radius \(1/n\)
at them. The principal cluster is treated separately below.
For \(|h|\le j\), a single extra root contributes to \(C_{n+h}\)
\[
 \begin{gathered}
 b_{n+h}(a)\rho_l(\theta)^{-n-h}
       \big(A_l(\theta)+O(n^{-1})\big),\\
 A_l(\theta)=
 \big(-B(\theta)\rho_l(\theta)D_{t(\theta)}'(B(\theta)\rho_l(\theta))\big)^{-a}.
 \end{gathered}
 \tag{1}
\]
The powers are continued from inside along the root directions.
Indeed subtract the model \(A_l(1-z/\rho_l)^{-a}\) there.
The difference at distance \(s=|z/\rho_l-1|\) is \(O(s^{1-a})\).
The indentation and the integral of \(s^{1-a}e^{-c_1ns}\) from
\(1/n\) on the slit give \(O(n^{a-2}|\rho_l|^{-n-h})\), for some
\(c_1>0\). The outer contour is exponentially small. These bounds
apply also at integer exponents. Terms analytic across a local
slit and its endpoint make zero contribution on that detour.

## The bounded scale

For \(\theta=v/n\) on a fixed compact complex \(v\)-disk,
\(\rho_l(v/n)=\rho_l(0)+O(n^{-2})\), hence the powers in (1)
are bounded even in this complex range. Let \(R_m\) denote the
contribution from the principal cluster, assigning the exponentially
small outer error to it. With \(h\) fixed and \(n+h\ge0\),
\[
 \begin{aligned}
 \frac{R_n(v/n)}{b_n(2a)}&=H_0^{-a}\Phi_a(v)+o(1),\\
 n\left(\frac{R_{n+h}(v/n)}{b_{n+h}(2a)}
       -\frac{R_n(v/n)}{b_n(2a)}\right)
   &=hH_0^{-a}v\Phi_a'(v)+o(1),\\
 \Phi_a(v)&=\mathbb E e^{iv(2U-1)},\qquad U\sim{\rm Beta}(a,a).
 \end{aligned}                                                    \tag{2}
\]
Here and below one can define the extra contributions as their
model coefficients plus the corresponding local remainder integrals.
For (2) replace \(H^{-a}\) by \(H_0^{-a}\) just near the cluster.
Enclose both zeros of \(Q_\theta\) inside \(|z-1|=L_0/n\), with
\(L_0\) fixed sufficiently large for the \(v\)-disk, and use one
slit from \(1+L_0/n\) to \(q\). On the circle and slit the
error integrand before the coefficient factor is
\(O(|z-1|^{1-2a})\), since each linear factor of \(Q_\theta\)
is comparable in modulus to \(|z-1|\) and
\(H(z,\theta)^{-a}-H_0^{-a}=O(|z-1|+|\theta|^2)\)
there after taking \(q\) close enough to one.
The coefficient error is \(O(n^{2a-2})\). For the normalized
difference the additional factor
\[
 z^{-h} b_n(2a)/b_{n+h}(2a)-1=O(|z-1|+1/n)
\]
gains one more power of \(1/n\) after integration. For the model
itself the normalized degree \(m\) coefficient of \(Q_\theta^{-a}\)
is \(\mathbb E(\cos\theta+i(2U-1)\sin\theta)^m\) by expansion.
Taking \(m=n,n+h\) gives both limits in (2), including negative
shifts. The bounds and the beta integrals are uniform on the stated
compact ranges.

In particular \(C_n(v/n)/b_n(2a)\to H_0^{-a}\Phi_a(v)\) in the
sense of a uniform \(o(1)\) error. The extra terms are \(O(n^{-a})\).
For the difference in (2) multiplied by \(n\) their size is
\(O(n^{1-a})\), which tends uniformly to zero on compact subsets
of \(a>1\). The convergence for \(C_n\) includes differentiation
in \(v\) by Cauchy's formula.

## The remaining real angles and the exact count

For small real \(\theta>0\) with \(n\theta\) sufficiently large
use the two principal radial slits with indentations of radius
\(1/n\). Put
\[
 A(\theta)=H(e^{i\theta},\theta)^{-a}(1-e^{2i\theta})^{-a},
 \quad \alpha=\arg A,\qquad \alpha(0+)=a\pi/2 .
\]
The [two-degree slit estimates](../../../phase-ten/ordered/quadratic-bounded-shapes.md#a-cut-contour-with-small-circles)
are local to these slits. Their proof uses the bounded multiplier
and derivative near 1, available here. Explicitly, with
\(s=|ze^{-i\theta}-1|\) the multiplier after removing the upper
factor differs from its frozen value by \(O(s\theta^{-a-1})\).
The opposite factor has modulus bounded below by a constant times
\(\theta\) along this detour. In the difference of the two degrees,
after removing their phases, one gains the factor
\((ze^{-i\theta})^{-h} b_n(a)/b_{n+h}(a)-1=O(s+1/n)\).
Using also (1), for \(m=n,n+h\) this gives
\[
 \begin{aligned}
 C_m(\theta)/b_m(a)&=2\Re(e^{-im\theta}M_m)+O(1),\\
 M_n&=A+O(\theta^{-a}/(n\theta)),\\
 M_{n+h}-M_n&=O(\theta^{-a}/(n^2\theta)).
 \end{aligned}                                                     \tag{3}
\]
The \(O(1)\) includes all extra roots. The outer error, at most
an exponential times a fixed power of \(n\), is absorbed there.
Since \(|A|\asymp\theta^{-a}\), the error after cosine normalization
is \(O(1/(n\theta)+\theta^a)\).

For the count take \(s_n=s_0+O(1/n)\) with \(ns_n-\alpha(s_n)=k\pi\),
for a small fixed \(s_0>0\) in an annulus with the strict gaps
described above. On the upper semicircle \(|\theta|=s_n\) the
branch \(e^{i\theta}\) is uniquely nearest except for the tie
with \(e^{-i\theta}\) at the ends. Indeed \(t\) is locally univalent
in \(\theta^2\), so the interior maps off the cut, with the imaginary
midpoint mapping to the right of \(t_c\). Continue the unique
minimum there from that midpoint. By compactness, all extra
roots have a strict uniform gap from the minimum on the semicircle.
Thus the [semicircle argument](../../../phase-ten/ordered/large-fixed-shape-small-cutoffs.md#an-exact-count-near-a-separated-quadratic-fold)
applies. In detail, \(C_n/(b_n(a)A e^{-in\theta})\) has positive
real part. Away from the ends it tends to one by the one-root estimate,
using local circles separating the unique minimum from every
other root. In particular at the imaginary midpoint no second
slit in the same direction is needed. Near the ends the
second main term in this quotient is \(O(e^{-2n\Im\theta})\),
and for \(n\Im\theta\) bounded it is
\(e^{-2n\Im\theta}(1+O(1/n))\) by phase alignment. The quotient
is positive real at both ends. The change of argument on the
semicircle is \(2ns_n-2\alpha(s_n)=2k\pi\), since the chosen
logarithm of \(A\) is real at the midpoint. Reflection gives
exactly \(2k\) zeros in the disk.

Choose \(s_0\) sufficiently small and then \(L\) sufficiently
large that the cosine error in (3) is less than \(1/2\) from
\((L+a/2)\pi/n\) to \(s_n\). By the
[beta transform count](../../../phase-ten/ordered/quadratic-bounded-shapes.md#keeping-the-low-angle-count-as-the-exponent-changes),
(2) with the extra terms included gives \(L\) positive roots
below that separator and sign \((-1)^L\) there. From there the
successive marks \(n\theta-\alpha(\theta)=(L+1)\pi,\ldots,k\pi\)
give the other \(k-L\) sign changes. Evenness exhausts the disk
count with simple real roots. Their paired images are simple
negative zeros in the marking variable. Since \(dt/d(\theta^2)\)
is nonzero at zero, the image contains a fixed neighborhood of
the moving endpoint after shrinking the parameter neighborhood.

At a root tending to \(\theta=0\) with \(n\theta\) bounded,
(2) and simplicity of the positive beta zeros give
\(\operatorname{sgn}(C_{n+h}/\partial_\theta C_n)=\operatorname{sgn} h\)
for \(a\) in compact subsets of \((1,\infty)\), \(0<|h|\le j\).
If \(n\theta\to\infty\), put \(V=e^{-in\theta}M_n\).
By (3), \(\Re V=O(1)\), \(|\Im V|\asymp\theta^{-a}\).
The sign of \(\Im V\) agrees with the crossing derivative by
the unique simple root in each successive phase interval.
The shifted numerator after positive normalization is
\[
 2\sin(h\theta)\Im V + O(1+\theta^{-a}/(n^2\theta)).
\]
The relative error is \(O(\theta^{a-1}+(n\theta)^{-2})\).
Thus the same sign holds. Since \(dt/d\theta<0\), the sign in
the marking variable is \(-\operatorname{sgn}h\).

For a base shape outside \(B_j^\circ\), all other points of the
bounded marking disk have the strict gaps of the
[single interval proof](gamma-zero-locus.md#contacts-and-stability).
Away from a fixed neighborhood of the fold, finite covers give
the same simple negative roots and comparison signs there.
The [exterior root](../../../phase-ten/ordered/fixed-cutoff-exterior.md)
and [exterior window](../../../phase-ten/ordered/exterior-interlacing-window.md)
theorems have common constants on compact positive rectangles.
The bounds near the fold exclude any sequence of exceptions
with parameters approaching this base shape within \(C\) and
exponents tending to a point of \(I\). Compactness gives the
common floors in part 2. Since leading coefficients are positive
and the degrees differ by at most one, the signs at the roots
give the stated direction of interlacing.

## Failure of interlacing at and below one

Fix a shape with extra endpoint roots and put
\(\rho_l=\rho_l(0)\), \(A_l=A_l(0)\). These \(\rho_l\) are distinct
points of modulus one different from 1. With
\[
 T_n=\sum_l A_l(\rho_l^{-1}-1)\rho_l^{-n},
\]
(1) gives the extra contribution to the normalized difference
in (2) for \(h=1\), including its factor \(n\), as
\[
 \frac{\Gamma(2a)}{\Gamma(a)}n^{1-a}\big(T_n+O(1/n)\big).
 \tag{4}
\]
Indeed the changes in the root positions and amplitudes at
\(\theta=v/n\) are \(O(n^{-2})\), so the error after taking
powers is \(O(1/n)\). The estimate is uniform on bounded \(v\)-disks.
The sum \(T_n\) is real by conjugation, bounded, and its Cesàro
mean square equals \(\sum_l |A_l(\rho_l^{-1}-1)|^2>0\) in the
limit, by geometric summation.

Evaluate (2) and (4) at the first two positive scaled roots
\(v=n\theta\) of \(C_n\). They converge to the first two positive
zeros of \(\Phi_a\), and their markings are consecutive simple
zeros of \(P_n\) by the local count. For \(a<1\), a set of
positive lower density has \(|T_n|>\epsilon\) for some
\(\epsilon>0\), by boundedness and the mean square. On that set
(4) dominates at both roots with the same sign.

For \(a=1\), \(\Phi_1(v)=\sin(v)/v\). The principal limits at
the two roots are \(-H_0^{-1}\) and \(H_0^{-1}\). Here
\[
 A_l=\frac{\kappa}{xK\rho_l(1-\rho_l^p)} .
\]
One conjugate pair with upper argument \(\phi\) contributes to
the limiting mean square of \(H_0T_n\) exactly
\[
 \frac{p^2}{2}\frac{|1-e^{i\phi}|^2}{|1-e^{ip\phi}|^2}
 \ \ge\ \frac{p^2}{2}\sin^2(\phi/2)>1 .
\]
The final inequality uses part 1 and
\(p\sin(\pi/(2p))\ge\sqrt2\) for \(p\ge2\). Thus
\(|H_0T_n|>1+\epsilon\) also has positive lower density for some
\(\epsilon>0\). Again the two signs agree for large \(n\) on
that set. At a zero of \(C_n\) the normalized difference has
the sign of \(P_{n+1}\), since the real normalizations are
positive. Equal nonzero signs at consecutive simple zeros of
\(P_n\) preclude even weak interlacing. This proves part 3.
\(\square\)
