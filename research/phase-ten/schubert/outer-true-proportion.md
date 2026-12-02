# Two true outer columns up to one sixty-fourth of the rank

For all \(1\le H\le K<n\) with \(n\ge64K\), every present double-column group has its strict true sign at every positive Jacobi node \(r\ge63/64\). The first height, all short columns and their nonnegative weights are arbitrary. In particular at \(K\ge6\cdot10^6\) this is a whole-board theorem: the remaining angular interval has \(u=\sqrt{1-r^2}>1/6\), where the [finite frequency theorem](finite-upper-frequency.md) supplies all its node signs. Together with the [unrestricted height cutoff](normalized-edge-slack.md) this proves the whole-board root count for arbitrary heights at all \(n\ge128\cdot10^{19}\). For the smaller heights \(K<6\cdot10^6\) in this last assertion one already has \(n\ge2000K\). The constant 64 here reflects the finite-to-free comparison at short second heights; it is uniform in the spectral angle.

Use \(r=\cos\theta,\ u=\sin\theta,\ V_j=A_{n-j}/A_{n-1}\). Through all \(k\le K\),
\[
   |uV_j-\sin(j\theta)|<0.029\,j/k \qquad (1\le j\le k).           \tag{1}
\]
As in the [true half-wave proof](true-first-half-wave.md) split \(V_j=\gamma_j W_{j-1}\). The variation bound from its monic recurrence holds without a half-wave restriction and gives
\[
 |uW_{j-1}-\sin(j\theta)|\le\epsilon_j/(1-\epsilon_j),\qquad
 \epsilon_j=\frac{3j}{4u(n-j)^2}.
\]
The bounded heights \(K\le25\) already have every true sign, so assume \(K\ge26\). Since the first actual angle exceeds \(\pi/(n+3/2)\), \(u/\theta>0.994\) and \(n\ge64K\), one has \(nu>3\). Thus \(\epsilon_k\le(3/4)(1/64)/[3(63/64)^2]<0.00404\). The convex function \((1-j/n)^{-3/2}-1\) bounds \(\gamma_j-1\) above and is at most \(j/k\) times its value at \(k\). Also \(\epsilon_j\le(j/k)\epsilon_k\). Together they give (1) since
\[
          (64/63)^{3/2}-1+(64/63)^{3/2}
                  (0.00404)/(1-0.00404)<0.029 .
\]

## The marked pairs

Every normalized free raw pair on this entire angular interval has a margin exceeding \(0.085\) **before division by \(r\)**. In the [outer pair proof](free-outer-decorated-pairs.md) sharpen its first forward estimate by the exact same differentiated bound:
\[
  |D_{j,1}|/u\le(\theta/u)^{3/2}
     \frac{(3/8)(j+1/2)+2\theta}{j+2}<0.379 .
\]
Here \(\theta<0.18,\ \theta/u<1.006\), and \(2\theta<9/16\). At \(k\theta\le\pi\) the nonnegative triple contribution and the two half-wave mask signs bound the adverse cost by \(2(0.379)\) in units of \(m_S\). The least normalized free drift exceeds \(0.945\). Beyond the first half-wave retain the original bounds \(1.71\) for the sine difference and \(0.155\) for the late marked term. The early raw factor divided by \(m_Su\) is now bounded by \(0.379,0.402,0.424\) in raw order. Subtract \(1.71\) times its respective bound and \(0.155\) from
\[
   63/64,\qquad (63/64)(1-5(0.177)^2/4),\qquad
                          (63/64)(1-(0.177)^2/2).
\]
The three results exceed \(0.085\). In passing to the finite rank, the three reverse changes in (1) cost at most \(3(0.424)(0.029)\) in these units; the only adverse drift change has magnitude below \(3u^2/[4(n-1)]\). It follows that every allowed raw marked pair still contributes strictly positively, retaining each raw mask in its proper row domain.

## Weighted transfer of the empty cut

Write \(\Delta_{H,k}\) for the increment adding \(k>H\) in the second column. The contribution from its first prefix has the weights \(j/k\) in (1), while the two terms at the late reverse index have their common difference
\[
 B_\theta=H\theta A_k-\theta\sum_{j=1}^H A_j A_{k-j}.
\]
Thus for \(y=k\theta,\ x=H\theta\),
\[
 |ru\theta(\Delta^n-\Delta^*)|
   <0.029\left(\theta\sum_{j\le H}(j/k)|A_j|+|B_\theta|\right).    \tag{2}
\]
If \(X=Hu\le17/20\), each empty pair is strictly positive. The [small-first estimates](free-scaled-polynomials.md) give \(A_j V_j\ge5j/8\) in the first quadrant, including \(j=1\). Its covariance loss before division by \(r\) is at most \(1.029j/2\). This includes the starting heights \(H=1,2\).

Assume now \(X>17/20\). The [Jacobi envelope](free-scaled-polynomials.md) implies \(|A_j|\le\min(1,3/(j\theta)^{3/2})\). Indeed the bound \(2/(ju)^{3/2}\) applies at \(ju\ge2\), and through \(ju=2\) the number \(3/(j\theta)^{3/2}\) exceeds one. The first sum in (2) is at most \(6\sqrt{x}/y\), by summing \((j\theta)^{-1/2}\) against its integral. The terms in \(B_\theta\) cost at most \(3/\sqrt y+(3/2)3^{2/3}\). For the second term use Cauchy–Schwarz and
\(\theta\sum_{j\ge1}\min(1,9/(j\theta)^3)\le\int_0^\infty\min(1,9/z^3)dz=(3/2)3^{2/3}\).
When \(y\ge\pi\), the full right side of (2) is at most \(0.029[9/\sqrt\pi+(3/2)3^{2/3}]<0.24\). The [certified free angular increment](free-angular-interpolation.md) exceeds \(0.25\) in the same units for \(\pi\le y\le26,\ x>17/20\). Hence these actual increments are strictly positive. For \(y\le\pi\) the [unrestricted first half-wave](true-first-half-wave.md) already proves the complete actual group.

It remains to treat \(Y=ku\ge25\); the two upper ranges overlap because \(\theta/u<1.006\). In (2) use \(u\) in place of the Riemann summation step \(\theta\), and \(X=Hu,Y=ku\). The early loss is at most \(0.029(6\sqrt X/Y)\) in units \(ru^2\Delta\). The [free tail estimates](free-scaled-polynomials.md) bound the absolute late coefficient \(B_u\) by
\[
  B_a=2X[Y^{-3/2}+(Y-X)^{-3/2}]\quad(X<Y),\qquad
  B_b=(2X+60)Y^{-3/2},\qquad B_c=2/\sqrt Y+60Y^{-3/2}.
\]
The first uses the envelope on both long forward factors at the places below, where \(Y-X\ge17\). The other two follow by splitting the convolution at half its length. Any of these bounds used for the free loss must be multiplied by at most \(1.029\) for the actual late factor.

For \(17/20<X\le2\) the true first singles themselves dominate the free first singles since \(A_j>0,\ V_j\ge U_{j-1}\) throughout this short prefix. The normalized free first prefix exceeds \(X^2/20\). The late cost is below \(1.029(4X/23^{3/2})<X^2/20\). For \(2\le X\le2.5\) and \(2.5\le X\le\pi\) the [two preserved free prefix estimates](free-all-to-finite.md) give respectively \(0.118,0.140\), while the late coefficient is below \(0.090,0.113\). The additional early loss is below \(0.029(6\sqrt\pi/25)<0.013\), preserving both signs. For \(\pi\le X\le4.3\), the same free Fejér bound gives \(0.205\), while \(B_a<0.161\) and the early cost is below \(0.015\).

At \(4.3\le X\le8\), the free prefix exceeds \(2(63/64)-3.61/\sqrt X\). Its difference from \(2X[25^{-3/2}+(25-X)^{-3/2}]\) is concave in \(X\) and exceeds \(0.06\) at both endpoints. The two finite perturbations cost at most \(0.029[6\sqrt8/25+0.36]<0.031\). At \(8\le X\le25\), subtract \(B_b\le(2X+60)/125\) from the same free prefix. The resulting concave lower bound exceeds \(0.08\) at both ends. The perturbations cost at most \(0.029[6/5+0.88]<0.061\). At \(X\ge25\) the first prefix exceeds \(1.24\), while \(B_c\le0.88\) and the early loss is below \(0.029(6/5)\). These cases prove all true increments beyond the first half-wave.

Finally the diagonal identity \(Q_{H,H}=Q_{H-1,H}\) and the increments for \(k>H\) give the complete empty groups by induction, using the already proved whole first half-wave for its initial segment. The single-column and short-column terms and the inherited Jacobi interlacer give the whole-board implications in the theorem.
