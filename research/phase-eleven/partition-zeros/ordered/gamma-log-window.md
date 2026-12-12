# Exact whole-row phases at logarithmic shapes of order at most the square root of the cutoff

For \(j\ge2,\ \kappa>0\) let
\[
 \begin{aligned}
 &\rho=\log(1+\kappa),\qquad \delta=\rho/j,\qquad K=e^\rho,\\
 &X(w)=\sum_{h=1}^{j-1} w^h/h!,\qquad Y(w)=e^w-1-X(w),\\
 &D_t(w)=1-(X(w)+tY(w))/\kappa,\qquad P_n(t)=[w^n]D_t(w)^{-a}.
 \end{aligned}
\]
The exponent \(a\) can be any fixed positive number at each
\((j,\kappa)\). On the Gamma diagonal it equals \(\kappa\).
Use the [strict windows and zero locus](gamma-zero-locus.md).
The unique positive fold is at
\[
 K=e^{x_c}(1-Y(x_c)/Y'(x_c)),\qquad
                 t_c=1-e^{x_c}/Y'(x_c)<0 .
\]
Write \(r_c\) for the smallest modulus of a zero of \(D_{t_c}\).

**Theorem.** For every \(C>0\) and all sufficiently large \(j\),
simultaneously throughout \(0<\rho\le C\sqrt j\),
\[
 \boxed{\quad F_j(\kappa)=0\quad\Longleftrightarrow\quad r_c=x_c
   \quad\Longleftrightarrow\quad
   \text{eventual strict windows on the Gamma diagonal}.\quad}    \tag{1}
\]
If \(r_c<x_c\), an asymptotically positive fraction of every
sufficiently large row is nonreal for every fixed exponent. If
\(r_c=x_c\), for every fixed exponent the rows are eventually
simple negative-rooted. The windows are eventually strict for
every \(a>1\), and for all \(a>0\) when the double positive
root is the sole minimum at the fold. At an extra minimum and \(0<a\le1\),
even weak adjacent interlacing fails with positive lower density
in the starting index. The floor for the row
index may depend on \(j,\kappa,a\).

In particular along a sequence with \(\rho/\sqrt j\to c>0\)
and \(e^{2\pi i j/\rho}\to e^{i\theta}\), put
\[
 B=2\pi^2/c^2,\quad \beta=\operatorname{dist}(\theta,2\pi\mathbb Z),
 \quad h(\beta)=1-\cos\nu,\quad \nu-\sin\nu=\beta,\quad 0\le\nu\le\pi .
\]
For \(B>h(\beta)\) the double root is eventually the sole
minimum, and for \(B<h(\beta)\) it is eventually preempted.
For \(c=0\) no phase hypothesis is needed and the double root
is eventually the sole minimum. At equality use the exact test
(1). At a tie with another minimum in (1), for large \(j\)
there is just one further simple conjugate pair, and no extra
tie anywhere else on the negative marking line.

The [logarithmic phase diagram](../../gamma-phase-diagram/ordered/log-shape-phase-diagram.md)
gives the limiting law and the strict preemption side. Its
real side concerns a limiting measure. The subsequent
[all-phase mass formula](phase-mass.md) gives the actual fraction
in the iterated limit and still allows a vanishing proportion of
exceptions. Here we eliminate
exceptional nonreal roots at each sufficiently large cutoff
on the real side, including the actual finite-cutoff boundary.
The main points are a uniform tail comparison and the strict
one-sided slope of a competing pair at the fold.

## The tail of the negative marking axis

Use the positive coordinate \(u=-tY(\rho)/(K\delta)\).
There is a finite \(U(C)\) such that, for the parameters of
the theorem and \(u\ge U(C)\), only a simple conjugate pair
minimizes the denominator radius. Its upper angle increases
strictly with \(u\) and tends to \(\pi/j\).

To prove this, fix \(M\) sufficiently large in terms of \(C\)
and use
\[
 0<r\le r_0=\rho-M\delta,\qquad
 G(w)=\frac{Y(w)}{K-e^w}.
\]
The equation is \(G(w)=-1/(1-t)\). Write
\(Y(w)=w^j V(w)/j!\) with
\(V(w)=\sum_{\ell\ge0}j!w^\ell/(j+\ell)!\).
On \(|w|\le\rho\), \(V=1+O(|w|/j)\).
On each circle under consideration \(|V|\) decreases strictly
on \(0<\phi<\pi\), where \(w=r e^{i\phi}\). Indeed the
derivative of its squared modulus is
\(-2r\sin\phi/(j+1)+O((r/j)^2\sin\phi)\) by the absolutely
convergent double series and
\(|\sin(\ell\phi)|\le\ell\sin\phi\).
The same estimate on the single series gives \(\Im V>0\)
on this arc. Also \(wV'/V=O(r/j)\).

Let \(L(\phi)=|K-e^{r e^{i\phi}}|^2,\ \phi_0=1/(1+r)\).
The derivative of \(L\) has the sign of
\[
       \sin(\phi+r\sin\phi)-e^{r\cos\phi-\rho}\sin\phi ,
\]
positive on \(0<\phi\le\phi_0\) because
\(\phi+r\sin\phi\le1\). For \(0\le\alpha\le\pi/j\) and
\(\phi_0\le\phi\le\pi\) use
\[
 \begin{aligned}
 L(\alpha)-L(0)&\le C_1 K e^r r(1+r)/j^2,\\
 L(\phi)-L(0)&\ge 2(K-e^r)e^r(1-e^{-r(1-\cos\phi_0)})
        \ge c_1 (K-e^r)e^r r/(1+r)^2
 \end{aligned}                                                    \tag{2}
\]
with absolute constants. These follow by separating the radial
term \((K-e^{r\cos\phi})^2\) and
\(2Ke^{r\cos\phi}(1-\cos(r\sin\phi))\).
In the upper bound one can replace \(1+r\) by
\(1-e^{r-\rho}+r\). Indeed, with
\(d=e^r-e^{r\cos\alpha}\le e^r r\alpha^2/2\), the radial
increment is \(2(K-e^r)d+d^2\).
Thus the ratio of the upper bound to the lower is at most
\[
 C_2\frac{(1+r)^2}{j^2}
          \left(1+\frac{r}{1-e^{r-\rho}}\right)
 \le C_2\frac{(1+C\sqrt j)^2}{j^2}
          \left(1+C\sqrt j+\frac jM\right) .
\]
Choose \(M\) and then \(j\) so this is less than one and
\(\pi/j<\phi_0\). The refined bound covers arbitrarily small
\(\rho\). We conclude that for \(0\le\alpha\le\pi/j\) and
every \(\phi>\alpha\) up to \(\pi\),
\[
                       |G(re^{i\phi})|<|G(re^{i\alpha})|.
\]

The lifted argument of \(G\) starts at zero. Its angular
derivative on the first sector is bounded below by
\(j-O(r/j)-r/(e^{\rho-r}-1)\ge j-O(r/j)-j/M>0\).
At \(\pi/j\) the argument exceeds \(\pi\), by the signs of
\(\Im V\) and \(\Im(K-e^w)\) and the positive real parts of
both factors. Thus the first negative crossing has angle
\(\alpha(r)\in(0,\pi/j)\) and strictly dominates all other
negative crossings apart from reflection. Along it
\(\partial_\phi\log|G|<0\) and the angular argument derivative
is positive. The Cauchy–Riemann equations in \(\log w\) give
\(\alpha'(r)<0\) and strict increase of \(|G|\) as \(r\)
increases, starting at zero. This crossing consequently gives
the unique smallest pair for all targets up to its final modulus.
Also \(\alpha(r)\to\pi/j\) as \(r\downarrow0\).

At the final point \(w_0=r_0 e^{i\alpha(r_0)}\),
\(|w_0-\rho|=O_M(\delta)\) and
\(|Y(w_0)|/Y(\rho)=(1-M/j)^j(1+o(1))\).
Hence \(Y(\rho)/(|G(w_0)|K\delta)=O_M(1)\), as
\(|K-e^{w_0}|=O_M(K\delta)\). This proves the assertion about
all sufficiently large \(u\).

## Compact marks and the only possible tie

We argue along arbitrary sequences of the indicated shapes,
extracting \(\rho/\sqrt j\to c\in[0,C]\) and a limiting phase.
The denominator equation is
\[
 e^{w-\rho}-1=(Y(\rho)/K+u\delta)Y(w)/Y(\rho).                    \tag{3}
\]
Here \(Y(\rho)/(K\delta)=o(1)\) uniformly, by the bound on \(V\)
and the factorial in \(Y\). For \(c>0\), at bounded \(u\ge0\)
the [compact root analysis](../../gamma-phase-diagram/ordered/log-shape-phase-diagram.md#the-limiting-potential)
locates every possible minimum in a chart
\(w=\rho+2\pi i k+\delta z\) with \(k,z\) bounded. In these
coordinates (3), after division by \(\delta\), and the scaled
log radius have limits
\[
 z=u e^{z+k^2B+ik\theta},\qquad
       j\log|w/\rho|=\Re z+k^2B+o(1).                             \tag{4}
\]
Convergence of the equations is holomorphic on compact sets of
\(z,u\), so includes all fixed derivatives. For the radii use the
real part of the logarithm, subtracting a constant imaginary
part if necessary. For \(c=0\) only the chart \(k=0\) occurs.
Indeed that chart gives a root of radius \(\le\rho+O(\delta)\)
by compactness and Rouché. A competing root there satisfies
\(|Y(w)|/Y(\rho)=O(1)\), so \(w=\rho+2\pi i k+O(\delta)\)
by (3). Thus \(k^2=O(\rho\delta+\delta^2)=o(1)\). In chart
zero the expansion follows directly from \((1+z/j)^j\), even
when \(\rho\to0\).

The principal solution in chart zero is real for \(u<e^{-1}\)
and has a conjugate minimum pair for \(u>e^{-1}\), with a
quadratic fold at \(u=e^{-1}\). In the limiting equation the
minimum refers to \(\Re z\), equivalently to \(|z|\) when
\(u>0\). The actual positive fold tends in these coordinates
to \(z=1,\ u=e^{-1}\) by analytic inversion of (3) for \(u\)
and convergence with two derivatives. It is the unique positive
fold by the degree-separation argument of the zero-locus theorem.

When \(c=0\) or \(B>h(\beta)\), all other charts lose strictly
for all finite \(u\ge0\). When \(B<h(\beta)\), some chart
beats the principal one at its fold. These assertions follow
from the [sharp radial comparison](../../gamma-phase-diagram/ordered/log-shape-phase-diagram.md#sharp-radial-comparison-for-the-lambert-branches).
In the equality case \(B=h(\beta)>0\), the only possible tie
with a different chart on the entire nonnegative \(u\)-axis
is at \(u=e^{-1}\), with \(k=\pm1\). Indeed for \(|k|\ge2\)
the maximal advantage is at most \(|k|h(\beta)<k^2 B\).
For \(|k|=1\) the advantage has its strict maximum at solution
modulus 1. At \(u=0\) the offsets \(k^2 B\) separate the charts.
At the tie the \(k=1\) solution is \(z_*=e^{\pm i\nu}\)
with sign chosen for \(e^{i\theta}\), simple since \(\nu>0\).
For \(\beta=\pi\) it is \(-1\). The root in the opposite chart
is its reflection in the original \(w\) variable.

Away from the limiting fold in the nonpreempted cases the
simple minimum or simple conjugate pair therefore persists on
compact real intervals, by (4), isolation of the minimizing
solutions and reflection. At the fold only its own two local
sheets and, in the equality case, the two simple competitors
need be retained. Every assertion about exclusion here follows
also by taking a hypothetical sequence of extra minima and
applying the bounded-chart extraction above.

## Why the fold alone decides

Write \(u_c=-t_c Y(\rho)/(K\delta)\) for the current fold.
Near it take \(q=\log(u/u_c)\). The two principal inverse
sheets in chart zero have a convergent square-root expansion
with real coefficients on the pre-fold side. This holds on a
fixed small neighborhood with convergence of the coefficients
and their analytic remainders, by factoring the nondegenerate
quadratic critical point of the map \(z\mapsto\log(u/u_c)\)
and inverting the resulting simple local coordinate. The same
is true of the analytic logarithm \(j\log(w/\rho)\), since it
tends to \(z\) in this chart. In the limit
\[
 q=\log z-z+1,\qquad
 z=1-\sqrt{-2q}+\tfrac23(-q)+O(|q|^{3/2}) .
\]
Consequently on \(q<0\) the smaller principal log radius
has derivative tending to positive infinity at zero, uniformly
in the sequence, while on \(q>0\) the common principal log
radius extends real analytically to \(q=0\) with derivative
tending to \(-2/3\) there. Here and below log radii are scaled
as in (4).

In the equality case the competing simple pair has an analytic
log radius with limiting derivative at zero
\[
             \Re\frac{z_*}{1-z_*}=-\frac12 .
\]
Hence the competing radius minus the smaller principal radius
in these logarithmic coordinates has a **strict minimum at the
actual fold**. It decreases on its left and increases on its
right, with the right derivative tending to \(1/6\). This holds
on a fixed small interval for all sufficiently large members of
the sequence. In particular, if \(r_c=x_c\), the principal
solutions win everywhere there except possibly for an extra
pair at the fold itself.

Combine this local statement with the compact and tail
comparisons. If \(r_c=x_c\), there is a continuous minimum
upper branch on the oscillating ray from the fold to the exterior,
running from angle zero to \(\pi/j\). The
[angular test](gamma-zero-locus.md#a-real-axis-test-without-branch-tracking)
gives \(F_j=0\). There is no extra minimum except possibly
the pair at the fold. With no extra pair use the separated-window
proof of that theorem. With an extra pair use the
[endpoint-contact theorem](gamma-endpoint-contact.md).
Such a tie requires \(c>0\) along the extracted sequence, so
\(\kappa>1\) for large \(j\). In particular the Gamma diagonal
passes the strict window test even there.
If \(r_c<x_c\), the support theorem at zero fraction excludes
\(F_j=0\), and the [actual fraction theorem](gamma-physical.md)
gives the nonreal alternative. All contradictions were obtained
along arbitrary subsequences of possible exceptions, proving
the uniform assertion (1). \(\square\)
