# The mean first-cut position in the Schubert transfer

Use \(X=Hh,\ Y=Kh\), \(h=\arccos r\) at a positive Jacobi node, and \(c\) for its matched Bessel zero. Let \(T_n,T_*\) denote the exact and surrogate mixed triangles. The [first-cut normalization](../../jacobi-first-cut-normalization/schubert/normalized-node-transfer.md) writes the normalized triangles as the divided differences with knots \((-h,0,X)\) for the empty short mask, and \((ah,X)\) for a marked short mask. Here \(a=1,2,2\) is the last forbidden first row in the three raw marked masks.

**Lemma.** For all \(c\ge13,\ 0<h\le1/10\) and physical cutoffs with a present group, the error between these normalized triangles is bounded by
\[
 \begin{cases}
 h^4[.72(Y-X/3+h/3)+.60],&\text{empty short mask},\\
 h^4[.72(Y-X/2-ah/2)+.25],&\text{marked short mask}.
 \end{cases}
\]
These are bounds on absolute errors, independent of the sign of the matched node.

For a first divided difference apply the fundamental theorem of calculus on the line from \(ah\) to \(X\). Its averaging parameter has mean position \((ah+X)/2\). For a second divided difference use the simplex integral of \(T_n''-T_*''\) on the convex combinations of \(-h,0,X\). The simplex has mass \(1/2\), and its uniform probability measure gives all three barycentric coordinates mean \(1/3\). Thus the position has mean \((X-h)/3\). In the two derivative comparison bounds from the normalized transfer, \(|Y-v|=Y-v\) throughout the respective averaging domains since \(v\le X\le Y\). Integrating those bounds gives the displayed estimates.

Set \(z=c-Y\) and take a rational upper bound \(c_+\) for \(c\). The absolute debits in the interval checker are therefore
\[
 \begin{aligned}
 D_0(X,h,z)&=h^4[.72(c_+-z-X/3)+.60]+.24h^5+1.1\cdot10^{-6},\\
 D_a(X,h,z)&=h^4[.72(c_+-z-X/2)+.25]-.36 a h^5+1.1\cdot10^{-6}.
 \end{aligned}
\]
The constant term is the same terminal, angle, first-cut and polynomial approximation allowance as in the previous checker. The debit terms occur as \(h^4\) times a function affine in \(X,z\), and a scalar multiple of \(h^5\). Their tensor Bernstein ordinates can be subtracted before any subdivision, with exact rational coefficients and downward rounding of the resulting lower ordinate. The program [reuses the existing integer ordinates](../../jacobi-first-cut-normalization/schubert/check_normalized_triangle.py) by adding back precisely the old rounded uniform debit and then subtracting the rounded new debit. Thus the rounded lower polynomial itself is unchanged except for the prescribed debit.

A run starts at angle cap \(1/10\). If a box cannot be certified there, it tests the angular restriction of its tensor with the next rational cap. This restriction uses de Casteljau left subdivision with rational parameter equal to the new cap divided by \(1/10\). Every convex average is rounded down. Tiles previously certified at the larger cap cover the restriction automatically. The proof therefore holds for every tile at the smallest cap reached by that mask. For each node, the continuum result applies from the largest rank floor among its masks, where a cap \(h_0\) has floor \(\lceil c_+/h_0\rceil\) by \(nh<c\). The finite checker tests the actual roots below that floor, accounting for all mixed groups when \(K>86\). [Verifier](check_refined_triangles.py) · [Finite-rank method](../../jacobi-first-cut-normalization/schubert/check_lower_ranks.py)

## The seventh and eighth positive nodes

**Theorem.** For every rank at which the seventh or eighth positive Jacobi node exists, the board \(1^p,2^q,H,K\) with \(3\le H\le K<n\) has the strict outward sign at the specified node for every present mixed group. The choices of short column counts, both heights and finite nonnegative column weights are arbitrary. The first eight positive nodes now have the required signs for all permitted ranks and heights.

The seventh node has rational upper enclosure \(4552017/200000\) and the eighth has upper enclosure \(25903673/1000000\). All eight raw-mask runs passed at angle cap \(1/10\), so their rank thresholds are 228 and 260. The finite check covers ranks 88 through 227 and 88 through 259 for \(K>86\), respectively. It tests 1,316,000 and 2,142,432 distinct height pairs, including every present physical group. Smaller \(K\) is covered by the [all-rank bounded-height theorem](../../short-height-interlacing/schubert/double-through-86.md), and the [three half-wave theorem](../../../phase-ten/schubert/true-third-wave.md) supplies the short-angle part.

The smallest verified continuum lower ordinate is \(69451160302/2^{50}\), at the eighth node with empty short mask. The previous uniform debit could not certify a seventh-node cell near \(h=1/10\). Its replay records the exact failure box. The position-dependent debit gives a strict bound throughout that cell while retaining the same rational subdivisions and certificate basis. [Completed replay](../verification/refined-nodes7-8.log) · [Earlier uniform debit](../verification/nodes7-8.log) · [Fifth and sixth nodes](../../jacobi-first-cut-normalization/schubert/normalized-node-transfer.md)
