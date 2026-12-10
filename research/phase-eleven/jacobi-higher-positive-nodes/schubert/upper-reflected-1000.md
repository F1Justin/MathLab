# A uniform upper Jacobi frequency cutoff of 1,000

Let \(r=\cos\theta\ge1/2\) be any zero of \(A_n=P_n^{(1,1)}/(n+1)\), and put \(u=\sin\theta\). For every \(1\le H\le K<n\) with \(Ku\ge1\,000\), all present mixed groups of \(1^p,2^q,H,K\) have the strict outward node sign with independent finite nonnegative column weights. This lowers the all-height [upper cutoff of 20,000](upper-frequency-20000.md). The [forward half-height theorem](upper-forward-450.md) already covers \(K\le n/2\) from \(Ku\ge450\). Below assume \(K>n/2\).

Use the masks, \(V_d\), and drift normalization of the [pair identity](upper-forward-450.md). As there, the diagonal reduces to \(H=K-1\), and the single-column case gives \(H\le2\). Write \(X=Hu,\ Y=Ku,\ \nu=nu\), so \(u<0.867\) and \(n\ge\nu\ge Y\ge1\,000\).

## Reverse estimates in the longer orientation

For \(d\le n/2+2\) keep the forward proof's error \(|E_d|<3.4d/(n^2u^2)\). In this extended range the amplitude satisfies \(\gamma_d<2.84,\ \gamma'_d<9/n\). For \(d\le2n/3+2\), the reverse step coefficients satisfy \(e_k<7.1/n^2,\ b_k<22/n^3\), \(k=n-d\), so the state norm is bounded by \(\exp(7.2d/(n^2u))\). The coefficient bounds follow from \(q_k=3/[(2k+1)(2k+3)]\) in the [orthonormal-state recurrence](../../../phase-nine/schubert/central-all-ranks.md#the-orthonormal-reverse-recurrence). In the short range, \(2k+1\ge n-3\) gives the same \(e_k<3.2/n^2,\ b_k<7/n^3\) as in the forward theorem. In the long range use \(2k+1\ge2n/3-3\). In both ranges, \(e_k\le q_k(1-q_k)^{-3/2}\) and \(b_k\le(q_k-q_{k+1})/[2(1-q_k)]\).

By the secant of \((1-t)^{-3/2}\) on \([0,2/3]\), the amplitude satisfies \(\gamma_d\le1+6.3d/n\) for \(d\le2n/3\). The exponential bound for the state then gives
\[
 u|V_d|\le(1+4.9/\nu)(1+6.3d/n)
 \quad(d\le2n/3),\qquad u|V_d|<5.5
 \quad(d\le2n/3+2).
 \tag{1}
\]
For the last inequality, use \(\gamma_d<5.4\) and \(\exp(7.2(2/3+2/n)/\nu)<5.5/5.4\). The [unnormalized stretch product](../../../phase-ten/schubert/angular-two-cut.md) bounds the norm of \((rV_d-V_{d-1},uV_d)\) by \((1-d/n)^{-3}<28\) through \(d\le2n/3+2\). The recurrence \(V_{d+1}=rV_d+(1+3/(n-d))(rV_d-V_{d-1})\) gives
\[
 |V_{d+1}-V_d|<34,\qquad |V_d-rV_{d+1}|<34
 \qquad (d+1\le2n/3+2).
 \tag{2}
\]
Indeed both bounds follow from \(5.5+28(1+3/(n-d))<34\), using \((1-r)/u\le1\).

## Empty cuts

All first-half estimates for \(S_{D,n}=\sum_{j\le D} A_jV_j/r\) in the [forward theorem](upper-forward-450.md#empty-cuts) hold at \(\nu\ge1\,000\). They give \(r u^2S_{D,n}>0.09\) for \(Du\ge3.5\) on the first half. They give \(r u^2 S_{H,n}>X^2/10\) for \(0.85\le X\le1.5\), and \(r u^2 S_{H,n}>0.0146X\) for \(1.5\le X\le3.5\), whenever \(3\le H\le n/2\).

For \(D\le n/2\), \(u^2S_{D,n}<3.56\). When \(Du<2\), this follows by adding the small-amplitude error to the free bound \(u^2S^*_D<3.54\). When \(Du\ge2\), drop \(-\gamma_D d_D\) in the forward theorem's Abel identity because \(d_D=2-u^2S_D^*\ge0\). For its weighted sum use \(|d_j|\le2\) when \((j+1)u<3.5\), and \(d_j\le3.35/\sqrt{(j+1)u}\) for the rest. The amplitude secants and integral from the forward theorem give
\[
 u^2S_{D,n}
 <2+\frac{2(1.6)(3.5)}{\nu}+\frac{3.35(4)}{\sqrt\nu}
       +\frac{87}{\sqrt2\,\nu^{3/2}}<3.56 .
\]
The same upper bound holds for \(D=0\). Using the [exact full empty sum](central-prefix-legendre.md#reverse-states-at-genuine-nodes) and reflection, we obtain
\[
 r u^2S_{D,n}>r(4-24/n-3.56)>0.2
 \qquad(n/2<D<n).
 \tag{3}
\]
For \(n/3<D\le n/2\), the bound for the endpoint Abel term is \(\gamma_D d_D<3.35(2.83)/\sqrt{\nu/3}\). The potentially negative part of its weighted sum again costs at most \(5/\nu\), so \(r u^2 S_{D,n}>0.7\).

For \(H\le n/3\), split at \(k=(n+j)/2\) for each \(j\). On the first part set \(\ell=k-j\) and \(d=k=j+\ell\). On the other part set \(\ell=n-k\) and \(d=n-k+j=j+\ell\). Both parts give \(A_j A_\ell V_d\), with \(d\le2n/3\). The [forward amplitude envelopes](upper-forward-450.md#empty-cuts) and (1) bound the total three-piece term in units \(ru^3\) by
\[
 2(1+4.9/\nu)\left[5.2^2+\frac{6.3}{\nu}(5.2)(4.5)
                  (2\sqrt\nu)\right]<75 .
 \tag{4}
\]
If \(X\le3.5\), use \(u\sum_{j\le H}|A_j|\le X\), \(ju\le X\), and the absolute mass and first moment in \(\ell\). This gives the sharper bound
\[
 2(1+4.9/\nu)X\left[5.2+\frac{6.3}{\nu}(5.2X+4.5\sqrt\nu)\right]
 <12.5X .
 \tag{5}
\]
For \(H>n/3\), choose the first length at least \(n/3\) among \(j,k-j,n-k\). The other lengths \(a,b'\) satisfy \(d=a+b'\le2n/3\), so after reflection the factors are \(A_aA_{b'}V_d\). Summing by the same weighted envelopes with three regions gives at most \(3/2\) times the expression in (4), which is below \(111\).

In units \(ru^3\) the two singles are \((Y-X-u)r u^2S_{H,n}+Xr u^2S_{K,n}\). For \(H>n/3\) their total exceeds \(0.2(Y-u)>111\) by (3) and the improved first-half lower bound for \(D>n/3\). For \(H\le n/3,\ X\ge3.5\) it exceeds \(0.09(Y-u)>75\). For \(0.85\le X\le3.5\), the first single alone exceeds \(12.5X\) by its appropriate small-prefix lower bound.

Finally for \(X<0.85\) the [small-first-frequency row estimate](../../../phase-ten/schubert/finite-upper-frequency.md#empty-pairs-when-the-first-frequency-tends-to-zero) applies with the verified bounds \(2.9/u,\ 5.5/u,\ 34\) from the forward orientation and (1)–(2). The reflected indices in that argument are at most \(n/2+H<2n/3\). Its row loss is below \(274j/u\), while the positive first term is at least \(5(K-j)j/8\) and \(5(Y-0.85)/8>274\). This completes the empty group.

## Reflected decorated corrections

For any decorated group let \(C_{G,D,n}=\sum_{j\le D} F_j V_j/r\) as in the [forward theorem](upper-forward-450.md#decorated-cuts-and-tails). We show
\[
 C_{G,K,n}>-17.3/u \qquad (n/2<K<n).
 \tag{6}
\]
Set \(D=n-1-K<n/2\). The discarded tail beyond \(K\) is \(R_{G,D,n}=\sum_{l\le D}A_l W_l^G/r\), where
\[
 W_l=V_l-rV_{l+1},\qquad
 W_l^G=W_l,\quad 2W_l+rW_{l+1}+(u^2/4)V_{l+2},\quad
                         W_l+(u^2/4)V_{l+2}
\]
in decorated order. This comes directly from changing \(j\) to \(n-l\). Every reflected row in this sum admits both of the singleton masks.

Write \(W_l^{G,*}\) for the free expression. Since \(W_l^*=-\cos((l+1)\theta)\), we have \(W_l^{G,*}/r=\Re(\beta_G z^l)\) with \(z=e^{i\theta}\) and
\[
 \beta_G\in\left\{-z/r,\ \frac{-2z-rz^2-iuz^2/4}{r},\
                               \frac{-z-iuz^2/4}{r}\right\},
 \qquad |\beta_G|<5.5 .
\]
The sum of \(p_l=z^l A_l\) for \(l\ge1\) is \(1+2ir/u\) by the same first-return equation as in the forward theorem. Thus the three free values \(R^*_{G,\infty}=\Re(\beta_G(1+2ir/u))\) are respectively \(1,\ 3+5r^2/2,\ 1+r^2/2\). In particular \(0\le uR_{G,\infty}^*\le5.5u\).

The proof of the complex Legendre tail estimate in the [forward theorem](upper-forward-450.md#reverse-states-and-the-legendre-deficit) also gives \(2.5/(u\sqrt{(D+1)u})\) for the tail whenever \((D+1)u\ge2\). Indeed \(L=D+1\ge3,\ a_L\le(\sqrt3/2)/\sqrt L,\ e^\eta\le8/7\), and its tangent factor is at most \(1+1/4\). It follows that
\[
 u|R^*_{G,D}-R^*_{G,\infty}|\le\frac{13.75}{\sqrt{Du}}
       \quad(Du\ge2),\qquad
 u|R^*_{G,D}-R^*_{G,\infty}|<15.77
       \quad(Du<2).
 \tag{7}
\]
For the small range the direct bound is \(u|R^*_{G,D}|<11\).

The reverse perturbation in \(W_l^G\) retains the cancellation of neighboring \(V\)'s. To quantify it, write \(Z_l=V_l/\gamma_l\) and \(w_l=(rZ_l-Z_{l-1},uZ_l)\). The exact normalized recurrence gives
\[
 Z_l-rZ_{l+1}=\left(u-\frac{r^2(e_k-b_k)}{u}\right)w_{l,2}
                -r(1+b_k)w_{l,1},\qquad k=n-l.
\]
The free coefficient vector has norm one. Through \(l+1\le n/2+2\), the state error is below \(1.71/\nu\) and the coefficient-vector change below \(3.3/(n^2u)\). Using \(\gamma_l<2.84\), \(\gamma'_l<9/n\), and \(|Z_{l+1}|\le(1+1.71/\nu)/u\) gives
\[
 |W_l-\gamma_l W_l^*|
 \le 2.84\left(\frac{1.71}{\nu}+
          \frac{3.3(1+1.71/\nu)}{n^2u}\right)
        +\frac{9(1+1.71/\nu)}{\nu}<\frac{14}{\nu}.
\]
The combined expression additionally shifts \(\gamma_l\) in \(W_{l+1}^*\) and in \(U_{l+1}\). Since \(|W_{l+1}^*|\le1\) and \(|U_{l+1}|\le1/u\), the three physical groups satisfy the common bound
\[
 |W_l^G-\gamma_l W_l^{G,*}|
 <\frac{42+9u+(u/4)(2.84(1.71)+18u)}{\nu}<\frac{55}{\nu}.
\]
By \(\sum |A_l|<5.2/u\) and \(r^{-1}\le2\), this costs at most \(572/\nu\) in \(uR_{G,D,n}\).

For \(Du\ge2\), use Abel summation on \(\gamma_l\) against the free tail in (7). The endpoint term \(13.75\gamma_D/\sqrt{Du}\) is below \(9.76\) by log-convexity of \((1-D/n)^{-3/2}/\sqrt{Du}\) and the two endpoints \(Du=2,\nu/2\). For \(lu<2\), the difference weights sum to at most \(1.6(2+u)/\nu\). For \(lu\ge2\), \(l\ge3\), so \(1/\sqrt l\le\sqrt{4/3}/\sqrt t\) on \([l,l+1]\); integrating the amplitude derivative as before costs at most \(13.75\sqrt{4/3}\cdot4/\sqrt\nu\). The resulting estimate is
\[
 u R_{G,D,n}
 <5.5u+9.76+\frac{15.77(1.6)(2+u)}{\nu}
       +\frac{13.75\sqrt{4/3}\cdot4}{\sqrt\nu}+\frac{572}{\nu}
 <17.2 .
\]
For \(0<Du<2\), the direct free bound weighted by \(\gamma_D\le1+3.2/\nu\), plus \(572/\nu\), gives \(uR_{G,D,n}<17.2\) as well. At \(D=0\) the sum is zero. The [exact full correction formulas](../../../phase-nine/schubert/central-all-ranks.md#the-actual-finite-prefixes) give \(uC_{G,n-1,n}>-37/\nu\) in each case. Subtracting the reflected tail proves (6).

## Decorated mixed signs

If \(H\le n/2\), the forward theorem's bounds for \(B_{G,H,n}-B^*_{G,H}\) depend only on \(\nu\). At \(\nu\ge1\,000\) their absolute value is less than \((1/8-1/16)H\), so \(B_{G,H,n}>H/16\). For \(H>n/2\), the grouped linear drift is at least \(0.6(H-2)\), and \(Hu>\nu/2\). Hence \(0.6(H-2)-17.3/u>H/16\) by (6).

For \(H\le n/3\), apply the exact two orientations of (4) with \(F_j\) in place of \(A_j\), the amplitude in (1), and the [forward mask mass](upper-forward-450.md#decorated-cuts-and-tails) \(\sum_{j\le H}|F_j|\le\min(1.6X,21.1)\). The decorated three-piece term \(T_G\) satisfies
\[
 \frac{u|T_G|}{H}
 \le 4(1+4.9/\nu)\min\{1.6,21.1/X\}
        \left[5.2+\frac{6.3}{\nu}(5.2X+4.5\sqrt\nu)\right]
 <42.1 .
\]
The one-variable maximum in \(X\) of this upper bound is at \(21.1/1.6\). It decreases with \(\nu\), so the last comparison uses \(\nu=1\,000\). For \(H>n/3\), choose the first length at least \(n/3\) as in (4). In the two regions where \(j\) remains forward, use (1) and the mask mass \(21.1\). When \(j\) is reversed, \(d=n-j\le2n/3\), and its grouped reverse mask \(W_d^G\) satisfies \(|W_d^G|<104\) by (1)–(2). These three regions give
\[
 |T_G|<\frac{4(21.1)(5.2)(5.5)+2(104)(5.2)^2}{u^2}
       <\frac{8040}{u^2}<42.1H/u
\]
because \(Hu>\nu/3\).

The [triangular count](upper-forward-450.md#decorated-mixed-signs) gives the first-cut term \((K-H-1)B_{G,H,n}\), a second correction bounded below by \(-17.3H/u\) by (6), and remaining drift at least \((H-2)(H-1)/4\). The second correction in the combined group uses both the first single-mask and the combined bounds in (6). Therefore every decorated quotient is greater than
\[
 (K-H-1)H/16+\frac{(H-2)(H-1)}4-(17.3+42.1)H/u
 \ \ge\ H\big((K-1)/16-3/4-59.4/u\big)>0
\]
at \(Ku\ge1\,000\).

The numerical margins are recorded in [the rational checker](check_upper_reflected_1000.py).
