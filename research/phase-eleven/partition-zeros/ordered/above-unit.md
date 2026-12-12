# Strict interlacing extends beyond the ordered point

Take integers \(j\ge2,\ n\ge0\), an exponent \(a>0\) and a scale
\(\lambda\ge0\). Use the rows
\[
 Q_n(y)=[z^n]\left(1-X_\lambda(z)-y z^j U_j(\lambda z)\right)^{-a},
 \quad X_\lambda(z)=\sum_{h=1}^{j-1}\lambda^{h-1}z^h/h!,\quad
 U_j(v)=\sum_{r\ge0}j!v^r/(j+r)! .
\]
In the Gamma model \(a=\lambda=\kappa\) and \(y=t\kappa^{j-1}/j!\).
A comparison means that both rows have the full number of simple
negative roots and strictly interlace, with the later rightmost
root farther right. Use the empty-root convention on constants.

**Theorem.** For each fixed \(A\ge1\) there is a finite \(N(A)\)
such that every pair \(Q_n,Q_{n+k}\) with \(n\ge N(A)\) and
\(1\le k\le j\) passes the comparison, simultaneously for every
\(j\ge2\) and every point of
\[
                  99/100\le a\le A,\qquad 0\le\lambda\le101/100.         \tag{1}
\]
In particular for all sufficiently large cutoffs, depending only
on \(A\), the rectangle has strict windows in **every** row.

**Corollary.** There is an absolute \(\eta>0\) such that for
\(0<\kappa\le1+\eta\) all Gamma rows, simultaneously at all
thresholds, have simple negative roots with the full strict window.
The assertion even holds for independent parameters in an open
neighborhood of \((1,1)\). In the rectangle (1) for rational
\(A\), the set passing all comparisons is relatively open and
semialgebraic over the rationals. The same holds if one tests
only adjacent comparisons or only simple negative roots.
On \(0<\kappa\le101/100\), each of the three diagonal sets is a
finite union of relatively open intervals with real algebraic
endpoints.

Earlier work gave a
[common neighborhood through degree thirteen](../../first-edge-separation/ordered/full-next-strips.md)
for the individual Gamma rows and a [finite reduction](finite-reduction.md)
on the triangle below one. For the separate ordered results and
their sources see the [ordered synthesis](all-orders.md).
The extension here allows arbitrarily
high degrees and all the comparisons, including independent changes
of the scale and the exponent.

The row floor in this result is existential. The number \(101/100\)
is a bound for the uniform eventual result. The all-row conclusion
uses an unspecified \(\eta\).

## Common negative marks at large cutoffs

For a fixed exponent start at \(\lambda=0\), where the
[rod recurrence](../../../phase-ten/ordered/rod-exponent-strip.md)
proves every comparison. Vary \(\lambda\) continuously in (1).
Every coefficient through degree \(\lfloor n/j\rfloor\) is strictly
positive by expansion, using only terms of sizes 1 and \(j\) if
necessary. For any fixed pair, the first loss forces a common
negative mark. Escape to zero or infinity is impossible. Even a
collision in just one row traps a root of the other row.

Suppose such marks exist along \(j\to\infty\). Necessarily \(n\ge j\).
Choose \(\rho\) by \(X_\lambda(\rho)=1\). Use
\(X(z)=X_\lambda(\rho z),\ U(z)=U_j(\lambda\rho z)\) and
\(b=-y\rho^j>0\). If \(jb\to\infty\) on a subsequence the
[delayed recurrence](above-large.md) excludes the common mark
for \(a\ge1\). For \(.99\le a\le1\) use the
[unit-exponent recurrence](gamma-large.md) with the following
details. Its coefficient and propagation estimates require only
\(.69\le\rho\le1,\ \lambda\rho\le\min(.7,a)\), which hold here.
The use of \(\lambda/a\le1\) in the first change of sign can be
avoided. In the notation of that proof, for every initial
\(u\ge0\), \(B_u/B_{u+1}\le1/.99\) by its (1),
\(C_u/C_{u+1}\le1/.69\), and \(E_u\le3\).
By (4) there \(S_0/F\le1.5\) for large \(j\), including at zero.
The two main terms in units of \(F\) are at least 1 and
\(.99\cdot .69\). Subtracting the bounds in its (6) and the tail
loss gives \(f_1/F>.47,\ f_2/F>.55\), total negative tail
below \(.026F\) from index three and \(\sum_{k\ge1}S_k<.68 F\)
over the range there. These imply (7).
In the subsequent backward estimate at \(u=0\), the original
inequality \(F\ge .69^3 a\) uses only \(B_1/B_0\ge a\).
The remaining estimates use the same coefficient bounds.

In the remaining case take \(jb\le B\).

If \(n/j\to\infty\), use the
[bounded-exponent contour argument](gamma-poles.md).
The upper scale 1 there enters the [pole estimates](poles.md)
only through \(\rho\le1,\ \lambda\rho\le3/4\) and the resulting
bounds for the weights and their analytic series. Here
\(\lambda\rho\le .7\) for large \(j\), by the first five terms
at \(.7\), as in the delayed recurrence. The local limits and
the horizontal and outer estimates of the contour argument are
therefore unchanged. That argument already allows every bounded
positive exponent and arbitrarily small \(k/j\).

It remains to consider bounded \(n/j\). Apply the
[bounded-length expansion](gamma-finite-delay.md), for which
we give the parameter details. Along a subsequence let
\(a\to a_0\in[99/100,A]\), \(n/j\to x\), \((n+k)/j\to y_0\), and
\(\beta=jbU(1)/\mu\to u\), where \(H=(1-X)/(1-z)\),
\(\mu=H(1)\). Write \(d_m(p)=(p)_m/m!\).
For a row index \(l\) between the two indices,
normalize its value by \(\rho^l\mu^a/d_l(a)\).
The unsigned term of mark degree \(q\ge0\) in this normalized
sum at \(y=-b/\rho^j\) equals
\[
 \frac{\mu^a d_q(a)b^q}{d_l(a)}
 [z^{l-jq}]\, U^q H^{-a-q}(1-z)^{-a-q}.                           \tag{2}
\]
Only boundedly many terms occur. The factor \(U^q H^{-a-q}\)
is uniformly bounded and analytic on a disk of radius greater
than one, since \(|H-1|\le .62\) on \(|z|\le1.01\).
The convolution estimates (1), (2) of the bounded-length proof
hold for any bounded range of the powers used here. In its
estimate (2), \(d_{m-r}(a)/d_m(a)\le1\) for \(a\ge1\). Below one
use the original bound.

For \(l/j\to v\ge1\) the signed sum therefore tends to
\[
 Y_{a_0}(v,-u)=1+\sum_{1\le q<v}\frac{(-u)^q}{q!}
                        v^{1-a_0}(v-q)^{a_0+q-1}.
\]
An entering \(q\ge1\) term with \(l-jq\ge0\) and \(v=q\)
is \(O(((l-jq+1)/j)^{a+q-1})=o(1)\). Thus \(x>1\) and \(u>0\)
are necessary. If \(y_0>x\), the
[continuum window](../../../phase-nine/ordered/proportional-cutoffs.md)
precludes simultaneous zeros since \(y_0\le x+1\).
If \(y_0=x\), the exact difference formula (4) of the
bounded-length proof applied to (2) gives, after multiplying the
forward difference by \(j\), the limit
\[
 -u\frac{(x+a_0-1)(x-1)^{a_0-1}}{x^{a_0}}\,
                       Y_{a_0}(x-1,-u)\ne0
\]
at any zero of \(Y_{a_0}(x,-u)\). Indeed the entering exponent
in the second term of that difference formula is \(a+q-2\)
when \(x=q\ge2\), hence at least \(99/100\). The derivative identity
and strict continuum window give nonvanishing, taking \(Y=1\)
through length one. The convergence holds along every intermediate
index, so all those differences have one strict sign. This proves
the all-row assertion for sufficiently large cutoffs.

## Fixed cutoffs

We need eventual comparisons only for the finitely many remaining
cutoffs. Fix any \(j\ge2\). At small \(\lambda\) use the
[small-scale strip](../../../phase-ten/ordered/rod-exponent-strip.md)
for bounded exponents. Thus we may restrict to a compact subinterval
of \((0,101/100]\). Assume common negative marks for \(n\to\infty\)
and pass to limits of both parameters and the negative mark in the
extended real line, holding \(k\) fixed.

If the mark tends to \(-\infty\), the
[exterior window](../../../phase-ten/ordered/exterior-interlacing-window.md)
excludes a common zero at every fixed \(j\), with both independent
parameters in compact positive intervals. In that notation the
scale is \(\kappa=\lambda\), the mark is \(y j!\lambda^{1-j}\)
and the exterior variable is \(\lambda(-y)^{-1/j}\).

For bounded marks we use the
[fixed-cutoff exclusion](fixed-shapes.md#excluding-a-common-negative-mark).
Its contour argument requires at the limit either a separated simple
positive nearest zero, or a separated pair of nearest zeros counted
with multiplicities, double positive or conjugate with upper angle
strictly below \(\pi/j\). The gap is only required at the limit.
At a double zero the nearby pair consists of positive real zeros or
a conjugate pair. The cofactor is nonvanishing on the detours by
analytic division and compactness. The one- and two-root exclusions
then hold for any bounded positive exponent. We check the geometry
for the enlarged scale range.

* For \(j\ge4\) the [circle comparison](fixed-shapes.md#geometry-of-the-negative-ray)
  and continuation there apply unchanged. The restriction on
  \(c=1+\lambda\) in that argument is \(1<c<3e/4\), so that
  \(e^R(1-R/4)=c\) has \(0<R<1\). Here \(c\le2.01<3e/4\).
* For \(j=2\) use the
  [Lambert parametrization](../../../phase-ten/ordered/quadratic-all-shapes-asymptotic.md#the-nearest-roots-of-the-denominator)
  with scale \(\lambda\). For negative marks of magnitude below
  the fold the positive root argument of [threshold two](two.md)
  gives strictly positive coefficients. Such marks cannot occur
  along the sequence. At the fold the nearest double zero is
  separated, and above it the nearest pair has upper angle strictly
  below \(\pi/2\). The fold depends continuously on positive scale
  and has strictly positive mark magnitude.
* For \(j=3\) the following short modification verifies the same
  assertions with angle bound \(\pi/3\).

## The third singularity with a larger scale

Use \(s=\lambda,\ v=sz,\ Y(v)=e^v-1-v-v^2/2\) and the denominator
\(D(v)=1-(v+v^2/2)/s+\beta Y(v)\), where
\(\beta=-6y/s^3\). Follow [the angular construction](three.md#locating-the-conjugate-pair)
with \(p=h e^{i\theta},\ c=\cos\theta,\ 0<\theta<\pi/3\).
The upper bound there becomes
\[
 h\le h_0\le\sqrt{4+6s}-2<6/5 .
\]
The derivative of the argument of \(U_3\) remains positive by
the same formula (2), since \(6/5<\pi/2\). The construction, including
the endpoint equation
\[
 s=h_*+h_*^2/2-(1+h_*)Y(h_*)/Y'(h_*),
\]
is therefore valid. At positive \(h\le6/5\), the tilted mean
\(U_3'(h)/U_3(h)\) starts at \(1/4\) and has derivative at most
\(1/4\), the variance bound for support in \([0,1]\).
Thus \(Y'/Y\le3/h+11/20\) and
\(2-h-(11/20)h^2>0\) throughout this range. Consequently \(h_*>s\).
The endpoint \(\beta_*=(1+h_*)/(sY'(h_*))\) is positive.
For \(0<\beta\le\beta_*\), use the positive zero \(r\ge h_*>s\)
to factor \(D(rz)/(1-z)\) as in the threshold-three proof.
All row values are then strictly positive. For \(\beta>\beta_*\)
the angular construction supplies the pair at some \(\theta\)
by continuity, with \(\beta\to\infty\) at \(\pi/3\).

To check the remaining modulus gap, factor
\[
 D(hz)=(1-2cz+z^2)(1+\tau z)H(z)
\]
using any negative zero \(-h/\tau\). It exists by the behavior
at \(-\infty\). The [divided difference representation](three.md#the-third-zero-and-the-cofactor)
has positive density also for \(h\le6/5\), since
\(\operatorname{sinc}(h u\sin\theta)>0\) for \(0\le u\le1\).
Thus \(H(z)=\mathbb E e^{htz}\) with \(0\le t\le1\), so \(H\)
has positive real part on \(|z|\le1\). Put \(q=\mathbb E t\),
\(q_2=\mathbb E t^2/2\le q/2\). The first two coefficients give
\[
 2c-\tau=h(1/s+q)>0,\qquad
 2c\tau-1=h^2((1/2-q)/s-q^2+q_2)
                 \le (s/2)(2c-\tau)^2 .
\]
Indeed \((1/2-q)/s-q^2+q_2\le1/(2s)\le(s/2)(1/s+q)^2\).
If \(\tau\ge1\), we would have \(0<2c-1\le(s/2)(2c-1)^2\)
with \(2c-1\le1\) and \(s<2\), impossible. Hence \(\tau<1\).
The argument holds also at \(\theta=0\) with repeated nodes.
There \(D(h_*)=D'(h_*)=0\) and \((1+\tau)H(1)>0\), so the
zero is exactly double.
For a bounded sequence of marks that could give zeros, the angles
stay away from \(\pi/3\) along compact positive scale ranges:
there \(h\to0\), and the numerator \(p+p^2/2-s\) stays away
from zero while \(Y(p)\to0\). The limiting factorization therefore
has the required strict gap. Taking the largest of the row thresholds for the finitely many
cutoffs left after the large-cutoff argument finishes the proof
of the theorem.

## Consequences for the all-row region

For rational \(A\ge1\), the only remaining tests in (1) have
\(2\le j\le n<N(A)\). Each is an open condition relative to the
rectangle and is semialgebraic over the rationals by the
[finite reduction](finite-reduction.md). The same proof works
separately for all rows and for adjacent comparisons. By the
[unit theorem](unit-theorem.md) the ordered point passes every
one of these tests. Taking \(A=2\) gives a full neighborhood
of \((1,1)\) and an extension of the entire unit diagonal.
Combining with the unit interval gives the stated diagonal
conclusions. \(\square\)
