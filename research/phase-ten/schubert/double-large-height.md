# Two arbitrary long columns and the fixed-height remainder

The two continuum sign tests \(E_0,E_1\) are strictly positive at each actual positive \(J_1\)-zero \(c\) and every \(0<X\le Y\le c\). The [endpoint-convolution theorem](fifty-interior-nodes.md) handles every \(c\ge160\). The [directed triangle checker](check_triangle.py) passed at all first fifty nodes on Kanako, with 32 panels per unit at index 1 and eight per unit at indices 2 through 50. Its independently reviewed integration encloses all real points of each triangle. [Node-by-node results](../verification/all-bessel-triangles.json) · [Independent checker review](../verification/triangle-review.md)

**Whole-board theorem.** There exists an absolute integer \(K_0\) such that, for every \(n>K\ge K_0\), every \(1\le H\le K\), all \(p,q\ge0\) and all independent nonnegative finite column weights, the board \(1^p,2^q,H,K\) has exactly \(n\) simple negative \(Z\)-zeros. The cutoff is on the second height. In particular the first height can be fixed and the two height ratios can approach any boundary of their ordered triangle independently.

If the assertion failed for all \(K_0\), take violations with \(K\to\infty\), at least one failing mixed node quotient, and pass to a fixed group. There are three possibilities for the first height after extraction. For bounded \(H\), the [fixed-first, growing-second lemma](full-second-boundary.md) supplies every present sign. For \(H\to\infty,H/n\to0\), the [small-first theorem](../../phase-nine/schubert/one-small-double.md) applies. Otherwise extract \(H/n\to h>0\), \(K/n\to k\ge h\). If \(n\sin\theta\to\infty\), then \(H\sin\theta\to\infty\) and the [high-frequency theorem](../../phase-nine/schubert/one-small-double.md) applies. At bounded frequency, the genuine upper-edge Jacobi node converges to a Bessel zero \(c\) of its same index on a further subsequence. The scaled empty mixed coefficient tends to \(E_0(ch,ck)\), and each decorated coefficient divided by its positive group multiplicity tends to \(E_1(ch,ck)\). The strict signs exclude the last possibility. Single-column and short-only groups have the inherited all-height signs. With at least one positive weight a single-column term gives strictness at every positive Jacobi node. Parity, the endpoint value and the alternating-sign count give the claimed number and location of zeros. At zero weights the board reduces to its ordinary Jacobi row.

## A fixed second height, every rank

For every prespecified integer \(k\ge3\), there are only \(k-2\) choices of \(3\le H\le k\); the choices \(H=1,2\) are contained in the one-long-column theorem. Write \(x=r^2\) for the squared positive node, \(D_k(n)=\prod_{i=1}^{k-1}(n-i)\), and use the [four mixed-prefix groups](../../phase-nine/schubert/two-flag-theorem.md). For each present group its quotient is \(P_{H,k,G}(n,x)/D_k(n)\), where \(P\in\mathbb Q[n,x]\) has rank degree at most \(k-1\). Indeed only reverse transfers \(V_1,\ldots,V_k\) and the drift factor \((2n+1)/(n-1)\) depend on the rank. Clearing the denominator uses the backward recurrence for \(V_j\), and parity cancels the division by \(r\). The coefficient of \(n^{k-1}\) is the free quotient of this fixed pair, evaluated by replacing \(V_j\) with \(U_{j-1}\) and the drift multiplier with 2.

At any integer rank floor \(N>k\), the exact expansion is
\[
 P_{H,k,G}(N+m,x)=\sum_{j=0}^{k-1}\binom mj\Delta^jP_{H,k,G}(N,x)
                    \qquad(m\in\mathbb Z_{\ge0}).
\]
The [bounded-height checker](check_bounded_double.py) generates the differences from \(k\) exact rational-polynomial rows, proves every present difference strictly positive over \([0,1]\) by integer Bernstein subdivision, and then checks every rank \(k<n<N\) separately at every actual positive Jacobi zero using exact rational interval evaluation. Its dyadic brackets are nominated numerically and accepted only after verifying the two Jacobi endpoint signs with the inherited integer recurrence error bound and checking disjointness and the full node count. One successful invocation covers every admissible rank and every first height at the stated \(k\).

On a squared-root interval \([m-d,m+d]\), ordinary Horner evaluation is followed, only when its interval contains zero, by the exact change of origin \(P(n,m+dt)=\sum b_jt^j\). The enclosure \([b_0-\sum_{j\ge1}|b_j|, b_0+\sum_{j\ge1}|b_j|]\) covers every \(|t|\le1\). If necessary the unsquared root is bisected. The sign of \(A_n(p/q)\) is the sign of the integer \(W_n\), where \(W_0=1,W_1=3p\) and \(W_{j+1}=(2j+3)pW_j-j(j+2)q^2W_{j-1}\), since \(W_j=q^j(j+2)!A_j(p/q)/2\). A rational root at a midpoint is evaluated exactly. The single-node mode returns a sign and a dyadic lower bound for the absolute normalized quotient.

For \(n=22,H=14,K=21\), the ordinary Horner interval for group 1 at the largest Jacobi node contained zero. On exactly the same node bracket, recentering proves that the normalized quotient is at least \(2^4=16\). The loss was entirely in evaluating the polynomial, and the certificate used zero Jacobi bisections. [Single-node record](../verification/schubert-node-22-14-21.json)

**All-rank bounded-height theorem.** For each \(1\le H\le K\le25\), all \(n>K\) and all independent nonnegative column weights on \(1^p,2^q,H,K\), the board has \(n\) simple negative zeros. For \(4\le K\le25\) with \(H\ge3\), Kanako returned a separate all-rank record for every second height. At \(K=25\) exact centered Taylor evaluation decided 50,236 finite signs for which the first enclosure was inconclusive. The runs for \(21\le K\le25\) needed zero additional Jacobi bisections. Heights \(H\le2\) are absorbed into the short family, and the direct calculation below covers \(H=K=3\). [Exact worker results](../verification/bounded-double-heights.json)

If the free quotient is strictly positive on \([0,1]\), its minimum \(\delta>0\) can be bounded by exact Bernstein subdivisions. One may alternatively bound the sum of the sup norms of the lower rank coefficients by \(M\), using their absolute monomial coefficients. For every \(n>1+M/\delta\) this gives \(P(n,x)>0\) uniformly; below that explicit floor only finitely many actual nodes remain. Strict positivity of the top coefficient also makes every Newton difference positive for all sufficiently large \(N\) because its leading term is a positive multiple of that same coefficient, uniformly on the compact interval. No supplied compactness argument gives a numerical \(K_0\). A free quotient with a zero on the closed interval may still have the correct signs on finite-rank nodes, and needs its own local analysis if the stronger polynomial certificates fail.

**Explicit all-rank pair.** For \(H=K=3\), every \(n\ge4\) and all allowed weights give the full simple negative root count, with no numerical certificate. Put \(D=(n-1)(n-2),\ y=(x-1)/4\), \(\alpha=(2n+1)/(n-1)\), \(V_3=[(4n^2-1)x-(n+1)(n-1)]/D\). Only the original mask \(\{1\}\) has a decorated pair, namely \((j,k)=(2,3)\). The first and the combined second decorated quotients both equal \(1+y(\alpha+V_3)\), and the two-short group is absent. Since \(\alpha+V_3=1-3/D+[(4n^2-1)/D]x\) and \((4n^2-1)/D\le21/2\),
\[
     4[1+y(\alpha+V_3)]\ge4-(1-x)(1+21x/2)>0
     \qquad(0\le x\le1).
\]
The quadratic being subtracted has maximum \(529/168<4\). The empty quotient is \(2+\alpha(x+2y)+4yV_3\), from the three possible pairs. After multiplication by \(2D\) it becomes
\[
       (8n^2-2)x^2-(4n^2+9n+2)x+(4n^2-9n+8).
\]
Four times its outer-coefficient product minus the squared middle coefficient equals \(112n^4-360n^3+127n^2+36n-68>0\) for \(n\ge4\); its leading coefficient is positive. Thus every present group has the required sign on the entire closed interval.

## A rational positivity form on the actual nodes

There is also a fixed-rank criterion that tests all the nodes without isolating them. Write \(e=n\bmod2,\ m=\lfloor n/2\rfloor\), and index a matrix \(L\) by \(j=e,e+2,\ldots,n-2\). Put \(a_j=(j+3)/(2j+3), b_j=j/(2j+3)\). In column \(j\), place \(a_j a_{j+1}\) at row \(j+2\), \(a_j b_{j+1}+b_j a_{j-1}\) at row \(j\), and \(b_j b_{j-1}\) at row \(j-2\). Omit indices outside the matrix and take the \(b_0a_{-1}\) term to be zero. Define
\[
 D_{jj}=\frac{6}{(j+1)(j+2)(2j+3)}.
\]
For every real polynomial \(P(x)\), the symmetric matrix \(D P(L)\) has precisely as many positive, zero and negative eigenvalues as there are respective signs of \(P\) at the \(m\) squared positive zeros of \(A_n\), counted individually.

Indeed \(rA_j=a_j A_{j+1}+b_j A_{j-1}\). Applying this identity twice shows that \(L\) represents multiplication by \(r^2\) in the indicated parity subspace modulo \(A_n(r)\). The missing top term is \(A_n\) itself. At a nonzero Jacobi root the basis \(A_j(r)\) is a nonzero multiple of a basis of polynomials of degrees \(0,\ldots,m-1\) in \(r^2\): for odd parity the common factor is \(r\). Hence evaluation at all \(m\) distinct squared nodes diagonalizes \(L\). The displayed diagonal satisfies \(D_{j+2,j+2}/D_{jj}=b_{j+1}b_{j+2}/(a_j a_{j+1})\), so \(D^{1/2}L D^{-1/2}\) is symmetric and \(D P(L)\) is congruent to its polynomial \(P\). This proves the inertia identity.

For the polynomial numerator of a mixed prefix, all entries are rational. Every node sign is strict and positive exactly when all leading principal determinants of \(D P(L)\) are positive. Its half-bandwidth is at most \(\deg_x P\le K-1\), since the longest product in the row formula has \(r\)-degree at most \(2K-1\) before division by \(r\). This alternative certificate uses the finite-rank quotient algebra and permits arbitrary signs between nodes. The recorded bounded-height runs use the interval checker above.

## When a free quotient touches zero

The first rank correction decides every isolated contact where it does not vanish. Fix the heights and a present group, take \(d=\deg_n P\), and write
\[
 n^{-d}P(n,x)=Q_0(x)+n^{-1}Q_1(x)+O(n^{-2})
\]
uniformly on the closed interval. The true rank degree gives \(Q_0\not\equiv0\). If \(Q_0\ge0\) there and \(Q_1>0\) at every zero of \(Q_0\), the mixed quotient is strictly positive throughout \([0,1]\) for all sufficiently large ranks. Indeed take fixed neighborhoods of the finitely many zeros where \(Q_1\) is uniformly positive, and use the positive minimum of \(Q_0\) on their complement. All required signs and bounds are univariate rational polynomial questions.

If instead \(Q_1(x_0)<0\) at any of those zeros, every sufficiently large integer rank has an actual positive Jacobi node at which this group has the wrong sign. At an interior minimum \(Q_0(x)=O((x-x_0)^2)\), and there is a squared positive Jacobi node \(x_n\) within \(O(1/n)\) of \(x_0\). For this spacing, the transformed Jacobi equation on a compact angle interval inside \((0,\pi/2)\) has frequency squared \((n+3/2)^2-3/(4\sin^2\theta)\ge(n+3/2)^2-C\). Sturm comparison gives a zero in any interior interval longer than \(\pi/\sqrt{(n+3/2)^2-C}\). At \(x_0=0\) the same comparison near \(\pi/2\) gives a strictly positive node \(x_n=O(n^{-2})\), taking the interval strictly below \(\pi/2\) to exclude the central zero in an odd rank. At \(x_0=1\) the [first-node Sturm comparison](../../phase-nine/schubert/sturm-transfer.md) gives \(1-x_n=O(n^{-2})\). Thus at either endpoint even a simple contact contributes only \(O(n^{-2})\). In every case \(n^{-d}P(n,x_n)=Q_1(x_0)/n+O(n^{-2})<0\). A negative open interval of \(Q_0\) itself also gives a failing node in every sufficiently large rank by the same spacing argument. These conclusions concern the mixed node-sign criterion. A simultaneous vanishing \(Q_0(x_0)=Q_1(x_0)=0\) calls for higher rank terms and finer node locations.

**Rank-density theorem for an interior quadratic contact.** Suppose \(0<x_0<1,\ Q_0(x_0)=Q_0'(x_0)=Q_1(x_0)=0,\ Q_0''(x_0)>0\). Let \(Q_2\) be the coefficient of \(n^{-2}\) in \(n^{-d}P\), using zero if absent. Define
\[
 W(v)=\tfrac12 Q_0''(x_0)v^2+Q_1'(x_0)v+Q_2(x_0),\qquad
 \theta_0=\arccos\sqrt{x_0},\quad D=\pi\sin(2\theta_0).
\]
When \(W\) has two distinct real zeros, write \(I\) for the open interval between them and \(\ell=|I|\). Fix a sufficiently small neighborhood of \(x_0\). If \(\theta_0/\pi\) is irrational, the ranks having a strictly negative mixed numerator at a Jacobi node in that neighborhood have natural density \(\min(1,\ell/D)\). For every angle, \(\ell>D\) gives such a node in every sufficiently large rank. If \(\theta_0/\pi=p/q\) in lowest terms and none of the \(q\) phases
\[
 a_n=(n+3/2)\theta_0/\pi-1/4\pmod 1
\]
is an endpoint of \(I/D\) modulo 1, the failing ranks are eventually periodic modulo \(q\). Their residues are exactly those with \(D(a_n+\mathbb Z)\cap I\ne\varnothing\). If \(W\) is strictly positive everywhere, every node in that neighborhood has positive numerator in all sufficiently large ranks. The statement gives a local conditional criterion; the recorded bounded pairs already have strict free signs.

To prove it, put \(v=n(x-x_0)\). In a fixed small neighborhood,
\[
 n^{2-d}P(n,x)\ \ge\ c v^2-C|v|-C.
\]
This follows from the strict second derivative of \(Q_0\), the vanishing of \(Q_1(x_0)\), and bounded higher rank coefficients. On each compact \(v\)-interval the left hand side equals \(W(v)+O(1/n)\) uniformly by Taylor's formula. It therefore suffices to locate the bounded scaled offsets of actual nodes.

Set \(M=n+3/2\) and \(w(\theta)=(\sin\theta)^{3/2}A_n(\cos\theta)\). Its differential equation is \(w''+M^2w=3w/(4\sin^2\theta)\). On a closed interval from a positive angle below \(\theta_0\) to \(\pi/2\), the right-hand coefficient is bounded. At the center, even ranks have \(w'=0,\ w\ne0\), and odd ranks have \(w=0,\ w'\ne0\). Normalize the nonzero datum to 1 in the coordinates \((w,-w'/M)\). Variation of constants in \(\pi/2-\theta\), followed by the integral inequality with kernel bounded by \(C/M\), shows that \(w\) and its scaled derivative differ uniformly by \(O(1/M)\) from the corresponding cosine or sine and its scaled derivative. The derivative bound gives exactly one zero near each simple trigonometric zero in the interior; the value bound excludes all others outside those neighborhoods. Both parities give
\[
 M\theta_j=\pi(k+1/4)+O(n^{-1}),\qquad k\in\mathbb Z.
\]
Indeed \(M\pi/2\) modulo \(\pi\) is \(3\pi/4\) in even ranks and \(\pi/4\) in odd ranks. The even comparison cosine vanishes at \(\pi/2\) modulo \(\pi\), and the odd comparison sine at zero. Taylor expansion of \(\cos^2\theta_j\) at \(\theta_0\) now gives
\[
 n(x_j-x_0)=D(a_n-k)+O(n^{-1})
\]
for all bounded offsets, using the unreduced representative of \(a_n\). Every such lattice point occurs with the same error.

For phases whose lattice misses both endpoints of \(I\) by a fixed distance, the sign classification on that lattice holds for all large ranks by the two uniform approximations. If \(\ell>D\), the lattice point nearest the midpoint of \(I\) stays at least \((\ell-D)/2\) inside, uniformly in phase. Rational rotations use only the stated finite set of phases. For an irrational rotation the \(a_n\) are equidistributed modulo one, by the geometric-sum formula for each nonconstant Fourier character. The projection of \(I/D\) to the circle has measure \(\min(1,\ell/D)\); neighborhoods of its two endpoint residues have arbitrarily small measure. Squeezing the proportions proves the density formula, including \(\ell=D\). A double zero of \(W\), or a rational phase exactly at an endpoint, can require the next rank term.

For rational input polynomials the angle classification is decidable. If \(x_0\) has algebraic degree \(s\), then \(z=e^{2i\theta_0}\) satisfies \(z+z^{-1}=4x_0-2\) and has degree at most \(2s\). A root of unity of order \(q\) must satisfy \(\varphi(q)\le2s\), hence \(q\le8s^2\) since \(\varphi(q)^2/q=\prod_{p^a\parallel q}p^{a-2}(p-1)^2\ge1/2\). Testing these finitely many orders decides rationality. Moreover the endpoints of \(I\) and \(\ell\) are algebraic, while \(D\) is \(\pi\) times a nonzero algebraic number. The transcendence of \(\pi\) rules out \(\ell=D\), and a rational lattice can hit an endpoint only if it is zero. For \(\theta_0/\pi=p/q\) a zero lattice offset occurs exactly when \(4pn+6p-q\equiv0\pmod{4q}\). Such a residue exists precisely for \(q\equiv2\pmod4\), when it is unique modulo \(q\). Thus at a rational angle with two simple zeros of \(W\), the only endpoint exception from the density theorem requires \(Q_2(x_0)=0\) and that single residue.
