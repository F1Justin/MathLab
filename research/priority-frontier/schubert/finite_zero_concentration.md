# Finite-rank concentration of complex Schubert zeros for every Ferrers shape

Let \(t_1,\ldots,t_n\) be the zeros, with multiplicity, of the \(Z\)-polynomial of any positive Schubert shape of rank \(n\ge2\). The assertion also holds for arbitrary nonnegative weights on individual allowed rook placements, with the empty placement given positive weight. Set \(x_j=(1+t_j)/(1-t_j)\). Let \(z_j,z_j^{-1}\) be the two solutions of \(x_j=(z+z^{-1})/2\), and let \(\phi_j\in(0,\pi)\) be the argument of the solution in the upper half-plane. Define \(g_j=|\log|z_j||\), independent of the choice. For a negative real zero, \(g_j=0\) and \(\phi_j=2\arctan\sqrt{-t_j}\).

**Theorem.** For every shape and every such weighting,
\[
 \sum_{j=1}^n g_j\le L_n,\qquad
 \left|\#\{j:\phi_j\in I\}-\frac{n|I|}{\pi}\right|
 \le \frac8\pi\sqrt{2nL_n}
 \quad\text{for each angular interval }I\subseteq[0,\pi],
\]
where \(L_n=\log[4n\,4^{n-1}/\binom{2n-2}{n-1}]<\log(8n^{3/2})\). Both are finite-degree estimates with no restrictions on the number of rows, columns, or selected rooks.

In particular, for \(L\ge0\) and \(0<\delta<\pi\), the number of zeros with \(e^{-L}\le|t_j|\le e^L\) and angular distance at least \(\delta\) from the negative axis is at most
\[
 \frac{L_n}{\operatorname{arctanh}(\sin(\delta/2)/\cosh(L/2))}.
\]
Indeed \(z=(1+\sqrt t)/(1-\sqrt t)\) is one solution. With \(\Re\sqrt t\ge0\), this gives \(g_j=\operatorname{arctanh}(2\Re\sqrt{t_j}/(1+|t_j|))\). The angle bound and \(\#\{j:g_j>\epsilon\}\le L_n/\epsilon\) imply that for every sequence of shapes and weights the empirical measure of the complex \(x_j\) converges weakly to the arcsine law on \([-1,1]\). To see this, discard those \(g_j>\epsilon\); the others differ from \(\cos\phi_j\) by at most \(e^\epsilon-1\). First let \(n\) tend to infinity and then \(\epsilon\) to zero.

## A contraction and a leading coefficient

Use [Alexandersson's Motzkin–rook formula](https://www.symmetricfunctions.com/schubertMatroidZ.htm). Divide \(F(x)=Z(t)/(1-t)^n\) by the sum of all placement weights, so that it is a convex combination of \(F_{n,J}\), the transformed paths required to be positive at the times \(J\). A horizontal step has weight \(x\); an up/down pair has weight \((x^2-1)/4\). At \(x=\cos\phi\) the step operator is \(T=xI+i\sin\phi\,(S+S^*)/2\), where \(S\) is the unilateral shift on nonnegative heights. Its norm is at most one by the spectral theorem. Inserting the orthogonal projection off height zero at each required time makes \(F_{n,J}\) a zero-to-zero matrix element of a product of contractions. Therefore
\[
                          \sup_{-1\le x\le1}|F(x)|\le1.             \tag{1}
\]

The leading coefficient contributed by a path with \(k\) upward steps is \(4^{-k}>0\). Every set of required times permits every path strictly above zero at all interior times. Their polynomial is \((x^2-1)A_{n-2}(x)/4\), by deleting the exterior up and down steps and lowering the interior heights by one. The unrestricted path polynomial is \(A_m=P_m^{(1,1)}/(m+1)\), with leading coefficient \(2^{-m}\binom{2m+2}{m}/(m+1)\). Consequently the leading coefficient \(a_n\) of the convex average satisfies
\[
             \frac{a_n}{2^n}\ge
 \frac{1}{(n-1)4^n}\binom{2n-2}{n-2}
 =\frac{1}{4n\,4^{n-1}}\binom{2n-2}{n-1}.                       \tag{2}
\]
The elementary Wallis bound \(\binom{2m}{m}\ge4^m/(2\sqrt m)\) for \(m\ge1\) gives the displayed simpler bound. This bound also follows by induction from \((2m+1)/(2m+2)\ge\sqrt{m/(m+1)}\).

## Applying the circle inequalities

The reciprocal polynomial \(Q(z)=2^n z^n F((z+z^{-1})/2)/a_n\) is monic of degree \(2n\) with constant one. Equations (1) and (2) give \(\log^+\|Q\|_{|z|=1}\le L_n\). Since \(Q\) has exactly the reciprocal pairs above, Jensen's formula gives
\[
 \sum_j g_j=\frac1{2\pi}\int_0^{2\pi}\log|Q(e^{i\theta})|\,d\theta\le L_n.
\]
Boundary zeros are allowed and their logarithmic singularities are integrable. Apply [Soundararajan's Theorem 2](https://arxiv.org/abs/1802.06506), the circle discrepancy inequality of Erdős and Turán with constant \(8/\pi\), to \(Q\). Its mean positive logarithm is at most \(L_n\). The transformed polynomial has no real roots outside \((-1,1)\), since such a root would correspond to \(t>0\), where the path formula is positive, or to an endpoint, where only the positively weighted empty placement contributes. Each pair \(z,z^{-1}\) therefore has exactly one member on the open upper half-plane. A single upper arc counts the desired angles and gives the second estimate.

The circle inequality is classical. The shape-independent contribution here is (1)–(2), which give the logarithmic bound on total departure from the negative axis for the entire Schubert family. The estimates control locations of complex zeros; in particular the concentration bounds allow a root to lie very close to the negative axis without being real.
