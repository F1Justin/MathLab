# Multiple roots have negligible mass, including off the real axis

With the notation of the [angle theorem](gamma-physical.md),
let \(T_n\) be the sum of the multiplicities of all zeros of
\(P_n\) of multiplicity at least two, anywhere in the complex
plane.

**Theorem.** For fixed \(j\ge2\),
\[
                  T_n/d_n\longrightarrow0
\]
uniformly on compact subsets of the positive \((a,\kappa)\)
quadrant. The conclusion includes the Gamma diagonal. Thus one
can use distinct roots, with the same normalization, in the
two restricted weak limits and both fractions.

For related methods, [Sokal, Theorem 1.5](https://arxiv.org/pdf/cond-mat/0012369#page=7)
studies limiting zero sets under a nondegeneracy assumption.
[Biskup et al., Theorem 2.2 and §4.1](https://arxiv.org/pdf/math-ph/0304007#page=26)
use logarithmic derivatives in a Vandermonde argument to bound
multiplicities of partition-function zeros. Here a limiting fixed
pair can split at any rate. It must be treated even when both
limiting logarithmic derivatives vanish.

**Proof.** It suffices to consider \(a_n\to a>0\),
\(\kappa_n\to\kappa>0\). Take an arbitrary subsequence. As in
the [moving parameter proof](gamma-physical.md#weak-convergence-as-the-parameters-move)
extract limits of \(n(\kappa_n-\kappa)\) in the extended real
line and of the powers of the fixed-pair ratios on the unit circle.
Pass also to a weak limit of the measures of the multiple roots
with their full multiplicities divided by \(d_n\). They are tight,
being dominated by the full zero measures. Their limit is dominated
by \(\mu_\kappa\).

## Ordinary points of the limiting support

With a set of \(\mu_\kappa\)-measure zero removed, a point of the
support has just two different simple minimum levels, of one of
the following types.

* Two moving singularities with distinct logarithmic derivatives.
* One moving singularity and one fixed level, with nonzero
  logarithmic derivative for the moving singularity.

Indeed, work on a compact marking disk and bound all minimum
singularities in a larger disk in \(w\). Multiple singularities
give only finitely many markings by the critical-value argument
in the angle theorem. On simple-branch patches, each moving
level has a nonconstant analytic ratio with any different
level by [branch independence](gamma-branch-rigidity.md).
An equality of their moduli with equal logarithmic derivatives
therefore occurs only at isolated points. Three different
levels cannot be tied along an analytic arc by
[the reflected-arc theorem](gamma-branch-rigidity.md#complex-arcs).
The common equality sets are locally semianalytic, so after
removing their isolated points no triple ties remain. This also
follows by parametrizing the equal-modulus curve of a transverse
pair, then using real analyticity. A lone simple level gives a
harmonic potential and has no support in its neighborhood. All
discarded points over a countable patch cover have zero mass
because the limiting measure has no atoms.

There is an extra check in the fixed-level case. Use the function
\(H\) of the angle theorem for the two fixed roots \(w_1,w_2\)
of modulus \(R\). For a finite scaled shape displacement \(b\),
discard the isolated zeros of
\(c_1+\xi e^{bH}c_2\), using the already extracted phase
\(\xi\). This function is not identically zero by the pole
argument there. For infinite scaled displacement, discard instead
points with \(\Re H(t)=0\) on the equal-modulus curve. These too
are locally isolated there. Otherwise complexify an open real
analytic subarc and write \(t^*,v\) for the reflected parameter
and reflected moving root \(w\). The rational function \(H\)
satisfies \(\overline{H(\bar t)}=-H(t)\), so
\[
                   H(t^*)=H(t),\qquad wv=R^2 .
\]
Hence \(t^*\) is algebraic over \(\mathbb C(t)\). The two
nonconstant germs \(w,R^2/w\) are linearly independent modulo
constants over \(\mathbb Q\). Ax gives transcendence degree
at least three for them and their exponentials. But all four
lie in \(\mathbb C(t,t^*,w)\) by the inverse equation, a
field of transcendence degree at most two. This contradiction
proves the assertion.

## Two equations at a multiple root

Suppose multiple roots \(t_n\) approach any of the remaining
points \(t_0\) along the extracted sequence. Use the simple
singularities at \(t_0\), continued with the current shape,
as \(w_{i,n}\), including both members of a fixed pair if present.
Let
\[
 M_n=\max_i|w_{i,n}(t_n)|^{-n},\qquad
 \alpha_i=\lim w_{i,n}(t_n)^{-n}/M_n
\]
after further extraction. The maximum of \(|\alpha_i|\) is one.
The two zero equations divided by \(b_n(a_n) M_n\) and
\(-n b_n(a_n) M_n\) respectively give
\[
 \sum_i \alpha_i c_i(t_0)=0,\qquad
 \sum_i \alpha_i c_i(t_0)\frac{w_i'(t_0)}{w_i(t_0)}=0.            \tag{1}
\]
Here \(c_i\) are the limiting nonzero amplitudes. To justify
differentiation use the holomorphic total remainder
\(P_n/b_n-\sum_i c_{i,n}w_{i,n}^{-n}\) in equation (2) of the
angle theorem on the circle \(|t-t_n|=1/n\). Each normalized
power is bounded there since the logarithmic derivatives are
bounded. Cauchy's estimate makes the differentiated remainder
\(O(M_n)\) before division by \(n M_n\). Amplitude derivatives
are bounded as well.

For two moving roots the determinant in (1) is nonzero. For a
moving root and a fixed level the second equation forces the
moving coefficient to vanish. At finite \(b\) the remaining two
terms cannot cancel since
\(\alpha_2=\xi e^{bH(t_0)}\alpha_1\), at least one has modulus one and the cancellation points have been removed.
At infinite displacement only one of the two fixed continuations
can have nonzero normalized power, since the logarithm of the
modulus ratio has first-order coefficient \(\Re H(t_0)\ne0\).
All cases contradict the maximum being one.

Thus none of these points can belong to the support of the
subsequential multiple-root measure. Its domination by
\(\mu_\kappa\) proves that it vanishes. Compactness gives the
uniform assertion. \(\square\)
