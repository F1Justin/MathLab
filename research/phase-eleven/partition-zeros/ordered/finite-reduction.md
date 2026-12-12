# A finite reduction for unit Gamma shapes

Let \(P_n(t)\) be the independent-exponent polynomials of the
[large-cutoff theorem](large-cutoffs.md). Consider the triangle
\[
 \mathcal T=\{(a,\lambda):0<a\le1,\ 0\le\lambda\le a\}.
\]
Write \(I(j,n,k)\) for simple negative roots of both \(P_n,P_{n+k}\)
and strict alternation with the later rightmost root farther right.
The separation satisfies \(1\le k\le j\), and constants use the empty-root
convention. On the diagonal \(a=\lambda=\kappa\) this is the Gamma family.

**Theorem 1.** There is an absolute \(N\) such that every point of
\(\mathcal T\) satisfies all \(I(j,n,k)\) with \(n\ge N,\ j\ge2\).
There is an absolute \(\epsilon>0\) such that every point of \(\mathcal T\)
with \(\lambda\le\epsilon\) satisfies all \(I(j,n,k)\) in **every** row.
In particular the unit Gamma conjecture holds simultaneously for all
cutoffs and rows on a single interval \(0<\kappa\le\epsilon\).

*Proof.* For \(j\ge J\) use the large-cutoff theorem directly, increasing
\(J\) to at least 5 if necessary. At the remaining cutoffs \(4\le j<J\)
the [fixed-cutoff theorem](fixed-shapes.md) with \(A_0=1\) gives finitely
many row thresholds. Take their maximum with 40. The independent-parameter
results for [two](two.md#two-independent-parameters) from 22 and
[three](three-window.md) from 40 cover the remaining positive tail scales,
and at zero use the [linear rods](../../../phase-ten/ordered/rod-exponent-strip.md).
This proves the first assertion. For the second one can likewise minimize
the finitely many positive small-scale bounds of the rod theorem with
exponent bound 1 over \(2\le j<J\). \(\square\)

**Corollary.** Within \(\mathcal T\), the locus satisfying all the windows
is relatively open and semialgebraic over the rationals. So are the loci
for just the adjacent windows, or just simple negative real-rootedness.
On the unit Gamma diagonal each is a finite union of relatively open intervals
with real algebraic endpoints. A failure, if present, occurs in the finite
list
\[
              2\le j\le n<N,\qquad 1\le k\le j.                               \tag{1}
\]
Here the assertion about a failure means existence of a failed test in this
list for any parameter outside the locus. There may be more failures there.

*Proof.* For \(n<j\) the earlier row is constant and the later row has
degree at most one. Thus (1) suffices and no row beyond \(2N-2\) occurs
even as a later row in the list. The rows have coefficients polynomial in
\(a,\lambda\) over \(\mathbb Q\), by finite expansion. Their degrees are fixed
on the triangle and the leading and constant coefficients are positive.
For each pair, existence of ordered lists of all its real roots with the
prescribed strict inequalities is a first-order polynomial condition over
\(\mathbb Q\). Real quantifier elimination gives semialgebraicity and
strict separation gives relative openness. The same reasoning applies to a
single row. In one variable only real zeros of finitely many rational
polynomials can occur as internal endpoints. \(\square\)

A more specific description is available for the full window and the adjacent
window. Starting at a fixed exponent with \(\lambda=0\), or on the diagonal
from small positive shape, every first failure must be a common negative
root of a pair in (1). Vanishing of its resultant is necessary. Subsequent
resultant zeros need not be boundaries of the success locus. These conclusions
do not provide a computable value of \(N\) from the compactness proofs alone.

## Why the two parameters cannot be freed on a rectangle

**Theorem 2.** Take independent \(0<a\le1,\ 0\le\lambda\le1\). Set
\[
 L(\lambda)=\lambda/\log(1+\lambda),\qquad L(0)=1 .
\]
Uniformly where \(1+a\ge L(\lambda)\), all the linear rows
\(j,\ldots,2j-1\) have their zeros strictly increasing with row number for
all sufficiently large \(j\). For any fixed point with \(1+a<L(\lambda)\)
the order of the very first two linear rows reverses for all sufficiently
large \(j\). Consequently no rectangle \(0<a\le a_0,\ 0\le\lambda\le\lambda_0\)
of positive side lengths can have the all-cutoff window property.

*Proof.* For \(X_\lambda(\rho_j)=1\), comparison with the infinite exponential
sum gives \(1/L\le\rho_j\le1\) and
\(0\le\rho_j-1/L\le\sum_{h\ge j}1/h!\), since the derivative is at least one.
In the notation of the [first-band proof](gamma-finite-delay.md#the-first-band)
the coefficients of the logarithmic derivative times \(z\) of
\((1-z)(1-X_\lambda(\rho_j z))^{-a-1}\) are bounded below at positive
indices by \((1+a)\rho_j-1\). The renewal argument for this bound uses
only \(\lambda\le1\). Hence \(L_m\) in that proof is nondecreasing on the
stated region. For \(a\le3/4\) the ratio of the constant terms after scaling
is \(M_{n+1}/M_n=1-(1-a)/(n+1)+O(n^{-2})<1\) uniformly for large \(n\).
For \(a>3/4\) the logarithmic derivative bound exceeds
\((7/4)\log 2-1>1/5\), since \(L\) increases. Thus \(L_m/L_{m-1}\ge
1+1/(5m)\), which also strictly exceeds \(M_{n+1}/M_n\) at \(m=n+1-j\).
The analytic estimate (2) there requires only \(0<a\le1,\ 0\le\lambda\le1\).
This proves the first claim, including equality.

In the unscaled rows the ratio of constant terms at \(j+1,j\) is
\(\rho_j^{-1}(j+a)/(j+1)\cdot(1+O(j^{-2}))\). The ratio of the
linear terms is exactly \(1+a+\lambda/(j+1)\). Their difference
(linear minus constant ratio) is
\[
 1+a-L(\lambda)+\frac{\lambda+(1-a)L(\lambda)}{j+1}+O(j^{-2}).
\]
This proves strict reversal at each fixed point below the boundary.
Every stated rectangle contains such a point. \(\square\)

The [constant checker](check_fixed.py) and [receipt](../verification/fixed.log)
cover the elementary margins here and in the fixed-cutoff geometry.
They do not estimate the finite bounds in Theorem 1.
