# Actual nonreal fractions at every finite Gamma shape

Use the notation of [branch independence](gamma-branch-rigidity.md).
For \(a,\kappa>0\), \(j\ge2\), put
\[
 P_n(t)=[w^n]D_t(w)^{-a},\qquad d_n=\lfloor n/j\rfloor,\qquad
 r_\kappa(t)=\min\{|w|:D_t(w)=0\}.
\]
The Gamma rows have \(a=\kappa\). Each row has degree \(d_n\)
and positive coefficients through this degree. Write \(N_n\)
for the number of nonreal roots with multiplicity. The
[earlier Gamma theorem, §4](https://hexagonmath.org/pdf/2612.00306v1#page=4)
and its [fixed-cutoff measure proof](../../../phase-ten/ordered/fixed-cutoff-zero-measure.md)
give the weak limit on the complex plane for fixed parameters,
\[
                \mu_\kappa=-\frac j{2\pi}\Delta\log r_\kappa .
\]
Counting actual real zeros requires a lower bound for roots
lying exactly on the real line.

## The angle formula

At real \(t<0\) retain the points where the smallest singularities
are exactly one simple moving conjugate pair \(w,\bar w\),
\(\Im w>0\), and
\[
       \theta'(t)=\Im\frac{w'(t)}{w(t)}
         =-\Im\frac{Y(w)}{w(X'(w)+tY'(w))}\ne0,
       \qquad \theta=\arg w\in(0,\pi).
\]
Let \(\mathcal I_\kappa\) be the connected intervals of this
open set. Angles at their endpoints denote limits from within.
Define
\[
 \boxed{\displaystyle
    F_j(\kappa)=1-\frac j\pi
        \sum_{I=(l,r)\in\mathcal I_\kappa}
             |\theta(r-)-\theta(l+)|.}                          \tag{1}
\]

**Theorem 1.** For every fixed \(j\) the sum is finite. For all
\(a,\kappa>0\),
\[
 \lim_{n\to\infty} N_n/d_n=F_j(\kappa)
       =\mu_\kappa(\mathbb C\setminus\mathbb R).
\]
Convergence is uniform for \((a,\kappa)\) in any compact subset
of the positive quadrant. The number of multiple real roots, counted
with all their multiplicities, is \(o(d_n)\) uniformly there. More precisely the empirical measures restricted
to the real line and to its complement separately converge weakly
on the plane to the corresponding restrictions of \(\mu_\kappa\).
This holds along any \(a_n\to a>0,\ \kappa_n\to\kappa>0\),
with the limiting restrictions at \(\kappa\).

**Theorem 2.** The fraction \(F_j\) is continuous. On each compact
positive shape interval its graph is globally subanalytic.
It has a finite subdivision there into real analytic pieces and
has convergent one-sided Puiseux expansions at internal endpoints.
In particular each zero-to-positive transition has a positive
rational leading exponent. The set
\[
                        \{\kappa>0:F_j(\kappa)=0\}
\]
has finitely many connected components on the full positive axis.
It contains \((0,101/100]\), contains a ray at infinity for
\(j\le5\), and is bounded for \(j\ge6\). For \(j=2\) it is the
entire positive axis. These assertions concern the limiting
fraction. They do not decide an exceptional pair in an individual
row.

## A finite subdivision of the real marking axis

On any compact set in \((\kappa,t)\) with \(\kappa>0\) the
minimum \(r_\kappa(t)\) is continuous, positive and bounded.
Existence and continuity in the marking are proved in the
fixed-cutoff measure theorem. Its disk argument using Rouché's
theorem works unchanged with \(\kappa\) varying. We include
the uniform bounds near the two ends of the marking axis.

Near \(t=0\) the unique minimum root is the positive simple
solution of \(X(w)=\kappa\) continued analytically. The linear
coefficient and equality in the triangle inequality give uniqueness
at zero, including \(p=1\). At every \(t>0\) the same argument
uses all the positive coefficients. For \(t=-h^{-j}\) with
\(h\downarrow0\), rescale \(w=hW\). The equation
\[
                    X(hW)-h^{-j}Y(hW)=\kappa
\]
extends analytically to \(h=0\). The \(j\) roots at that point
are simple. With \(u=(\kappa j!)^{1/j}\) and \(\omega^j=-1\)
they continue as
\[
 W=u\omega\left(1-\frac{u\omega}j
            (1/\kappa+1/(j+1))h+O(h^2)\right).
\]
The two choices with angles \(\pm\pi/j\) alone minimize the
modulus for small positive \(h\), with the two choices exhausting
the list at \(j=2\). There are no other roots of bounded rescaled
modulus on any fixed larger enclosing circle by Rouché.
The angle of the upper root has nonzero derivative in \(h\)
at zero. The two end descriptions are uniform for \(\kappa\)
in compact positive intervals.

Fix \(\kappa\) and a remaining compact real marking interval.
All possible minima are in a fixed \(w\)-disk. The critical
markings of moving branches there are finite, by applying
the meromorphic function \((\kappa-X)/Y\) as in the fixed-cutoff
measure theorem. At a common zero of numerator and denominator
the quotient has a removable singularity because
\(Y'(w)=w^p/p!\ne0\) there. Such a fixed root can be multiple
at only one marking. Away from these exceptions use a local
finite list of simple analytic branches containing all minima.
By [Theorem 1 and its real-interval consequence](gamma-branch-rigidity.md#real-intervals),
the only persistent ties among moving minima are conjugate pairs,
with nonconstant angle. A fixed level cannot tie persistently
with a moving one. Two different fixed roots of one modulus
form a conjugate pair, since \(w=\log(1+\kappa)+2\pi i k\).
On an interval with only fixed minima their modulus is constant
also in a complex neighborhood of each interior point.

For finiteness, including at exceptional markings, we use
[globally subanalytic cell decomposition and one-variable preparation, Valette, Theorems 1.2.3 and 1.8.2 and Proposition 1.8.4](https://guillaume-valette.u.matinf.uj.edu.pl/images/articles/subanalytic.pdf).
On the bounded disk and parameter box the equation \(D_t=0\)
uses restricted analytic functions of real coordinates.
Minimality is expressed by excluding a solution of smaller
modulus in the same disk. Cardinalities, conjugacy, simplicity,
fixed roots and the angle derivative condition are therefore
definable in \(\mathbb R_{\rm an}\). On the open upper half-plane
the argument is definable using finitely many sectors and restricted
arctangents. The end coordinates just given are also restricted
analytic on finitely many charts for a compact shape interval.
Consequently the exceptional sets on each real fiber are finite
unions of points and intervals. The analytic branch arguments
exclude intervals of any unaccounted type. Thus apart from
finitely many points each real marking is in a retained interval,
a simple unique-minimum region or a constant-minimum region.

On a retained interval the fixed-cutoff jump formula gives density
\(j|\theta'(t)|/\pi\). The potential is harmonic near every
simple unique minimum and locally constant in a fixed-minimum
region. The fixed-cutoff measure has no atoms, so the exceptional
points contribute no mass. Integration on each strictly monotone
interval proves (1) for the measure. This argument uses finiteness
of the fibers, not a bound on the number of competing branches
independent of \(j\).

## Weak convergence as the parameters move

We give details because an exactly fixed conjugate pair in the
limiting denominator could split at an arbitrarily small rate
along a sequence. Use \(a_n\to a>0,\ \kappa_n\to\kappa>0\).
On a patch where only simple singularities \(w_i(t)\) are relevant,
with all remaining roots separated on a slightly larger disk, the
coefficient formula, with the current parameters, is
\[
 \frac{P_n(t)}{b_n(a_n)}
     =\sum_i w_i^{-n}\bigl(c_i(t)+O(n^{-1})\bigr)
         +O((r_{\kappa_n}(t)+\delta)^{-n}),\quad
 b_n(a_n)=\frac{(a_n)_n}{n!},
 \quad c_i=(-w_i D_t'(w_i))^{-a_n}.                              \tag{2}
\]
The last prime differentiates in \(w\). The amplitudes use the
branches continued from the inner disk. Errors may equivalently
be taken as \(O(n^{-1}\sum|w_i|^{-n})\) in the first sum.
Use (2) only on sufficiently small patches where the listed
singularities have distinct directions. For uniformity factor
off \(1-w/w_i\) at each one and Taylor expand the analytic
multiplier there. Its constant gives the displayed binomial
coefficient. The other finitely many powers \(l-a_n\), \(l\ge1\),
contribute \(O(n^{-l})\) relative to \(b_n(a_n)\) by binomial
coefficient ratios, including integer exponents by continuity.
After more than \(\sup a_n+2\) terms, the cut remainder is bounded
by integration of \(s^{l-a_n}(1+s)^{-n-1}\) from 0 on a short
radial slit, with the same relative bound for the first omitted
power. The outer contour is exponentially smaller. All local
analytic bounds are uniform after shrinking the patch.
This is the usual [uniform singularity argument](../../../phase-ten/ordered/fixed-cutoff-exterior.md)
on separated disks.

Almost everywhere in the plane the limiting minimum is either
unique and simple or a simple fixed conjugate pair. Indeed moving
ties have area zero by analyticity and branch independence. At a
unique simple minimum (2) gives
\(\log|P_n(t)|/n\to-\log r_\kappa(t)\). Consider an open patch
with a fixed pair \(w_1,w_2\) at the limiting shape. Let
\(\delta_n=\kappa_n-\kappa\) and use their analytic continuations
at \(\kappa_n\). On smaller patches,
\[
 \log(w_{1,n}/w_{2,n})=\log(w_1/w_2)+\delta_n H(t)+O(\delta_n^2),
 \quad
 H(t)=\frac1{w_1(X'(w_1)+tY'(w_1))}
       -\frac1{w_2(X'(w_2)+tY'(w_2))}.
\]
The two affine denominators have distinct zeros as proved in the
[fixed-pair argument](../../../phase-ten/ordered/fixed-cutoff-zero-measure.md#a-possible-fixed-tie).
Briefly, equality would require \(w_1^p=w_2^p\), making
\(w_1/|w_1|\) a root of unity. Then \(\Im X(w_1)=0\) is a nonzero
polynomial equation for \(|w_1|\) with algebraic coefficients.
Its imaginary coordinate would be algebraic despite being a
nonzero integral multiple of \(2\pi\). Hence \(H\) has two simple
poles and is nonconstant.

From any subsequence extract one on which \(n\delta_n\) has
a limit in the extended real line and \((w_1/w_2)^n\) converges
for every possible limiting fixed pair. There are only finitely
many pairs. If \(|n\delta_n|\to\infty\), one term in (2) dominates
wherever \(\Re H\ne0\), hence almost everywhere in the patch.
For finite limit \(b\), multiplying the two-term expression by
\(w_{1,n}^n\) gives a limiting analytic function
\(c_1+\xi e^{bH}c_2\), \(|\xi|=1\), where \(c_i\) now denote the
limiting amplitudes. It cannot vanish identically. Indeed the
logarithmic derivative of \(c_1/c_2\) is a nonzero rational
function with only simple poles, while \(bH'\) has double poles
for \(b\ne0\) and is identically zero for \(b=0\).
Thus the same logarithmic limit holds almost everywhere after
extraction, using a countable patch cover.

The subharmonic functions \(n^{-1}\log|P_n|\) are locally bounded
above by Cauchy's estimate on a small common zero-free disk in
\(w\). The almost-everywhere subsequential limits just proved
exclude local uniform escape to \(-\infty\). Subharmonic
compactness in \(L^1_{\rm loc}\) and uniqueness of the limit
therefore give \(L^1_{\rm loc}\) convergence to \(-\log r_\kappa\)
for the full sequence. Indeed every subsequence admits the
extraction above, and each further \(L^1_{\rm loc}\) limit agrees
almost everywhere with that same function. Taking distributional
Laplacians, then using \(n/d_n\to j\), gives vague convergence
of the probability measures to \(\mu_\kappa\). It is a probability
measure by the fixed-cutoff theorem, so the convergence is weak.

## Counting actual real roots

On a closed subinterval of a retained interval with endpoints
strictly inside it, the simple conjugate pair and the strict gap
to all other singularities persist under the perturbation. The
angle derivative remains bounded away from zero. In (2), on the
real interval choose the amplitudes by conjugation. After removing
positive factors the expression is
\[
      \cos(n\theta_n(t)-\arg c_n(t))+O(1/n)
\]
with \(c_n\ne0\) denoting the upper amplitude. The arguments
can be chosen continuously with bounded derivative. Consecutive
integer multiples of \(\pi\) of the displayed phase give
opposite signs. The number of distinct real roots on that
interval is therefore at least
\[
       n\,|\theta_n(t_2)-\theta_n(t_1)|/\pi-O(1).
\]
The inequality uses no assumption on multiplicities.
Take finitely many disjoint such subintervals, then exhaust the
retained intervals. The lower bound tends after normalization
to all the real mass in (1). Weak convergence and the closed-set
inequality on the real line give the matching upper bound with
multiplicities. The excess of multiplicity over distinct count
is therefore \(o(d_n)\), which also bounds the mass of multiple
real roots up to a factor two.

For clarity, weak convergence of the two restricted measures
follows as well. Every subsequential limit of the real restriction
is supported on the real line and dominated by \(\mu_\kappa\).
It has the entire mass of the real restriction, so it must equal
that restriction. Subtraction gives the other convergence.

## Continuity and the shape intervals

For any \(\kappa_m\to\kappa>0\) choose \(n_m\ge m\) so large
that at \(a=1,\kappa_m\) the nonreal fraction differs from
\(F_j(\kappa_m)\) by at most \(1/m\). The moving-parameter
assertion gives convergence of the same fractions to \(F_j(\kappa)\).
This proves continuity. Compact uniformity now follows by taking
convergent subsequences of any proposed exceptions.

Over any compact positive shape interval the cell decomposition
above gives a uniform finite bound on the number of intervals in
each fiber. Their endpoints and the one-sided limits of the
bounded angles are definable, for example by ordered enumeration
of the interval components and the limit criterion. Thus (1) is
a finite sum of globally subanalytic functions on a finite
partition. One-variable analytic cell decomposition and the
Puiseux theorem give the stated regularity. In particular a
positive side adjacent to a zero has a first nonzero Puiseux term
of positive order and positive coefficient in the one-sided
distance. The zero locus is a finite union of intervals and
points on each compact subinterval.

The [uniform eventual theorem](above-unit.md) gives the initial
interval through \(101/100\), using \(a=1,\lambda=\kappa\),
\(w=\kappa z,\ y=t\kappa^{j-1}/j!\) and independence of the
limiting fraction from the exponent.
For \(j=2\) use [all fixed shapes at two](../../../phase-ten/ordered/quadratic-bounded-shapes.md).
For \(3\le j\le5\) the [large fixed shapes](../../../phase-ten/ordered/large-fixed-shape-small-cutoffs.md)
give the terminal real ray. For \(j\ge6\) the
[positive nonreal fraction](../../../phase-ten/ordered/finite-shape-nonreal-expansion.md)
at every sufficiently large shape excludes that ray from the
zero locus. This proves global finiteness and completes the proof.

In particular the inner lower and upper limits of the actual
fractions in the [logarithmic phase theorem](phase-mass.md)
are both ordinary limits. This observation preserves the order
of the two limits, with the row tending to infinity first.
