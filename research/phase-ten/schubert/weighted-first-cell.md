# Quadrature with the exact mass of the first cut

At a positive Jacobi node write \(r=\cos\theta,\ u=\sin\theta\). Let \(c\) be the positive \(J_1\) zero of the same index, \(Y=K\theta\ge1/3,\ H<K<n\), and \(X=H\theta\le1\). Assume \(\theta\le10^{-5},\ c<3\cdot10^9,\ \theta\sqrt{c+1}<1\). Write \(Q_0\) and \(Q_S\) for the actual empty and raw marked two-cut quotients, \(m_S=1,2,1\) for the raw masks \(\{1\},\{2\},\{1,2\}\). Set
\[
 X_0=\theta\sqrt{H(H+1)},\qquad X_S=(H-\max S)\theta .
\]
For every such integer pair of heights,
\[
 \begin{split}
  |\theta^3Q_0-E_0(X_0,Y)|&\le 500000\,\theta X_0^2Y,\\
  \theta^2 Q_S/m_S&\ge E_1(X_S,Y)-3\cdot10^6\,\theta X_SY
                   \qquad(H>\max S).
 \end{split}                                                       \tag{1}
\]
The [Bessel primitives](effective-double-height.md) are integrated on \(0<s<X_i,\ s<t<Y\). Both endpoints belong to this triangle, including \(H=K-1\). If \(H=K\) the actual triangles are exactly those for \(H=K-1\). A mask with no admissible first cut contributes zero.

## The first row as a divided difference

Put \(g=2J_1(t)/t,\ q(t)=-g(c-t)/g'(c)\), and \(\widehat q_i=uV_i/r\). The empty integrand divided by \(s\) extends smoothly to \(s=0\). Its value is
\[
 J(s,t)=g(s)\int_0^1q'(vs)\,dv
    +q(t)\left[\int_0^1g'(t-vs)\,dv
            -g(t-s)\int_0^1 g'(vs)\,dv\right].                    \tag{2}
\]
Each average is the integral form of a divided difference. In particular \(J(0,t)=1+q(t)g'(t)\). Use \(w(t)=(1+t)^{-3/2}\) and \(p_c(t)=c^{3/2}(1+c-t)^{-3/2}\). The [weighted comparison](weighted-edge-transfer.md) gives \(wp_c\le1,\ |g^{(a)}|\le16w,\ |q^{(a)}|\le16p_c\) for \(a=0,1,2\); the last inequality for \(a=2\) follows from the same formula for \(g''\). For \(0\le s\le1+\theta,\ 0\le t\le Y,\ t\ge s-\theta\), one has \(p_c(vs)<1.001\) and \(w(|t-vs|)\le3w(t)\) for \(0\le v\le1\). The same derivative bounds hold for negative short arguments by parity. Formula (2) and its first partial derivatives have absolute value below \(10000\). Indeed every differentiated summand has at most one \(q\) derivative and one long \(g\) derivative, whose product is bounded by \(16^2\cdot3\); all remaining short \(g\) derivatives have modulus at most one by the semicircle formula. Fewer than ten such terms occur.

We compare the true empty pair divided by \(j\) to (2) at \(s=j\theta,\ t=k\theta\):
\[
 \frac {q^0_{j,k}}j =
 A_j\frac{\theta}{u}\frac{\widehat q_j}{s}
       + \frac{A_k-A_jA_{k-j}}{ju}\widehat q_k.                    \tag{3}
\]
For \(1\le l\le n\) the finite difference \((A_l-A_{l-1})/u\) differs from \(g'(\beta)\) by at most \(140\theta w((l-1)\theta)\) whenever \((l-1)\theta\le\beta\le l\theta\). Apply the first raw comparison with error \(100\theta w(l\theta)\) to \(D_{l,1}\), use \((A_l-A_{l-1})/u=D_{l,1}/u+(r-1)A_{l-1}/u\), then move the argument by \(\theta\), at cost at most \(16\theta w((l-1)\theta)\). This also covers \(l=1\) by \(D_{1,1}=0\).

The initial reverse sample \(\widehat q_0\) vanishes exactly at the true node. Its increments satisfy
\[
 \frac{\widehat q_i-\widehat q_{i-1}}\theta
  =\frac{A_{n-i+1}-A_{n-i}}{u}\,\frac{u/\theta}{D_{n,1}/u}.
\]
For \((i-1)\theta\le v\le i\theta\), the finite forward difference in this formula differs from \(g'(c-v)\) by at most \(170\theta w(c-i\theta)\). In fact its comparison can be made at \((n-i+1)\theta\) with cost \(100+17.1\) in these units before the weight shift. Moving this endpoint to \(c-v\) costs at most \(1.5\theta\cdot16\) times the largest intervening weight because \(0<c-n\theta\le1.5\theta\). All these shifts change a weight by a factor less than \(1.001\). Furthermore \(|D_{n,1}/(u g'(c))-1|\le130\theta\) and \(|g'(c)|^{-1}\le c^{3/2}\). Since \(|u/\theta-1|\le\theta^2/6\), the reverse increment differs from \(q'(v)\) by less than \(2600\theta p_c(i\theta)\). For \(i\theta\le1\) the latter weight is at most one. Summing from the exact zero gives
\[
                |\widehat q_j-q(s)|\le2600\theta s.                \tag{4}
\]
This vanishing factor is needed when \(j=1\). With \(|q(s)|\le16s,\ |A_j|\le1,\ |A_j-g(s)|\le30\theta\), the first term in (3) differs from \(g(s)q(s)/s\) by less than \(3200\theta\).

For the remaining coefficient telescope \(A_k-A_{k-j}\) over its \(j\) steps. Its quotient by \(ju\) differs from \((g(t)-g(t-s))/s\) by at most \(420\theta w(t)\), using \(w(t-s)\le3w(t)\). Telescoping from \(A_0=1\) gives an error \(140\theta\) between \((1-A_j)/(ju)\) and \((1-g(s))/s\). The latter has modulus at most one. Now \(|A_{k-j}|\le17w(t-s),\ |A_{k-j}-g(t-s)|\le30\theta w(t-s)\). Adding both contributions bounds the error in the whole coefficient by
\[
       (420+140\cdot17\cdot3+30\cdot3)\theta w(t)
                  <7700\,\theta w(t).
\]
The corresponding continuous coefficient has modulus at most \(96w(t)\): the term involving the long averaged derivative and the term involving the long \(g(t-s)\) each cost at most \(48w(t)\). Using \(|\widehat q_k|\le17p_c(t)\) and \(|\widehat q_k-q(t)|\le2200\theta p_c(t)\), (3) therefore gives
\[
             |q^0_{j,k}/j-J(j\theta,k\theta)|<400000\theta.         \tag{5}
\]

## Cells of mass \(j\theta^2\)

Choose \(a_0=0,\ a_j=\theta\sqrt{j(j+1)}\). The empty discrete measure in (5) has first-coordinate weight \(j\). The corresponding continuous integrand in (2) has density \(s\,ds\). These fix the cell endpoints from \(\int_{a_{j-1}}^{a_j}s\,ds=j\theta^2\). Every point of this cell is within \(\theta\) of \(j\theta\), and \(a_H=X_0\le Y\). Comparison first with the rectangles \(a_{j-1}<s\le a_j,\ j\theta<t\le Y\) integrates (5) with weight \(s\,ds\,dt\) and total mass at most \(X_0^2Y/2\). Over each \(t\)-cell of width \(\theta\), (2) changes by at most \(20000\theta\). The horizontal boundary \(t=j\theta\) differs from \(t=s\) by at most \(\theta\), costing at most \(10000\theta X_0^2/2\). Since \(Y\ge1/3\), the first bound of (1) follows. This proof includes a bounded first height and the diagonal \(H=K-1\).

For a raw mask shift its first index to \(j'=j-\max S\), so \(1\le j'\le H-\max S\). Use ordinary cells ending at \(j'\theta,k\theta\), retaining \(k>j\). The earlier [point estimate](weighted-edge-transfer.md) costs at most \(610000\theta W+2u^2\), where \(W\le3\) everywhere on the triangle. Moving the first argument from \(j\theta\) to \(j'\theta\) costs at most \(78000\theta\) since \(|\partial_s e_1|\le13000W\). Ordinary cell integration costs at most \(78000\theta\) per unit area by the same two derivative estimates. The omitted strip along \(t=s\) has thickness at most \(3\theta\); \(|e_1|<1300\), hence its loss is bounded by \(11700\theta X_SY\). This proves (1) for every present original mask, including the \(\{1\}\)-only second row of the merged group.

## A common test at the bounded Bessel zeros

For \(0<\eta\le1\), the optional debit in the [triangle checker](check_triangle.py) subtracts \(\eta s\,{\bf1}_{s\le1}\) from \(e_0\) and \(\eta\) from \(e_1\). On a noninitial empty \(s\)-cell meeting \([0,1)\) the interval debit uses the upper endpoint, rounded upwards in fixed-point units. The first cell already encloses \(e_0/s\). Consequently a successful run proves on the whole triangle at the checked zero that
\[
 E_0(X,Y)\ge\frac{\eta}{6}\min(X^2,1)Y,\qquad
 E_1(X,Y)\ge\frac{\eta}{2}XY.                                     \tag{6}
\]
Indeed \(\int_0^b s(Y-s)\,ds\ge b^2Y/6\), with \(b=\min(X,1)\), and the area is at least \(XY/2\). For all \(c\ge160\), (6) is already an analytic theorem at \(\eta=2^{-10}\) by the [large-node derivative estimates](normalized-edge-slack.md).

The first bounded-node diagnostic uses exactly the original \(m=32\) mesh:

    python schubert/check_triangle.py --first 1 --last 1 --mesh 32 --coercivity-bits 10

If (6) holds at all fifty bounded zeros with this \(\eta\), every actual mixed group has its strict sign whenever \(\theta\le10^{-11}\). At \(H\theta\le1\), apply (1) at its own two endpoints. Here \(X_0^2\le(1+\theta) \min(X_0^2,1)\). At \(H\theta>1\), use the \(7\cdot10^6\theta Y\) global transfer from the [existing lower bound](normalized-edge-slack.md) against (6) at \(X=H\theta\). In both ranges the strict margins exceed the losses. The existing \(n\ge2000K,\ Ku\ge10^6\) and \(K\theta\le1/3\) theorems give the corresponding conditional whole-board bounds \(K\ge2\cdot10^{17}\) or \(n\ge4\cdot10^{20}\). Formula (1) itself needs no new computation. The currently unconditional whole-board cutoffs remain those in the preceding proof until all the bounded zeros have quantitative evidence.
