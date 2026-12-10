# An obstruction to cubic-pair differences of a sextic norm

Let \(K=\mathbb F_q\) have characteristic greater than seven, and let \(C=\gamma N_{\mathbb F_{q^6}/K}\circ\ell\) be a rank-four linear norm. Assume any four of its six conjugate forms are independent, and let \(s\) have nonzero projection onto the essential quotient. Choose a \(K\)-frame \(u,v_1,v_2,v_3\) on that quotient with \(u\)-direction \(s\). All directions below are projected onto this quotient.

**Theorem.** There is an explicit homogeneous polynomial \(R_{C,s}(t)\) of degree \(1440\) in the coefficients of the direction \(t\). For \(G=\partial_t C\) with \(G(s)\ne0\), it vanishes whenever \(G=\partial_s D\) for a product \(D\) of two geometric cubic forms. For every characteristic outside a finite set, including characteristics \(101,103,107,109\), this polynomial is nonzero for a nonempty Zariski-open set of rank-four linear maps \(\ell\). For each of those characteristics, and every \(q\ge 16384\) of that characteristic, such maps exist over \(K\) and may occur in actual zero-free centered differences of degree-seven polynomials.

**Corollary.** Suppose \(q\ge16384\), and a degree-at-most-seven Cayley colouring has a proper step \(s\) with centered difference \(\gamma N(\ell+b)\). Assume the rank and independence hypotheses above and \(R_{C,s}\not\equiv0\). Then every proper step with nonzero quotient projection has its projective direction in a \(K\)-hypersurface of degree at most \(1472\). In particular at most \(1472q^2+q+1\) projective quotient directions can occur. This applies to the specified nonempty open set of norm arrangements and frames. The theorem leaves the structure of steps on the hypersurface open.

## A quartic contact test

Use \(v=(v_1,v_2,v_3)\) and integrate \(G\) in \(u\). Write the coefficients of \(u^{6-i}\) in this antiderivative as \(c_{6-i}(v)\) for \(0\le i\le5\). They are known from \(G\), homogeneous of degree \(i\) in \(v\) and linear in \(t\). The undetermined term is a sextic in \(v\) alone. Set \(c=c_6=G(s)/6\). For \(c\ne0\), apply the substitution
\[
 (u,v)\longmapsto(u-c_5(v)/6,cv)
\]
and divide by \(c\). The result is monic with zero \(u^5\) coefficient. Denote the next four coefficients by \(a_2,a_3,a_4,a_5\), so that the polynomial is
\[
 u^6+a_2u^4+a_3u^3+a_4u^2+a_5u+a_6.
\]
For \(a_k\), the contribution of \(c_{6-i}\) is
\[
 \binom{6-i}{k-i}c^{i-1}c_{6-i}(v)(-c_5(v)/6)^{k-i}.
\]
The \(i=0\) term uses \(c^{i-1}c_{6-i}=1\). Hence \(a_k\) for \(k\le5\) is polynomial even where \(c=0\), and homogeneous of degree \(k\) in both \(v\) and \(t\).

If this monic sextic comes from a cubic pair, take both factors monic in \(u\). Their average has no \(u^2\) term, and their half-difference has no \(u^3\) term. Thus the sextic is
\[
 (u^3+Pu+Q)^2-(Lu^2+Mu+N)^2,
\]
where \(P,M\) are quadratic, \(Q,N\) cubic, and \(L\) linear in \(v\). Define
\[
 F=a_2^2/4-a_4,\qquad J=a_2a_3/2-a_5 .
\]
Comparison of coefficients on \(L=0\) gives \(F=M^2\) and \(J=2MN\). In particular if \(L\ne0\), the projective line \(L=0\) has a point where \(M=0\), and there \(F=J=0\). The restriction of \(F\) to that line is a square, including the possibility that it vanishes on the entire line.

For a vector \(v\), let \(w=(F_{v_2}(v),-F_{v_1}(v),0)\), put \(h_k(v)=[z^k]F(v+zw)\), and set \(H=h_3^2-4h_2h_4\). If the selected point is singular for \(F\), then \(w=0\) there. If it has \(v_3=0\), Euler's identity shows that \(w\) is proportional to \(v\), including \(w=0\), and all \(h_k\) vanish there. In the remaining case \(v,w\) span the tangent line to \(F\). This line is \(L=0\), because the square restriction vanishes to order at least two at \(v\). Along it \(F(v+zw)=z^2(\alpha+\beta z)^2\) for some \(\alpha,\beta\), giving \(H=0\). The same conclusion if \(L=0\) identically follows by taking a projective zero of \(M\) on \(v_3=0\), where \(F=M^2\) and \(J=2MN\) hold everywhere. These arguments give a common geometric zero of \(F,J,H\) in every case.

## Degree and a nonzero specialization

The degrees of \(F,J,H\) in \(v\) are \(4,5,20\). Their degrees in \(t\) are \(4,5,32\), since \(h_k\) uses \(k\) factors of \(w\). Define \(R_{C,s}=\operatorname{Res}_{4,5,20}(F,J,H)\), the homogeneous resultant in three variables. Its respective multidegrees in the three coefficient families are \(100,80,20\). Consequently the total degree after substitution is \(4\cdot100+5\cdot80+32\cdot20=1440\), unless the polynomial is identically zero. [Resultant and degree-27 multiplication matrix](https://www.mimuw.edu.pl/~oskar/lecture_14.pdf#page=194)

In the split model set \(C\) equal to the product of
\[
 u,\quad u+v_1,\quad u+v_2,\quad u+v_3,\quad
 u+v_1+2v_2+3v_3,\quad u+4v_1+5v_2+7v_3.
\]
Take \(s=(1,0,0,0)\) and \(t_0=(2,3,5,7)\). The multiplication map
\[
 S_{23}\oplus S_{22}\oplus S_7\longrightarrow S_{27},\quad
 (A,B,D)\longmapsto AF+BJ+DH
\]
has rank 406 over each of \(\mathbb F_{101},\mathbb F_{103},\mathbb F_{107},\mathbb F_{109}\). All four-form determinants are nonzero in each field. Surjectivity implies projective emptiness over the algebraic closure because every degree-27 monomial is in the ideal. The same calculation at \(t=s\), where a grouping of the six planes supplies a cubic pair, has rank 386 in each field. The witness at \(t_0\) also works in characteristic zero and outside a finite set of primes, by lifting any full-rank minor to \(\mathbb Z[1/30]\). [Exact rank replay](check_cubic_pair.py) · [Guarded log](../verification/modular-cubic-pair.log)

Over \(\overline K\) the six linear factors of the universal linear norm range independently, since the scalar extension of \(\mathbb F_{q^6}\) is a product of six copies of \(\overline K\). The specialization therefore proves nonvanishing also for the norm written using an arbitrary fixed \(K\)-basis of \(\mathbb F_{q^6}\). For fixed \(s\) and the chosen frame, consider the condition \(R_{C,s}(t_0)\ne0\). This is one sufficient open condition and has degree \(8640\) in the 24 coordinates of \(\ell\), since the coefficients of \(C/\gamma\) have degree six. The product of the 15 four-form determinants has degree \(60\). Thus fewer than all \(q^{24}\) choices are zeros of the product for \(q>8700\), by the polynomial zero bound on \(K^{24}\). We may take \(\gamma=1\), since multiplying \(C\) by a nonzero scalar scales \(R_{C,s}\) by a nonzero scalar. For any resulting \(\ell\), choose \(b\notin\ell(K^4)\); the affine norm is zero-free. It is a centered difference along \(s\) of a polynomial of degree at most seven. Indeed the centered finite difference in \(u\) is triangular with nonzero diagonal \(1,2,\ldots,7\) when ordered from positive powers to their leading images of degree one less. Inverting coefficient by coefficient preserves the total degree bound.

## Application to proper steps

Combine \(R_{C,s}\) with the [exceptional polar hypersurface of degree at most 32](../../first-edge-separation/cayley/codimension-two-norms.md). For a projected direction off that hypersurface and off the line of \(s\), the [preceding factor analysis](../../two-column-interlacing/cayley/three-quadratic-factors.md) forces its leading sextic \(D\) to be a scalar times a pair of conjugate geometric cubics. The mixed difference gives \(G=\partial_t C=\partial_s D\). If the ambient space is larger than the essential quotient, take a \(K\)-linear section of the quotient containing the original step \(s\). Restriction commutes with \(\partial_s\). If \(D(s)=0\), both cubic factors vanish at that base-field point by conjugacy, so \(\nabla D(s)=0\). By homogeneity \(\nabla G(s)=5\nabla D(s)=0\). Yet the only singularities of a regular polar on the quotient are the triple intersections of the norm planes, which contain no base-field projective point. This proves \(G(s)=6D(s)\ne0\), also ensuring both cubics remain of degree three on the chosen section. The contact test gives \(R_{C,s}(t)=0\). The line of \(s\) itself lies in \(R_{C,s}=0\), since for \(t=s\) one may use \(D=C\) grouped into two cubics. Here \(C(s)\ne0\) follows from the nonzero norm of \(\ell(s)\).

Taking the product of the two hypersurface equations now gives the degree \(1472\) bound. For completeness, a nonzero homogeneous form of degree \(1\le d\le q\) on \(\mathbb P^3(K)\) has at most \(dq^2+q+1\) projective zeros. If a base-field plane is contained in the hypersurface, its linear equation divides the form. On its complement the remaining degree is at most \(d-1\), giving the bound by the affine polynomial zero estimate. If no plane is contained, count incident pairs of zeros and planes. The plane bound \(dq+1\) follows the same way if a line is contained, and otherwise by counting with at most \(d\) zeros per line. Counting in space then gives at most \((dq+1)(q^3+q^2+q+1)/(q^2+q+1)\le dq^2+q+1\), using \(dq+1\le q^2+q+1\). This proves the claimed count for the projected proper steps.
