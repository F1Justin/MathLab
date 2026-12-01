# Six simultaneous conjugate pairs in a Gamma set-partition row

For every real \(\kappa\) in \([7138-10^{-12},7138+10^{-12}]\), the degree-1748 polynomial \(R_{15733,9}^{(\kappa)}\) has at least six **distinct** nonreal conjugate pairs. On each side of this closed interval the positive parameter axis contains zeros of the mark discriminant of total multiplicity at least six.

## Sampling the logarithmic derivative

Let \(P\) be a nonzero real polynomial, \(t_1,\ldots,t_k\) distinct real points off its zeros, and \(L=P'/P\). Form the real symmetric matrix
\[
 K_{ii}=-L'(t_i),\qquad K_{ij}=\frac{L(t_i)-L(t_j)}{t_j-t_i}\quad(i\ne j).
\]
If \(P\) has \(b\) distinct conjugate pairs off the real axis, \(K\) has at most \(b\) negative eigenvalues. When \(k\) is at least the number of distinct roots, \(K\) has exactly \(b\) negative eigenvalues, exactly \(b+a\) positive ones for \(a\) distinct real roots, and all others zero. Only the lower bound for \(b\) is used for the Gamma row.

Indeed, over all distinct complex roots \(\zeta\) with their positive multiplicities \(m_\zeta\),
\[
 K=\sum_\zeta m_\zeta v_\zeta v_\zeta^T,\qquad
 (v_\zeta)_i=(t_i-\zeta)^{-1}.
\]
Each real root gives a positive semidefinite term. Each nonreal pair contributes
\(2m_\zeta(\operatorname{Re}v_\zeta\operatorname{Re}v_\zeta^T-
\operatorname{Im}v_\zeta\operatorname{Im}v_\zeta^T)\).
The restriction to the common orthogonal complement of the \(b\) imaginary columns is positive semidefinite. For the equality statement, the rectangular Cauchy matrix of the \(v_\zeta\)'s has full column rank for \(k\ge a+2b\) by its square Cauchy minor. Its real columns together with the real and imaginary parts of one representative of each nonreal pair are then linearly independent over the reals. Congruence gives the claimed inertia. This is the logarithmic-derivative form of the classical Hermite signature argument. At a single mark it gives the usual Laguerre inequality test. The application here needs only six real marks even though the degree is 1748.

## An interval certificate

In units of \(10^{-6}\), the marks in elimination order are
\[
 -642345,\quad-617205,\quad-632775,\quad-619260,\quad-628530,\quad-630645 .
\]
At every mark the certified coefficient \(F\), a positive multiple of \(P(t_i)\), stays away from zero across the whole shape interval. With the per-mark centered jets \(F,G,H\) and integer center \(c\), the formulae are \(L(t_i)=c+G/F\) and \(-L'(t_i)=(G/F)^2-H/F\). The analytic normalization may differ across marks since the physical slope is reconstructed before taking divided differences. The streamed circle calculation uses radii \(212/25,7109/800\), 16384 Fourier nodes at 160 bits, and explicit bounds on discarded arcs and aliased coefficients. The six no-pivot elimination pivots of \(-K\) exceed respectively
\[
 278000000,\quad244000000,\quad116000000,\quad57000000,\quad50000000,\quad26600000 .
\]
Interval elimination encloses every elimination of a physical matrix for a *single common* shape in the interval. Positive pivots give a negative definite \(K\) throughout. The same sign can be recovered directly from the displayed original matrix by strict diagonal dominance with positive diagonal for \(-K\). Only the Fourier coefficient enclosures and rational choices enter the proof. The scouting grid merely selects locations. [Fourier error proof](finite-shape-test.md) · [Checker](check_gamma_inertia.py) · [All entries, centers and pivots](../verification/gamma-inertia-15733.json)

## Counting collisions without following individual roots

For a real-analytic one-parameter polynomial family of constant degree and nonvanishing leading coefficient, suppose the discriminant is not identically zero. At its regular parameters let \(h\) be the number of nonreal conjugate pairs counted with multiplicity. At a real singular parameter the magnitude of the difference of adjacent regular values of \(h\) is at most the order of the discriminant. To prove it take pairwise disjoint small disks about the distinct roots at the central parameter, stable under conjugation as a collection. Complex-conjugate nonreal disks retain all their roots off the axis on both sides. A real cluster of size \(s\) changes the pair count by at most \(\lfloor s/2\rfloor\). Its local monic factor is analytic by the contour formula for power sums and Newton identities. Centering its root at zero, the nonleading coefficients are \(O(|u|)\) in parameter displacement \(u\). Its roots are \(O(|u|^{1/s})\) by Cauchy's root bound after dilation; its discriminant is \(O(|u|^{s-1})\) from the squared Vandermonde product. Distinct clusters have nonvanishing mutual resultants. Summing \(s-1\) over multiple real clusters proves the assertion. Summing absolute pair-count changes over intervals gives a lower bound for the total discriminant multiplicity.

For the present row both tails of the positive shape axis consist of simple real-rooted polynomials, so the discriminant in \(1/\kappa\) is a nonzero polynomial. The strict definiteness and nonzero mark evaluations persist in an open neighborhood of each endpoint of the certified closed interval. Consequently there are regular points just below and just above that interval with at least six nonreal pairs. Going from the respective all-real tails to those regular points gains at least six pairs on each side. The total positive discriminant multiplicity is therefore at least twelve. The four disjoint transverse boxes and two boundary shapes already give six distinct positive critical values by a different argument. Multiplicity alone leaves their exact number and the topology of the components open. [Two real tails](smaller-disconnected.md) · [Transverse folds](small-row-folds.md) · [Discriminant orders](discriminant-divisors.md)
