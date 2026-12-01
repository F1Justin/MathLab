# Pairing adjacent rows at the central free node

**Theorem.** At \(r=0\), every present double-column free quotient is strictly positive for every \(3\le H\le K\). There are absolute \(0<r_c<r_e<1\) such that all four present free groups are strictly positive on \([0,r_c]\cup[r_e,1]\) for every such pair. At every finite rank \(n>K\), all actual positive Jacobi nodes in the same two intervals also have the strict mixed signs, after reducing \(r_c\) and increasing \(r_e\) if needed. The resulting spectral bands are independent of both heights. Their numerical endpoints are not obtained here.

Let \(c_a=4^{-a}\binom{2a}{a}/(a+1)\), \(c_0=1\). At the center
\[
 A_{2a}(0)=(-1)^a c_a,\qquad A'_{2a-1}(0)=(-1)^{a-1}(2a-1)c_{a-1}.
\]
For \(b=a+l\), \(a,l\ge1\), the increasing ratios \(c_j/c_{j-1}=(2j-1)/(2j+2)\) imply \(c_a c_l\le c_1 c_{b-1}\le c_b/2\). The sequence \((2b+2)c_b\) decreases and is \(3/4\) at \(b=2\). Also \(2b c_b\le1/2\) for \(b\ge1\), by the same ratios.

For \(j<k\) in a given original short mask let \(F_i\) be its constrained polynomial, \(s\) its final short row, and \(C\) the free drift of that mask at zero. Its contribution for \(s<j\le H,\ j<k\le K\) is the polynomial value at zero of
\[
 C(r)+\big[F_jU_{j-1}+F_kU_{k-1}-F_j A_{k-j}U_{k-1}\big]/r,
\]
with \(C(0)=C\). The empty mask has \(F=A,C=0\). For \(j\ge3\) the other three groups have \(F=D_1,\,D_1+D_2,\,D_{12}\), with \(C=1,1/2,1/2\), respectively. The combined group's allowed choice at \(j=2\) uses only \(D_1\).

Index row pairs by \(o_a=2a-1,\ e_a=2a\), and define
\[
 E_a=(-1)^a F_{2a}(0),\qquad O_a=(-1)^{a-1}F'_{2a-1}(0),
 \qquad \Delta_a=O_a-2a E_a.
\]
The two individual terms \(F_jU_{j-1}/r\) at \(o_a,e_a\) are \(O_a,-2aE_a\). This follows from \(U_{2a-2}(0)=(-1)^{a-1}\), \(U'_{2a-1}(0)=(-1)^{a-1}2a\). Substituting the short-mask polynomials gives the following table; the three decorated rows use \(a\ge2\).

| Group | \(E_a\) | \(\Delta_a\) |
| --- | --- | --- |
| Empty | \(c_a\) | \(2c_a\) |
| First | \(c_a\) | \(2c_a-c_{a-1}\) |
| Combined second | \(2c_a-c_{a-1}/4\) | \(4c_a-c_{a-1}\) |
| Two short marks | \(c_a-c_{a-1}/4\) | \(2c_a-c_{a-1}\) |

Indeed \(D_{i,1}=A_i-rA_{i-1}\), \(D_{i,2}=A_i-(5r^2-1)A_{i-2}/4\), and \(D_{i,12}=D_{i,1}-(r^2-1)A_{i-2}/4\). A shift by two multiplied by \(1/4\) subtracts \(c_{a-1}/4\) from \(E_a\) and \(2a c_{a-1}/4\) from \(O_a\). The shift therefore preserves \(\Delta_a\). The table gives \(0\le E_a\le 2c_a,\ \Delta_a\ge0,\ O_a=2aE_a+\Delta_a\ge0\) in each decorated row.

For \(a<b\) put \(l=b-a\). In the block \(j\in\{o_a,e_a\},k\in\{o_b,e_b\}\) the last product \(F_j A_{k-j}U_{k-1}/r\), before its minus sign, has array
\[
 c_l
 \begin{pmatrix} O_a&0\\(2l+2)E_a&-2bE_a\end{pmatrix}.
\]
For example the lower left entry uses \((2l-1)c_{l-1}=(2l+2)c_l\). The contribution of a full block is consequently
\[
 4C+(2-c_l)\Delta_a+2\Delta_b-2 E_a c_l .
\]
For the empty mask this is \(4(c_a+c_b-c_a c_l)>0\). For each decorated group \(C\ge1/2\), \(E_a\le2c_a\le1/4\) and \(c_l\le1/4\), so it is strictly positive as well.

The two upper bounds \(H,K\) can leave an odd row at the end of either pair. A block with just the odd \(j\) contributes \(2C+(2-c_l)O_a+\Delta_b\) if its \(k\)-pair is full, and \(C+(1-c_l)O_a+O_b\) if only the odd \(k\) is present. Both are positive, including for the empty mask. A full \(j\)-pair and only the odd \(k\) contribute
\[
  2C+(1-c_l)\Delta_a+2O_b-(2b+2)E_a c_l .
\]
For every row of the table \(E_a c_l\le c_b\). In the empty mask \(O_b=(2b+2)c_b\). In each decorated group \(2C\ge1>(2b+2)c_b\) since \(b\ge2\). The only possible diagonal pair \(j=o_a,k=e_a\) contributes \(C+\Delta_a>0\).

For the first and combined groups, reserve \(j=2\) and use the decorated blocks starting at \(j=3\). At this exceptional row the mask is \(D_1\), with \(F_2(0)=-c_1=-1/4\). At \(k=o_b\), \(b\ge2\), its individual contribution is \(1/2+(3b/2-2)c_{b-1}>0\). At \(k=e_b\) it is \(1/2-2b c_b+(b/2)c_{b-1}>0\). The latter uses \(2b c_b\le1/2\). Thus every allowed triangle splits into strictly positive pieces, proving the central assertion.

At \(r=1\), first impose the node equation \(A_n=0\) and then take the free polynomial endpoint. An individual tuple whose old marked rows are nonempty has normalized free drift equal to its first marked row \(t\), and all constrained continuation terms vanish. For an empty old short mask the pair of long rows \(j<k\) therefore contributes \(j\). For a nonempty short mask it contributes its first short mark. Every present free group is strictly positive at this endpoint as well. [Fixed-mark identity](iterated-separated-flags.md)

The [uniform free double margin](iterated-separated-flags.md) covers all sufficiently large second heights on the entire interval. For the finitely many smaller height pairs, polynomial continuity and the two endpoint signs provide common nonempty neighborhoods of zero and one. For the finite-rank assertion, the [large-height theorem](double-large-height.md) already gives every mixed sign whenever \(K\) is sufficiently large. For the finitely many remaining height pairs, their finite-rank polynomials converge uniformly to the free ones on the two slightly shortened closed neighborhoods. Hence all sufficiently large ranks have the strict mixed signs there. Finally the finitely many lower ranks have only finitely many positive Jacobi nodes, all strictly between zero and one. Shortening each neighborhood again if needed completes the all-rank spectral assertion.

## Explicit central bounds

For all permitted \(H,K\), at every \(0\le r\le1/(4000K)\) the empty free quotient exceeds \(K/16\) and every present decorated free quotient exceeds \(HK/256\). **Every rank \(n>K\)** has lower bounds \(K/32\) and \(HK/512\), respectively, at all positive Jacobi nodes in this same interval.

First, at \(r=0\) the empty quotient is at least \(K/8\). Use the diagonal in the first pair and the full blocks \(a=1,\ 2\le b\le\lfloor K/2\rfloor\), each worth at least 1. This gives \(\lfloor K/2\rfloor-1/2\ge K/8\) for \(K\ge3\). In a decorated group every full or partial block gives at least \(1/8\) per included pair, as seen from the displayed formulas. In the exceptional even case, \((b/2)c_{b-1}\ge(2b c_b)/4\), giving the same \(1/8\) lower bound. With largest old short row 2, the number of admissible pairs is \((H-2)[K-2-(H-1)/2]\). For \(K\ge H\ge4\) this is at least \(HK/16\), using \(H-2\ge H/2,\ K-3\ge K/4\). For \(H=3,\ K\ge4\) it equals \(K-3\ge K/4\). The first and combined groups also permit the original first mask at \(j=2\); at \(K=3\) this provides their sole pair. Thus every present decorated quotient at zero is at least \(HK/128\).

We bound the free polynomials throughout \(|r|\le1/2\). The [central Jacobi bounds](../../phase-nine/schubert/sturm-transfer.md) give \(|A_i|\le4(i+1)^{-3/2},\ |A'_i|\le4(i+1)^{-1/2}\). For any admissible original mask these imply
\[
 |F_i|\le12(i+1)^{-3/2},\qquad |F'_i|\le40(i+1)^{-1/2}.
\]
Indeed only the shifts \(0,1,2\) occur. The shift by two occurs for \(i\ge3\), has coefficient of absolute value at most \(1/4\), and changes the index ratio by at most 2. The shift by one has coefficient at most \(1/2\). The sum of the absolute derivatives of the coefficients is at most \(5/4\). Also \(|U_{i-1}|\le2,\ |U'_{i-1}|\le2(i+1)\), directly from its sine formula. Each normalized odd product divided by \(r\) is bounded by the supremum of its derivative on this interval.

For the empty group the single cuts are \((K-H-1)S_H+HS_K\) with \(0\le S_m<4/u^2<6\). In the triple term put \(l=k-j\). Differentiating \(A_j A_l U_{k-1}\) bounds the normalized product by
\[
 64\{(j+1)^{-1/2}(l+1)^{-3/2}+(j+1)^{-3/2}(l+1)^{-1/2}\},
\]
using \(k+1\le(j+1)+(l+1)\). The sum is at most \(512\sqrt K\), since the respective single sums through \(K\) are bounded by \(2\sqrt K\) and 2. Thus the empty supremum is \(\le524K\). In a decorated original mask the two single products divided by \(r\) have absolute value at most 104 each. The triple product divided by \(r\) has bound \(320+96+96=512\) by the same derivative rule, using \((j+1)(l+1)\ge k+1\). The drift has modulus at most 2, and the combined group sums at most two original masks. Thus every decorated supremum is \(\le1600HK\).

For any of these even polynomials \(Q(r)\), the trigonometric polynomial \(f(t)=Q(\tfrac12\sin t)\) has degree at most \(2K\), and \(f'(0)=0\). By the classical Bernstein inequality applied twice, \(\|f''\|_\infty\le(2K)^2\|f\|_\infty\). Since \(\arcsin(2r)\le4r\) on \([0,1/4]\), we obtain \(|Q(r)-Q(0)|\le32K^2r^2\|f\|_\infty\). Combining this with the two explicit suprema and the central margins gives the asserted free interval.

For the finite-rank estimate, compare the reverse state \(w_i\) from the [angular proof](angular-two-cut.md) with the free rotation, and write \(\delta V_i=V_i-U_{i-1}\). When \(K\le n/2\), each partial product of finite transfers through \(K\) has norm at most 8; each transfer differs from its rotation by at most \(6/n\). Expanding the difference of the two products at its first changed factor yields a state difference of norm at most \(48i/n\). Differentiating the telescoping sum in \(\theta\) costs at most \(i\) times this bound: the derivative of a rotation, including the rotation in the difference factor, has the same norm as the rotation, and the initial state has unit derivative. Dividing the second coordinate by \(u\), then differentiating in \(r\) with \(u\ge\sqrt{3}/2\), gives
\[
 |\delta V_i|\le60i/n,\qquad |(\delta V_i)'|\le128i^2/n.
\]
The odd-product derivative bound gives \(|F_i\delta V_i/r|\le4000\sqrt{i+1}/n\). For the third term, the three differentiated factors in \(F_jA_l\delta V_k\) give, after division by \(r\), at most \((9600+2880+6144)\sqrt{k+1}/n\), again using \((j+1)(l+1)\ge k+1\). The change of raw drift has magnitude \(\le4/n\), since \(\alpha-2=3/(n-1)\). Summing at most \(HK\) pairs and two original masks gives, for every group including the empty one,
\[
 |Q_{n,H,K,G}(r)-Q^*_{H,K,G}(r)|
           \le 60\,000\,HK\sqrt{K+1}/n\qquad(|r|\le1/2,\ K\le n/2).
\]
For \(n\ge12\,000\,000H\sqrt{K+1}\) this is at most \(K/200\), which lies below \(K/32\) and \(HK/512\) for \(H\ge3\).

An alternative sufficient rank restriction is **\(n\ge16\,000\,000 K\)**, independently of \(H\). Indeed the [orthonormal reverse comparison](../../phase-nine/schubert/central-all-ranks.md) gives \(V_i=\gamma_i(U_{i-1}+E_i)\) with \(1=\gamma_1\le\gamma_i\le3,\ \gamma_K-1\le9K/n,\ |E_i|\le2.4i/n^2,\ |E'_i|\le(2.8i^2+8i)/n^2\) on the central interval for \(n\ge257,\ K\le n/2\).

Writing the entire free mixed numerator after its raw drifts as \(\sum_{i=1}^K f_i(r)U_{i-1}/r\), we need the supremum of its partial sums over \(i\le D\le K\). In the empty group this sum has single terms \((K-H-1)S_{\min(D,H)}+HS_D\), and the triple sum is just truncated at \(k\le D\). Its previous bound \(524K\) still applies. In each decorated group, partial summation in the index of the reverse factor retains either, both, or neither of the two single terms of any row pair, and may retain the triple term. The individual absolute bounds used above therefore still give \(1600HK\). Abel summation bounds the change on inserting the factor \(\gamma_i\) by \(2(\gamma_K-1)\) times these suprema. The part with \(\gamma_i E_i\) obeys the previous individual-product proof with \(60i/n^2,128i^2/n^2\) in place of the bounds for \(\delta V_i\), because \(\gamma_i\) is independent of \(r\). The raw drift changes by at most \(8HK/n\) over both original masks, and is unchanged in the empty group. Thus the total errors are at most
\[
 9432K^2/n+60000HK\sqrt{K+1}/n^2
\]
in the empty group and
\[
 28800HK^2/n+60000HK\sqrt{K+1}/n^2+8HK/n
\]
in a decorated group. At the claimed linear rank bound these are below \(K/32\) and \(HK/512\), respectively. This gives an explicit proportional range for the finite-rank central certificate.

To close the whole interval \(r\le1/(4000K)\), start the transformed Jacobi equation at \(\theta=\pi/2\) and move toward decreasing angles. Its frequency squared is at most \(M^2=(n+3/2)^2\), so Sturm comparison gives a distance of at least \(\pi/(2M)\) to the nearest positive node for even ranks with zero central derivative. For odd ranks the center itself is a root and the next root is at distance at least \(\pi/M\). Thus every positive node satisfies \(r\ge\sin(\pi/(2M))\ge1/M\). On our interval this forces \(n\ge3999K\). The exact amplitude bound \(\gamma_K\le(1-K/n)^{-3/2}\) now gives \(\gamma_K-1\le2K/n\), by differentiation on \(0\le K/n\le1/3999\).

At \(r=0\) every partial sum in the reverse index has a sharper estimate. The central empty prefix \(S_D\) has absolute value at most 3: complete adjacent pairs sum to \(2c_a\) each and a final odd term gives at most 1. Here \(\sum_{a\ge1}c_a=1\) by the Catalan generating function. The entire three-factor term truncated at \(k\le D\) lies between zero and 11, uniformly in \(D,H,K\). In its adjacent-pair decomposition the complete blocks contribute \(4c_a c_{b-a}\), totaling at most 4. A single trailing odd \(j\)-row against full \(k\)-pairs gives at most \(O_a\sum_{l\ge1}c_l\le1\). Full \(j\)-pairs against a trailing odd \(k=o_b\) give at most \((2b+4)\sum_{a=0}^b c_a c_{b-a}=4(2b+4)c_{b+1}\le4\), using the Catalan convolution. A double odd corner is at most 1, and the diagonal triple term is zero. All these pieces are nonnegative. Thus the central empty partial sum after drifts has modulus at most \(6K+11\).

In a decorated group let \(N\) count admissible row pairs, counting a combined pair just once, so \(HK/16\le N\le HK\) when the group is present. At zero, \(2aE_a\le1\) and \(O_a=2aE_a+\Delta_a\le3/2\) for the grouped table. The exceptional even \(j=2\) term uses \(2c_1=1/2\). Each of the two individual single terms therefore has modulus at most \(3/2\). In the displayed triple array all entries have modulus at most \(1/2\): use \(c_l\le1/4,\ (2l+2)c_l\le1,\ E_a\le1/2,\ E_a c_l\le c_b,\ 2b c_b\le1/2\). This also covers the exceptional \(j=2\) row with \(E_1=c_1\). A reverse-index partial sum has modulus at most \(7N/2\).

Each of these truncated free sums is still even of degree at most \(2K\), with the same global suprema \(524K,1600HK\) proved above. The same second-order Bernstein bound at \(r\le1/(4000K)\) increases their central upper bounds by at most \(0.001048K,0.0032HK\), respectively. Hence those partial sums are bounded by \(11K,4N\). The decorated free value itself is at least \(N/8-0.0032HK\ge0.0738N\). In the orthonormal comparison the empty amplitude error is now at most \(44K^2/n\), and the decorated one is at most \(16KN/n\). At \(n\ge3999K\) the additional error \(60000HK\sqrt{K+1}/n^2\) is less than \(0.0026K\) in the empty group and \(0.0134N\) in the decorated groups, using \(K\ge3,\ HK\le16N\). The decorated raw drift costs at most \(8HK/n<0.0107N\). Subtracting these errors gives more than \(K/32\) in the empty group and more than \(0.045N>HK/512\) in each decorated group. This proves the all-rank quantitative assertion. The [angular bound](angular-two-cut.md) supplies an explicit all-rank band at the opposite endpoint.
