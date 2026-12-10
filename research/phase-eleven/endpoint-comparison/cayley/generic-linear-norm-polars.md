# Recovering general-position linear norms of arbitrary degree

Let \(K=\mathbb F_q\) have characteristic greater than \(d+1\). Let \(\ell:V\to\mathbb F_{q^d}\) be \(K\)-linear of rank \(r\ge5\), and let \(L_1,\ldots,L_d\) denote its conjugate forms after scalar extension to \(\overline K\). Assume any five of the forms are independent. Put \(C=\lambda N_{\mathbb F_{q^d}/K}(\ell)\), with \(\lambda\in K^\times\).

**Theorem.** For every \(t\in V(K)\) with \(\ell(t)\ne0\), the polar \(\partial_t C\) has essential rank \(r\), is absolutely irreducible, and determines the arrangement of the \(d\) hyperplanes \(L_i=0\). In particular it determines \(C\) up to scalar. There is no requirement that \(r\) be close to \(d\).

**Cayley consequence.** Suppose a proper step \(s\) of a polynomial of degree at most \(d+1\) has leading difference \(C_s=C\) of this type. Two steps in this class with nonzero common mixed derivative have the same norm hyperplanes and proportional projections to their essential quotient. If the proper steps span \(V\), at least \(r-1\) independent projected directions must come from other classes. Their leading differences must have essential rank at least \(r\), and their leading forms must be square-free over \(\overline K\).

The argument below uses the singular linear subspaces of the polar, even if the singular locus contains other components of higher dimension. This removes the rank-\((d-1)\) hypothesis of the [previous high-degree polar recovery](../../row-cones-and-runner-thresholds/cayley/higher-norm-polars.md) under the stated general-position assumption.

## Essential coordinates and absolute irreducibility

Work over \(\overline K\) on the \(r\)-dimensional essential quotient of \(C\), and discard the scalar \(\lambda\). Write \(a_i=L_i(t)\), all nonzero because they are conjugates of a nonzero field element. Then
\[
                   G=\sum_i a_i\prod_{j\ne i}L_j .
\]
At a point of \(L_i=L_j=0\) outside every other hyperplane, the differential of \(G\) is a nonzero scalar multiple of \(a_i L_j+a_j L_i\). If \(\partial_v G=0\), these identities for all pairs imply \(L_i(v)/a_i+L_j(v)/a_j=0\) for all \(i\ne j\), hence \(L_i(v)=0\) for every \(i\). This proves the essential-rank assertion.

The restriction of \(G\) to \(L_i=0\) is the product of the \(d-1\) distinct restrictions \(L_j\), up to scalar. Thus any geometric factor of \(G\) restricts to a nonzero polynomial of the same degree and takes a subset of these factors, each of multiplicity one. For an unordered pair \(\{i,j\}\), the generic point of \(L_i=L_j=0\) is smooth on \(G=0\). Exactly one geometric irreducible factor of \(G\) vanishes there. The restrictions to \(L_i=0\) and \(L_j=0\) must assign this pair to the same factor, since both contain that intersection.

At a point of \(L_i=L_j=L_k=0\) outside the remaining hyperplanes the first nonzero Taylor term has degree two and, up to a nonzero scalar, is
\[
                   a_i L_j L_k+a_j L_i L_k+a_k L_i L_j
\]
in the displacement variables. The three forms are independent and this quadratic has rank three. If the three pairs in the triple were assigned to two or more different irreducible factors, those factors would all vanish at the triple intersection. The quadratic Taylor term would then be a product of two linear forms or would vanish. Rank three excludes both possibilities. Consequently all three pairs have the same factor. Any two edges of the complete graph are joined by a sequence of triangles, so all pairs belong to a single irreducible factor. Its restriction to any \(L_i=0\) has degree \(d-1\). Therefore the factor exhausts \(G\), proving absolute irreducibility. The proof of this assertion only requires that any four forms be independent.

## Identifying the triple intersections

No point with exactly one vanishing \(L_i\) lies on \(G=0\), and every point with exactly two is smooth on it. Every triple intersection is singular and has projective dimension \(r-4\). We claim these are precisely the projective linear subspaces of dimension at least \(r-4\) contained in the singular locus.

In the complement of the hyperplanes the singular equations imply the rational identity
\[
                            \sum_i \frac{a_i L_i}{L_i(x)^2}=0
\]
as a covector in the ambient quotient. Indeed \(G=(\prod L_i)\sum a_i/L_i\), and the term from differentiating the product vanishes on \(G=0\). Suppose a projective linear subspace \(S\) in the singular locus, of dimension \(b\ge r-4\), is not contained in any of the \(L_i=0\). Restrict the identity to \(S\) and group the nonzero restrictions \(L_i|_S\) by proportionality. The dimension \(b\) is at least one. For one group write \(L_i|_S=c_i M\). Multiply by \(M^2\) and evaluate at a point of \(M=0\) on \(S\) away from the hyperplanes of the other groups. This gives
\[
                          \sum_{i\ \mathrm{in\ the\ group}}
                                      \frac{a_i}{c_i^2} L_i=0 .
\]
The ambient forms in this group lie in the preimage of a one-dimensional restriction space, a space of dimension \(r-b\le4\). The independence of every five forms implies that the group contains at most four and that they are independent. The nonzero coefficients give a contradiction.

Thus \(S\) lies in at least one coordinate hyperplane. Since singular points in the union have at least three zero coordinates, \(S\) lies in the union of the triple intersections. A projective linear subspace is irreducible, so \(S\) is contained in one such intersection and must equal it by dimension. This proves that the collection can be recovered from \(G\) alone.

## Recovering the hyperplanes and applying mixed derivatives

A coordinate hyperplane contains exactly \(\binom{d-1}{2}\) triple intersections. A different hyperplane has defining form \(M\) and contains a triple intersection precisely when \(M\) belongs to the span of that triple. If two such triples share exactly one index, independence of their five forms would put \(M\) on the common coordinate line, impossible. If they share two indices, \(M\) lies in the span of that pair. For any other triple the union with the pair has at most five forms, so that triple must contain both indices. This gives at most \(d-2\) triples. If the triples never overlap, there are at most \(\lfloor d/3\rfloor\). Both numbers are strictly smaller than \(\binom{d-1}{2}\). Hence the coordinate hyperplanes are intrinsic and their product recovers \(C\) up to scalar.

For steps \(s,t\) the common mixed derivative is \(\partial_t C_s=\partial_s C_t\), where \(C_u=\partial_u f_{d+1}\) for the degree-\((d+1)\) homogeneous part of the colouring. If both leading forms lie in the stated class and the mixed derivative is nonzero, recovery gives \(C_t=\kappa C_s\) for some \(\kappa\in K^\times\). It follows that \(\partial_{t-\kappa s}C_s=0\). Restricting that derivative to a generic point on each norm hyperplane forces \(t-\kappa s\) to annihilate every \(L_i\). The projection of each such \(t\) therefore lies on the line of the projection of \(s\). Steps with zero common derivative annihilate the essential quotient by the same restriction argument. A spanning set must supply \(r-1\) independent projected directions modulo that line from other classes. Any one of those steps must have leading form of essential rank at least \(r\), since its derivative equals a polar of rank \(r\). A repeated geometric factor of the leading form would divide that derivative. If the mixed derivative is irreducible, this could only happen with degree \(d-1\) for the repeated factor, which is impossible for \(d\ge5\). This proves the stated square-freeness restriction.

## Examples and the remaining classification

For every \(5\le r<d\), choose a generator \(\alpha\) of \(\mathbb F_{q^d}\) over \(K\) and take the image of \(\ell\) to be \(\operatorname{span}_K(1,\alpha,\ldots,\alpha^{r-1})\). The conjugate coefficient rows are Vandermonde rows at the distinct points \(\alpha^{q^i}\). Any \(r\) are independent. Translating \(\ell\) by \(\alpha^r\) gives a zero-free affine norm of degree \(d\). Every such norm is the centered difference of a polynomial of degree \(d+1\) in one fixed nonzero direction, by triangular integration in a coordinate \(x\) with \(x(s)=1\). The coefficient of \(x^k\) in the difference of \(x^{k+1}\) is \(k+1\ne0\). This realizes the local branch for every rank in the stated range.

The reconstruction supplies a test for competing high-degree difference types. One may compare their essential ranks, geometric factors and intrinsic singular linear subspaces against the recovered hyperplane arrangement. Linear norms with dependent small subsets of conjugates and extension norms of nonlinear factors remain to be classified.
