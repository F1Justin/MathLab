# Three polynomials decide real-rootedness over all short columns

Fix \(3\le H\le K<n\) and long-column weights \(a,b\ge0\). For each fixed total height-two weight \(Q>0\), uniform real-rootedness over every finite choice of the short columns is equivalent to a common weak interlacer of just three explicit degree-\(n\) polynomials. This permits moving interlacing points, even if an ordinary Jacobi node gives a wrong sign. For strict simplicity an exact two-equation elimination is given below.

Define \(F_0,F_1,F_2,F_3\) in the ordinary Jacobi variable \(x\), by summing respectively over an empty short choice, a forced row-one choice, the two possible rows of a single height-two choice, and a forced choice of rows one and two. In each polynomial sum also over all compatible choices from the two long columns, including neither, with their original weights. Thus the \(F_i\) depend on \(n,H,K,a,b\). With \(P\) the sum of the height-one weights and \(R=e_2\) of the height-two weights, the physical polynomial is
\[
       F=F_0+QF_2+P(F_1+QF_3)+R F_3.                               \tag{1}
\]
This is a polynomial identity at every \(x\). It follows directly by counting ordered short choices. All four polynomials have positive leading coefficient: in each group a permitted short assignment alone admits the excursion consisting of one up-step, horizontal steps, and one down-step. The leading coefficient of a normalized physical excursion polynomial is \(2^{-n}\) times its original value at one. Every finite physical polynomial in (1) has endpoints \(1,(-1)^n\) at \(1,-1\) and exact degree \(n\). Its real roots belong to \((-1,1)\), by positivity of the original polynomial at nonnegative \(t\) and the change \(t=(x-1)/(x+1)\). [Ordered rook and excursion model](../../priority-frontier/schubert/rook_jacobi.md) · [Original mixed masks](../../phase-nine/schubert/two-flag-theorem.md)

For fixed \(Q>0\) and exactly \(q\ge1\) available height-two columns, including possible zero weights, the attainable values of \(R\) are the entire interval
\[
               0\le R\le \frac{q-1}{2q}Q^2 .
\]
Indeed \(2R=Q^2-\sum q_i^2\). The continuous line segment between the concentrated vector and the equal vector attains both endpoint values and every intermediate value. Thus any finite short assignment can be replaced by one height-one weight and at most two distinct height-two weights, with all but one of the height-two weights equal. Over all finite counts one obtains precisely \(0\le R<Q^2/2\). Every \(P\ge0\) is independently attainable. At \(Q=0\) one has \(R=0\).

Write
\[
        A=F_0+QF_2,\qquad B=F_1+QF_3,\qquad C=A+(Q^2/2)F_3 .
\]
Then every finite physical polynomial at \(Q\) is real-rooted if and only if \(A,B,C\) are real-rooted and share a weak interlacer of degree \(n-1\). Equivalently, order the roots of each of these three polynomials increasingly with multiplicity. For every \(i=1,\ldots,n-1\), the three intervals between roots \(i\) and \(i+1\) must have nonempty intersection. At a fixed count \(q\), replace \(Q^2/2\) by \((q-1)Q^2/(2q)\). At zero \(Q\) it suffices to use \(A,B\).

In fact the nonnegative cone spanned by \(A,B,C\) is the closure, up to nonnegative overall scaling, of (1). Divide positive coefficients on \(A,C\) by their sum to see (1), and take limits for the missing boundary values. Real-rootedness is closed for degree \(n\) with positive leading coefficient. To see the interlacing criterion directly, consider any two real-rooted polynomials in this cone. If their \(i\)-th gap intervals were disjoint, some open interval would separate the right endpoint of one from the left endpoint of the other. Choose an \(x\) there outside the zeros of the two polynomials and their Wronskian. A proportional pair already has identical gaps. The two counts of roots to the left of \(x\) differ by at least two. A convex pencil between the two polynomials has at most one member vanishing at \(x\), and the Wronskian condition makes that root simple. If every pencil member had all roots real, continuity of its ordered roots would allow the count to change by at most one. This contradiction proves pairwise intersection in every gap. Intervals on a line have the pairwise intersection property, so all three have a common point in each gap. Conversely, for strict interlacing the same alternating signs pass to every positive combination. In the weak case move each \(i\)-th root of each input by \(i\epsilon\) and its \(i\)-th common interlacing point by \((i+1/2)\epsilon\). This gives strict interlacing before passage to \(\epsilon\downarrow0\).

## Actual multiple roots

Let a prime denote the \(x\) derivative and \([U,V]=UV'-U'V\). At a proposed root \(x\in(-1,1)\), put \(D=F_3,\ E=F_1\) and \(W=PQ+R\). The two equations for a real multiple root are
\[
        (A,A')+P(E,E')+W(D,D')=0.                                    \tag{2}
\]
If \([E,D]\ne0\), the only solution is
\[
      P=-[A,D]/[E,D],\qquad W=-[E,A]/[E,D].                          \tag{3}
\]
These are affine in \(Q\), with denominator independent of \(Q\). For any fixed \(x,a,b\), attainability requires just \(Q\ge0,\ P\ge0\) and
\[
      0\le W-PQ<Q^2/2 \quad(Q>0),\qquad W=0\quad(Q=0).
\]
These are scalar polynomial inequalities of degree at most two in \(Q\) after multiplication by the fixed denominator with the correct sign. Fixed \(q\) uses the non-strict upper endpoint above. Thus any solution is a physically attainable multiple root, including repeated real roots at which no complex pair has yet formed.

If \([E,D]=0\) and the two column vectors in (2) vanish, require \(A=A'=0\). Otherwise require \((A,A')\) to belong to their common line. Choose a coordinate on which one of \((E,E'),(D,D')\) is nonzero and denote the chosen coordinates by \(A_*,E_*,D_*\). The remaining test is the one-dimensional inclusion
\[
       -A_*\in (E_*+Q D_*)[0,\infty)+D_*[0,Q^2/2).
\]
At \(Q=0\) the second interval is \(\{0\}\), and fixed \(q\) again uses its attained closed interval. This treats \(x=0\) for both parities.

For fixed \(a,b\), suppose the no-short polynomial \(F_0\) has \(n\) simple roots in \((-1,1)\). Then universal simple real-rootedness over all shorts is equivalent to infeasibility of (2) on the stated domains. Each finite physical configuration is connected to the no-short configuration by scaling its short weights: \(P,Q,R\) scale by \(\lambda,\lambda,\lambda^2\). The first loss of \(n\) simple real roots must be a real multiple root, since degree stays fixed and the endpoint values are nonzero. Conversely a feasible (2) violates simplicity. If \(a,b\) also range over all nonnegative values, the identical equivalence holds without a separate hypothesis on \(F_0\): scale the long weights at the same time and start at the ordinary \(A_n\). The remaining uniform assertion for the unresolved finite ranks and height pairs is the infeasibility of these explicit systems. The common-interlacer criterion tests real-rootedness even in the presence of multiplicities.
