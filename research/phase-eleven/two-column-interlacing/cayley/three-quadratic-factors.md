# Excluding cubic-extension norms of quadratics from a regular sextic interaction

Let \(K=\mathbb F_q\) have characteristic greater than seven. Let \(C=\gamma N_{\mathbb F_{q^6}/K}\circ\ell\) have rank four with every four conjugate forms independent. A direction \(t\) has nonzero projection and its polar \(G=\partial_t C\) is smooth away from the six norm planes, as it is outside the [degree-at-most-32 exceptional hypersurface](../../first-edge-separation/cayley/codimension-two-norms.md).

**Theorem.** Suppose \(D=\gamma' N_{\mathbb F_{q^3}/K}(Q)\), with \(Q\) a homogeneous quadratic, satisfies \(\partial_s D=G\) for a base-field direction \(s\). Then \(D\) is proportional to \(C\). The three conjugate quadratics are proportional, in some order, to the three opposite-pair products \(L_iL_{i+3}\), \(i=0,1,2\), of the norm planes.

**Corollary.** In a degree-at-most-seven Cayley colouring over \(q\ge16384\), suppose a proper step \(s\) has a rank-four affine linear sextic norm difference with the stated independence. For a proper step \(t\) whose quotient projection is off the line of \(s\) and outside the exceptional hypersurface, its centered difference must be, up to scalar, a norm from the quadratic extension of an absolutely irreducible cubic. Its leading sextic is square-free, has essential rank at least four, and does not split into linear forms over the algebraic closure.

## Eight singular points

Work over \(\overline K\) and denote the original ambient dimension by \(m\). On the essential projective space \(\mathbb P^3\) the singularities of \(G\) are exactly the twenty triple intersections of the \(L_i=0\), each with a quadratic initial form of rank three. In the original ambient space the singular locus is their union of linear lifts through the kernel of \(\ell\), each of dimension \(m-4\). [Polar singularities](../../full-height-columns/cayley/rank-four-norm-polars.md#recover-the-arrangement)

Write \(Q_0,Q_1,Q_2\) for the conjugate quadratics of \(D\). Their common zero set is contained in the singular locus of \(G\) by differentiation of the product. Each component of the common zero set has dimension at least \(m-4\) and hence equals one of the lifted spaces. At a point of such a space with nonzero quotient, the leading quadratic Taylor term of \(G\) in the displacements is a linear combination of the products of pairs of \(dQ_i\). Its rank three forces those three differentials to be independent. The three quadratics therefore give a generically reduced complete intersection of codimension three. Its ideal is radical because the complete intersection has no embedded components and is reduced at each generic point.

In fact all three \(Q_i\) are supported on the essential quotient. In coordinates \(x,y\) with \(y\) along the kernel, any \(Q_i\) vanishes on the full kernel and therefore has no pure \(y\) term. Every coefficient of a mixed \(y\) term is a linear form in \(x\) vanishing at all the selected nodes. These nodes span the quotient, since otherwise the radical ideal of the lifted union would contain a nonzero linear form. The ideal is generated in degree two. Thus the mixed coefficients vanish as well. We now have a reduced complete intersection of three quadratics in \(\mathbb P^3\), of length eight.

Frobenius shifts the labels \(0,\ldots,5\) cyclically, so the selected set of eight nodes is a union of its orbits. The four orbits of triples are represented by
\[
 \{0,2,4\},\quad \{0,1,2\},\quad \{0,1,3\},\quad \{0,1,4\},
\]
with lengths \(2,6,6,6\). The selected eight include the two alternating triples and one of the length-six orbits. In either of the last two orbits each consecutive plane pair occurs in one triple, and it occurs in neither alternating triple. Every plane contains four of the selected nodes by cyclic symmetry. Therefore the union of two consecutive planes contains seven of the eight nodes. Its equation is a quadric, contradicting Cayley–Bacharach for the reduced three-quadric complete intersection. [Cayley–Bacharach for complete intersections](https://www.numdam.org/item/AST_1993__218__187_0.pdf#page=11)

The remaining eight triples select one plane in each of the opposite pairs. Set \(X=L_0L_3,\ Y=L_1L_4,\ Z=L_2L_5\). The three pair products cut out precisely those eight points and intersect transversely there. Their span is the space of all quadratics vanishing on the eight points. Thus \(Q_0,Q_1,Q_2\) are independent linear combinations of \(X,Y,Z\), and \(D=F(X,Y,Z)\) for a product \(F\) of three independent linear factors in these symbols, up to a scalar.

## The polar identity on an opposite line

Restrict \(\partial_s F(X,Y,Z)=\partial_t(\gamma XYZ)\) to the line \(L_0=L_3=0\). Both \(X\) and its two directional derivatives vanish there. Put \(S_Y=\partial_sY,S_Z=\partial_sZ\) on the line. The identity reduces to
\[
 S_Y F_Y(0,Y,Z)+S_Z F_Z(0,Y,Z)=0.                                    \tag{1}
\]
The direction \(s\) has nonzero projection because \(D\) uses only the quotient and \(G\ne0\). Both \(S_Y,S_Z\) are nonzero sections on the line. Each comes from its own opposite pair, whose two restricted forms are independent, and the corresponding evaluations of \(s\) are nonzero conjugates of \(\ell(s)\). The binary quadratics \(Y,Z\) have disjoint root sets, so \(Y/Z\) has degree two on the line.

If \(S_Y,S_Z\) are independent and both formal partials in (1) are nonzero, their quotient expresses the degree-one function \(S_Y/S_Z\) as a rational function of the degree-two map \(Y/Z\). This is impossible by multiplication of degrees. If one partial vanishes, so does the other by (1) and the injectivity of substitution on forms in \(Y,Z\). Thus in the independent case \(F(0,Y,Z)=0\).

If the sections are proportional, (1) is a nonzero directional derivative of the binary cubic \(F(0,Y,Z)\). Its vanishing makes that cubic a scalar multiple of a cube of a linear form, or zero. If none of the three restrictions of the factors vanishes identically, their span is two-dimensional because the original factors are independent. The product then cannot be a cube. Thus \(F(0,Y,Z)=0\) in this case as well.

It follows that one of the conjugate quadratics is proportional to \(X\). Frobenius permutes \(X,Y,Z\) cyclically, forcing the remaining two factors to be \(Y,Z\) up to scalars. This gives \(D\) proportional to \(C\). The proportionality scalar belongs to \(K\) because both forms are defined over \(K\).

## The remaining nonlinear factor degree

For proper steps, apply the theorem to the leading mixed difference \(\partial_t C=\partial_s D\). If \(D\) is proportional to \(C\), the identity forces \(\ell(t)\) to be proportional to \(\ell(s)\), since the essential rank-four norm has no other invariant directions. The previous classification excludes reducible sextic differences on nonzero quotient directions and split leading forms off this line when the polar is regular. Of the two nonlinear orbit lengths left there, the theorem excludes three conjugate quadratics. Consequently only two conjugate cubics remain. [Irreducibility and the orbit-length alternatives](../../first-edge-separation/cayley/codimension-two-norms.md#restriction-on-competing-cayley-differences)
