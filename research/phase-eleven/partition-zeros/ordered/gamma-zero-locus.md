# From zero nonreal fraction to eventual strict interlacing

Fix \(j\ge2\) and write \(p=j-1\). Use
\[
 E(w)=\sum_{\ell=0}^p w^\ell/\ell!,\qquad Y(w)=e^w-E(w),\qquad
 K=1+\kappa,\qquad S_t(w)=E(w)+tY(w).
\]
For \(a,\kappa>0\) use the polynomials
\(P_n(t)=[w^n]((K-S_t(w))/\kappa)^{-a}\).
Call the window starting at \(n\) strict if all its rows from \(n\)
through \(n+j\) have only simple negative roots, with directed
strict interlacing for every pair, using the later rightmost root
first. Use the empty-root convention on constants. Write
\[
 Z_j=\{\kappa>0:F_j(\kappa)=0\}
\]
for the zero locus in the [angle formula](gamma-physical.md).
All assertions about eventual windows refer to all sufficiently
large starting rows.

**Theorem 1.** If \(\kappa\in Z_j\), the limiting zero measure has
a single interval of support. Its finite endpoint is exactly
\[
 t_c=\min_{x>0}\frac{K-E(x)}{Y(x)}<0.
\]
Throughout \((-\infty,t_c)\) it has a positive real analytic
density \( -j\theta'(t)/\pi\). Here \(\theta\) is the angle of
a simple upper solution of \(S_t(w)=K\) of smallest modulus.
It increases strictly from 0 to \(\pi/j\) as \(t\) decreases from
\(t_c\) to \(-\infty\). At \(t_c\) the branch meets its conjugate
in a double positive solution. Extra minimum solutions, if any,
occur only at isolated points of this closed ray.

**Angular test.** Membership of \(Z_j\) is equivalent to the
following condition on the real negative marking axis alone.
For **every** \(\theta\in(0,\pi/j)\), there are \(r>0,\ t<0\)
such that
\[
 S_t(r e^{i\theta})=K,\qquad
 S_t(v)\ne K\quad \text{for every }|v|<r .
\]
The witnesses need not be specified continuously. Whenever
\(F_j(\kappa)>0\), there is an open interval of missing angles
in this sector.

**Theorem 2.** There is a finite set \(B_j\subset Z_j\) such
that, simultaneously for every independent fixed exponent \(a>0\),

* if \(\kappa\in Z_j\setminus B_j\), the windows are eventually
  strict, locally uniformly in \(a,\kappa\);
* if \(\kappa\notin Z_j\), every sufficiently large row has a
  positive proportion of nonreal roots, locally uniformly in
  \(a,\kappa\).

Here local uniformity means that a common row floor works in a
neighborhood of the specified positive pair. At the exceptional
shapes the limiting fraction is still zero. The theorem gives
no automatic whole-row verdict there.

In particular, on the Gamma diagonal \(a=\kappa\), each of the
eventual simple negative-rootedness, eventual adjacent-comparison and eventual
full-window sets has **finitely many connected components on the
entire positive axis**. Each can differ from \(Z_j\) only by
deleting a subset of \(B_j\). On every compact interval disjoint
from \(B_j\), each corresponding **all-row** test reduces to
finitely many rows. For an interval with real algebraic endpoints,
this last set is semialgebraic over the rationals. The bounds on
the row floors here are existential.

## The analytic branch in the upper half-plane

For fixed \(\kappa\in Z_j\) write \(r(t)\) for the minimum modulus.
The function \(-\log r\) is harmonic in the upper half-plane by
the [potential formula](../../../phase-ten/ordered/fixed-cutoff-zero-measure.md).
At any interior point, a minimum solution may be followed on a
finite local branched cover, since the equation is analytic in
\(t,w\) and its zeros in \(w\) are isolated. Equivalently use the
inverse of the meromorphic function \((K-E)/Y\), with removable
points filled in, and the separate fixed solutions. On this
cover
\[
                          \log|w|-\log r\ge0
\]
is harmonic and vanishes at the center, so vanishes identically.
A fixed minimum would force \(r\) constant throughout the upper
half-plane, contrary to its small-root behavior at large marks.
Two moving minima, including two sheets of a ramified inverse,
would have constant modulus ratio on an open set, impossible by
[branch independence](gamma-branch-rigidity.md). A multiple
solution is either such a ramification or involves a fixed root,
since the marking derivative is \(Y\). Hence throughout the upper
half-plane the unique minimum \(W(t)\) is simple and holomorphic.
Reflection gives the corresponding lower-half-plane statement.

On \(x>0\) the quotient \(E'(x)/Y'(x)\) decreases strictly from
infinity to zero with strictly negative derivative. This follows
by comparing the degrees in \(E'\), at most \(p-1\), with those
in \(Y'\), at least \(p\). The function
\[
                   E(x)-Y(x)E'(x)/Y'(x)
\]
increases strictly from 1 to infinity, the last limit following
from \(Y/Y'\to1\). It takes the value \(K\) at a unique \(x_c\).
Thus \(t_c=-E'(x_c)/Y'(x_c)\) is the unique minimum in Theorem 1,
and \(S_{t_c}''(x_c)=Y'(x_c)(E'/Y')'(x_c)<0\).
The smaller positive inverse extends simply throughout
\((t_c,\infty)\), with the unique positive solution used at
\(t\ge0\). It gives the upper and lower boundary values of the
minimum, first near zero by the positive-coefficient argument,
then everywhere on this interval by analytic continuation along
overlapping upper and lower half-disks. The potential is harmonic
across the interval. As above, any additional minimum there
would persist on a neighborhood and is impossible.

## The angle cannot turn or stop

Immediately to the left of \(t_c\) the upper-half-plane inverse
is the lower member of the conjugate pair, by continuation of
\(x_c-c\sqrt{t-t_c}+O(t-t_c)\), \(c>0\). Write \(w_+\) for the
other member and \(\theta=\arg w_+>0\). Follow the two solutions
on the real line towards \(-\infty\) as long as they are simple
and nonreal with \(0<\theta<\pi/j\). By analytic continuation,
\(w_-=\bar w_+\) continues to agree with \(W\) on the upper
side and \(w_+\) with its reflection on the lower side.
The harmonic difference \(\log|w_+|-\log|w_-|\) on a local disk
vanishes on the real diameter and is strictly positive above it.
The boundary point lemma, or the first nonzero harmonic Taylor
term, gives
\[
             -2\theta'(t)=\partial_y
             \big(\log|w_+(t+iy)|-\log|w_-(t+iy)|\big)_{y=0}>0.
\]
The jump of the normal derivative of the potential gives the
density in Theorem 1, even at a contact with a further solution,
since the same two branches still represent the two open sides.

At a prospective finite endpoint to the left, the angle has a
limit in \((0,\pi/j]\) and the radius has a positive finite
limit by continuity of \(r\). The identity
\[
              S'_t(w)=K-(1-t)w^p/p!
                 \quad\text{when } S_t(w)=K
\]
excludes a multiple root in that sector, as \(0<p\theta<\pi\).
Hence the branches continue, with the same strict derivative
sign. Reaching \(\pi/j\) would already exhaust the probability
mass by integration of the density, leaving no mass for the
next open interval. Thus there is no finite endpoint. The limit
at \(-\infty\) is \(\pi/j\) by the [exterior chart](gamma-physical.md#a-finite-subdivision-of-the-real-marking-axis).
There are no atoms. This proves the support and density statements.
The absence of persistent extra ties, with finiteness for each
fixed shape, follows from the real-interval argument there.

## A real-axis test without branch tracking

Necessity in the angular test follows from Theorem 1.
For sufficiency, the upper minimum arguments on the negative
axis form a finite union of points and intervals, by the
[finite subdivision](gamma-physical.md#a-finite-subdivision-of-the-real-marking-axis).
Indeed a lone simple minimum on a real interval is real, a fixed
pair supplies one point, and finitely many exceptional markings
give only finitely many angles. The remaining contributions are
the argument images of the moving pairs in (1) of the angle
theorem. The sum of their lengths, **with overlaps counted**,
is \((1-F_j(\kappa))\pi/j\). Covering the sector even up to a
null set therefore forces \(F_j(\kappa)=0\). A positive fraction
leaves a missing set of positive length, necessarily containing
an open interval. This proves the test.

## Contacts and stability

Any additional minimum at \(t_c\) is an exceptional contact
because the positive solution is double. At \(t<t_c\) an extra
class either has a multiple representative or its logarithmic
radius minus that of \(w_+\) is differentiable and nonnegative,
with a local minimum zero. Thus it is an
[exceptional contact](gamma-tangencies.md) as well.
Only finitely many shapes in any compact positive interval
can have such a contact.

Suppose now there is no extra minimum. We explain why this
implies local uniform eventual strict windows. The hypotheses
needed for the [separated-fold and window argument](../../../phase-ten/ordered/large-fixed-shape-small-cutoffs.md)
hold here for every \(j\).

1. The [exterior root theorem](../../../phase-ten/ordered/fixed-cutoff-exterior.md)
   and [exterior sign theorem](../../../phase-ten/ordered/exterior-interlacing-window.md)
   are uniform on compact positive parameter ranges. They give
   only simple negative roots outside a common disk and the
   derivative sign for every signed shift \(0<|h|\le j\).
2. In the remaining bounded marking disk, compact sets off the
   cut have a unique simple minimum. The single-term estimate
   excludes zeros there. On compact portions of the open cut,
   exactly two separated simple minima have a transverse angle.
   In small complex neighborhoods take the local coordinate
   \((2i)^{-1}\log(w_+/w_-)\). The separated-pair estimate gives
   the cosine zeros, with one real simple root in each small
   phase disk and none elsewhere, as in the cited argument.
   The derivative signs follow from \(\theta'<0\) and
   \(0<\theta<\pi/j\), hence \(\operatorname{sgn}\sin(h\theta)
   =\operatorname{sgn}h\). These strict inequalities, gaps and
   coordinate bounds persist in a finite cover under small real
   changes of shape, with conjugate pairs on the real diameter.
3. At the only remaining point the double positive root is
   separated, \(Y(x_c)>0\) and \(S''_{t_c}(x_c)<0\).
   The two local roots have an analytic square-root parameter
   centered at the varying \(t_c\). Division by their quadratic
   factor, after scaling by their geometric mean, gives a
   holomorphic nonvanishing factor on a common disk slightly
   larger than the unit disk. This follows by continuity on
   the boundary and analytic division, also at coalescence.
   It equals one at the origin and is positive at the double
   root. These are exactly the inputs of the
   [local fold count](../../../phase-ten/ordered/large-fixed-shape-small-cutoffs.md#an-exact-count-near-a-separated-quadratic-fold)
   and its [signed-shift proof](../../../phase-ten/ordered/large-fixed-shape-small-cutoffs.md#signs-at-neighboring-rows).
   For uniformity one may take arbitrary sequences of parameters
   approaching the specified pair. Their analytic factors have
   a common zero-free disk and bounded logarithms, so the slit
   constants can be taken common. In the bounded scaled angle
   limit the beta integrals and their derivatives converge to
   those for the limiting exponent by dominated convergence.
   Choose the large phase index \(L\) in the fold count at this
   exponent with strict endpoint sign. The sign and the \(L\)
   simple roots persist, and the endpoint phase can use the
   current exponent. For unbounded scaled angles the two-degree
   slit error divided by the shift term is \(O((n\theta)^{-2})\),
   uniformly. Thus both the exact count and the comparison signs
   apply along every such sequence.

The three regions together exclude every nonreal or multiple
root at sufficiently large \(n\) and give
\(\operatorname{sgn}(P_{n+h}/P_n')=-\operatorname{sgn}h\)
at every root of \(P_n\). The degrees differ by at most one.
This proves the strict windows including their direction, with
the asserted local uniformity. In particular such shapes have
a neighborhood in \(Z_j\) by the actual fraction theorem.

## The two ends of the shape axis

Near zero, for \(0<\kappa<101/100\), use
[the uniform eventual theorem](above-unit.md) at \(a=1\)
to obtain \(F_j=0\). For very small shapes, the simple-pair
geometry can also be checked directly as follows. Set
\(w=\kappa z,\ y=t\kappa^{j-1}/j!\). The limiting denominator
at \(\kappa=0\) is \(1-z-yz^j\). On bounded complex \(y\)-sets
its minimum zeros remain bounded, since each polynomial has
a finite zero and Rouché gives a finite cover. This argument
bounds the minimum for small shapes too. At large negative
\(y=-h^{-j}\), put \(z=hZ\). The first correction to the simple
roots \(\omega^j=-1\) is
\[
                Z=\omega\big(1-\omega h(1+\kappa/(j+1))/j
                                      +O(h^2)\big).
\]
Thus only the extreme pair of arguments \(\pm\pi/j\) can
minimize there, uniformly down to shape zero. At \(\kappa=0\)
distinct roots of any one modulus for a real negative marking
must be conjugate, by \(|1-z|=|y||z|^j\). The only multiple
root is the positive double one at the fold, from the derivative
of the polynomial. Therefore further minimum classes are also
excluded at small positive shapes. Otherwise take a convergent
sequence of bounded real marks and use the persistence of the
unique simple minimum, the separated pair or the separated
double root. At a double root the two local roots are conjugate
or real positive, with different moduli in the distinct real
case. The dependence of the fold on the shape is analytic at
zero by its nondegenerate equations. This proves the small-end
claim without a compact lower bound on \(a\) independent of
the point under consideration.

At \(j\ge6\) the [large-shape theorem](../../../phase-ten/ordered/finite-shape-nonreal-expansion.md)
gives \(F_j>0\) on the terminal ray. For \(2\le j\le5\)
the [single-cut geometry](../../../phase-ten/ordered/additive-bulk-and-real-shapes.md)
together with the [finite real layer](../../../phase-ten/ordered/critical-cutoff-real-layer.md)
gives the separated fold and the unique simple pair on the cut
at all sufficiently large fixed shapes. In particular there is
no extra contact there. Only a compact shape interval remains.
Take \(B_j\) to consist of the shapes of \(Z_j\) with an extra
minimum there. Its finiteness follows from the contact theorem.

Finally if \(F_j>0\), compact uniform convergence and continuity
give a locally uniform positive lower bound on the fractions
for all sufficiently large \(n\). This completes the alternatives.
The finite-component assertions now follow from the corresponding
result for \(Z_j\). On a compact interval avoiding \(B_j\),
take finitely many neighborhoods covering it. Outside \(Z_j\)
a failure occurs already at the local floor. Inside \(Z_j\)
all windows from the local floor on pass. The maximum of the
finitely many floors therefore suffices, testing through the
last shifted row. The finite Gamma rows on the diagonal have
rational-function coefficients in \(\kappa\) with positive
denominators. Quantifier elimination over the reals proves the
semialgebraic assertion. \(\square\)
