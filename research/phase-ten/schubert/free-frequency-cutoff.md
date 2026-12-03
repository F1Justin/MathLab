# A bounded frequency test for every free double-column group

Let \(r=\cos\theta,\ u=\sin\theta\), and let \(Q^*_{G,H,K}\) be any present free mixed quotient for \(3\le H\le K\). The following two cutoffs hold simultaneously for all heights.

* At \(1/2\le r<1\), increasing the second height from \(k-1\) to \(k>H\) strictly increases every group whenever \(ku\ge128\).
* At \(0\le r\le1/2\), all four quotients are strictly positive for \(K\ge750\). The empty quotient already has this property for \(K\ge337\). For a decorated quotient, \(H\ge52\) also suffices at every \(K>H\).

The [central finite test](free-central-certificate.md) has now passed and gives strict signs for all heights on \(0\le r\le1/2\). The compact scaled upper triangle has \(K\sin\theta<128,\ 10^{-3}<\theta\le\pi/3\), and the [outer-angle refinement](free-scaled-polynomials.md) lowers the frequency cutoff to 25 when \(r\ge63/64\). The [small-angle theorem](free-small-angle.md) covers the omitted angular edge. For fixed \(\theta\), the diagonal identity \(Q^*_{G,H,H}=Q^*_{G,H-1,H}\) and induction on the second height propagate the strict signs beyond the triangle. If \(H=3\) and the two-short group is first present when adding a second row, the positive increment starts from its zero empty sum. This is a reduction for the free polynomial, evaluated after imposing the Jacobi node relation and sending the rank to infinity.

## The empty increment above the center

Put \(S_H=\sum_{j=1}^H A_j U_{j-1}/r,\ X=Hu,\ Y=ku\), with \(A_j=P_j^{(1,1)}(r)/(j+1)\). The exact increment \(\Delta_k\) satisfies
\[
r u^2\Delta_k=r u^2S_H+u\sin(k\theta)
 \left[H A_k-\sum_{j=1}^H A_j A_{k-j}\right].                       \tag{1}
\]
Everywhere on the interval,
\[
 |A_j|\le\min(1,(9/4)(ju)^{-3/2}),\qquad
 |A_j|\le2(ju)^{-3/2}\ (ju\ge2),\qquad u\sum_{j\ge1}|A_j|<5.2.
\]
Indeed the [central energy](../../phase-nine/schubert/short-prefix.md) of \(u^{3/2}A_j\) is at most \(3/j\), by the displayed even and odd central formulas there, valid for every \(j\ge1\). The potential is at least \((1-3/[4(ju)^2])j^2\). This gives the second estimate. For the first, use \(|A_j|\le1\) up to \(ju=(9/4)^{2/3}>3/2\), and the same energy bound above this point. The integral of the decreasing envelope is \(3(9/4)^{2/3}<5.2\).

We need an explicit lower bound for the first term of (1) when the shorter cut is at moderate frequency. With \(T\sim\operatorname{Beta}(3/2,3/2)\), set \(w=1-T+Te^{2i\theta}\), and let \(b_m\) be the coefficients in powers of \(e^{2i\theta}\) of \(\sum_{j=0}^H\mathbb Ew^j\). Write \(\delta_m=b_m-2b_{m+1}+b_{m+2}\). The [convex sine-sum identity](../../phase-nine/schubert/large-rank-theorem.md) gives \(\delta_m\ge0\) and
\[
 u^2 S_H=\tfrac12\sum_{m\ge1}(m+1)\delta_m
   \left[1-\frac{\sin((m+1)\phi)}{(m+1)\sin\phi}\right],\qquad \phi=2\theta.
\]
For \(H\ge2\) put \(d=\lfloor H/2\rfloor\). Telescoping gives \(\sum_{m\ge d}(m+1)\delta_m=(d+1)(b_d-b_{d+1})+b_{d+1}\ge b_d\). The binomial tail identity for \(b_d\) is an expectation of \(T^{-1}\Pr(\operatorname{Bin}(H+1,T)\ge d+1\mid T)\). The unconditional beta-binomial law is symmetric about \((H+1)/2\), so this mass is at least \(1/2\).

For these \(m\), \(v=(m+1)\phi\ge X\). When \(v\le\pi\), the normalized sine ratio is the average of \(\cos(l\phi)\) over \(l=-m,-m+2,\ldots,m\), and these indices have mean square \(m(m+2)/3\). The inequality \(1-\cos t\ge2t^2/\pi^2\) through \(|t|\le\pi\) bounds the bracket below by \(v^2/(2\pi^2)\). On \([\pi,2\pi]\) the ratio is nonpositive. For \(v\ge2\pi\) use \(\sin\phi/\phi\ge3\sqrt3/(4\pi)\) on \([0,2\pi/3]\), giving a bracket at least \(1-2/(3\sqrt3)>3/5\). Since \(r\ge1/2\), these estimates show
\[
 r u^2 S_H\ge\min\{X^2/(16\pi^2),\,3/40\},
 \qquad r u^2 S_H>3/40\quad (X\ge4).                             \tag{2}
\]
For large \(X\) the same prefix admits the stronger estimate \(r u^2 S_H\ge2r-8\sqrt 2/(\pi\sqrt X)\). Indeed its exact value is \(2r-\Re(e^{-i\theta}\mathbb E[w^{H+1}/T])/2\). Split the beta integral at \(b=1/[2(H+2)u]\). Its portion below \(b\) costs at most \(16\sqrt b/\pi\). Above \(b\), integrate against the derivative of \(w^{H+2}/[(H+2)(e^{2i\theta}-1)]\), using the decreasing density factor \(T^{-1/2}(1-T)^{1/2}\). This costs at most \(8/[\pi(H+2)u\sqrt b]\), proving the claim for \(X\ge1\).

Assume \(Y\ge128\). For \(4\le X\le22\), split the convolution in (1) at \(k/2\). Its cost after multiplication by \(u\) is at most \(2\cdot2\cdot2^{3/2}(5.2)/Y^{3/2}<60/Y^{3/2}\). The other error is at most \(2X/Y^{3/2}\). Their sum is below \(104/128^{3/2}<3/40\). For \(X\ge22\), replace the first term by its stronger lower bound \(1-8\sqrt2/(\pi\sqrt{22})>0.23\), while the error is at most \(2/\sqrt{128}+60/128^{3/2}<0.22\). For \(4/5\le X\le4\), keeping the longer argument \((k-j)u\ge Y-X\) bounds the entire error by \(4X/(Y-X)^{3/2}<X/330\). This is smaller than (2).

For \(X<4/5\), the bound \(\theta/u\le2\pi/(3\sqrt3)\) gives \(H\theta<1\). For \(j\ge2\), \(A_j\ge1-j(j+3)\theta^2/8\ge11/16\) and \(U_{j-1}/j\ge5/6\). Each empty pair contributes at least \((A_jU_{j-1}-j/2)/r>0\), by the [semicircle covariance inequality](angular-two-cut.md). The \(j=1\) term is positive at every \(r\ge1/2\), since its exact value is \(1+D_{k,1}U_{k-1}/r\), and \(|D_{k,1}|/u\le4/(3\pi)<1/2\). This last bound also handles \(H=1\) directly in the other frequency ranges. This proves the empty increment assertion.

## A uniform lower bound for every decorated first cut

For every \(H\ge3\) and \(0\le r\le1\), each of the three grouped *single*-column free quotients \(B_{G,H}\) exceeds \(H/8\). The [small integer checker](check_free_single_margins.py) verifies heights 3 through 21 using the original three masks and positive Bernstein subdivisions in \(r^2\). The 57 checks passed on Kanako with 115 positive leaves and maximum depth two. [Actual run](../verification/free-single-margins.log)

For \(H\ge22\) at \(r\le1/2\) the [central correction bound](../../phase-nine/schubert/central-all-ranks.md) gives \(B_{G,H}\ge(H-2)/2-7>H/8\). At \(r\ge1/2\) put \(d=4/(3\pi)<3/7,\ b=1-5u^2/4\ge1/16\). The [free single-column formulas](../../phase-nine/schubert/large-rank-theorem.md) give \(B_{1,H}\ge H-1-dH\) and \(B_{12,H}\ge5(H-2)/8-dH\). For the combined second group at \(b\le1/4\), they give \(B_{2,H}\ge(1-d)H-2-25/12\), using \(u^2\ge3/5\). At \(b\ge1/4\) they give \(B_{2,H}\ge(1+2b-3d)H-1-4b+d\ge (3/14)H-11/7\). All these lower bounds exceed \(H/8\) in the specified range.

At \(r\ge1/2\), each new second-height increment is its first-height quotient \(B_{G,H}\) plus
\[
 \frac{\sin(k\theta)}{ru}\sum_{j}\big[F_{k,S}-F_{j,S}A_{k-j}\big]
\]
summed over each admissible original mask. At \(j\ge3\) combine \(F=D_1+D_2\) for the second group, and at \(j=2\) retain only \(D_1\). For every such grouped or exceptional factor we have \(|F_i|/u<2\) and, when \(iu\ge64\), \(|F_i|/u<7(iu)^{-3/2}\). For the first bound, use \(|D_{i,1}|/u\le d\) and the two exact shifts \(D_{i,2}=D_{i,1}+rD_{i-1,1}+u^2A_{i-2}/4,\ D_{i,12}=D_{i,1}+u^2A_{i-2}/4\). For the second, \(|D_{i,1}|/u=|\partial_\theta A_{i-1}|/(i+2)\). With \(t=i-1\) or \(i-2\), the same Jacobi energy gives \(|\partial_\theta A_t|/(t+3)\le(\sqrt3+3/(tu))(tu)^{-3/2}<1.9(iu)^{-3/2}\), since \(tu\ge iu-2\ge62\). The remaining shift costs at most \((64/62)^{3/2}(iu)^{-3/2}/2\). The asserted grouped envelope follows.

At \(Y\ge128\), either \(ju\) or \((k-j)u\) is at least \(Y/2\). The absolute correction per row, counting the group only once, is therefore at most \(2(7+7\cdot2^{3/2})Y^{-3/2}<54Y^{-3/2}\). There are at most \(H\) rows and \(54/128^{3/2}<1/8\). This proves strict increase in every decorated group.

## The whole central interval

We use a bounded derivative for the *summed* triple convolution. Put \(a=e^{i\theta},\ p_j=a^j A_j=\mathbb E w^j\), and \(P=\sum_{j\ge1}|p_j|\). On \(0\le r\le1/2\), uniformly in all indices,
\[
 P<3.8,\qquad (j+1)|p_j|\le1.4 .
\]
Indeed for a semicircle variable \(V\), \(Z=r+iuV\), geometric summation gives \(P\le\mathbb E[(|Z|+|Z|^2)/(u^2(1-V^2))]\). Here \(\mathbb E(1-V^2)^{-1}=2\), \(\mathbb E[|Z|^2/(1-V^2)]=2-u^2\), and Cauchy–Schwarz bounds the remaining expectation by \(\sqrt{2(2-u^2)}\). The result is below 3.8 at \(u^2\ge3/4\). The central energy gives \(|A_j|<2.16j^{-3/2}\) since the potential exceeds \(j^2\), proving the second bound for \(j\ge4\). At \(j=0,1,2,3\) use the explicit polynomials \(1,r,(5r^2-1)/4,(7r^3-3r)/4\).

For integers \(1\le d\le e<N\) set \(T=\sum_{j=d}^e\sum_{l=1}^{N-j}p_jp_l\). Then \(|T|<3.8^2\) and \(|\partial_\theta T|<63\), including all empty boundary sums. To see the second estimate, write \(\beta=2ie^{2i\theta}/(1-e^{2i\theta})\), so \(p_j'=\beta j(p_{j-1}-p_j)\) and \(|\beta|=1/u\). Shifting both differentiated indices gives the exact identity
\[
 T'/\beta=2T+d p_{d-1}\sum_{l=1}^{N-d}p_l+\sum_{j=d}^e p_j
 -(e+1)p_e\sum_{l=1}^{N-e-1}p_l
 -(N+2)\sum_{j=d}^e p_jp_{N-j}.
\]
In the last term use \(N+2=(j+1)+(N-j+1)\). The total bound is \([2P^2+(4\cdot1.4+1)P]/u<63\). Each shifted triple sum in an original mask is of this form, with a prefactor \(t_v(r)a^v\) for a shift by \(v\). The total absolute coefficients are at most \(2.75\) even for the combined second group, since \(|b|,|y|\le1/4\) and \(|r|\le1/2\), with \(y=-u^2/4\). Their angular derivatives sum to at most \(2.75\) as well, using \(|(ra)'|=1,\ |(ba^2)'|\le1.75,\ |(ya^2)'|\le0.75\). At \(r=0\) the imaginary parts vanish by parity. Integration from \(\pi/2\) to \(\theta\), followed by division by \(ru\), costs at most \(\arcsin(r)/(ru)\le2\pi/(3\sqrt3)<1.21\). Accordingly the normalized triple term has absolute value below 77 for the empty group and below \(1.21\cdot2.75(63+3.8^2)<258\) for every decorated group.

For the empty group in the central interval, \(u^2S_H>0.23\) for every \(H\ge3\). Indeed its value at \(r=0\) is \(\sum_{m\text{ odd}}(m+1)\delta_m\ge3/4\). The latter bound follows by pairing consecutive indices as in the [central Catalan calculation](free-central-blocks.md): at even \(H=2a\ge4\) the value is \(\sum_{v=1}^a2\operatorname{Cat}_v/4^v\ge3/4\), and the following odd term is positive; \(S_3(0)=5/4\). With \(\eta=\pi-2\theta\le\pi/3\), the sine ratio at odd \(m\) is \(-\sin((m+1)\eta)/[(m+1)\sin\eta]\). It can be positive only when \((m+1)\eta>\pi\), where it is at most \(2/(3\sqrt3)\). The Fejér formula now gives \(u^2S_H\ge(3/8)(1-2/(3\sqrt3))>0.23\), with the endpoint interpreted continuously. For \(K>H\), the two single cuts sum to \((K-H-1)S_H+H S_K\). Hence \(Q^*_{\varnothing,H,K}>0.23(K-1)-77>0\) for \(K\ge337\).

For a raw short mask of last row \(s\), its triangular constant drift divided by its per-pair drift equals \((K-H-1)(H-s)+(H-s)(H+1-s)/2\). Combining the first term with the corresponding short single cut yields \((K-H-1)B_{G,H}\). The remaining quadratic drift in any group is at least \((H-2)(H-1)/4\). For the combined group this follows by adding the \(s=1\) drift to the possibly negative \(s=2\) drift, using \(2b\ge-1/2\). The residual second single cut is bounded below by \(-7H\), by the [central prefix bounds](../../phase-nine/schubert/central-all-ranks.md). In the combined group its precise form is \((H-2)(C_{1,K}+C_{2,K})+C_{1,K}\), with \(C_{1,K}\ge-4\) and \(C_{1,K}+C_{2,K}\ge-7\). We conclude
\[
 Q^*_{G,H,K}>(K-H-1)H/8+(H-2)(H-1)/4-7H-258.                    \tag{3}
\]
For \(H\ge52,\ K\ge H+1\) this is positive. For \(K\ge750\) the right side is \([H^2+(K-63)H]/8-257.5>0\) already at \(H=3\), and increases thereafter. The diagonal reduces exactly to \((H-1,H)\). This completes the central assertion.
