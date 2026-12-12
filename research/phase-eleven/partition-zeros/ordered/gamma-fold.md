# The exact positive interval of the Gamma rows

For integers \(j\ge2\), \(0\le\lambda\le1\), set
\[
 X(z)=\sum_{k=1}^{j-1}\lambda^{k-1}z^k/k!,\qquad
 U(w)=\sum_{k\ge0}\frac{j!}{(j+k)!}w^k,\qquad Y(z)=z^j U(\lambda z).
\]
Write \(D_b=1-X+bY\). The row of exponent \(a>0\) at the negative
mark \(-b\) is \([z^n]D_b^{-a}\). The scale and exponent can vary
independently. The original Gamma family is obtained by taking
\(a=\lambda=\kappa\in(0,1]\), replacing the EGF variable by \(\kappa z\)
and taking \(b=-t\kappa^{j-1}/j!\). In formulas,
\[
 [z^n]D_b(z)^{-\kappa}
 =\frac{\kappa^n}{n!}\,R_{n,j}^{(\kappa)}(t),\qquad
 R_{n,j}^{(\kappa)}(t)=n![s^n]\left(
 1-\frac{\sum_{k=1}^{j-1}s^k/k!+t\sum_{k\ge j}s^k/k!}{\kappa}
 \right)^{-\kappa}.
\]

**Theorem.** Put
\[
 b_*=\max_{x>0}\frac{X(x)-1}{Y(x)} .
\]
For every \(0\le b\le b_*\), each nonconstant coefficient of
\(-\log D_b\) is strictly positive. In particular all coefficients
of \(D_b^{-a}\) are strictly positive for every \(a>0\), including
at the double positive zero of the denominator when \(b=b_*\).
For each \(b>b_*\) and each \(a>0\), infinitely many coefficients
of \(D_b^{-a}\) are positive and infinitely many are negative.
The same two conclusions hold for \(-\log D_b\) in the latter range.

Thus for fixed \(j,\lambda,a\) the intersection of the positivity
sets of **all** rows on \(b\ge0\) is \([0,b_*]\). Every finite
prefix stays positive on a slightly larger interval by continuity.
Every interval \((b_*,b)\) with \(b>b_*\) contains zeros from
infinitely many distinct rows, by the intermediate value theorem.

For \(a=\lambda=1\), [ProgramComputer's lower-edge theorem](https://github.com/ProgramComputer/open-math-research/blob/main/topics/ordered-large-blocks/sharp-edge.tex)
already gives the precise interval, the unique nearest double pole
at the endpoint and infinitely many rows with a zero just beyond it,
in the normalization \(q_j^*=j!b_*\). In the case \(x\ge1\) below
we use the same partial sums. The logarithmic assertion and the
multiplier for \(x<1\) allow the exponent to be arbitrarily small
or large independently of the scale. For \(j\ge4,\ 0<\lambda\le1\)
the [fixed-cutoff argument](fixed-shapes.md) describes the continuation
of the nearest singularities past the double zero.

## The double zero

The maximum is positive and attained in the interior, since the
ratio is negative near zero, eventually positive and tends to zero
at infinity. At a maximizer \(x\), \(D_{b_*}(x)=D_{b_*}'(x)=0\).
Write \(D=D_{b_*}\), \(w=\lambda x\). From
\[
 D'(z)-\lambda D(z)=-(1+\lambda)
+\left(\frac{\lambda^{j-1}}{(j-1)!}+jb_*\right)z^{j-1}
\]
we obtain
\[
 j b_* x^j=x\left(1+\lambda-\frac{w^{j-1}}{(j-1)!}\right),\qquad
 1=(1+\lambda)x\int_0^1 e^{-w t}(1-t^{j-1})\,dt .                  \tag{1}
\]
The second right side is strictly increasing in \(x\), by changing
variables to \(xt\). Thus \(x\) is unique. The differentiated identity
gives \(D''(x)=(1+\lambda)(j-1)/x>0\).

If \(x\ge1\), the nonconstant coefficients of \(D(xz)/(1-z)\) are
nonpositive. Indeed the partial sums of coefficients of \(D(xz)\)
first decrease through degree \(j-1\), then increase to zero.
This already proves strict positivity of all nonconstant coefficients
of \(-\log D\), by the contribution of \(-\log(1-z)\).

Assume \(x<1\), so \(\lambda>0\) by (1). Write
\(\rho=\log(1+\lambda)/\lambda\), \(\delta=1-x\). Substituting the
first identity of (1) into \(D(x)=0\) gives
\[
 w=\log(1+\lambda)+\log(1+wU(w)/j).
\]
Since \(w<1\) we have
\[
 x\ge\frac{j\rho}{j-1},\quad
 w\le\frac{.694}{1-1/j-1/j^2},\quad
 .693<\rho\le1,\quad 1\le(1+\lambda)\rho<1.39,\quad
 (1+\lambda/2)\rho\ge1.                                           \tag{2}
\]
For the first bound, use \(U(w)\ge1+w/(j+1)\) and
\(\log(1+y)\ge2y/(2+y)\), giving \(\log(1+wU(w)/j)\ge w/j\)
since \(2j\ge j+1+w\). For the second bound, use
\(U(w)\le1+1/j\) by the geometric series. The remaining bounds follow
from monotonicity of \(\rho\) and \((1+\lambda)\rho\), the same
logarithm inequality, and \(.693<\log 2<.694\) from
\(2\sum_{k\ge0}3^{-2k-1}/(2k+1)\). In particular \(j\ge4\).

## A multiplier for the delay

Define
\[
 P(z)=D(xz)/(1-z)=\sum_{i\ge0}d_i z^i,\qquad A=b_* x^j U(w)>0 .
\]
Then \(d_0=1,\ d_1=\delta\), and
\[
 d_i=-A+x\sum_{k=i+1}^{j-1}\frac{w^{k-1}}{k!}\quad(0\le i<j).
\]
From \(i=j-1\) onward the \(d_i\) increase strictly to zero.
In particular
\[
 \sum_{i\ge0}d_i^+\le(1+\lambda)\rho .                              \tag{3}
\]
For \(i<j\) bound each positive part by the corresponding partial
sum of \(1-\sum_{k\ge1}\lambda^{k-1}(\rho z)^k/k!\) through degree
\(i\). These sums are nonnegative and their total over all \(i\)
is \(\rho e^{\lambda\rho}\).

For \(2\le i\le j-1\),
\[
 d_i-\delta d_{i-1}\le-\frac{x(1+\lambda)\rho}{1.39(j-1)}.          \tag{4}
\]
Indeed the differences on the left first decrease and then
increase, since the change to the next one has sign
\(\delta-w/(i+1)\). At \(i=2\) the left side is
\(-x(w/2-\delta)\le-x/(j-1)\) by (2). At \(i=j-1\) it is at most
\(-xA\). By (1)–(2),
\[
 A\ge\frac{x(1+\lambda)}{j}\left(1-\frac1{(j-1)!}\right)
     \ge\frac{(1+\lambda)\rho}{1.39(j-1)} .
\]

Choose \(2\le h\le j-2\), put \(m=j-h-1\), and take \(\epsilon<1\)
so that
\[
 \frac{x}{A}\sum_{k=h+1}^{j-1}\frac{w^{k-1}}{k!}\le\epsilon,\qquad
 q:=\frac{\delta}{x(1-\epsilon)}
       \le\min\left\{\frac12,\frac{m}{1.39(j-1)}\right\}.           \tag{5}
\]
Explicit choices are given below. With \(\beta=xq/m\), let
\[
 H(z)=1-\delta z+\beta\sum_{r=2}^{j-h}z^r .
\]
Every nonconstant coefficient of \(PH\) is nonpositive. The linear
one vanishes. For \(2\le i<j\) use (3), (4) and (5). For \(i\ge j\)
and \(2\le r\le j-h\), we have
\[
 d_{i-r}\le-(1-\epsilon)|d_{i-1}|.
\]
Indeed \(i-r\ge h\). From \(h\) through \(j-1\) the entries are
at most \(-(1-\epsilon)A\), and from \(j-1\) onward they increase
to zero. Thus the coefficient of degree \(i\) is at most
\(d_i+\delta|d_{i-1}|-\beta m(1-\epsilon)|d_{i-1}|=d_i<0\).

It remains to show strict positivity for \(\log(H/(1-z))\) in
every positive degree, since
\[
 -\log D(xz)=\log(H/(1-z))-\log(PH).
\]
Write \(H=(1-\delta z)(1+K)\). The coefficients of
\[
 K=\beta\frac{\sum_{r=2}^{j-h}z^r}{1-\delta z}
\]
are nonnegative and \(K(1)=q\). Each coefficient of \(zK'\) is at
most \((m+1)\beta/x=(1+1/m)q\), since the coefficients of \(K\)
are bounded by \(\beta/x\) through degree \(m+1\) and decrease
geometrically thereafter with ratio \(\delta<.307\). Therefore
for \(n\ge1\),
\[
 n[z^n]\log\frac{H}{1-z}
 \ge 1-\delta^n-\sum_{\ell\ge1}[z^n]z K'K^{2\ell-1}
 \ge 1-\delta^n-\frac{(1+1/m)q^2}{1-q^2}>0,
\]
using \(m\ge1,\ q\le1/2\) and \(1-.307>2/3\).

## Constants in (5)

The first left side in (5) is at most
\[
 \frac{j w^h}{(1+w)(h+1)!(1-w/(h+2))(1-1/(j-1)!)} .               \tag{6}
\]
This uses (1), \(U(w)\ge1\), \(\lambda\ge w\) and the factorial
tail bounded by a geometric series. The expression increases with
\(w\). The table uses (2), so \(x\ge x_0,\ w\le w_0\).

| \(j\) | \(h\) | \(x_0\) | \(w_0\) | \(\epsilon\) |
| --- | --- | --- | --- | --- |
| 4 | 2 | .924 | 1 | .54 |
| 5 | 2 | .866 | .92 | .50 |
| 6 | 2 | .8316 | .87 | .525 |
| 7–10 | 3 | .770 | .83 | .16 |
| 11–15 | 3 | .7425 | .78 | .20 |
| 16–20 | 3 | .729 | .75 | .24 |
| \(\ge21\) | \(\lceil j/6\rceil\) | .693 | .75 | .05 |

For each finite range, use the largest \(j\) in the numerator
of (6), and the smallest one in the factorial in the denominator.
For the final range use \(j\le6h\) and \(1-1/(j-1)!\ge.999\).
The resulting bound decreases from its value at \(h=4\).
The left side defining \(q\) is bounded by
\((1-x_0)/(x_0(1-\epsilon))\). For the finite ranges the minimum
of \(m/(j-1)\) is at their first index. For \(j\ge21\) use
\(m/(j-1)\ge1-(j+5)/(6(j-1))\ge47/60\).
These substitutions give (5). The [rational checker](check_gamma_fold.py)
checks the table, its unbounded last range and the constants in (2)–(5).

## Both sides of the endpoint

For \(0\le b<b_*\), the identity
\[
 -\log D_b=-\log D-\log(1-(b_*-b)Y/D)
\]
preserves strict positivity, since \(1/D=\exp(-\log D)\).
Exponentiation after positive rescaling proves the coefficient
assertion for \(D_b^{-a}\).

For \(b>b_*\), \(D_b\) has no positive real zero, yet it has a
complex zero. To see the latter, if \(D_b=e^g\) for an entire \(g\)
with \(g(0)=0\), then \(\Re g(z)\le C(1+|z|)\) by the defining
series. On \(|z|=R\) the mean of \(\Re g\) is zero, so its mean
absolute value is at most \(2C(1+R)\). Its Fourier coefficients
give \(|[z^k]g|\le4C(1+R)R^{-k}\), forcing \(g\) affine. This
contradicts the displayed differential identity for \(D_b\), whose
right side is a nonconstant polynomial. Both \(D_b^{-a}\) and
\(-\log D_b\) consequently have finite Taylor radius and continue
analytically along the positive axis. By Pringsheim's theorem,
neither can have coefficients of one weak sign beyond any finite
index, as one may first subtract a polynomial and change sign.


## The nearest singularity through the endpoint

At \(b=b_*\) let \(P=D(xz)/(1-z)\) and take \(H=1\) if \(x\ge1\).
The entire function \(B=1-PH\) has nonnegative coefficients and
\(B(0)=0,\ B(1)=1\). Their positive support has greatest common
divisor one. Indeed for \(\lambda>0\) it contains every sufficiently
large integer by the strict tail estimates. For \(\lambda=0\),
(1) gives \(x=j/(j-1)>1\), hence \([z]B>0\). The triangle inequality
and its equality condition now exclude \(B(z)=1\) on the closed
unit disk except at \(1\). It follows that \(x\) is the unique
minimum-modulus zero of \(D\).

For \(0\le b<b_*\), put \(C=(b_*-b)Y/D\), which is analytic on
\(|z|<x\). Its coefficients are positive in every degree from \(j\)
onwards. On \((0,x)\) it increases from zero to infinity, crossing
one at a unique \(r\) with \(C'(r)>0\). Apply the same argument to
\(C(rz)\). Since \(D_b=D(1-C)\), the unique minimum-modulus zero
of \(D_b\) is \(r\), and it is simple.
