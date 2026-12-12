# The finite edge of the Gamma rows to arbitrary order

Use the notation of the [common interval theorem](gamma-fold.md). Put
\[
 X(z)=\sum_{m=1}^{j-1}\lambda^{m-1}z^m/m!,\qquad
 Y(z)=z^j\sum_{m\ge0}\frac{j!(\lambda z)^m}{(j+m)!},\qquad
 D_b=1-X+bY .
\]
For \(n>0\) and a fixed nonnegative integer \(d\) consider
\[
 P_{n,d}(b)=(-\partial_b)^d[z^n]\frac{D_b^{-a}-1}{a}.
\]
At \(a=0\) use \(-\log D_b\). At \(a=\lambda>0,\ d=0\), this is the
[Gamma row](unit-theorem.md) in the positive coordinate
\(b=-a^{j-1}t/j!\), up to a positive constant. Write \(b_{n,k}\) for
the \(k\)-th smallest positive real zero, with \(d\) fixed throughout.

Let \(r\) be the maximizer defining \(b_*=(X(r)-1)/Y(r)\), and set
\[
 \alpha=a+d,\quad N=n/j,\quad h=e/j,\quad
 \gamma=\frac{r^2D_{b_*}''(r)}{2j^2},\quad c=\frac{\gamma}{Y(r)},
 \qquad
 L=\frac{d\,rY'(r)}{jY(r)}-\frac{\alpha(j+1+\lambda r)}{3j}.
\]
Let \(\xi_k\) be the \(k\)-th positive zero of
\[
 \Phi_\alpha(T)={}_0F_1\!\left(;\alpha+\tfrac12;-T^2/4\right).
\]
Thus \(\xi_k\) is the \(k\)-th positive zero of \(J_{\alpha-1/2}\).
Two special cases are \(\Phi_0(T)=\cos T\) and
\(\Phi_1(T)=\sin T/T\).

**Theorem.** Fix \(j\ge2\) and \(0<A_{\max}<\infty\). All estimates
are uniform in **independent** \(0\le\lambda\le1,\ 0\le a\le A_{\max}\),
in the integer shifts \(1\le e\le j\) and in the indicated ranks.
Both rows in a comparison use the same \(j,a,\lambda,d\). There is \(\epsilon>0\)
such that for large \(N\) the first \(\lfloor\epsilon N\rfloor+1\)
positive roots exist and are simple. For \(1\le k\le\epsilon N\),
\[
\begin{aligned}
 b_{n,k}-b_* &=
 \frac{c\xi_k^2}{N^2}
 \left[1+\frac{2L}{N}+O\!\left((k/N)^2\right)\right],\\
 b_{n,k+1}-b_{n,k} &=
 \frac{c(\xi_{k+1}^2-\xi_k^2)}{N^2}
 \left[1+\frac{2L}{N}+O\!\left((k/N)^2\right)\right],\\
 b_{n,k}-b_{n+e,k} &=
 \frac{2hc\xi_k^2}{N^3}
 \left[1+\frac{3L-3h/2}{N}+O\!\left((k/N)^2\right)\right].
                                                               \tag{1}
\end{aligned}
\]
In particular these are relative asymptotics for every \(k=o(N)\).
The leading constants at fixed rank in the original row index are
\(r^2D_{b_*}''(r)\xi_k^2/(2Y(r))\) for \(n^2(b_{n,k}-b_*)\) and
\(e r^2 D_{b_*}''(r)\xi_k^2/Y(r)\) for \(n^3(b_{n,k}-b_{n+e,k})\).
For \(d=0\) the first correction in the location is equivalent to
replacing \(n\) by \(n+a(j+1+\lambda r)/3\) in the leading term.

More generally, for every integer \(m\ge0\) there are coefficients
\(B_{\ell,k}\) independent of \(n,e\), with
\[
 B_{0,k}=c\xi_k^2,\quad B_{1,k}=2L c\xi_k^2,\qquad
 |B_{\ell,k}|\le C_\ell c\,\xi_k^{2+\ell}.
\]
For \(1\le k\le\epsilon_m N\) and large \(N\),
\[
\begin{aligned}
 b_{n,k}&=b_*+\sum_{\ell=0}^m B_{\ell,k}N^{-2-\ell}
                 +O_m\!\left(c\xi_k^2 N^{-2}(k/N)^{m+1}\right),\\
 b_{n,k}-b_{n+e,k}
 &=\sum_{\ell=0}^m B_{\ell,k}
          \big[N^{-2-\ell}-(N+h)^{-2-\ell}\big]
                 +O_m\!\left(hc\xi_k^2 N^{-3}(k/N)^{m+1}\right).    \tag{2}
\end{aligned}
\]
The companion [uniform cutoff argument](unit-edge-uniform.md)
allows all \(j\ge2\) simultaneously, with constants depending only
on \(A_{\max},d\) and the order. In particular the factor \(h\) in the
second error is retained even when \(e=1\) and \(j\) grows arbitrarily
fast compared with \(N\).

## Earlier results

At \(a=\lambda=1\), [ProgramComputer, fixed version, lines 119–164](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/sharp-edge.tex#L119-L164)
gives the fixed-\(j\) lower-edge constant with \(q=j!b\), the
initial positive fraction of simple roots and their consecutive
interlacing. Its [derivative theorem](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/sharp-edge.tex#L166-L189)
already gives the Bessel constants for every fixed \(d\) there.
[Schubr, edition 1](https://doi.org/10.5281/zenodo.24575152)
uses pole phases for the ordered window.
For \(j=2,\ \lambda=0,\ \alpha>0\) the row is proportional to
\(b^{(n-2d)/2}C_{n-2d}^{(\alpha)}(1/(2\sqrt b))\) by the
[Gegenbauer generating function](https://dlmf.nist.gov/18.12.E4).
Its Bessel limit is classical, by the [Jacobi Mehler–Heine
formula](https://dlmf.nist.gov/18.11.E5) of Szegő (1975, Theorem 8.1.1).
For fixed \(\alpha>0\) the Jacobi angle expansion of
[Frenzen and Wong](https://dlmf.nist.gov/18.16.E8)
already uses \(n-2d+\alpha=n+a-d\) in this subfamily.
At \(a=1,\ d=0\) in this subfamily the exact answer
\(b_{n,k}=1/(4\cos^2(k\pi/(n+1)))\) checks the shift in (1).
For \(j=2,\ d=0\) on compact positive parameter intervals,
the [two-edge theorem](../../../phase-ten/ordered/quadratic-two-edges.md)
gives all three leading terms of (1) at fixed rank.
For fixed \(j\ge2,\ a>0,\ 0\le\lambda\le1\) and \(d=0\), combining the earlier
[separated fold lemma](../../../phase-ten/ordered/large-fixed-shape-small-cutoffs.md#an-exact-count-near-a-separated-quadratic-fold)
with separation in the [positivity theorem](gamma-fold.md)
already yields the fixed-rank leading term in the location. The
[bounded-exponent contour lemma](gamma-poles.md) supplies the
logarithmic normalization, the scaled Hankel identity and a
shift-preserving outer contour estimate. We use these ingredients
below. For fixed parameters, the expansion into Bessel functions
for two coalescing singularities has a classical antecedent in
[Wong and Zhao (2005)](https://doi.org/10.1007/s00365-004-0562-9),
also described in their [survey](https://arxiv.org/pdf/2204.09305#page=9).
The extra conclusions are the common expansion through zero
shape, the simultaneous rank range and the error for the difference
of two close rows. No assertion on the far edge is needed.

## Local coordinates

The [common interval theorem](gamma-fold.md) gives strict positivity
of \(P_{n,0}\) on \([0,b_*]\). For \(d\ge1\),
\[
 P_{n,d}=(1+a)_{d-1}[z^n]Y^d D_b^{-\alpha}
\]
is also strictly positive there for \(n\ge jd\). At the endpoint
the double zero \(r\) is the unique zero of minimum modulus.
In the coordinate \(w=j\log(z/r)\) this leaves, for small positive
\(\eta\), only that double zero in \(\Re w\le 2\eta\) in one
period. For fixed \(j\), \(\eta\) can be chosen uniformly by
compactness in \(\lambda\), continuity of \(r\), and analytic
division at the double zero.

There are even analytic functions \(b(\tau),u(\tau)\) such that
the two zeros are \(w=u(\tau)\pm i\tau\) and
\[
 b(\tau)=b_*+c(\tau^2+O(\tau^4)),\qquad u(\tau)=O(\tau^2).
                                                               \tag{3}
\]
Indeed \(((X-1)/Y-b_*)/c\) evaluated at \(re^{w/j}\) is
\(-w^2+O(w^3)\). Invert the analytic square root of its negative
and evaluate the inverse at \(\pm i y\). The half-difference
divided by \(i\) is odd with derivative 1. Invert it to take \(\tau\)
as parameter, and take the half-sum as \(u\). This is the local
phase construction of the ordered edge. In particular \(b\) is
strictly increasing for small positive \(\tau\).

Write \(\sigma=r e^{u(\tau)/j},\ v=w-u(\tau)\) and
\[
 f(v,\tau)=D_{b(\tau)}(\sigma e^{v/j})/\gamma
          =(v^2+\tau^2)H(v,\tau),\qquad
 C(v,\tau)=\left(\frac{Y(\sigma e^{v/j})}{Y(\sigma)}\right)^d .
\]
Here \(H(0,0)=1\). On a common small bidisk \(H,C\), their
reciprocals and all fixed derivatives on smaller bidisks are bounded.
Define
\[
 A(v,\tau)=C(v,\tau)\left(\frac{H(v,\tau)}{H(0,\tau)}\right)^{-\alpha}
          =\sum_{\ell\ge0} A_\ell(\tau)v^\ell .
\]
Then \(A_0=1\), each \(A_\ell\) is even in \(\tau\), and
\((A-1)/\alpha\) is uniformly bounded on a smaller bidisk,
using continuity at \(\alpha=0\) where \(d=0\). Moreover
\[
 A_1(0)=L .
\]
Indeed \(H_v(0,0)=f_{vvv}(0,0)/(3f_{vv}(0,0))\), and the
differential identity for \(D\) in the common interval theorem gives
\(D'''_{b_*}(r)/D''_{b_*}(r)=\lambda+(j-2)/r\).

## Two rows on a single contour

Put \(T=N\tau,\ M=N+h,\ p=M/N\). Allow \(h=0\) as well.
On a vertical line to the left of the zeros, upward over one
period, normalize the coefficient as
\[
 F_h(T)=\frac{\Gamma(1+2\alpha)H(0,\tau)^\alpha}{2 M^{2\alpha}}
 \frac1{2\pi i}\int e^{-Mv}
       \frac{\partial_v(C f^{-\alpha})}{\alpha}\,dv.             \tag{4}
\]
For \(\alpha=0\) use \(-f_v/f\). This equals the row evaluated at
\(b(\tau)\) times a nonvanishing analytic factor. Indeed integration
by parts gives the positive multiplier \(M\) of the undifferentiated
integral since \(Mj\) is integral. Apply Cauchy's formula at
\(z=\sigma e^{v/j}\), with the branch chosen at the origin.
At zero exponent take the limit after differentiation. This is the
[differentiated contour identity](gamma-poles.md#the-contour-identity)
with the additional analytic numerator for mark derivatives.

Move the contour to \(\Re v=\eta\), detouring around the two
rightward cuts. Choose \(\eta\) small enough that the detours
lie in the bidisk above. For real \(\tau\) the factorization of
the powers matches on the negative real \(v\)-axis, where \(f\),
\(H\) and \(v^2+\tau^2\) are positive. It then matches on the
detours by continuation, including complex \(\tau\) by continuing
from a fixed negative \(v\) to the left of both zeros.
On the outer vertical pieces, excluding
the detours, the integral in (4) is \(O(e^{-\eta N})\), and its
difference from the integral at \(h=0\) is \(O(h e^{-\eta N})\).
For fixed \(j\) these follow by boundedness on a compact line and
\(|e^{-hv}-1|\le C h\). The common endpoint branches cancel at
the top and bottom by periodicity. The proof below uses precisely
these two outer estimates, with any fixed exponential rate.

For \(\ell\ge0\) put
\[
 W_\ell(T)=
  \left.(-\partial_q)^\ell\{q^{2\alpha-1}\Phi_\alpha(qT)\}\right|_{q=1}.
\]
For fixed \(m\ge0\) we claim
\[
\begin{split}
 F_h(T)&=\sum_{\ell=0}^m
       M^{-\ell} A_\ell(T/N) W_\ell(pT)+E_h(T),\\
 |E_h(T)|&\le C_m V^{-\alpha}(V/N)^{m+1},\\
 |E_h(T)-E_0(T)|&\le C_m (hV/N)V^{-\alpha}(V/N)^{m+1},           \tag{5}
\end{split}
\]
where \(V=1+|T|\), \(0\le\Re T\le\delta N,\ |\Im T|\le1/4\),
for sufficiently small fixed \(\delta>0\).

To see this put \(s=Nv,\ Q=s^2+T^2\). On the detours the integrand
including differential, apart from the common factor
\(\Gamma(1+2\alpha)p^{-2\alpha}/(4\pi i)\), becomes
\[
 e^{-ps}\left[-2s Q^{-1-\alpha} A(s/N,\tau)
             + Q^{-\alpha}\frac{A_v(s/N,\tau)}{\alpha N}\right]ds .
                                                               \tag{6}
\]
For \(\Re T\le4\) take one rectangular detour enclosing both
rays, with left edge \(\Re s=-7\) and sides \(\Im s=\pm7\).
Otherwise take separate detours centered at \(\pm iT\), each with
relative left edge \(-1\) and sides at relative heights \(\pm1\).
The sides stop at \(\Re s=N\eta\). On either type of detour
\[
 |Q| \ge c_0 V,\qquad |s|/|Q|\le C_0,\qquad
 |s|\le C_0(V+\max(\Re s,0))
\]
for absolute positive constants. These follow from the distances
to the two points \(\pm iT\).
Replace \(A\) by its degree \(m\) Taylor polynomial in \(v\) and
\(A_v\) by the derivative thereof. The errors before the factors
in (6) are bounded by \(C_m\alpha |v|^{m+1}\) and
\(C_m\alpha |v|^m\), respectively. Integrating against the
exponential gives the first error bound in (5). In the difference
only \(p^{-2\alpha}e^{-ps}\) changes. Its change is at most
\(C(h/N)(1+|s|)e^{-\Re s}\), giving the second error bound.
Extending the polynomial terms to infinite rays incurs exponentially
small errors with the same difference bound, as do the outer pieces.

For the constant term the [scaled Hankel identity](gamma-poles.md#the-scaled-hankel-integral)
gives
\[
 \frac1{2\pi i}\int e^{-ps}(-2s)Q^{-1-\alpha}\,ds
   =\frac{2p^{2\alpha}}{\Gamma(1+2\alpha)}\Phi_\alpha(pT).
\]
The imaginary argument of the moment generating function in that
identity gives our characteristic function. The identity continues
to the stated complex neighborhoods by analyticity. The sum of
the two separate integrals equals the common one by deformation.
The \(\ell\)-th term in (6) uses
\(\partial_s(s^\ell Q^{-\alpha})/\alpha\). Integration by parts
therefore applies \(p(-\partial_p)^\ell\) to the last display
divided by \(p\). After normalization this gives exactly
\(p^{-\ell} W_\ell(pT)\). The identity at zero exponent follows by
continuity using the bounds for \((A-1)/\alpha\). This proves (5).

## Uniform rank labels

The positive zeros of \(\Phi_\alpha\) are simple, satisfy
\(\xi_k\asymp k\) and have consecutive gaps bounded above and
away from zero, uniformly for \(0\le\alpha\le A_{\max}+d\). We give the
estimates used to count the rows. The beta integral or its series
gives \(\Phi_\alpha''+(2\alpha/T)\Phi_\alpha'+\Phi_\alpha=0\).
On \(T\ge1\) let \(y=T^\alpha\Phi_\alpha(T)\). Then
\[
 y''+\left(1+\frac{\alpha(1-\alpha)}{T^2}\right)y=0 .
\]
The logarithmic derivative of \(y^2+(y')^2\) in modulus is bounded
by \(|\alpha(1-\alpha)|/T^2\). The energy at 1 is bounded above
and away from zero by compactness and ODE uniqueness. The phase
of \(y'+iy\) has derivative \(1+O(T^{-2})\), giving the large
zero and gap bounds. On the remaining compact interval use
simplicity and \(\Phi_\alpha(0)=1\). The same equation along
short vertical segments bounds \(y,y'\) and every fixed derivative
in the strip where \(\Re T\ge1\). On \(|T|\le2\)
use the entire series for \(\Phi_\alpha\) and its derivatives
directly, with bounds uniform in \(\alpha\).
Consequently \(|W_\ell(T)|\le C_\ell V^{\ell-\alpha}\).
The function \(|\Phi_\alpha|\) is bounded below by \(c_1 V^{-\alpha}\)
on circles of a sufficiently small common radius \(s_0<1/8\)
about the positive zeros, by Taylor's formula and the energy
bound. In fact the linear Taylor term dominates the remaining
terms on those circles and the same holds at every smaller radius.
This lower bound also holds on the real half-axis outside
the disks, by the phase estimate and compactness.

Use (5) first with \(m=0,\ h=0\). For small \(\delta\), Rouché's
theorem gives one simple zero per complete disk up to
\(\Re T=\delta N\), real by conjugation. Outside the disks on
the positive axis there is no earlier zero. Positivity up to \(b_*\)
and (3) identify the ranks. On a circle centered at \(\xi_k\)
we may use the same lower bounds for \(\Phi_\alpha(pT)\) by
decreasing \(\delta\), since \(|pT-T|\le V/N\). The row \(n+e\)
also has exactly its \(k\)-th zero in this disk, by the same count
in its own coordinate \(pT\) and the \(O(V/N)\) bound on the
distance to the corresponding center from (5).

## A coefficient rule and the paired remainder

For a small complex \(x\), take the unique zero \(T_{m,k}(x)\)
near \(\xi_k\) of
\[
 \mathcal R_m(T,x)=\sum_{\ell=0}^m x^\ell A_\ell(Tx) W_\ell(T).
\]
It is analytic for \(|x|\le c_m/\xi_k\) by the circle bounds,
Rouché's theorem and simplicity, with \(c_m>0\) small. Set
\[
 \mathcal B_{m,k}(x)=b(xT_{m,k}(x)),\qquad
 B_{\ell,k}=[x^{2+\ell}]\mathcal B_{m,k}(x)\quad(0\le\ell\le m).
                                                               \tag{7}
\]
Increasing \(m\) preserves these coefficients by the implicit
equation. The coefficient bound preceding (2) follows from
\(|\mathcal B_{m,k}(x)-b_*|\le Cc\,\xi_k^2|x|^2\) and Cauchy's
inequality. Since \(W_1(\xi_k)=-\xi_k\Phi_\alpha'(\xi_k)\),
\(T_{1,k}'(0)=L\xi_k\), which gives the first two coefficients.

Write \(R_h=\mathcal R_m(pT,1/M)\) on the common circle about
\(\xi_k\). Both \(R_h\) and \(R_0\) have modulus at least a
constant times \(\xi_k^{-\alpha}\). Their difference is
\(O_m((h\xi_k/N)\xi_k^{-\alpha})\) by the derivative bounds for
\(W_\ell\), as \(pT/M=T/N\). As for the rows, by decreasing
\(\epsilon_m\) the zero \(T_{m,k}(1/M)/p\) is the unique zero
of \(R_h\) inside the common circle. Hence on this circle (5) gives
\[
\begin{aligned}
 |\log(F_h/R_h)|&\le C_m(\xi_k/N)^{m+1},\\
 |\log(F_h/R_h)-\log(F_0/R_0)|
       &\le C_m(h\xi_k/N)(\xi_k/N)^{m+1}.
\end{aligned}
\]
Take the branches near 1. By the argument principle and integration
by parts,
\[
 b_{n+e,k}-\mathcal B_{m,k}(1/M)
    =-\frac1{2\pi i}\oint \frac{b'(T/N)}{N}\log(F_h/R_h)\,dT .
                                                               \tag{8}
\]
The derivative factor is \(O(c\xi_k/N^2)\). In particular subtraction
at the two rows gives the paired error asserted in (2) before the
Taylor expansion of \(\mathcal B_{m,k}\). For the Taylor tail use
the circle \(|x|=c_m/\xi_k\) in (7) and restrict \(\xi_k/N\le c_m/2\).
The tail after degree \(m+2\) is
\(O_m(c\xi_k^2 N^{-2}(\xi_k/N)^{m+1})\) on
\([1/(N+h),1/N]\), with derivative bounded by \(N\) times this
order there. The interval has length at most \(h/N^2\), proving
(2). In particular \(m=1\) gives the location and row difference
in (1).

For the within-row gap use (8) with \(m=1,h=0\) before truncating
\(b\). Cauchy's bound on \(T_{1,k}-\xi_k\), bounded by \(s_0\)
on \(|x|\le c_1'/\xi_k\), gives
\[
 b_{n,k}=b\left(\frac{\xi_k}{N}(1+L/N)\right)
               +O\left(\frac{c\xi_k}{N^2}(\xi_k/N)^2\right).
\]
Subtract at consecutive ranks and use \(b'(\tau)=2c\tau+O(c\tau^3)\)
from (3) and the uniform gap bounds. This proves the middle line
of (1). \(\square\)

**Logarithmic endpoint.** When \(a=d=0\), every \(A_\ell\) for
\(\ell\ge1\) vanishes. For \(1\le k\le\epsilon N\) and some \(\nu>0\) one has
\[
 b_{n,k}=b(\xi_k/N)+O(c\,\xi_k N^{-2}e^{-\nu N}),
 \qquad \xi_k=(k-\tfrac12)\pi .
\]
Subtracting the corresponding expressions for rows \(n,n+e\)
leaves an error \(O(hc\,\xi_k N^{-2}e^{-\nu N})\).
Indeed (4) now uses the meromorphic function \(-f_v/f\).
The two residues give \(\cos(pT)\) exactly in the normalization
of (4), including the limiting double root. Only the outer
vertical line remains. The two outer bounds give the asserted
errors by (8) with \(m=0\), since the denominators
\(\cos(pT)\) stay away from zero on the common circles.
