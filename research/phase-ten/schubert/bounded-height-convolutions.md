# Bounded second heights through 33 at every rank

For every \(1\le H\le K\le33,\ n>K\), the weighted Schubert board \(1^p,2^q,H,K\) has exactly \(n\) simple negative zeros for every choice of the short-column counts and the independent nonnegative column weights. Previous work covered \(K\le25\). The new range uses a direct convolution of the true finite Jacobi factors. Its cost does not involve high-order rational polynomial shifts at every individual node.

For each \(K=26,\ldots,33\), the [rank-polynomial certificate](double-large-height.md) proves the four group signs on all ranks \(n\ge4K\). It clears the positive rank denominator, expands at \(n=4K\) in the binomial basis using exact rank differences, and verifies the positive Bernstein subdivisions on the full squared-node interval. Lower ranks \(K<n<4K\) use the original \(A_j\) values. Take the dyadic grid \(S=2^{100}\) and at each actual positive zero of \(A_n\) enclose \(A_0,\ldots,A_n\) by the [contractive integer recurrence and disjoint root brackets](../../phase-nine/schubert/finite-certificate.md). Its integer error \(eS\) includes the derivative bound for moving from the center to the unknown root, the drift rounding and the coefficient uncertainty; \(0<e<1/100\) is verified at each node. Write \(R=r A_{n-1}(r)\). Its sign is checked by the same bound.

Let \(F_j\) be a forward mask, \(s\) its first admitted row, and \(C\) its normalized drift. In the four masks these drifts are \(0,1,\alpha b,1+\alpha y\) with the notation of the [actual mixed coefficient](../../phase-nine/schubert/two-flag-theorem.md). For each admitted first row \(j\), its contribution to \(R\) times the quotient at height \(K\) is
\[
 (K-j)(CR+F_j A_{n-j})+\sum_{k=j+1}^{K}F_k A_{n-k}
                      -F_j\sum_{k=j+1}^{K} A_{k-j}A_{n-k}.             \tag{1}
\]
The second sum is shared by all masks in the last term, and the middle term is a suffix sum within each mask. Sum (1) over \(s\le j\le H\). At \(j=K\) all its terms vanish, proving the diagonal equality directly. Every lower height is obtained from the same row sums. The returned groups are the empty, first, first-plus-second, and two-short groups in their original row domains.

In units of one, the stored errors satisfy \(|\widehat F_j-F_j|<7e\), \(|\widehat A_j-A_j|\le e\), and \(|\widehat {CR}-CR|<9e\), by the inherited drift and mask estimates. Real masks obey \(|F_j|\le3\), and \(|A_j|\le1\). Each of the two single products has error \(<7e(1+e)+3e<11e\). The triple error is \(<7e(1+e)^2+3(2+e)e<14e\). Thus an original pair has error below \(45e\), and \(100e\) per *potential* ordered pair covers the sum of two masks with their distinct starting rows. In (1) all multiplications after forming the masks and drifts keep full integer precision with denominator \(S^3\). For every present group the [checker](check_bounded_convolution.py) subtracts the full error, then requires a strictly positive signed margin. The inherited single-long signs and alternating Jacobi root count prove the board assertion including zero weights.

| \(K\) | Exact-rank tail starts | True nodes below the tail | Certified mixed signs below the tail |
| --- | ---: | ---: | ---: |
| 26 | 104 | 2,483 | 238,368 |
| 27 | 108 | 2,680 | 268,000 |
| 28 | 112 | 2,884 | 299,936 |
| 29 | 116 | 3,096 | 334,368 |
| 30 | 120 | 3,315 | 371,280 |
| 31 | 124 | 3,542 | 410,872 |
| 32 | 128 | 3,776 | 453,120 |
| 33 | 132 | 4,018 | 498,232 |

The raw receipts give the minimum positive margins as integers over \(2^{300}\) and the exact Bernstein counts. The complete four-height batch peaked at 50,708,480 bytes within the single-CPU worker. [Height 26](../verification/bounded-convolution-26.log) · [Heights 27–30](../verification/bounded-convolution-27-30.log). The next three heights certified 1,362,224 further mixed signs below their respective rank floors. The serial worker, including two scalar checks and a fifth-node check, peaked at 54,882,304 bytes. [Heights 31–33 and scalar checks](../verification/bounded-convolution-31-33.log).
