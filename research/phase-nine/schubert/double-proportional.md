# A two-dimensional range of moving double cuts

**Whole-board theorem.** There exist absolute constants \(L\in\mathbb N\) and \(0<\epsilon<1\) such that, for every integer \(n\), every pair of integers \(L\le H\le K\le\epsilon n\), every \(p,q\in\mathbb Z_{\ge0}\), and every assignment of finite nonnegative column weights to \(1^p,2^q,H,K\), the \(Z\)-polynomial has exactly \(n\) simple negative zeros. There is no restriction on \(K/H\). Both tall heights may grow in proportion to \(n\). The constants \(L,\epsilon\) are existential. The common transition estimate uses \(|\partial_Y^2 E|\le12\) on \(1\le X\le Y\); the [96-bit interval run](../verification/two-cut.log) certifies a lower bound greater than \(0.22075879\) for \(\partial_Y E\) on the entire remaining triangle. The equal and widely separated cut proofs below also give analytical proofs on two subfamilies.

Let \(Q^{(2)}_G=-M_G/(r A_{n-1})\) denote the four grouped mixed-prefix quotients in [the two-column identity (1)](two-flag-theorem.md), and put \(u=\sin\theta\) for a positive node \(r=\cos\theta\) of \(A_n\).

**Theorem.** Fix \(\delta>0\). Along every sequence of ranks and heights with \(H\le K\le(1-\delta)n\) and \(Hu\longrightarrow\infty\), all four mixed quotients are eventually positive. More precisely
\[
 u^2 Q^{(2)}_{\varnothing}/K\longrightarrow2,
 \qquad
 \frac{(Q^{(2)}_1,Q^{(2)}_2,Q^{(2)}_{12})}{HK-H(H+1)/2}
   =(1,1+\alpha b,1+\alpha y)+o(1).
\]
This permits both cuts to be proportional to the rank, and also permits \(H=o(K)\). The assertion concerns node signs. The lower-frequency edge requires a further argument to give whole-board real-rootedness in these families.

Write \(V_j=A_{n-j}/A_{n-1}\), \(x_j=A_jV_j/r\), \(S_D=\sum_{j=1}^D x_j\), \(S_0=0\). Uniformly through \(D\le(1-\delta)n\), when \(nu\ge1\),
\[
 u^2 S_D=2+O_\delta((Du)^{-1/2}+(nu)^{-3/2}),\qquad 1\le D\le(1-\delta)n.     \tag{1}
\]
Here is the free counterpart. With \(z=e^{2i\theta}, w=1-t+tz\) and \(t\) having law \(\mathrm{Beta}(3/2,3/2)\), geometric summation of \(e^{ij\theta} A_j=\mathbb E w^j\) gives
\[
 u^2 S_D^*=2-\frac{\operatorname{Re}(e^{-i\theta}\mathbb E[w^{D+1}/t])}{2r},
 \qquad S_D^*=\sum_{j=1}^D A_j U_{j-1}/r.
\]
For \(r\ge1/2\), the expectation is \(O((Du)^{-1/2})\). Its density factor is a fixed constant times \(t^{-1/2}(1-t)^{1/2}\). Split the integral at \(a=1/(Du)\) when \(Du\ge1\). The first piece costs \(O(\sqrt a)\). Integrate the second piece against the derivative of \(w^{D+2}/[(D+2)(z-1)]\); the monotone density there gives \(O(a^{-1/2}/(Du))\). For \(r\le1/2\) the real numerator vanishes at zero by parity. Its \(r\)-derivative is \(O(D^{-1/2})\). To see this use \(|w|^2=1-4u^2t(1-t)\) with \(u^2\ge3/4\). Differentiating \(w^{D+1}\) adds a factor bounded by \(C D t\). The endpoint integrals near zero and one then have density bounds \(C D t^{1/2}e^{-cDt}\) and \(C D(1-t)^{1/2}e^{-cD(1-t)}\). Each integrates to \(O(D^{-1/2})\). Differentiation of the exterior phase instead leaves the original density, whose integral has the same bound. Integration from zero proves the free estimate on the whole central interval.

For (1) use \(V_j=\gamma_j(U_{j-1}+E_j)\) from [the orthonormal recurrence](central-all-ranks.md), now up to \(j\le(1-\delta)n\). The same product proof gives \(\gamma_j=O_\delta(1),\ \gamma_{j+1}-\gamma_j=O_\delta(1/n)\). Abel summation transports the free estimate, since \(n^{-1}\sum_{j=1}^D(ju)^{-1/2}=O((Du)^{-1/2})\) and \(\gamma_1=1\). On \(r\ge1/2\) the orthonormal transfers differ from rotations by \(O_\delta(1/(n^2u))\). Their product is uniformly bounded at \(nu\ge1\), so \(|E_j|=O_\delta(j/(n^2u^2))\). The [Jacobi envelope](effective-onset.md) \(|A_j|\le12(1+ju)^{-3/2}\) now bounds the scaled error by \(O_\delta(\sqrt D/(n^2u^{3/2}))=O_\delta((nu)^{-3/2})\). On \(r\le1/2\), the additional derivative bound \(|\partial_r E_j|=O_\delta((j^2+j)/n^2)\) and the central Jacobi bounds \(|A_j|=O(j^{-3/2}), |A'_j|=O(j^{-1/2})\) give \(O_\delta(n^{-1/2})\) on summing the divided products, by differentiating the odd factor. This is absorbed in \((Du)^{-1/2}\).

For the empty group the two single-cut terms in the inclusion–exclusion formula add, exactly, to
\[
 (K-H-1) S_H+ H S_K.
\]
Indeed the coefficient of \(x_j\) is \(K-1\) up to \(H\) and \(H\) afterwards. By (1) this sum, scaled by \(u^2/K\), tends to 2. The triple product to subtract is \(\sum_{j<k} A_j A_{k-j} V_k/r\) over the allowed triangle. For \(r\ge1/2\) it costs \(O_\delta(u^{-3})\), since \(u|V_k|\le C_\delta\) and \(\sum |A_j|<17/u\). For \(r\le1/2\), \(V_k=O_\delta(1), V'_k=O_\delta(k+1)\). The product has odd parity, and differentiating as above bounds the entire cost by \(O_\delta(\sqrt K)\). Explicitly, for each \(k\) the sum of differentiated product bounds is \(O_\delta(k^{-1/2})\): split at \(j=k/2\) and use the convolution of the summable \((1+j)^{-3/2}\) envelope with either the same envelope or \((1+j)^{-1/2}\). Thus the scaled triple cost tends to zero.

For the decorated groups, the number of admissible pairs for a mask with largest short row \(s\le2\) differs from \(N=HK-H(H+1)/2\) by \(O(K)\). At the node the grouped constant drifts per pair are \(1,1+\alpha b,1+\alpha y\), uniformly bounded below for large \(n\). For \(r\ge1/2\) the absolute sums of the unscaled single-mask numerators \(D_{j,S}\) are \(O(1)\), by \(\sum |D_{j,1}|<13,\ \sum|A_j|<17/u\) and the two-shift identities. Hence the single-cut errors cost \(O_\delta((K+H)/u)\) and the triple terms cost \(O_\delta(1/u^2)\). For \(r\le1/2\) one can apply exactly the odd-factor bounds above, since \(|D_{j,S}|=O((1+j)^{-3/2})\) and \(|D'_{j,S}|=O((1+j)^{-1/2})\). They give \(O_\delta(K\sqrt H+H\sqrt K)\) for the single-cut terms and \(O_\delta(\sqrt K)\) for the triple terms. Each error is \(o(N)\). This proves the theorem.

## A pointwise sign for the three nonempty boundary groups

When \(K=o(n)\) and \(\theta\to0\), each individual two-cut contribution of the original masks \(\{1\},\{2\},\{1,2\}\), divided by its respective limiting multiplicity \(m=1,2,1\), is at least \(1/64-o(1)\), uniformly in admissible \(j,k\). The combined second group has multiplicity 3 for \(j\ge3\). At \(j=2\) only its \(\{1\}\) contribution is present. To see the bound let \(x=j\theta, y=k\theta\) and \(g(x)=2J_1(x)/x\). The raw reverse transfer gives \(uV_l=\sin(l\theta)+O(K/n)\) through \(K\). Uniformly in \(l\), \(A_l=g(l\theta)+o(1)\) and \(D_{l,1}/u=g'(l\theta)+o(1)\). On bounded frequencies these follow from the semicircle integral by approximating \((\cos\theta+iv\sin\theta)^l\) by \(e^{il\theta v}\), also after the single marked difference. Outside any fixed bounded-frequency interval both sides decay uniformly by the Jacobi and Bessel envelopes. The two-shift relations supply the other multiplicities. Since the drifts tend to \(1,2,1\), the limiting expression per pair is
\[
 1+g'(y)\sin y+g'(x)[\sin x-g(y-x)\sin y].
\]
For every \(t\ge0\), \(|g'(t)|\le3/8\) and \(|1-g(t)e^{it}|\le13/8\). For the first bound use \(3t^{-3/2}\) at \(t\ge4\). Below 4 the alternating Bessel series sandwiches \(-g'(t)\) between \(t/4-t^3/48\) and \(t/4-t^3/48+t^5/1536\): the omitted tail decreases in magnitude from its first term. The lower polynomial is at least \(-1/3\); the maximum of the upper one is below \(3/8\) by differentiation (the interior maximum occurs at \(t^2=(48-8\sqrt6)/5\)). For the second bound, at \(t\le3/2\) both \(g(t)\) and \(\cos t\) are positive and the modulus is at most \(\sqrt2\). At \(3/2\le t\le9/4\), \(0\le g(t)\le1-t^2/8+t^4/192<3/4\) and \(\cos t\ge-2/3\). The squared modulus is at most \(41/16<(13/8)^2\). For \(t\ge9/4\), \(|g(t)|\le2t^{-3/2}\le16/27<5/8\). Therefore the pair expression is at least \(1-(3/8)(1+13/8)=1/64\).

For the empty group there is also a pointwise positive regime when \(K=o(n)\) and \(Ku\to0\). In the semicircle representation let \(Z=r+iuv\). Independent copies and the difference-of-powers formula give \(|A_k-A_j A_{k-j}|\le j(k-j)u^2/4\), using \(\operatorname{Var}v=1/4\). Uniformly for \(j\le K\), \(A_j=1+o(1)\) and \(V_j/j=1+o(1)\). For the latter assertion, the free reverse recurrence with forcing \(3(rV_i-V_{i-1})/(n-i)\) and kernel \(U_{j-i-1}\) gives an error \(O(j^2/n)\), since \(|U_l|\le l+1\) and the raw states are uniformly bounded. Also \(U_{j-1}/j=1+o(1)\) since \(K\theta\to0\). Thus the normalized empty pair is \([A_jV_j+(A_k-A_jA_{k-j})V_k]/r\ge j(1-o(1))\).

## Closing the equal-cut transition

For sublinear equal cuts the transition at \(H\theta\to X\in(0,\infty)\) has a one-variable continuum test. Exact convolution gives \(Q^{(2)}_{\varnothing,H,H}=(H+1)S_H-\sum_{k=1}^H (k+1)B_k V_k/r\), since \([v^k]A(v)^2=(k+1)B_k\) by the first-return equation and Jacobi differentiation. Under the transition scaling, \(u^3 Q^{(2)}_{\varnothing,H,H}\) tends to
\[
 X\int_0^X g(t)\sin t\,dt+4\int_0^X g'(t)\sin t\,dt,
\]
using \(B_k\to8J_2(t)/t^2=-4g'(t)/t\) for \(k\theta\to t\). This last bounded-frequency approximation follows from the same semicircle integral with density proportional to \((1-v^2)^{3/2}\), or from the parameter-raised Dirichlet–Mehler formula. The limit follows by ordinary Riemann sums, using \(u\sim\theta\) and the uniform free-state bound above. Denote its value by \(F(X)\).

**Lemma.** \(F(X)>0\) for every \(X>0\). For \(X\ge3\), \(F(X)\ge X/10\).

Indeed, the Bessel derivative identities give
\[
 \int_0^X g(t)\sin t\,dt=2(1-J_0(X)\cos X-J_1(X)\sin X),\qquad
 \int_0^X g(t)\cos t\,dt=2(J_0(X)\sin X-J_1(X)\cos X).
\]
Integrating \(g'\sin\) by parts gives
\[
 F(X)/2=X-(X\cos X+4\sin X)J_0(X)
           -((X-4/X)\sin X-4\cos X)J_1(X).
\]
The Euclidean norm of the two coefficients of the Bessel terms is at most \(\sqrt{X^2+16}+4/X\le19X/9\) for \(X\ge3\). Also \((J_0^2+J_1^2)'=-2J_1^2/X\), and \(|J_0(3)|<27/100,\ |J_1(3)|<35/100\) by alternating Taylor bounds at 3 (use successive partial sums through degrees \(k=5,6\) of the usual Bessel series). Thus the Bessel norm is below \(9/20\) throughout \(X\ge3\), proving the quantitative claim.

For \(0<X\le3\) put \(a=1+v\) for a semicircle variable \(v\), and \(M_l=\mathbb E a^l=2^l(3/2)_l/(3)_l\). Symmetry gives
\[
 F(X)=\mathbb E\left[\frac{X(1-\cos(aX))+4(a-1)\sin(aX)}a\right]
      =\sum_{k\ge1}(-1)^{k+1}\frac{M_{2k-1}D_k}{(2k)!}X^{2k+1},
\quad D_k=1-\frac{8k(4k+1)}{(2k+1)(2k+2)(2k+3)}.
\]
The ratio \(M_l/M_{l-1}=(2l+1)/(l+2)\) gives the coefficient formula. For \(k\ge3\), \(1/3\le D_k<1\), directly by multiplication. From \(k=5\) onward the ratio of successive absolute summands is at most \(108/[(2k+1)(2k+2)]<1\). The tail following the first four terms is nonnegative. The first three absolute coefficients are \(1/6,11/480,11/5040\), and the fourth is \((715/64)(223/495)/40320<1/7800\). Hence \(F(X)/X^3\) is bounded below by
\[
 1/6-11y/480+11y^2/5040-y^3/7800,\qquad y=X^2.
\]
Its derivative is negative everywhere (the quadratic discriminant is negative), and at 9 the polynomial exceeds \(1/25\). This proves the lemma with rational bounds.

If \(K/H\to1\) in this transition, the difference between the mixed empty groups at \((H,K)\) and \((H,H)\) is \(O(H(K-H)/u)\), since each additional pair has absolute normalized cost \(O(1/u)\) by the bounded raw reverse state. After multiplication by \(u^3\) this tends to zero. Therefore the unequal cuts have the same strictly positive limit \(F(X)\).

For the near-equal assertion, failure would give, by choosing successively \(L=m,\epsilon=1/m,\tau=1/m\), arbitrarily large ranks with a failing mixed sign, \(H\to\infty, K/n\to0, K/H\to1\). The single-cut groups have their uniform large-rank theorem. Pass to a subsequence with \(Hu\) tending to zero, a finite positive limit, or infinity. At infinity the first theorem in this note handles all four groups. In either bounded case \(\theta\to0\) and all three nonempty groups have the uniform pointwise lower bound above. At zero the empty pair estimate applies since \(Ku\to0\); at a finite positive limit its mixed prefix has the strictly positive value from the lemma after scaling. These cases exhaust the positive nodes.

## Separated cuts

Failure in every sufficiently separated cone similarly produces \(H\to\infty, K/n\to0, K/H\to\infty\). Again it suffices to consider the empty group at finite or zero limiting \(Hu\). Suppose first that \(Hu\to0\). Then \(A_j=1+o(1)\) and \(V_j/j=1+o(1)\) uniformly through \(j\le H\), while \(u|V_k|\le1+o(1)\) through the larger cut. For every \(k\) use
\[
 |A_k-A_{k-1}|\le |D_{k,1}|+(1-r)|A_{k-1}|\le(3/8+o(1))u
\]
from the uniform derivative approximation and Bessel bound above. The normalized derivative identity gives \(0\le1-A_j\le j(j+3)(1-r)/4\); here \(|A'_j(r)|\le A'_j(1)=j(j+3)/4\) follows by passing to parameter \((2,2)\) and its integral bound. Consequently \(|A_k-A_jA_{k-j}|\le(3/8+o(1))ju\), uniformly for \(j\le H< K,\ j<k\le K\). Each empty pair is at least \((5/8-o(1))j\).

If \(Hu\to X\in(0,\infty)\), then \(Ku\to\infty\). At the small cut the free-state approximation yields \(u^2 S_H\to G(X)=\int_0^X g(t)\sin t\,dt\). It is strictly positive at every \(X>0\), since by semicircle symmetry
\[
 G(X)=\mathbb E[(1-\cos((1+v)X))/(1+v)]>0.
\]
At the larger cut \(u^2 S_K=O(1)\) by (1). Therefore \(u^2[(K-H-1)S_H+H S_K]/K\to G(X)\). The triple-product correction is \(O(u^{-3})\) before scaling and tends to zero after scaling since \(Ku\to\infty\). This proves the separated case. Taking the smaller admissible \(\epsilon\) and the larger \(L\) combines the two assertions. The node signs, parity and the endpoint value give the full simple-root count as in the single-column theorem.

For the intermediate ratio range the finite-frequency empty-group criterion in the sublinear scaling is positivity of
\[
 \int_{0<s<X,\ s<t<Y}\big[g(s)\sin s+g(t)\sin t-g(s)g(t-s)\sin t\big],ds\,dt
\]
for \(0<X<Y<\infty\). Write this integral as \(E(X,Y)\). It is enough to prove strict positivity on the fixed triangle \(1\le X\le Y\le25\). For \(0\le s\le X\le1\), \(|g(t)-g(s)g(t-s)|\le3s/8+s^2/8\), using the derivative bound and the semicircle variance. Also \(g(s)\sin s\ge(1-s^2/8)(1-s^2/6)s\). Thus the pair integrand is at least \(11s/48\) throughout this strip. For the opposite end differentiate:
\[
 \partial_Y E=G(X)+\sin Y\left[Xg(Y)-\int_0^Xg(s)g(Y-s)\,ds\right].
\]
If \(X\ge3\), the Bessel norm estimate above gives \(G(X)\ge11/10\). For \(Y\ge25\), \(X\le Y\), the absolute value of the bracket is at most \(2/\sqrt Y+57/Y^{3/2}<11/10\). For the integral, split at \(Y/2\), apply \(|g(t)|\le2t^{-3/2}\) on the long side and \(\int_0^\infty |g|<5\) on the short side. For \(1\le X\le3\), the same Bessel energy evaluated at 1 gives \(G(X)>1/5\), since \(|J_0(1)|<0.77, |J_1(1)|<0.45\). The bracket is then bounded by \(6/Y^{3/2}+6/(Y-3)^{3/2}<1/5\) for \(Y\ge25\). Therefore the function increases in \(Y\) there. For \(X\ge25\) it starts at the positive equal-cut value. For \(X\le25\) only its value at the top of the stated finite triangle is needed.

**Reduction for all ratios.** If \(E>0\) throughout \(1\le X\le Y\le25\), then there are absolute \(L,\epsilon>0\) such that **all** heights \(L\le H\le K\le\epsilon n\) give real-rooted boards with arbitrary finite nonnegative weights. In fact any sequence contradicting this claim would have \(H\to\infty\), \(K/n\to0\). Take an extended-real subsequential limit \(X=\lim Hu\) and then \(Y=\lim Ku\in[X,\infty]\). At \(X=\infty\), (1) and the first theorem handle every mixed group. At finite \(X\), the angle tends to zero and all present nonempty masks have the pointwise positive sign. If \(X=0\), the small-first-cut bound in the separated proof works at every \(Y\), including zero and infinity. If \(0<X<\infty=Y\), necessarily \(K/H\to\infty\), and the rescaled empty group tends to \(G(X)>0\) as in that proof. Finally, for \(0<X\le Y<\infty\), the bounded-frequency formulas \(A_l=g(l\theta)+o(1)\), \(uV_l=\sin(l\theta)+o(1)\) hold uniformly for all three indices of the empty pair. Multiplying the mixed empty prefix by \(u^3\) yields the ordinary double Riemann sum, with cell area asymptotic to \(u^2\), for \(E(X,Y)\). Its boundary has area zero, so varying lattice cutoffs have this same integral limit. The sign just established on the compact triangle, diagonal and exterior excludes every case.

A sufficient compact test is strict positivity of \(T=\partial_Y E\). On a common mesh of step \(h\) in the two coordinates, the integrand \(q(s)=g(s)g(Y-s)\) of its one convolution has \(|q''|\le2/4+2(3/8)^2=25/32<1\). The composite trapezoid error for the convolution is at most \(Xh^2/12\). The derivative bounds \(|T_X|\le3, |T_Y|\le2X+2(3/8)X\le3X\) follow directly from the displayed derivative formula. A nearest mesh point whose first coordinate is \(X_0\) thus controls its cell by an additional absolute error \((3+3(X_0+h/2))h/2\). Rounding both coordinates to the same mesh preserves their order. Positive lower bounds throughout imply \(E(X,Y)\ge E(X,X)>0\), which is the exact hypothesis of the all-ratios reduction.

The uniform improvement \(|T_Y|\le12\) on \(1\le X\le Y\) follows by differentiating the formula for \(T\). The terms without integrals cost at most \(X(|g(Y)|+|g'(Y)|)\), which is at most \(4.5\) for \(Y\le3\) and at most \(5/\sqrt Y<3\) for \(Y\ge3\). The two integral terms cost at most \(1.5\int_0^\infty |g|<7.5\). The line segment from a mesh center to its point stays within the triangle. Thus the checker may use the smaller cell error \((3+\min(12,3(X_0+h/2)))h/2\).

The [checker](check_two_cut_transition.py) covered all 296,065 centers at mesh \(h=1/32\), with 96-bit Arb arithmetic on Kanako. Its smallest certified lower endpoint after quadrature and both coordinate errors was \(0.22075879428482879993\ldots\) at \((X_0,Y_0)=(1,2)\). The process exited successfully with peak memory 18,198,528 bytes. This proves \(T>0\) on the entire triangle and completes the whole-board theorem for all \(K/H\). Explicit values for \(L,\epsilon\), unrestricted larger heights and all-rank double-column real-rootedness remain open. [Actual run](../verification/two-cut.log) · [Independent audit](../verification/two-cut-grid-review.md)
