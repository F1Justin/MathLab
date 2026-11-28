# A finite counterexample with 800,000 elements and threshold 17

Let \(P_{n,j}(t)\) count set partitions of \([n]\) by the number of blocks of size at least \(j\). The explicit polynomial \(P_{800000,17}\), of degree \(47058\), has a conjugate pair of nonreal roots. This disproves the [real-rootedness conjecture posted by Per Alexandersson](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) at a specified finite pair. The proof verifies a sign of the logarithmic derivative by real and complex interval arithmetic. It does not require constructing the 47,059 integer coefficients. The [critical-scale family](critical_alias_counterexample.md) gives a separate asymptotic failure mechanism.

## The forbidden sign

Set \(T(w)=P_{n,j}(1+w)\). If all roots were real, they would be negative in the original variable because its coefficients are nonnegative with nonzero constant. Thus the roots of \(T\) would have the form \(-a_i\) with \(a_i>0\). For every \(w\) in the upper half-plane one would have
\[
             \Im\frac{wT'(w)}{T(w)}
                =\sum_i\frac{a_i\Im w}{|w+a_i|^2}>0 .              \tag{1}
\]
We give a point in this half-plane where the left side is negative and \(T(w)\ne0\).

Take \(n=800000,\ j=17\), let \(B(z)=\sum_{h\ge17}z^h/h!\), and put \(D=z\,d/dz\). The following terminating decimals specify exact real constants:
\[
 \rho=11.140718,\quad \theta_0=0.53069533,\quad
 z_0=\rho e^{i\theta_0},\quad
 w=\frac{n-z_0e^{z_0}}{DB(z_0)},\quad
 \delta=0.006,\quad M=100000 .
\]
In particular \(\Im w>0\) and \(-\Im(wB(z_0))/M>0.00684\), as enclosed by the checker.

The exponential formula gives \(T(w)/n!=[z^n]\exp(e^z-1+wB(z))\). For real \(s\in[-\pi,\pi]\), put \(z=z_0e^{is}\) and
\[
 S(s)=e^z-e^{z_0}+w(B(z)-B(z_0))-ins,\qquad
 V(s)=w(B(z)-B(z_0))/M.
\]
The defining choice of \(w\) gives \(S(0)=S'(0)=0\). Integrating on this circle and differentiating in \(w\), with the circle held fixed, gives
\[
 \frac{wT'(w)}{M T(w)}=\frac{wB(z_0)}M+
     \frac{\int_{-\pi}^\pi e^{S(s)}V(s)\,ds}
          {\int_{-\pi}^\pi e^{S(s)}\,ds}.                           \tag{2}
\]
The same nonzero constant multiplies the original and weighted contour integrals.

## Validated finite integral bounds

The [Arb checker](check_800000_alias.py) verifies \(\Re S(s)<-28\) on \(\delta\le|s|\le\pi\) by repeated bisection until each entire subinterval passes. Only real parts of \(e^z+wB(z)\) enter this test. On \(|s|\le\delta\), use
\[
 K(s)=-S''(s)=(z+z^2)e^z+wD^2B(z),\qquad |V'(s)|=|wDB(z)|/M.
\]
Enclose the ranges on 192 equal subintervals and take their union. Write \(0<a\le\Re K\le b\), \(|\Im K|\le c\) and \(|V'|\le g\) for the resulting endpoint bounds. The checker uses \(B_j'=B_{j-1}\) and \(D^2B_j=zB_{j-1}+z^2B_{j-2}\), evaluating each exponential tail by subtracting its finite Taylor polynomial from \(e^z\).

Twice integrating \(S''\) yields \(-bs^2/2\le\Re S(s)\le-as^2/2\), \(|\Im S(s)|\le cs^2/2\). Because \(\cos u\ge1-|u|\) for real \(u\), a lower bound for the real part of the denominator in (2) is
\[
 D_0=\sqrt{2\pi/b}-\frac{2e^{-b\delta^2/2}}{b\delta}
       -\frac{c\sqrt{2\pi}}{2a^{3/2}}-2\pi e^{-28}.
\]
The second term bounds the omitted Gaussian tails. The third bounds the integral of \(cs^2 e^{-as^2/2}/2\) on the full line. The last term pays for the outer arcs. Since \(V(0)=0\), the central numerator modulus is at most \(g\int_{\mathbb R}|s|e^{-as^2/2}\,ds=2g/a\). The outer numerator modulus is at most \(2|w|B(\rho)\,2\pi e^{-28}/M\). Denote the sum of these two upper bounds by \(N_0\).

The certificate verifies \(D_0>0.00059\) and \(N_0/D_0<0.00181\). Thus the denominator is nonzero and (2) gives \(\Im[wT'(w)/(MT(w))]<-0.00503\), strictly opposite to (1). All interval subdivisions, arithmetic, integrand derivatives, and final comparisons are reproducible with Python and python-flint 0.9.0:

```sh
python3 research/priority-frontier/partitions/check_800000_alias.py
```

The parameters were located by numerical optimization of a nonreal stationary point and the next largest angular maximum. The certificate uses only the displayed decimal rationals, the integer row parameters, and Arb enclosures. It makes no claim of minimality.
