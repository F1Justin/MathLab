# Upper Jacobi frequencies from 450 when the second height is at most half the rank

Let \(r=\cos\theta\ge1/2\) be a zero of \(A_n=P_n^{(1,1)}/(n+1)\), and put \(u=\sin\theta\). For \(1\le H\le K<n\), every present mixed group of \(1^p,2^q,H,K\) has the strict outward node sign if \(K\le n/2\) and \(Ku\ge450\). The claim holds with independent finite nonnegative weights on every column and with no lower bound on \(Hu\).

Use the [mixed pair identity](../../../phase-nine/schubert/two-flag-theorem.md#the-mixed-prefix-for-any-two-heights) in the normalization of the [Legendre transfer](central-prefix-legendre.md#two-cut-convolution-bounds). If the raw mask \(S\) has last marked row \(s\), its pair at \(s<j\le H,\ j<k\le K\) contributes
\[
 c_S+\frac{F_{j,S}V_j+F_{k,S}V_k-F_{j,S}A_{k-j}V_k}{r}.
 \tag{1}
\]
Here \(V_j=A_{n-j}/A_{n-1}\) and \(F_{j,S}\) has the shift polynomial \(p_S(z)\). For the four raw masks these polynomials and pair drifts are
\[
\begin{array}{c|c|c}
S&p_S(z)&c_S\\ \hline
\varnothing&1&0\\
\{1\}&1-rz&1\\
\{2\}&1-bz^2&\alpha b\\
\{1,2\}&1-rz-yz^2&1+\alpha y
\end{array}
 \qquad b=1-\frac{5u^2}{4},\quad y=-\frac{u^2}{4},\quad
 \alpha=2+\frac3{n-1}.
\]
The four physical groups are the empty mask, the first mask, the sum of the two singleton masks, and the two-mark mask. The combined singleton mask uses only the first singleton at \(j=2\). The diagonal \(H=K\) uses the same mixed sum as \(H=K-1\), and \(H\le2\) is part of the [single-column reduction](central-prefix-legendre.md#recombining-the-physical-groups). Assume \(3\le H<K\) below. Write \(X=Hu,\ Y=Ku,\ \nu=nu\), so that \(\nu\ge2Y\ge900\) and \(u<0.867\).

## Reverse states and the Legendre deficit

Write \(V_j=\gamma_j(U_{j-1}+E_j)\), with \(U_{j-1}=\sin(j\theta)/u\). The [reverse-state recurrence](central-prefix-legendre.md#reverse-states-at-genuine-nodes) has a perturbation of norm at most \(b_k+e_k r/u\), where \(k=n-j\). For \(j\le n/2\), the coefficient bounds \(e_k<3.2/n^2,\ b_k<7/n^3\) give a step bound \(3.3/(n^2u)\). Telescoping against the free rotation bounds the state error at \(j\) by \(3.3j\exp(3.3j/(n^2u))/(n^2u)\). Dividing the second coordinate by \(u\) gives
\[
 |E_j|<\frac{3.4j}{n^2u^2},\qquad
 u|V_j|\le\gamma_j(1+1.7/\nu)<2.9 .
 \tag{2}
\]
The same normalization gives
\[
 1\le\gamma_j<2.83,\qquad
 \gamma_j-1\le3.657j/n,\qquad
 \gamma'_t\le\frac{3n^{3/2}}{2(n-t+1)^{5/2}} .
 \tag{3}
\]
For the second inequality take the secant of \((1-t)^{-3/2}\) on \([0,1/2]\); for \(ju\le8\) the secant on \([0,8/900]\) gives \(\gamma_j-1\le1.6j/n\). We will use
\[
 \int_0^{1/2}\frac{3}{2}(1-t)^{-5/2}t^{-1/2}\,dt=4
\]
from the substitution \(t=s^2/(1+s^2)\).

Take \(z=e^{i\theta}\), \(p_j=z^jA_j\), \(L=D+1\), \(x=Lu\), \(t=\arcsin r\), and \(N=L+1/2\). Put \(S_D^*=\sum_{j=1}^D A_j U_{j-1}/r\), \(d_D=2-u^2 S_D^*\). The [Legendre prefix identities](central-prefix-legendre.md#the-free-prefix) give \(d_D=2I/r\) and
\[
 I=P_L(r)\cos((L-1)\theta)+\frac{uP_L'(r)}{L+1}\sin((L-1)\theta),
 \qquad
 \sum_{j>D}p_j=\frac{4z^L}{1-z^2}
     \left(P_L(r)-\frac{iuP'_L(r)}{L+1}\right).
 \tag{4}
\]
For \(v(t)=\sqrt{\cos t}\,P_L(\sin t)\), the state \((v,v'/N)\) has initial norm \(a_L\le\sqrt{2/(3L-1)}\). Its equation is \(v''+(N^2+\sec^2(t)/4)v=0\). Perturbation of the free rotation now costs
\[
 \eta=\int_0^t\frac{\sec^2 s}{4N}\,ds=\frac{r}{4Nu}\le\frac{r}{4x}.
\]
Variation of constants bounds the state norm by \(a_L e^\eta\) and its error from the free state by \(a_L(e^\eta-1)\). Use the even and odd initial states in (4), and \(u^{1/2}uP_L'=v'+(\tan t/2)v\). As in the free-prefix calculation, \(\sqrt u\,I/a_L\) is \(\sin(3t/2)\) plus three errors bounded in modulus by
\[
 \frac{1}{2(L+1)},\qquad e^\eta-1,\qquad
 \frac{r e^\eta}{2u(L+1)}.
\]
For \(x\ge2\), \(L\ge3\), so their sum is at most \(1/8+1/7+2/7\), while \(\sin(3t/2)\ge1/\sqrt2\) on \([\pi/6,\pi/2]\). For \(x\ge3.5\), \(L\ge5\) and \(a_L\le0.846/\sqrt L\). Using \(r\ge1/2\), \(\sin(3t/2)/r\le3/2\) by monotonicity of sinc, and \(e^\eta\le(1-\eta)^{-1}\) gives
\[
 d_D\ge0\quad(x\ge2),\qquad
 d_D\le\frac{2(0.846)}{\sqrt{x}}
     \left(\frac32+\frac{0.867}{x}+\frac{3}{4x-1}\right)
 <\frac{3.35}{\sqrt{x}}\quad(x\ge3.5).
 \tag{5}
\]
In the complex combination in (4), the normalized state contributes to the two coordinates with operator norm at most one, and the tangent term contributes at most \(r/(2u(L+1))\) times its norm. Thus
\[
 \left|\sum_{j>D}p_j\right|
 \le\frac{2a_Le^\eta}{u\sqrt u}
           \left(1+\frac{r}{2u(L+1)}\right)
 <\frac{2.1}{u\sqrt{x}}
 \qquad(x\ge4).
 \tag{6}
\]

## Empty cuts

Use the [Jacobi envelopes](../../../phase-ten/schubert/free-frequency-cutoff.md#the-empty-increment-above-the-center)
\[
 |A_j|\le\min\{1,(9/4)(ju)^{-3/2}\},\quad
 |A_j|\le2(ju)^{-3/2}\ (ju\ge2),\quad
 \sum_{j\ge1}|A_j|<5.2/u.
 \tag{7}
\]
The termwise power bound and \(\sum_{j=1}^D j^{-1/2}\le2\sqrt D\) also give \(\sum_{j\le D}j|A_j|\le4.5\sqrt{Du}/u^2\). For \(D\le n/2\), summation by parts for \(S_{D,n}=\sum_{j=1}^D A_j V_j/r\) gives
\[
 u^2 S_{D,n}=2-\gamma_D d_D+
       \sum_{j<D}(\gamma_{j+1}-\gamma_j)d_j+\epsilon_D,\qquad
 |\epsilon_D|<87\sqrt{Du}/\nu^2 .
 \tag{8}
\]
The last inequality uses (2), the first moment of (7), and \(r^{-1}\le2\). The [free Fejér bound](upper-frequency-20000.md#empty-prefixes) gives \(-1.54<d_j\le2\). By (5), only \((j+1)u<2\) can contribute negatively to the Abel sum in (8), and (3) bounds that loss by \(1.54\cdot1.6\cdot2/\nu<5/\nu\). For \(Du\ge3.5\),
\[
 \gamma_Dd_D
 \le \frac{3.35}{\sqrt{Du}}(1-D/n)^{-3/2}<1.81 .
\]
The right side before the strict bound is log-convex as a function of \(Du\) on \([3.5,\nu/2]\). Its endpoint values decrease as \(\nu\) increases and are below \(1.81\) at \(\nu=900\). Hence \(r u^2 S_{D,n}>0.09\) in this range. For \(Du\le3.5\), use \(|d_j|\le2\) in the amplitude change to obtain
\[
 u^2|S_{D,n}-S_D^*|
 <6.4Du/\nu+87\sqrt{Du}/\nu^2 .
 \tag{9}
\]

For \(1.5\le X\le3.5\), the free Fejér formula has at least \(1/2\) of unnormalized mass on \(m\ge\lfloor H/2\rfloor\), by the symmetric beta-binomial argument in the [free increment calculation](../../../phase-ten/schubert/free-frequency-cutoff.md#the-empty-increment-above-the-center). Put \(M=m+1\ge2\), \(\phi=2\theta\), and \(v=M\phi\ge X\). On \(v\le\pi\), sinc monotonicity gives \(M\sin(v/M)\ge2\sin(v/2)\), so the normalized sine ratio is at most \(\cos(v/2)\). It is nonpositive on \([\pi,2\pi]\) and at most \(2/(3\sqrt3)\) for \(v\ge2\pi\), using \(\sin\phi/\phi\ge3\sqrt3/(4\pi)\). This yields
\[
 r u^2 S_H^*\ge\frac18\min\{1-\cos(X/2),1-2/(3\sqrt3)\}
 >0.0219X.
\]
Indeed \((X^2/8-X^4/384)/X\) increases through \(X=3.5\), so the two components are checked at \(1.5\) and \(3.5\), respectively. By (9) we obtain \(r u^2 S_{H,n}>0.0146X\).

For \(0.85\le X\le1.5\), \(H\ge3\) gives \(u\le1/2\) and \(H\theta\le(\pi/3)X\le\pi/2\). The [first-quadrant comparison](../../../phase-ten/schubert/angular-two-cut.md) gives \(V_j\ge U_{j-1}\ge2j/\pi\) for \(j\le H\). The derivative bound \(\|A'_j\|_\infty\le j(j+3)/4\) gives
\[
 A_j\ge1-\frac{X^2+3Xu}{4(1+r)}>3/8 .
\]
Summing and using \(r\ge\sqrt3/2\) proves \(r u^2 S_{H,n}> X^2/10\).

For \(X<0.85\), the [small-first-frequency bounds](../../../phase-ten/schubert/finite-upper-frequency.md#empty-pairs-when-the-first-frequency-tends-to-zero) give \(A_j V_j\ge5j/8\), \(1-A_j\le j^2u^2\), and \(\sum_{m\ge1}|A_m-A_{m-1}|<20\). For fixed \(j\), using (2) throughout \(k\le K\) gives
\[
 \sum_{k=j+1}^K|(A_k-A_jA_{k-j})V_k|
 <58j/u+2.9\cdot5.2\,j^2<71j/u .
\]
The first bound telescopes \(A_k-A_{k-j}\) and uses (7) on the remaining part. The positive row total \((K-j)A_jV_j\) dominates because \(5(Y-X)/8>71\). This proves the empty sign in that range.

For \(X\ge0.85\) use the two singles in (1), which in units \(ru^3\) contribute
\[
 (Y-X-u)\,r u^2S_{H,n}+X\,r u^2S_{K,n}.
\]
The three-piece term can be kept in the orientation \(k=j+\ell\le K\). By (2)–(3), \(u|V_k|\le(1+1.7/\nu)(1+3.657(j+\ell)/n)\). Summing the absolute values by (7) gives the following bounds in the same units:
\[
\begin{split}
 & (1+1.7/\nu)X\left[5.2+\frac{3.657}{\nu}
      (5.2X+4.5\sqrt Y)\right]<5.7X\qquad(X\le3.5),\\
 & (1+1.7/\nu)\left[5.2^2+\frac{3.657}{\nu}(5.2)(4.5)
     (\sqrt X+\sqrt Y)\right]<32 .
\end{split}
 \tag{10}
\]
In the first line use \(u\sum_{j\le H}|A_j|\le X\) and \(ju\le X\). The second uses the first moments for both forward factors. The constants follow from \(\nu\ge2Y\ge900\). For \(0.85\le X\le1.5\) and \(1.5\le X\le3.5\), the first single alone is greater than \(5.7X\) by the corresponding lower bound for \(r u^2S_{H,n}\). The second single is positive. For \(X\ge3.5\), the sum of the singles exceeds \(0.09(Y-u)>32\). This completes the empty group.

## Decorated cuts and tails

Let \(F_j\) be the physical decorated mask at its admitted rows, with absent terms set to zero. The raw identities \(F_{j,2}=F_{j,1}+rF_{j-1,1}+(u^2/4)A_{j-2}\) and \(F_{j,12}=F_{j,1}+(u^2/4)A_{j-2}\) give
\[
 |F_j|\le1.6u,\qquad |F_j|\le 11u(ju)^{-3/2}\quad(ju\ge8).
 \tag{11}
\]
For the first use \(|F_{j,1}|/u\le3/7\). For the second, the [Jacobi energy estimate](../../../phase-ten/schubert/free-frequency-cutoff.md#a-uniform-lower-bound-for-every-decorated-first-cut) gives
\[
 \frac{|\partial_\theta A_t|}{t+3}
 \le(\sqrt3+3/(tu))(tu)^{-3/2}\qquad(tu\ge2),
 \qquad \frac{|F_{j,1}|}{u}=\frac{|\partial_\theta A_{j-1}|}{j+2}.
\]
For \(t=j-1,j-2\), use \(tu\ge ju-2u\ge(1-2(0.867)/8)ju\ge6.266\). Each first-mask copy costs less than \(3.2(ju)^{-3/2}\), and the \(A_{j-2}\) shift costs less than \(0.63(ju)^{-3/2}\) by (7). This proves (11) even when the physical mask has three first-mask copies.

Summing the tail of (11) by its integral gives
\[
 \sum_{j\ge1}|F_j|<21.1,\qquad
 \sum_{j\le D}j|F_j|\le
 \begin{cases}
 1.6uD^2,&Du\le8,\\
 22\sqrt{Du}/u,&Du\ge8 .
 \end{cases}
 \tag{12}
\]
In the first sum, the two parts are at most \(12.8\) and \(22/\sqrt{8-u}\). In the first moment for \(Du\ge8\), the small part is at most \((51.2+6.4u)/u\) and the tail at most \(22(\sqrt{Du}-\sqrt{8-u})/u\).

Write \(C_{G,D,n}\) for the sum of \(F_jV_j/r\) through \(D\). For \(D\ge3\), write \(B_{G,D,n}\) for \(C_{G,D,n}\) plus \(\sum_{S\in G}(D-s)c_S\), and let a star replace \(V_j\) by \(U_{j-1}\) and \(\alpha\) by \(2\). The [uniform free first-cut margin](../../../phase-ten/schubert/free-frequency-cutoff.md#a-uniform-lower-bound-for-every-decorated-first-cut) is \(B^*_{G,H}>H/8\). Inserting (2)–(3) and (12) costs, per unit \(H\), at most
\[
 \begin{cases}
 \displaystyle\frac{2(1.6)^2X}{\nu}
 +\frac{2(2.83)(3.4)(1.6)X}{\nu^2}+\frac4n,& X\le8,\\[2mm]
 \displaystyle\frac{2(3.657)(22)}{\nu\sqrt X}
 +\frac{2(2.83)(3.4)(22)}{\nu^2\sqrt X}+\frac4n,& X\ge8 .
 \end{cases}
\]
The final term bounds the drift change. Both losses are at most their bounds at \(X=8,\ \nu=900,\ n\ge900\), which are less than \(1/8-1/18\). Thus \(B_{G,H,n}>H/18\).

To control the larger second cut, use its exact free limit. The first-return series \(\mathcal A(z)=\sum A_jz^j\) satisfies \(\mathcal A=1+rz\mathcal A-(u^2/4)z^2\mathcal A^2\), so \(\mathcal A(z)=2i/(uz)\) at \(z=e^{i\theta}\). The mask generating series are given by the [two-flag generating identities](../../../phase-nine/schubert/two-flag-theorem.md#a-complete-triangle-and-finite-edge-corrections), including the exceptional second row in the combined mask. Taking the imaginary parts divided by \(ru\) gives the three limits \(C^*_{G,\infty}=0,\ 3/2,\ 1/2\), in physical decorated order.

The physical shift polynomials at \(z=e^{i\theta}\) are \(-iuz,\ -3iuz+(5/4)u^2z^2,\ -iuz+(1/4)u^2z^2\). Their moduli are at most \(u,3u,u\), as follows by squaring. In each case their coefficients \(t_v\) satisfy \(\sum v|t_v|\le3\). For \(D u\ge4\), the shift identity for the tail reads
\[
 \sum_{j>D}F_j z^j
 =p_G(z)\sum_{\ell>D}p_\ell+
   \sum_{v\ge1}t_v z^v \sum_{\ell=D-v+1}^D p_\ell .
\]
Here \(p_G\) is the physical shift polynomial. Use (6) on the first term and (7) on the boundary, where \(\ell u\ge Du-u\ge(1-0.867/4)Du\). With \(Z=Du\), the resulting estimate is
\[
 u|C^*_{G,D}-C^*_{G,\infty}|
 <\frac{12.6}{\sqrt Z}+\frac{17.4}{Z^{3/2}}
 \le\frac{17}{\sqrt Z}\qquad(Z\ge4).
 \tag{13}
\]
For \(Z\ge450\) the right side can be replaced by \(13/\sqrt Z\). For \(Z<4\), (11) and \(u C^*_{G,\infty}\le1.5u\) give \(u|C^*_{G,D}-C^*_{G,\infty}|<14.2\).

Set \(J_j=C^*_{G,j}-C^*_{G,\infty}\). Abel summation against the tail yields
\[
 C_{G,K,n}
 = C^*_{G,\infty}+\gamma_K J_K-\sum_{j<K}(\gamma_{j+1}-\gamma_j)J_j+\epsilon .
\]
The part with \(ju<4\) costs at most \(14.2\cdot1.6(4+u)/\nu\) in units \(u\). For \(ju\ge4\) one has \(j\ge5\), so \(1/\sqrt j\le\sqrt{6/5}/\sqrt t<1.1/\sqrt t\) on \([j,j+1]\). Inserting (3) and integrating bounds that part by \(17\cdot1.1\cdot4/\sqrt\nu<75/\sqrt\nu\). For the error from (2), apply (12) at \(K\). Since the free limit is nonnegative,
\[
 uC_{G,K,n}>
 -\left[\frac{2.83(13)}{\sqrt Y}
 +\frac{14.2(1.6)(4+u)}{\nu}
 +\frac{75}{\sqrt\nu}
 +\frac{2(2.83)(3.4)(22)\sqrt Y}{\nu^2}\right]>-4.4 .
 \tag{14}
\]

## Decorated mixed signs

Use (2)–(3) with \(k=j+\ell\) and sum by (7) as in the first inequality of (10). The normalized decorated three-piece term \(T_G\) in (1) satisfies
\[
 |T_G|
 \le \frac{2(1+1.7/\nu)}{u^2}
    \left(\sum_{j\le H}|F_j|\right)
    \left[5.2+\frac{3.657}{\nu}(5.2X+4.5\sqrt Y)\right]
 <19 H/u .
\]
After division by \(H/u\), the \(X\)-dependent product is bounded by a positive affine function times \(\min\{1.6,21.1/X\}\), using (12). This product increases through \(X=21.1/1.6\) and decreases thereafter. At this \(X\), the resulting bound decreases in \(Y\) with \(\nu\ge2Y\), and is less than \(19\) at \(Y=450\).

The two singles and the constant drifts in (1) give \((K-H-1)B_{G,H,n}\), a residual second correction, and a remaining triangular drift. In each raw mask these last two terms are \((H-s)C_{S,K,n}\) and \(c_S(H-s)(H+1-s)/2\). In the combined group, the second correction is \((H-2)C_{G,K,n}+C_{\{1\},K,n}\), so (14) bounds it below by \(-4.4H/u\) for each physical group. The remaining triangular drift is at least \((H-2)(H-1)/4\), since the common pair drift is at least \(1/2\) in each physical group. For the combined group the extra first-mask drift is positive. Thus the decorated quotient exceeds
\[
 (K-H-1)H/18+(H-2)(H-1)/4-23.4H/u
 \ \ge\ H\left((K-1)/18-3/4-23.4/u\right)>0 .
\]
The last inequality follows from \(Ku\ge450,\ u<0.867\). This proves all four signs on the specified half-height range.

The arithmetic comparisons in the proof are recorded in [the rational margin checker](check_upper_forward_450.py).
