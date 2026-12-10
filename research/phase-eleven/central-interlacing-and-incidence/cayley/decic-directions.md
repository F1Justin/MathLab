# Exceptional proper directions for decic and higher even norm differences

Let \(d=2e\), \(e\ge4\), and let \(C=\gamma N_{\mathbb F_{q^d}/K}(\ell)\) have rank \(d-1\) over \(K=\mathbb F_q\) in characteristic greater than \(d+1\). Use \(s\) with nonzero quotient projection as the \(u\)-axis on \(W=V/\ker\ell\). Put \(k=\lfloor(e+1)/2\rfloor\) and choose a transverse \(r=(2k+1)\)-dimensional linear coordinate space for \(v\), so the test takes place on the section with coordinates \((u,v)\).

**Proposition.** There is a homogeneous polynomial \(R_{C,s}(t)\) in projected directions, of degree
\[
  \frac{(e+1)(r+1)e^{r-1}}{2}+\mathbf 1_{\{e\ {\rm odd}\}},
\]
which vanishes whenever \(\partial_t C=\partial_s D\) for a product \(D\) of two degree-\(e\) geometric forms. It also vanishes when \((\partial_t C)(s)=0\). Its nonvanishing as a polynomial is established below for the decic case in the stated characteristics.

**Theorem (decic).** For \(d=10\), in every characteristic greater than eleven, the degree-\(375001\) polynomial \(R_{C,s}\) is nonzero for a nonempty Zariski-open set of rank-nine maps \(\ell\). Suppose a polynomial \(f\) of degree at most eleven has a proper step \(s\) giving the affine norm difference above, and \(q-72\sqrt q-5\cdot10^{13/3}>0\). Every proper step with nonzero projection to \(W\) then belongs to \(R_{C,s}=0\). In the nonvanishing cases this gives at most \(375001q^7+q^6+\cdots+1\) projective directions. For \(q>3750019\) the nonvanishing condition is attained by a genuine zero-free centered difference over \(K\).

## An obstruction from the formal square root

Let \(G=\partial_t C\). Integrate its restriction in \(u\), retaining the coefficients \(c_{d-i}(v)\) of \(u^{d-i}\) for \(0\le i\le d-1\). Write \(c=c_d=G(s)/d\). When \(c\ne0\), substitute \((u,v)\mapsto(u-c_{d-1}(v)/d,cv)\) and divide by \(c\). The result is monic and centered, with coefficient \(a_j(v)\) of \(u^{d-j}\) homogeneous of degree \(j\) in both \(t\) and \(v\) for \(1\le j<d\). In fact if \(h=-c_{d-1}(v)/d\), the coefficient is a sum of \(\binom{d-i}{j-i}c^{i-1}c_{d-i}(v)h^{j-i}\), with the \(i=0\) factor \(c^{-1}c_d\) interpreted as one.

Put \(m=e+1\) and define the known polynomial
\[
              J(v)=[w^m]\sqrt{1+\sum_{j=2}^m a_j(v)w^j}.
\]
If the integrated polynomial has two degree-\(e\) factors, normalize each to be monic and write their product as \(A^2-B^2\), with \(A\) monic of degree \(e\) in \(u\) and \(\deg_u B<e\). Write \(B=u^e\sum_{i=1}^e b_i(v)w^i\), where \(w=1/u\). Modulo \((b_1,\ldots,b_k)\) the square of this latter series starts beyond order \(m\), whereas \(u^{-e}A\) has no coefficient of \(w^m\). The square root identity therefore gives \(J=\sum_{i=1}^k b_i h_i\) for homogeneous \(h_i\) of degree \(m-i>0\). The common projective zero set of the \(2k\) equations \(b_i=h_i=0\) in \(\mathbb P^{2k}\) is nonempty over the algebraic closure, and \(J\) is singular there. This proves the vanishing of its discriminant in any competing two-factor case with \(c\ne0\). Restricting from an ambient \(V\) larger than the quotient is allowed by taking a linear lift of the chosen section that contains \(s\). Monicity after restriction when \(c\ne0\) ensures that both geometric factors keep their degree in \(u\).

## Dividing out the centering factor

Let \(M=r(m-1)^{r-1}\) be the degree in coefficients of the homogeneous discriminant \(\Delta=\operatorname{Disc}_v(J)\), obtained by taking the resultant of the partial derivatives. The relative weight under a linear change of the \(r\) variables is \(m(m-1)^{r-1}\), as follows from the determinant transformation law and homogeneity under a common scalar. Thus the raw degree in \(t\) is \(mM\).

Take the raw coefficients as independent first. At the generic point of \(c=0\), use the linear form \(h\) as one coordinate. Adjoin \(\xi\) with \(c=\xi^2\) and replace \(h\) by \(\xi y_1\) in the new coordinates. The displayed binomial formula shows that every term of \(a_j\) has weight at least \(j\) under weights two on \(c\) and one on \(h\). The coefficient \(J\) is weighted homogeneous of total weight \(m\) in the \(a_j\) with weights \(j\). Its substituted polynomial is therefore \(\xi^m J^\#\) with regular coefficients. The discriminant transformation and scalar homogeneity give
\[
 \nu_\xi(\Delta)\ \ge\ mM-m(m-1)^{r-1}=m(r-1)(m-1)^{r-1}.
\]
This lower bound is even. If \(m\) is odd, every monomial of weight \(m\) has an odd positive power of \(y_1\), so \(J^\#\bmod\xi\) has a linear factor and is singular. Then the lower bound for \(\nu_\xi(\Delta)\) increases by at least one, and evenness of the valuation in the original coefficient ring increases the power of \(c\) by one. Dividing by these universal powers of \(c\) and multiplying the quotient by \(c\) gives \(R_{C,s}\) of the stated degree. For \(d=10\) one removes \(c^{281250}\) from the original degree \(656250\), giving \(375001\) after multiplication. [Degree of the discriminant](https://math.mit.edu/~poonen/papers/discriminant.pdf)

## A nonzero decic specialization

Over the algebraic closure, on a frame \((u,v,w_0)\) with \(\dim v=7\), take \(C=(u+w_0)\prod_{i=1}^9(u+x_i(v))\) and \(t=\partial/\partial w_0\). The \(x_i\) identify the \(v\)-space with a linear hyperplane inside \(\sum x_i=0\). On \(w_0=0\) the monic antiderivative has centered coefficients \(a_j=10e_j/(10-j)\), up to a common nonzero scaling of the \(x_i\). For \(p_i=\sum x_j^i\), Newton's identities show that \(J\) is proportional to
\[
 P=p_6-\frac7{16}p_2p_4-\frac{29}{147}p_3^2+\frac{43}{1024}p_2^3 .
\]
It suffices to show that the singular locus of \(P\) on the projective trace-zero hyperplane is finite. A general hyperplane then avoids those singularities and is transverse at the smooth points, giving a smooth test in \(\mathbb P^6\).

At a singular point, the coordinates are roots of one quintic
\[
 X^5-\frac7{24}p_2X^3-\frac{29}{147}p_3X^2+
       \left(-\frac7{48}p_4+\frac{43}{1024}p_2^2\right)X-\frac{\lambda}{6}.
\]
For at most two coordinate values the weighted trace-zero condition already leaves only finitely many projective points. For three values, the remaining two roots of this quintic have determined sum and product, by the first and second Newton sums. The third and fourth Newton sums become a cubic and a quartic in the three used values on their weighted trace-zero plane. For four distinct values, the fifth root is the negative unweighted sum of those values. For five distinct values the unweighted trace condition is a second independent linear condition, since their positive multiplicities sum to nine and cannot all agree. In the four- and five-value cases the second and third Newton sums give a quadratic \(Q\) and cubic \(B\) on a three-variable linear space. These conditions use the sums over all five quintic roots with multiplicity. The second, third and fourth sums are \(7p_2/12\), \(29p_3/49\), and \(7p_4/12+5p_2^2/2304\).

The exact check treats all 18 multiplicity partitions with three, four or five parts at once over the rationals. Its denominators have prime factors at most eleven. At three values it computes a gcd of numerators of grid evaluations of the binary cubic and quartic. Each prime greater than eleven which makes both polynomials zero would divide this gcd. At four and five values, it computes nonzero minors of the grid-evaluated map \((H_2,H_1)\mapsto QH_2+BH_1\), where \(H_j\) is a homogeneous ternary form of degree \(j\). A rank-nine minor proves injectivity, hence that \(Q\) and \(B\) have no common factor. A common factor of degree \(a\ge1\) would give the nonzero kernel vector \((B/\gcd(Q,B),-Q/\gcd(Q,B))\) multiplied by any form of degree \(a-1\). In every case the gcd of the nonzero certificates after removing primes at most eleven is one. Thus the binary intersection and the ternary intersections are finite over the algebraic closure in every characteristic greater than eleven. [Exact checker](check_decic_signal.py) · [Replay](../verification/decic-signal.jsonl)

## Application over the finite field

The preceding specialization proves the nonzero universal claim after extending scalars: over the algebraic closure a universal affine linear norm has independently varying conjugate linear forms. For its leading homogeneous norm the degrees in the coefficients of \(\ell\) are ten times the degrees in \(t\). Multiplying the nonzero specialization at the fixed \(w_0\)-direction by any nonzero nine-row minor gives a nonzero polynomial of degree at most \(10\cdot375001+9=3750019\) in the \(90\) map entries. For \(q\) above this bound the affine grid zero estimate supplies a rank-nine map with \(R_{C,s}\not\equiv0\). Choose the affine offset \(b\) outside the image of \(\ell\). The resulting affine norm is zero-free and is realized as a centered difference by triangular integration in \(u\), whose diagonal coefficients \(1,\dots,11\) are invertible.

The [two-factor reduction](three-or-more-factors.md) applies to every proper step projecting off \(K\ell(s)\), giving the two quintic factors required by the proposition. Projected steps on the line also pass the polynomial zero test because \(\partial_s C\) has \(C\) itself as a split antiderivative, which can be grouped into two quintics in the section. The standard finite-field projective hypersurface bound gives the claimed count when the test polynomial is nonzero. [Projective bound argument](../../fixed-columns-and-octic-colouring/cayley/octic-norm-directions.md#exhausting-the-proper-difference-types)
