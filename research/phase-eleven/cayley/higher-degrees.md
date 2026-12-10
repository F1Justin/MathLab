# Higher-degree Cayley colouring beyond the plane

The [planar classification](plane-degree.md) fixes the least degree in dimension two. The next classification is the possible appearance of quartic obstructions in dimensions three and above in the fields where all cubic colourings linearize. The algebraic reduction for quartics uses a field-size bound independent of dimension. The monomial criterion gives constructions at higher prescribed degrees.

## The exact local quartic test over large fields

For \(K=\mathbb F_q\) with \(q\ge729\) and characteristic greater than three, let \(f:K^m\to K\) be represented by a polynomial of degree at most four. For a step \(s\), define \(P_s(x)=f(x+s/2)-f(x-s/2)\). If \(P_s\) has degree three, it avoids zero if and only if
\[
                   P_s(x)=a N_{K_3/K}(\ell(x)+b),
     \quad a\in K^*,\quad K_3=\mathbb F_{q^3},\quad b\notin\ell(K^m),
                                                                    \tag{1}
\]
for a nonzero \(K\)-linear map \(\ell:K^m\to K_3\). In particular \(\ell\) has rank at most two. For rank two the leading cubic specifies its three homogeneous factors up to scaling and conjugation. After one choice of scaling and conjugation, the quadratic coefficient determines at most one admissible \(b\), which can be found by matching coefficients over \(K\). The linear term and constant then give direct equalities to test.

To prove this, a reducible cubic over \(K\) has a \(K\)-linear affine factor and a zero. An absolutely irreducible cubic in \(m\ge2\) variables has at least \(q^{m-2}(q-2\sqrt q-5\cdot3^{13/3})>0\) rational points by the Cafure–Matera hypersurface bound. The numerical inequality holds at 729 and increases thereafter, using \(3^{1/3}<3/2\). Absolute irreducibility is already impossible for a univariate cubic. An irreducible but geometrically reducible cubic is, up to scalar, the norm of an affine form over \(K_3\), by its Frobenius orbit. The norm can vanish exactly when \(\ell(x)+b=0\), giving (1) and the rank condition. [Cafure and Matera](https://arxiv.org/abs/math/0405302)

In rank two write the three homogeneous factors as \(\ell_i\), indexed by Frobenius conjugation. They are distinct projective forms, as proportionality of any two would propagate to all three and force rank one. The three products \(\prod_{j\ne i}\ell_j\) are independent binary quadratics: on the zero direction of \(\ell_i\) the other two products vanish, and this product survives. The norm's quadratic term is the linear combination of these products with coefficients equal to the conjugates of \(b\) times \(a\). It therefore gives the claimed unique affine parameter test. Rank one reduces to a zero-free univariate cubic, and steps with lower difference degree permit the elementary quadratic, affine or constant tests. For a quadratic difference use completion of the square: its linear part must vanish on the quadratic radical and its quadratic rank must be at most one, since a nonsingular binary quadratic represents every field value. At rank one one asks whether the resulting univariate quadratic has a root.

For an arbitrary quartic, its homogeneous degree-four part supplies the pencil of derivatives \(s\mapsto\partial_s f_4\). A potential obstruction requires the good directions from (1) and the lower-degree cases to meet every projective hyperplane. This is now a test of derivative factorization, coefficient compatibility, and a finite incidence condition. In dimension two the same logic used only the slope lines and the geometry of plane cubics, allowing the exact small-field classification. In dimensions three and four the next target is the compatibility of rank-two norm slices under equality of the mixed derivatives. To test a proposed example, enumerate its good directions by (1), then certify coverage of all dual hyperplanes over the base field. To prove linearization, it suffices to exhibit one avoided hyperplane for every compatible collection of slices. For \(q<729\) the point-count cutoff alone gives no such local reduction; plane sections and exact field arithmetic can handle those cases separately.

## An effective higher-monomial family

**Theorem.** Let \(q\) and \(d\ge3\) be odd, with \(\operatorname{char}K\nmid d\) and \(\gcd(d,q-1)=1\). Set \(g=\gcd(d-1,q-1)\). If
\[
                         q-(g-1)(d-2)\sqrt q> g+2,                     \tag{2}
\]
then \(y+x^d\) gives a proper \(q\)-colouring of a Cayley graph on \(K^2\) of chromatic number \(q\) with no linear colouring. This is an explicit criterion for each odd degree and field, and the exact coset test below also works in fields below the bound.

For \(h(x)=x^d\), write \(P(z)=(z+1/2)^d-(z-1/2)^d\). The nonzero-increment slope sets are \(D_a(h)=a^{d-1}P(K)\). Since \(x^d\) is a permutation, \(P(K)\) does not contain zero. Thus a common slope exists precisely when \(P(K)\) contains an entire coset of \(H=(K^*)^{d-1}\). This is an exact finite test, using just one difference polynomial.

The polynomial \(P\) has degree \(d-1\) and has \(d-1\) distinct geometric roots, one for each nontrivial \(d\)-th root of unity via \((z+1/2)/(z-1/2)\). It is even. For any coset \(C\) of \(H\), the number of inputs \(z\) with \(P(z)\in C\) is at most \([q+(g-1)(d-2)\sqrt q]/g\), by the character indicator of the coset and the multiplicative Weil bound applied to the squarefree \(P\). If that coset were contained in the image, evenness would require at least \(2(q-1)/g-1\) inputs, as each value uses an opposite pair except possibly the one from zero. Condition (2) makes the upper bound strictly smaller than that count. Hence no slope is common to all increments, and the [graph-of-a-function construction](plane-degree.md#quintic-witnesses) applies. [Lidl and Niederreiter, Theorem 5.41](https://www.cambridge.org/core/books/abs/finite-fields/exponential-sums/60D3D9DC74D98A5DF17D7BF9D2019B34)

For univariate degree four in characteristic greater than three, a translation removes the cubic term. Evaluating the resulting quartic difference at the midpoint gives one common slope. The next classification is which coprime odd exponents have an inhabited slope coset in the finite fields below (2), and what happens for coupled quartic and quintic forms in dimensions above two.
