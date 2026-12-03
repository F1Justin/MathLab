# An explicit unrestricted second-height cutoff

**Theorem.** For every integer \(K\ge10^{120}\), every \(n>K\), every \(1\le H\le K\), all \(p,q\ge0\), and all independent finite nonnegative column weights, the Schubert board \(1^p,2^q,H,K\) has exactly \(n\) simple negative \(Z\)-zeros. The cutoff is simultaneous in the rank, both height ratios and the first height itself. It makes the earlier [unrestricted large-height theorem](double-large-height.md) effective. The all-height question still includes the bounded second heights below this cutoff.

Use \(r=\cos\theta>0,\ u=\sin\theta\) at a positive Jacobi node. The [explicit short-proportion theorem](finite-short-proportion.md) already treats \(n\ge2000K\). The [finite-frequency theorem](finite-upper-frequency.md), with its central counterpart, treats \(Ku\ge10^6\) at every rank. In the remaining region \(n<2000K,\ Ku<10^6\). Consequently \(u<10^{-114}\), \(\theta<2\cdot10^{-114}\), and \(\theta/u<1.001\). Let \(c\) be the positive zero of \(J_1\) of the same index. With \(M=n+3/2\), [Sturm comparison](finite-edge-brackets.md) gives \(c/M\le\theta\le c/\sqrt{M^2-1}\). In particular
\[
             0<c-n\theta\le 3\theta/2,\qquad 3<c<3\cdot10^9 .
\]
Write \(X=H\theta,\ Y=K\theta<c\), and assume \(Y\ge1/3\), since the [all-rank angular theorem](angular-two-cut.md) covers the complementary case. The proof compares the actual mixed group directly to the two previously certified continuum functions and supplies a common numerical margin across the possible indices.

## A common lower bound from the Bessel triangles

Put \(g(t)=2J_1(t)/t,\ q(t)=-g(c-t)/g'(c)\), and \(L(Y)=\int_0^Y[1+g'(t)q(t)]\,dt\). On \(0\le s<t\le c\) the two primitive integrands are
\[
 e_0=g(s)q(s)+[g(t)-g(s)g(t-s)]q(t),\qquad
 e_1=1+g'(s)q(s)+[g'(t)-g'(s)g(t-s)]q(t).
\]
Write \(E_i(X,Y)\) for their integrals over \(0<s<X,\ s<t<Y\). For every positive Bessel zero \(c\),
\[
  E_0(X,Y),\,E_1(X,Y)>10^{-47}
      \quad\text{if } 10^{-22}\le X\le Y\le c,\ Y\ge1/3.           \tag{1}
\]

Set \(a=1/256\). For \(X\le a\) we have \(Y\ge16X\); the [all-node small-first inequalities](interior-triangle.md) give \(2E_0/(X^2Y)>1/16,\ E_1/(XY)>1/16\) by substituting \(X\le1/256,\ Y\ge1/3\). They imply (1).

Now \(X\ge a\). For the first fifty zeros use the [directed triangle checker and its audit](../verification/triangle-review.md). Its mesh width \(h=1/m\) has \(8\le m\le32\). For \(X\ge h\), the two signed integer tests have slack at least one, in four times the integration units \(6m^3 2^{20}\), on all cells outside the first row. In a diagonal cell with a nonnegative diagonal entry the two tests separately bound its two old corners by the same \(1/(24m^3 2^{20})\), as in the audit. Thus the continuous integral is bounded below by this number. For \(a\le X\le h\) we have \(Y\ge h\). The first diagonal integrand is at least \(2^{-20}s\) for empty and \(2^{-20}\) for decorated, since its lower integer was strictly positive in the [successful run](../verification/all-bessel-triangles.json). In the part \(h\le t\le Y\), the first-row lower entries have nonnegative integrated whole-plus-partial column prefix. Hence the complete first row costs at least \(2^{-20}h X^2/6\) or \(2^{-20}h X/2\), respectively, by integrating the first diagonal. Both bounds are more than \(10^{-14}\).

At every other zero \(c>160\) by \(c_i>i\pi\). For \(Y\le c/2\) the [large-node proof](fifty-interior-nodes.md) gives \(\partial_Y E_i>0\) throughout. For the decorated integral this follows from the pointwise positive pair up to \(Y=25\) and from its strictly positive derivative thereafter. Since \(\partial_X E_i=0\) on the diagonal, \(E_i(X,Y)\ge E_i(a,a)\). On this tiny starting triangle the [origin bounds](interior-triangle.md) give \(e_0\ge sL'(t)-11s^2>0.9s,\ e_1\ge L'(t)-5s>0.9\), using \(L'(t)\ge1-0.28t^2\). Their integrals exceed \(10^{-9}\).

For \(Y\ge c/2\ge80\) the reflected estimates of the same large-node proof give \(E_0>Y-76\) at \(X\ge3\), \(E_0>0.37(Y-X)-7.55X\) at \(1\le X\le3\), and \(E_0\ge[35(Y-X)/96-15]X^2\) at \(X\le1\). These are all at least \(10^{-5}\) in the present range \(X\ge a\). They also give \(E_1\ge Y(X/2-6.5)-200\) at \(X\ge20\) and \(E_1\ge X[(Y-X)/4-9.9]\) otherwise. This proves (1) without an additional set of fixed-index certificates.

## Uniform finite-to-continuum error at the remaining nodes

Set \(D=10^{15}\). The [Bessel energy lower bound](interior-triangle.md) gives \(1/|g'(c)|\le c^{3/2}<D\). The semicircle integral gives \(|g|,|g'|,|g''|\le1\), more specifically \(|g'|\le3/8,\ |g''|\le1/4\). Thus \(|q|,|q'|\le D\), both integrands have modulus at most \(4D\), and each of their two partial derivatives has modulus at most \(5D\) on the full triangle.

Write \(F_{j,S}\) for a raw short mask and \(m_S=1,2,1\) in the order \(\{1\},\{2\},\{1,2\}\). The [uniform forward comparisons](free-small-angle.md) on this angular interval give
\[
 |A_j-g(j\theta)|<\theta,\qquad
 |F_{j,S}/(m_Su)-g'(j\theta)|<3\theta .
\]
At \(j=1\) the derivative comparison for the first mask also holds directly since \(D_{1,1}=0\). At the Jacobi node \(D_{n,1}=-rA_{n-1}\), so for every \(0\le j\le n\),
\[
 \widehat q_j:=u V_j/r=-A_{n-j}/(D_{n,1}/u),\qquad
 |\widehat q_j-q(j\theta)|<10^{31}\theta,\qquad |\widehat q_j|\le 2D.   \tag{2}
\]
Indeed the finite denominator differs from \(g'(c)\) by at most \(3\theta+(1/4)(3\theta/2)<4\theta\), giving reciprocal norm below \(2D\). The numerator differs from \(g(c-j\theta)\) by at most \(\theta+(3/8)(3\theta/2)<1.6\theta\). Subtraction of the two fractions yields (2).

For the empty triangle multiply the finite quotient by \(u\theta^2\); for a nonempty raw mask multiply by \(\theta^2/m_S\). The true sum then has weight \(\theta^2\) per pair, and its summand differs from the corresponding \(e_i(j\theta,k\theta)\) by at most \(10^{32}\theta\). This follows by substitution in the exact [two-cut formula](../../phase-nine/schubert/two-flag-theorem.md) using (2) and the forward error bounds. In the nonempty case the additional per-pair drift differs from \(m_S\), after division by \(m_S\), by at most \(4/n+3u^2<5\theta\), using \(n\theta>3\). For example the triple uses \((F_{j,S}/(m_Su)) A_{k-j}\widehat q_k\) in the decorated case, with the first factor of modulus below one.

The rectangles ending at \(j\theta,k\theta,\ j<k\) lie inside \(s<t\); replacing their point samples by integrals adds at most \(10D\theta\) times the area. The omitted diagonal half-cells have total area \(X\theta/2\) and omitting the at most two initial first rows of a decorated mask removes at most \(2Y\theta\). The full area is at most \(c^2\). Therefore the absolute error in either scaled group from \(E_i(X,Y)\) is smaller than
\[
 (10^{32}+10D)c^2\theta+10Dc\theta<10^{54}\theta .
\]
At \(\theta<2\cdot10^{-114}\) this is smaller than \(10^{-47}\), proving all raw signs at \(X\ge10^{-22}\). Each raw mask uses its own admissible first row. Adding the two appropriate positive raw quotients gives the combined short group.

## Bounded or very small first heights

Let \(X<10^{-22}\), still with \(Y\ge1/3\). For each admissible first row \(j\le H\), the unscaled empty pair divided by \(j\), or a decorated pair divided by \(m_S\), differs from \(L'(k\theta)=1+g'(k\theta)q(k\theta)\) by at most
\[
                         10^{17}X+10^{32}\theta <1/100 .              \tag{3}
\]
Here the normalization by \(j\) retains the signal even for a fixed first height.

For the empty pair its two terms are \(A_jV_j/(rj)\) and \([(A_k-A_jA_{k-j})/(ju)]\widehat q_k\). Strictly \(j/n\le X/(n\theta)<X/3\). In the exact [Volterra reverse identity](angular-two-cut.md), the state through \(j\) has norm at most \((1-j/n)^{-3}<2\). Using \(|U_{j-i-1}|\le j-i\) bounds \(|V_j-U_{j-1}|\le 4j^2/n\). Also \(|U_{j-1}/j-1|\le X^2\) by the sine formula and \(|1-A_j|\le j(j+3)(1-r)/4\le j^2 u^2\). The first term therefore differs from one by less than \(10X\). In the second term telescope \(A_k-A_{k-j}\) over its \(j\) consecutive differences. Each is \(D_{\ell,1}+(r-1)A_{\ell-1}\). Division by \(u\) and the derivative comparison show that the average differs from \(g'(k\theta)\) by at most \(4\theta+X/4\). The additional term \((1-A_j)A_{k-j}/(ju)\) has modulus at most \(ju\le X\). Equation (2) now proves (3). For a decorated pair use \(|F_j|/(m_Su)\le ju/4\), the [semicircle small-first bound](angular-two-cut.md), multiplying \(\widehat q_j-A_{k-j}\widehat q_k\). Its second-cut term approximates \(g'(k\theta)q(k\theta)\) by (2), and the normalized drift differs from one by at most \(5\theta\).

Finally the [certified Bessel prefix theorem](../../phase-nine/schubert/large-rank-theorem.md) gives \(L(Y)>Y/8\). Since \(|L'|,|L''|\le 3D\), right-end rectangles at \(k=j+1,\ldots,K\) give
\[
 \theta\sum_{k=j+1}^{K}L'(k\theta)
       \ge Y/8-3DX-3DY\theta > Y/9 .
\]
The loss from (3) is at most \(Y/100\), so every admissible complete \(k\)-row is strictly positive. This includes all fixed \(H\ge3\), and the second group has only its first original mask at \(j=2\). Heights below three merge with the shorter families. The known single-long and short-only grouped signs, endpoint values and alternating-node count give all \(n\) simple negative zeros. If every weight is zero this is the unperturbed Jacobi row.
