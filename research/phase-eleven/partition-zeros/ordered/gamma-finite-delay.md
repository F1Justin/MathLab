# All shifts in bounded length at bounded negative mark

For \(0<a\le1,\ 0\le\lambda\le a\) put
\[
 X(z)=\sum_{h=1}^{j-1}\rho(\lambda\rho)^{h-1}z^h/h!,\quad
 X(1)=1,\quad \rho>0,\quad
 U(z)=\sum_{m\ge0}j!(\lambda\rho z)^m/(j+m)! .
\]
Write \(H=(1-X)/(1-z),\ A=H(1),\ b_n(a)=(a)_n/n!\) and
\[
 F_n=\frac{A^a}{b_n(a)}[z^n](1-X(z)+b z^j U(z))^{-a}.
\]

**Theorem.** Given finite \(D,B\ge1\), for all sufficiently large \(j\)
depending only on \(D,B\), no two indices \(n,n+h\), \(0\le n\le Dj,\ 1\le h\le j\),
give simultaneous zeros of \(F\) anywhere in the displayed parameter range
and \(0\le b\le B/j\).

The [continuum theorem](../../../phase-nine/ordered/proportional-cutoffs.md)
already gives strict interlacing at distinct continuum lengths. We need
a derivative estimate when the lengths merge, including the corner at
shape zero and length two, and a separate strict comparison in the first band.

## Uniform coefficient estimates

For \(0\le p\le P\) with fixed \(P\), and a family \(G\) bounded and analytic
in a fixed disk of radius greater than one,
\[
 [z^m]G(z)(1-z)^{-p}=G(1)b_m(p)+O\big(p(m+1)^{p-2}+R^{-m}\big),                \tag{1}
\]
for some fixed \(R>1\) smaller than that radius. Indeed the coefficients
of \(G\) decay geometrically. For indices \(l\le m/2\) in their convolution
use \(|b_{m-l}(p)-b_m(p)|\le C_P l p(m+1)^{p-2}\) for \(m\ge4\),
by \(b_r(p)=O_P(p(r+1)^{p-1})\) for \(r\ge1\) and the exact consecutive
ratio. The remaining tail is exponentially small. We use the uniform
Gamma quotient
\(b_m(p)=m^{p-1}(1+O_P(1/m))/\Gamma(p)\) for \(m\ge1\), with reciprocal
Gamma zero at \(p=0\), from Stirling's formula.
If \(G=1+O(a)\) uniformly, the error in (1) gains an extra factor \(a\).
For \(G=H^{-a}\) the sharper row normalization
\[
 A^a[z^m](1-X)^{-a}/b_m(a)=1+O(1/m),\qquad
 \Delta_m\big(A^a[z^m](1-X)^{-a}/b_m(a)\big)=O(1/m^2)                         \tag{2}
\]
holds, with forward difference \(\Delta_m\). In fact for \(l\le m/2\)
the factor \(b_{m-l}(a)/b_m(a)=1+O(l/m)\) changes by \(O(l/m^2)\)
under a unit increment, by the ratio formula. For \(l>m/2\) the
exponential tail still absorbs the factor \(O(m/a)\), since all nonconstant
coefficients of \(H^{-a}\) carry \(a\).

All uses of these estimates below have uniform analytic bounds. For example
\(\rho\le1,\ \lambda\rho\le3/4\) for \(j\ge3\) by the first two terms.
As in the [scaled denominator estimates](poles.md), \(1\le A\le8/5\)
and \(|H-1|\le0.62\) on \(|z|\le1.01\), and \(U\) is bounded there.
In particular the logarithm of \(H\) is uniformly bounded and powers are
normalized at zero.

## The first band

Throughout \(j\le n<2j\), \(F_n\) is proportional to
\[
 M_n-a b L_{n-j},\quad M_n=[z^n](1-X)^{-a},\quad
 L_m=[z^m]U(1-X)^{-a-1}.
\]
We prove that \(L_{n-j}/M_n\) increases strictly on this band once \(j\)
is large. This deals even with \(a\to0\) arbitrarily fast.

Let \(p_h=[z^h]X\). Then \(\sum_{h\ge i}p_h\le p_i/\rho\) for
\(1\le i\le j-1\), by comparing successive ratios with the ratios
starting at \(p_1=\rho\). Thus \(D_i=[z^i](1-X)^{-1}\ge\rho\)
for all \(i\), by induction in \(D_i=p_i+\sum_{h<i}p_hD_{i-h}\)
for \(i\ge1\). The coefficients at each positive index of
\(zX'/(1-X)\) are at least \(\rho\). At 1 this is equality. At larger
indices use the first two terms of \(zX'\) and
\(\rho(1+\lambda\rho)\ge1\), since
\(\rho^{-1}=\sum_{h<j,\ h\ge1}(\lambda\rho)^{h-1}/h!\le1+\lambda\rho\).
More precisely \(\rho^{-1}\le1+2\lambda\rho/3\) by bounding the tail
starting at \(h=2\) geometrically with ratio at most \(1/4\).
Consequently \((1+a)\rho-1\ge a/5\).

The logarithmic derivative multiplied by \(z\) of
\(G=(1-z)(1-X)^{-a-1}\) therefore has every positive-index coefficient
at least \(a/5\). Comparing coefficients in \(zG'=G(zG'/G)\) first
gives nonnegativity of \(G\)'s coefficients and then
\[
 [z^m]G\ge \frac{a}{5m}[z^{m-1}](1-X)^{-a-1},\qquad m\ge1.
\]
Convolution with \(U\) gives \(L_m/L_{m-1}\ge1+a/(5m)\).
By (2), \(M_{n+1}/M_n=1-(1-a)/(n+1)+O(1/n^2)\).
The strict comparison follows uniformly for \(m=n+1-j\le n\),
and nonadjacent ratios follow by multiplication.

## Limits and first differences

Suppose a sequence of common zeros exists with \(j\to\infty\), necessarily
\(n\ge j\). Pass to limits
\[
 a\to a_0\in[0,1],\quad x=n/j\to x_0\in[1,D],\quad
 (n+h)/j\to y_0\in[x_0,x_0+1],\quad \beta=jbU(1)/A\to u\in[0,2B].
\]
For bounded \(k\ge1\) put
\[
 T_{n,k}=\frac{A^a b_k(a)b^k}{b_n(a)}
 [z^{n-jk}]G_k(z)(1-z)^{-a-k},\quad G_k=U^k H^{-a-k},
\]
with negative coefficients taken as zero. Thus \(F_n\) is the first
term in (2) plus \(\sum_{k\ge1}(-1)^k T_{n,k}\), with boundedly many
terms. For \(x_0>1\), (1) gives
\[
 F_n\to Y_{a_0}(x_0,-u)
 =1+\sum_{1\le k<x_0}\frac{(-u)^k}{k!}x_0^{1-a_0}(x_0-k)^{a_0+k-1}.             \tag{3}
\]
Indeed \(b_k(a)/b_n(a)=\Gamma(a+k)n^{1-a}(1+O(1/n))/k!\).
At \(x_0=k\ge2\) the possible entering term vanishes by the bound
\(O(((n-jk+1)/j)^{a+k-1})\) for nonnegative offset. If \(x_0=1\)
and \(a_0>0\), the same bound gives \(F_n\to1\). If \(x_0=1,\ a_0=0\),
the only possible nonconstant term has \(\limsup T_{n,1}\le u\).
For offset \(m=n-j\to\infty\), (1) gives a factor
\((m/j)^a\le1\) times \(\beta x^{1-a}(1+o(1))\).
For bounded offset use \(G_1\to1,\ A\to1\) from \(\lambda\le a\to0\),
and \(j^{-a}\le1\).

If \(x_0=1\) a zero thus requires \(a_0=0,\ u\ge1\), and \(1<y_0\le2\)
is excluded by \(Y_0(y_0,-u)=1-u y_0\). For \(y_0=1\) both rows
are in the first band. For \(1<x_0<y_0\), (3) gives a contradiction
by strict continuum interlacing. It remains to exclude \(1<x_0=y_0\)
with \(u>0\) and \(Y_{a_0}(x_0,-u)=0\).

In any sequence of intermediate steps \(n\le l<n+h\), put \(m=l+1-jk\).
The exact formula is
\[
 j(T_{l+1,k}-T_{l,k})
 =\frac{j(1-a)}{l+a}T_{l,k}
 +\frac{j A^a b_k(a)b^k}{b_{l+1}(a)}
     [z^m] G_k(z)(1-z)^{-(a+k-1)} .                                           \tag{4}
\]
For \(x_0>k\) this converges to the derivative in length of the
unsigned limiting \(k\)-th term in (3), by (1) including \(p=0\).
For \(x_0=k\ge2\) the second summand is zero for negative offset,
otherwise \(O(((m+1)/j)^{a+k-2})\). Thus it tends to zero except
possibly when \(k=2,\ a_0=0\). Away from that corner all scaled
differences of \(F_l\) converge to
\[
 -u\,w_{a_0}(x_0)Y_{a_0}(x_0-1,-u),\qquad
 w_a(x)=\frac{(x+a-1)(x-1)^{a-1}}{x^a},
\]
using the continuum differential identity. This is nonzero by the
strict one-unit window, or by the constant initial rod value.
Hence the differences have the same strict sign, precluding a common zero.

At the corner \(x_0=2,\ a_0=0\) a zero requires \(u=1/2\).
The linear term contributes \(-u\) to the scaled difference.
The unsigned quadratic contribution has limsup at most \(u^2\):
for \(m\to\infty,\ m=o(j)\) the second summand in (4) is
\[
  \beta^2\,\frac{1+a}{2}\left(\frac{l+1}{j}\right)^{1-a}
    (m/j)^a(1+o(1)),
\]
and for bounded nonnegative \(m\) use \(G_2\to1,\ A\to1,\ j^{-a}\le1\).
The first summand vanishes. Consequently the limsup of every intermediate
scaled difference is at most \(-1/4\). This also rules out a common zero
and completes the proof. \(\square\)
