# Exceptional polar directions for Cayley norm differences

Let \(K=\mathbb F_q\), \(d\ge6\), \(r=d-2\), and \(\operatorname{char}K>d+1\). Let \(C=\gamma N_{\mathbb F_{q^d}/K}\circ\ell\), where \(\ell:V\to\mathbb F_{q^d}\) has rank \(r\) and \(\gamma\in K^\times\). Assume that any \(r\) of its conjugate forms are independent on the essential quotient. Projective directions are taken in that quotient.

**Theorem.** The projective directions for which the polar of \(C\) acquires a singular point away from the norm hyperplanes, after closure, lie in a \(K\)-hypersurface of degree at most \(r2^{r-1}\). There are at most \(r2^{r-1}\) such geometric singular points for each nonzero direction. For base-field directions, membership in the hypersurface constructed below is equivalent to having such a point over the algebraic closure. For a sextic norm of rank four the degree bound is 32, for every arrangement satisfying the independence hypothesis.

**Corollary.** Suppose \(d=6\), \(q\ge16384\), \(\deg f\le7\), and a proper step \(s\) has centered difference \(P_s=\gamma N(\ell+b)\) with the rank-four hypothesis above. Every proper step \(t\) whose projection \(\ell(t)\) is nonzero has an irreducible sextic centered difference over \(K\). If its projective direction lies outside the hypersurface of degree at most 32 and \(\ell(t)\notin K\ell(s)\), then its difference is, up to a nonzero scalar, an extension norm of a geometric quadratic or cubic. Its square-free leading form has rank at least four and does not split into linear forms over the algebraic closure.

The exceptional set is a polar discriminant with persistent singularities along the arrangement removed, as in the residual Steinerian construction. The relation pencil below gives a degree and fiber bound in positive characteristic for each arrangement of the stated rank. The [previous norm reconstruction theorem](../../full-height-columns/cayley/rank-four-norm-polars.md) applies at every direction outside this set. [Sanyal, Sturmfels and Vinzant, §2](https://arxiv.org/pdf/1108.2925#page=6)

## The two relations

Over \(\overline K\), use the conjugate coordinates of \(\ell\) to realize its image as an \(r\)-space \(W\subset\overline K^d\). The two-dimensional relation space \(W^\perp\) has the property that restriction to any two coordinates is an isomorphism. Indeed failure at those coordinates would give a nonzero relation on the other \(r\) forms. Choose a relation vector with no zero entries and scale the conjugate coordinates by those entries. In the resulting coordinates we have
\[
 W=\{z:\textstyle\sum_i z_i=\sum_i\lambda_i z_i=0\},\qquad
 W^\perp=\langle (1)_i,(\lambda_i)_i\rangle
\]
with distinct \(\lambda_i\). The form \(C\) is a scalar multiple of \(\prod_i z_i\). For a direction \(a\in W\) its polar off the coordinate hyperplanes is this product times \(\sum_i a_i/z_i\). A point of the torus is singular exactly when \((a_i/z_i^2)_i\in W^\perp\). This condition gives both the vanishing derivative on \(W\) and the zero equation, the latter by pairing with \(z\in W\).

Put \(Q_j(z)=\sum_i\lambda_i^j z_i^2\) for \(j=0,1,2\). The incidence in \(\mathbb P(W)\times\mathbb P^1\) is given by
\[
 \mu Q_0+\nu Q_1=0,\qquad \mu Q_1+\nu Q_2=0,
 \qquad
 [a_i]=[(\mu+\nu\lambda_i)z_i^2].                                      \tag{1}
\]
These are the two conditions for the displayed direction to belong to \(W\). Every nonzero \(z\in W\) has at least three nonzero coordinates. Since \(\mu+\nu\lambda_i\) can vanish at most once, the direction map is defined everywhere on the incidence. Its defining coordinates have bidegree \((2,1)\) and no common zero, so the pullback of the hyperplane bundle is ample. The map has finite fibers, since a positive-dimensional projective fiber would contain a curve on which that ample bundle has degree zero.

For a small arithmetic instance, take \(\lambda_i=0,1,2,3,4,5\) in the split model over \(\mathbb F_{11}\). The point \(z=(1,2,4,1,6,8)\) has \((Q_0,Q_1,Q_2)=(1,8,9)\); the pencil point \([1:4]\) yields the torus direction \([1:9:1:2:7:2]\). Both equations in (1) vanish, and the direction has no zero coordinates.

## Degree and fiber bounds

The projection to \([z]\) lands on \(Q_0Q_2-Q_1^2=0\). This quartic is nonzero on \(W\). Choose a point on three coordinates \(i,j,k\) with respective values \(\lambda_j-\lambda_k,\lambda_k-\lambda_i,\lambda_i-\lambda_j\). The quartic equals \(\sum_{i<j}(\lambda_i-\lambda_j)^2z_i^2z_j^2\), so at that point it is three times the square of the product of the three slopes' differences.

The fiber of the projection to \([z]\) is a point unless all three quadrics vanish. The first quadric is irreducible on \(W\). Its radical is \(W\cap W^\perp\) for the dot product, which has dimension at most one because \((1)_i\) squares to \(d\ne0\). Thus \(Q_0\) has rank at least \(r-1\ge3\). The second quadric is not proportional to it on \(W\), because the ambient diagonal form with entries \(\lambda_i-c\) has rank at least \(d-1\) for every \(c\), and restriction to a codimension-two space costs at most four in rank. The common zero set of the three quadrics therefore has dimension at most \(r-3\) in \(\mathbb P(W)\).

These fiber bounds give dimension at most \(r-2\) for the incidence. Its two equations cut out a complete intersection of that dimension, with class \((2h+k)^2\), where \(h,k\) are the hyperplane classes of the factors. Intersecting with \(r-2\) pulled-back hyperplanes gives length
\[
 \int_{\mathbb P^{r-1}\times\mathbb P^1}(2h+k)^r=r2^{r-1}.
\]
The projective direction image is closed and has dimension \(r-2\), since the map is finite. Its reduced degree is bounded by the intersection length, which counts each component with its multiplicity and its degree over the image. For any fixed image point, choose \(r-2\) hyperplanes through it whose intersection line is contained in no image component. The corresponding finite intersection contains the entire fiber. This proves the uniform fiber bound.

The construction before rescaling sends \(([z],[u])\) to \([(u_i z_i^2)]\) for \([u]\in\mathbb P(W^\perp)\), imposing that the output belongs to \(\mathbb P(W)\). It is equivariant under the Frobenius permutation of the conjugate coordinates, so the reduced image hypersurface descends to \(K\). If a direction has no zero coordinates, every point over it has \(z\) in the torus. In particular the equivalence holds for every nonzero base-field direction, whose conjugates are all nonzero. In rank four the affine polynomial zero bound on one projective chart gives at most \(32q^2+q^2+q+1\) exceptional base-field directions, including the points in its plane at infinity.

## Restriction on competing Cayley differences

In rank four fix a nonzero base-field direction \(a\). The polar has only finitely many singular points. Off the coordinate planes this follows from (1), and on them the only singularities are the twenty triple intersections. At a triple intersection the initial term is the nondegenerate rank-three quadratic from the [pair and triple calculation](../../full-height-columns/cayley/rank-four-norm-polars.md#recover-the-arrangement). At a torus singularity the Hessian, up to a nonzero scalar, is the restriction to \(W\) of the diagonal form with entries \(a_i/z_i^3\). Every diagonal entry is nonzero, so the restricted rank is at least two. Thus every singular point has multiplicity two, and the polar is absolutely irreducible of essential rank four by the same pair and triple calculation.

Suppose a product \(D\) of six geometric linear forms on the original ambient space has a directional derivative equal to this polar. Its factors must be distinct, and the derivative direction evaluates nontrivially on each, since either failure would give a linear factor of the polar. If any three are dependent, their intersection has codimension two and is singular for the derivative. It projects to at least a projective line in the rank-four quotient, contrary to the finite singular locus. Therefore every triple is independent. Evaluating a second derivative on each pair intersection now shows that an invariant direction of the polar annihilates all the factors of \(D\). The pair equations say that the ratios of the invariant-direction evaluations to the original-direction evaluations sum to zero for each pair, so they all vanish. Hence \(D\) uses the same four-dimensional quotient. Four dependent factors of \(D\) would give a projective point of multiplicity at least three on the polar. Thus every four competing factors are independent even on the exceptional hypersurface.

For a proper step \(t\) of nonzero projection, the leading mixed derivative of \(P_s\) equals that of \(P_t\). Its degree is five and it is absolutely irreducible of essential rank four. Consequently \(P_t\) has degree six and its leading sextic is square-free, since a repeated factor of degree at most three would divide the polar. The reducible zero-free possibilities over \(K\) have degree partitions \(2+4\), \(2+2+2\), or \(3+3\). A zero-free quadratic supplies a repeated leading linear factor. In \(3+3\), each zero-free cubic is an affine linear norm from the cubic extension and its three leading forms lie in at most two essential coordinates. This contradicts the triple independence just proved for a split competing sextic. [Factor tests for zero-free differences](../../quartic-colouring/cayley/higher-differences.md#from-local-tests-to-global-degrees)

The absolute-irreducibility point bound of Cafure and Matera gives a base-field zero for an absolutely irreducible sextic at \(q\ge16384\). The remaining Frobenius orbit lengths for an irreducible sextic are two, three and six. The orbit of length six consists of affine linear forms. Outside the exceptional hypersurface a split leading form is determined up to scalar by its polar, so it must be proportional to \(C\). The mixed derivative identity then puts \(\ell(t)\) on the line of \(\ell(s)\). This leaves exactly the two nonlinear factor degrees as possibilities for the indicated proper steps. [Cafure and Matera, Theorem 5.2](https://arxiv.org/abs/math/0405302) · [Previous rank-five reduction](../../row-cones-and-runner-thresholds/cayley/higher-norm-polars.md)
