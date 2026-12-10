# The least obstructing degree for finite-field Cayley graphs in the plane

Let \(K=\mathbb F_q\). A symmetric set \(S\subset K^2\setminus\{0\}\) defines the Cayley graph with edge increments in \(S\). A polynomial colouring is a map \(f:K^2\to K\) such that \(f(x+s)\ne f(x)\) for every \(x\) and \(s\in S\). Its degree is the least total degree of a polynomial representing the map. Define \(d_2(q)\) to be the least degree of a proper polynomial colouring on such a graph without a proper \(K\)-linear colouring. Use \(d_2(q)=\infty\) if no such graph exists.

**Theorem.** The exact values are

| Field | \(d_2(q)\) |
|---|---:|
| \(q=2,3,5\) | \(\infty\) |
| \(\operatorname{char}K=2,\ q>2\) | 2 |
| \(\operatorname{char}K=3,\ q>3\), or \(\operatorname{char}K>3,\ q>5,\ q\equiv2\pmod3\) | 3 |
| \(\operatorname{char}K>3,\ q\equiv1\pmod3\) | 5 |

Every finite entry is attained by a graph of chromatic number exactly \(q\). In particular, degree four introduces no additional obstructing fields in dimension two. Every finite-order field admits an exact answer in this dimension.

The [cubic classification](../../../papers/editions/cubic-cayley/cubic-cayley.tex) gives the degree-two and degree-three entries and handles arbitrary colourings over \(\mathbb F_2,\mathbb F_3\). It also gives the graph-of-a-function reduction used below. We prove three additional assertions: the unrestricted \(\mathbb F_5\) plane, the quartic lower bound, and matching quintic witnesses.

## Five colours over \(\mathbb F_5\)

A proper linear colouring exists exactly when some direction (a one-dimensional subspace) misses \(S\). Suppose instead that \(S\) meets all six directions. Every independent set of size at least five would contain a five-set \(A\). In each direction, the difference set \(A-A\) can use at most one pair \(\{v,-v\}\) of the two available pairs of nonzero vectors, because one pair belongs to \(S\). No three points of \(A\) are collinear. Indeed the graph on a line with precisely one difference pair is a 5-cycle and has no triangle.

Each direction accounts for zero, one or two unordered pairs of points from \(A\). When a direction accounts for two, their pairs are disjoint and, after choosing their orientations, have identical directed differences. The four endpoints therefore form a nondegenerate parallelogram. Each parallelogram accounts for exactly two doubled directions, and each doubled direction specifies its parallelogram. Among ten unordered pairs in six directions there are at least four doubled directions and at most five. Thus there must be exactly four doubled directions and two parallelograms. The parallelograms share three points. Given a noncollinear triple \(A_1,A_2,A_3\), the three possible completions have the form \(A_i+A_j-A_k\). Any two completions have a point of the original triple as their midpoint. This contradicts the absence of a collinear triple. A five-colouring of the 25 vertices would give an independent class of size at least five, so \(S\) must miss a direction. This argument applies to every colouring as a function.

## A zero-free cubic in two variables

Let \(P\in K[X,Y]\) be a cubic without an affine \(K\)-zero, and suppose \(q\ge7\). Its leading homogeneous cubic is \(C\).

1. If \(P\) is reducible over \(K\), it has an affine linear factor and hence a zero. Thus it is irreducible. If it is not geometrically irreducible, it is a scalar times the product of three conjugate affine linear forms. Irreducibility and degree three give this via the Frobenius action on the factors, which is transitive. At a \(K\)-rational projective zero of \(C\) all three homogeneous linear factors vanish. In two variables this forces them to be proportional; \(C\) is then a scalar times the cube of a \(K\)-linear form \(\ell\), and \(P\) depends only on \(\ell(X,Y)\). Otherwise \(C\) has no rational projective zero.
2. If the projective closure is geometrically irreducible and singular, its normalization has genus zero and hence \(q+1\) rational points by the Weil bound. At most three points on the normalization lie over the line at infinity, by the degree of the pulled-back line divisor. Therefore an affine rational point exists.
3. If the projective closure is smooth, the Hasse bound gives at least \(q+1-2\sqrt q\) rational points. At most three can be at infinity. For \(q\ge11\) this precludes a zero-free affine polynomial. Over \(\mathbb F_7\) there must be three **distinct** rational infinity points if no affine point exists.

Thus for \(q\ge11\) a rational projective zero of \(C\) forces the pure-cube case with univariate dependence. For \(q=7\) it forces this case or three distinct rational projective zeros. These statements use the usual genus and point bounds for plane cubics. [Cubic hypersurfaces over finite fields, §2.6](https://www.math.ens.psl.eu/~debarre/CIMPA2015i.pdf)

## Quartic rigidity in the plane

Let \(q=7\) or \(q\ge11\), with characteristic greater than three. Assume \(S\) meets every direction and that \(f=F+T+B+L+c\), decomposed into homogeneous degrees \(4,3,2,1,0\), properly colours the graph. If \(F=0\), the existing cubic classification applies in the fields at issue. Otherwise, for any step \(s\), the centered difference \(f(x+s/2)-f(x-s/2)\) has leading cubic \(\partial_s F(x)\) when that cubic is nonzero. Its quadratic part is \(\partial_s T(x)\). The root types in the preceding lemma apply to the leading derivative in **every** direction with nonzero derivative, since one can choose a step on that direction and rescaling the derivative preserves its root type.

Suppose first that \(s\mapsto\partial_s F\) has rank one. Its kernel is a line. Choose coordinates with that line given by the second coordinate direction. Vanishing of the second partial derivative implies \(F=A\ell^4\), using characteristic greater than four. The steps with \(\ell(s)\ne0\) span the plane. For each of them the leading cubic is a pure cube. The lemma forces its centered difference to depend only on \(\ell(x)\), so \(\partial_s T\) is a multiple of \(\ell^2\). Applying this to two independent steps gives \(T=C\ell^3\). A translation in \(\ell\) removes the entire cubic part.

Suppose next that the derivative map has rank two. Its image is a pencil of binary cubics. There are at most two pure-cube directions in the pencil, as any three distinct cubes of binary linear forms are linearly independent in this characteristic. For example send two of the three forms to \(X,Y\), and the third cube then has a nonzero mixed coefficient.

- For \(q\ge11\), at each rational projective \(x\) the linear equation \(\partial_sF(x)=0\) has a nonzero solution \(s\). The corresponding cubic is nonzero and must be a pure cube. Each pure cube has only one projective zero. This demands at least \(q+1\) pure cubes, which is impossible.
- For \(q=7\), the two partial derivatives cannot vanish at a common rational projective point. Such a point would be a repeated root of \(F\). If its multiplicity is at least three, every cubic in the pencil has that point as a repeated root, and the lemma would force every cubic to be a multiple of the same pure cube. If the multiplicity is exactly two, put the root at \(X=0\) and write \(F=X^2(aY^2+bXY+cX^2)\) with \(a\ne0\). Then \(\partial_Y F=X^2(2aY+bX)\) has a double root and a different simple root, excluded by the lemma. Consequently each of the eight rational projective points lies in exactly one pencil member. Those members have either zero, one (the pure cubes), or three rational roots. With at most two pure cubes, the only decomposition of eight is \(8=3\cdot2+2\). Let \(s_1,s_2\) be the two pure-cube directions and \(\ell_1,\ell_2\) their forms. The equality \(\partial_{s_2}\partial_{s_1}F=\partial_{s_1}\partial_{s_2}F\) forces \(\ell_i(s_j)=0\) for \(i\ne j\), since \(\ell_1^2,\ell_2^2\) are independent. Thus \(F=A_1\ell_1^4+A_2\ell_2^4\) with nonzero coefficients. The two actual steps along \(s_1,s_2\) have zero-free centered differences depending only on \(\ell_1,\ell_2\), respectively. Their quadratic parts force \(T=C_1\ell_1^3+C_2\ell_2^3\). Independent translations in the two coordinates remove \(T\).

After the translation, the colouring has the form \(F+B+L_*+c_*\) with no cubic part. Its difference between \(s/2\) and \(-s/2\) is \(L_*(s)\). Properness makes this nonzero for every step, giving a proper linear colouring. This contradicts the assumption that \(S\) meets every direction. Together with the cubic theorem this proves the lower bound \(d_2(q)\ge5\) in the last row of the table.

## Quintic witnesses

For a univariate map \(h:K\to K\), let \(D_a(h)=\{(h(x+a)-h(x))/a:x\in K\}\) for \(a\ne0\). On \(K^2\) take \(f(x,y)=y+h(x)\) and every nonzero step satisfying \(f(x+a,y+b)\ne f(x,y)\) at all points. Vertical lines are cliques of size \(q\), so this graph has chromatic number exactly \(q\). A proper linear functional, normalized by its nonzero vertical coefficient, is \(y+cx\). It exists exactly when \(c\in\bigcap_{a\ne0}D_a(h)\). [Cubic construction and normalization](../../../papers/editions/cubic-cayley/cubic-cayley.tex)

In characteristic five with \(q>5\), take \(h=x^5\). The slopes at \(a\) are the singleton \(\{a^4\}\); some \(a\) has \(a^4\ne1\), proving the obstruction. Over the three remaining small fields use the following slope sets. Only the listed increments are needed to make the intersection empty.

| \(q\) | \(h\) | \(a\) and \(D_a(h)\) |
|---:|---|---|
| 7 | \(x^5\) | \(1:\{1,3,4\}\), \(2:\{1,2,6\}\), \(3:\{2,4,5\}\) |
| 13 | \(x^5+x^3\) | \(2:\{2,4,7,8\}\), \(5:\{0,3,10,11,12\}\) |
| 19 | \(x^5+x^3\) | \(2:\{1,2,8,9,11,13,15\}\), \(7:\{2,3,4,7,9,14,18\}\), \(8:\{3,4,5,6,10,15,16,18\}\) |

Now assume \(\operatorname{char}K>5\) and \(q\ge29\). Use \(h=x^5+x^3\). In the midpoint coordinate \(z=x+a/2\) the equation for slope \(c\) is
\[
 5z^4+(5a^2/2+3)z^2+a^4/16+a^2/4-c=0.
\]
Its discriminant as a quadratic in \(z^2\) is \(G_c(a)=5(a^2+1)^2+4+20c\). If \(c\) belongs to every slope set, \(G_c(a)\) is a square or zero for all nonzero \(a\). For squarefree \(G_c\), writing \(\chi\) for the quadratic character with \(\chi(0)=0\), this forces \(\sum_a\chi(G_c(a))\ge q-6>3\sqrt q\). The Weil character-sum bound is at most \(3\sqrt q\) in absolute value, a contradiction. The only exceptional parameters are \(c=-9/20\) and \(c=-1/5\), found by testing the roots of \(G_c'=20a(a^2+1)\). In the first case \(G_c=5a^2(a^2+2)\); the sum over \(a\ne0\) has absolute value at most two because \(\sum_a\chi(a^2+2)=-1\). This excludes universal square values. In the second case \(G_c=5(a^2+1)^2\); if \(5\) is a nonsquare, it is excluded immediately.

For the remaining case choose \(\eta^2=5\). Put \(t=a^2\). The two possible values of \(z^2\) are
\[
 L_\pm(t)=\frac{-5\pm2\eta}{20}\,t+\frac{-3\pm\eta}{10}.
\]
The three linear factors \(t,L_+(t),L_-(t)\) have distinct roots and nonzero leading coefficients. Their constants for \(L_\pm\) are nonzero and the determinant of their two coefficient pairs is \(-\eta/100\ne0\). The count of \(t\) with \(\chi(t)=1,\ \chi(L_+(t))=\chi(L_-(t))=-1\) is positive. Expand \((1+\chi(t))(1-\chi(L_+))(1-\chi(L_-))\) and sum over \(K\). Single-character terms sum to zero, the three double terms have absolute values one by the quadratic character identity, and the triple term has absolute value at most \(2\sqrt q\) by Weil. Remove the three zero points, at a cost at most twelve. The desired count is at least \((q-15-2\sqrt q)/8>0\). A square root \(a\) of such a \(t\) excludes both quadratic solutions for \(z^2\), so \(c\) misses that increment. This completes the quintic witnesses and the classification.

The standard character bound used here is \(\big|\sum_x\chi(P(x))\big|\le(d-1)\sqrt q\) for a squarefree polynomial of degree \(d\). The quadratic identity also follows by counting \(u^2-v^2=w\) for nonzero \(w\), since \(u-v,u+v\) are invertible linear coordinates. [Lidl and Niederreiter, Theorem 5.41](https://www.cambridge.org/core/books/abs/finite-fields/exponential-sums/60D3D9DC74D98A5DF17D7BF9D2019B34)
