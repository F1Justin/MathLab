# All rows of the threshold-four two-block label transfer

Let \(P_{k,4}(t)\) count ordinary set partitions of \(k\) labels by the number of blocks of size at least four. For \(n\ge7\) put \(A=P_{n,4}, B=P_{n-3,4}, C=P_{n-6,4}\). The original sampled Turán inequality now holds for **every \(n\ge7\)** and every zero \(z\) of \(B-(1-t)C\). In fact
\[
                    A(z)C(z)<0,\qquad 10B(z)^2-A(z)C(z)>0 .
\]
More generally, each of the three actual updated pairs below strictly interlaces in every admissible row. Here \(M_{n,e}\) also counts a triple consisting entirely of any of \(e\) specified eligible labels as a marked block. With \(s=1-t,\ c=\binom{p-1}{3},\ d=\binom{p-4}{3}\), the lower row \(F=B-dsC=M_{n-3,p-4}\) has simple negative roots and
\[
                         \frac{c}{2d}B(z)^2-A(z)C(z)>0
                            \qquad(F(z)=0).
\]

| Eligible labels before cancellation | Admissible rows | Lower row | Upper row | \(d\) | \(c/(2d)\) |
|---|---|---|---|---:|---:|
| \(p=7\) | \(n\ge7\) | \(M_{n-3,3}\) | \(M_{n,6}\) | 1 | 10 |
| \(p=8\) | \(n\ge8\) | \(M_{n-3,4}\) | \(M_{n,7}\) | 4 | \(35/8\) |
| \(p=9\) | \(n\ge9\) | \(M_{n-3,5}\) | \(M_{n,8}\) | 10 | \(14/5\) |

The continuous pencil also satisfies the stronger \(AC<0\) at every anchor for all \(0<d\le1\) if \(n\ge7\), all \(0<d\le4\) if \(n\ge8\), and all \(0<d\le10\) if \(n\ge10\). For \(n\ge2006\) it holds throughout \(0<d\le(n-3)^2/50000\). The stronger comparison fails at the actual \(n=p=9\) anchor, where the required sampled inequality remains strict.

## The complete range of row indices

For \(10\le n\le2005\) the finite certificate verifies a dyadic point \(q_i\) just to the left of each ordinary \(A\)-root, with the three alternating strict signs of \(A,B,B-10sC\). Since \(B-dsC=(1-d/10)B+(d/10)(B-10sC)\), the same one-sided test holds for every \(0<d\le10\). The strictly increasing branches of \(B/(sC)\) then give simple negative roots with \(AC<0\). The [separator theorem and its proof](dyadic-pencil-separators.md) verify this implication without approximating moving roots.

Direct Kanako replay at strength 10 certified \(32\,632\) separators for rows 10–512 and \(469\,362\) for rows 513–2005. The initial strength-one generation and replay on rows 7–512 cover \(32\,637\) separators. These counts index ordinary roots, each checked by three outward-rounded strict signs against the exact integer recurrence. The predictions used to generate the points are absent from the replay. [Run evidence](../verification/turan-evidence.json) · [Dyadic witnesses](../verification/turan-separators.gz) · [Replay verifier](check_turan_separators.py)

For \(n\ge2006\) the [quadratic-strength theorem](quadratic-strength.md) gives the same strict sign throughout \(0<d\le(n-3)^2/50000\), with no upper bound on \(n\). In particular the admissible strengths exceed 10 from the joining row. Its proof uses the ordinary five outer windows, a four-step coefficient identity on the small-radius saddle, the middle Gaussian bounds and a quantified separation on the inner fold. [Independent contour review](../verification/effective-turan-review.md)

For the label transfer, at most two disjoint eligible triples remain after cancelling one of \(p\le9\) tags. Expansion on those triples gives
\[
 U=M_{n,p-1}=A-csB+\tfrac12 cd s^2 C,\qquad F=M_{n-3,p-4}=B-dsC .
\]
Consequently \(U(z)C(z)=A(z)C(z)-\tfrac{c}{2d}B(z)^2\) at every \(F\)-zero. There \(F'(z)/C(z)>0\), by ordinary directed interlacing or the positive derivative of \(B/(sC)\). The sampled inequality gives \(U(z)F'(z)<0\). The upper degree is exactly one larger, with positive leading and constant coefficients. These signs give a simple negative \(U\)-root to each side and one in every intervening \(F\)-gap. For \(p=9\) the updated rows retain only eight and five eligible labels, so the same expansion applies at this first three-block boundary.

## Exact calculations in the first two rows of each transfer

For \(p=7,\ n=7\) the ordinary rows are \(652+225t,\ 14+t,\ 1\). The root is \(z=-13/2\), with \(AC=-1621/2\) and \(10B^2-AC=1373\). At \(n=8\) the ordinary rows are \(2780+1325t+35t^2,\ 46+6t,\ 2\). The strength-one root is \(-11/2\) and \(AC=-13795/2\).

For \(p=8,\ n=8\) the root at \(d=4\) is \(-19/7\), with \(A=-27370/49<0\). At \(n=9\) the rows are
\[
             A=12644+8062t+441t^2,\quad B=166+37t,\quad C=5 .
\]
The strength-four root \(-146/57\) belongs to \((-3,-2)\). The convex quadratic \(A\) has values \(-7573,-1716\) at the two endpoints and is negative throughout. In each row the unique moving pencil root starts between the two \(A\)-roots by ordinary interlacing, moves strictly to the right and ends between them at \(d=4\). This also proves the strong sign for all intermediate \(d\) in both rows.

For \(p=9,\ n=9\), the strength-ten root is \(z=-4/3\). Here \(A=8036/3,\ B=350/3,\ C=5\), so the two signs are exactly
\[
                AC=40180/3>0,\qquad (14/5)B^2-AC=222460/9>0 .
\]
At \(n=10\), \(A=61136+50093t+4746t^2,\ B=652+225t,\ C=14+t\), and \(F=512+355t+10t^2\). Its left root lies in \((-35,-33)\) since \(F(-35)=337,\ F(-33)=-313\). There \(C<0\) and \(A=61136+t(50093+4746t)>0\). Its right root lies in \((-8/5,-3/2)\), where the endpoint signs of \(F\) are \(-152/5,2\). Here \(C>0\), and \(A\) is convex with negative endpoint values \(-171576/25,-3325\). This gives \(AC<0\) at both roots. All these ordinary row coefficients follow from the same integer partition recurrence used by the verifier.

The proof of the all-row index theorem uses the certified ordinary contour estimates. The [two-coefficient interlacing criterion](two-coefficient-interlacing.md) separately gives an algebraic characterization of the allowed coefficient pairs, and a strictly increasing envelope that locates the unique strong or label-transfer transition in each fixed ordinary row. Extending the elementary tag-by-tag induction to all eligible tag counts remains open.
