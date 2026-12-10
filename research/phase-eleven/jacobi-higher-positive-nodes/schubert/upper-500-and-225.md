# Upper Jacobi cutoffs of 500 at all heights and 225 below half rank

Let \(r=\cos\theta\ge1/2\) be a positive zero of \(A_n=P_n^{(1,1)}/(n+1)\), and put \(u=\sin\theta\). Every present mixed group of \(1^p,2^q,H,K\), with \(1\le H\le K<n\), has the strict outward node sign at \(Ku\ge500\). The conclusion holds already at \(Ku\ge225\) when \(K\le n/2\). All column weights are independent, finite and nonnegative.

Use \(X=Hu,\ Y=Ku,\ \nu=nu,\ u<0.867\) and the raw masks, corrections, and pair identity of the [450 forward theorem](upper-forward-450.md). As in that theorem it suffices to consider \(3\le H<K\). The changes below are a sharper Fejér mass bound for the empty group, a uniform free decorated first-cut bound \(H/5\), and a tighter upper bound for the empty prefix that is removed in the reflected orientation.

## The free first-cut bounds

For the empty free prefix \(S_H^*=\sum_{j\le H}A_jU_{j-1}/r\), let \(T\) have the beta law with parameters \(3/2,3/2\). Let \(M\) conditionally on \(T\) be binomial with parameters \(N=H+1,T\). With \(d=\lfloor H/2\rfloor\), the [free Fejér identity](../../../phase-ten/schubert/free-frequency-cutoff.md#the-empty-increment-above-the-center) uses coefficients \(b_j=\mathbb E[T^{-1}\mathbf 1_{M\ge j+1}]\) and weights \(\delta_j=b_j-2b_{j+1}+b_{j+2}\). Its tail mass is
\[
 \sum_{j\ge d}(j+1)\delta_j
 =b_d+d(b_d-b_{d+1})\ \ge\ 7/5 .
 \tag{1}
\]
To prove the inequality, the maximum atom of \(M\) is attained at \(d+1\) by its consecutive atom ratio
\[
 \frac{\Pr(M=m+1)}{\Pr(M=m)}
   =\frac{(N-m)(m+3/2)}{(m+1)(N-m+1/2)}.
\]
Thus \(p=\Pr(M=d+1)\ge1/(N+1)\). The posterior beta law gives \(\mathbb E(T^{-1}\mid M=m)=(N+2)/(m+1/2)\). In particular \(b_d-b_{d+1}\ge2p\). Let \(P=\Pr(M\ge d+1)\ge1/2\). Symmetry and \(\operatorname{Var}(M)=N(N+3)/16\) give
\[
 \mathbb E(M\mid M\ge d+1)\le
 N/2+\sqrt{N(N+3)}/4\le3N/4+3/8 .
\]
Indeed the conditional excess over \(N/2\) is \(\mathbb E|M-N/2|/(2P)\). Jensen's inequality for the posterior inverse therefore gives \(b_d\ge (4/3)P\). If \(H=2d\), then \(P=1/2\), so for \(d\ge3\) the right side in (1) is at least \(2/3+2d/(2d+2)>7/5\). If \(H=2d+1\), then \(P=(1+p)/2\), so for \(d\ge3\) the bound is \(2/3+(2d+2/3)/(2d+3)>7/5\). For \(H=3,4,5\) the respective exact masses are \(55/32,\ 103/64,\ 231/128\) by the beta moments.

For \(j\ge d\), the free Fejér bracket has \(v=(j+1)2\theta\ge X\). Its lower bound is \(1-\cos(X/2)\) on \(X\le v\le\pi\), one on \([\pi,2\pi]\), and \(1-2/(3\sqrt3)\) beyond \(2\pi\), as in the [forward empty-cut argument](upper-forward-450.md#empty-cuts). Inserting (1) gives
\[
 r u^2S_H^*>0.0613X \quad(1.5\le X\le3.5),
 \qquad
 r u^2S_H^*>0.215 \quad(X\ge3.5).
 \tag{2}
\]
For the first inequality bound the cosine term by \(X^2/8-X^4/384\), divide by \(X\), and use the endpoints for the increasing polynomial and the decreasing constant divided by \(X\). For the second, \(v\ge3.5>\pi\), so the lower bound is \(1-2/(3\sqrt3)\) throughout.

For the decorated first cuts use \(B^*_{G,H}\) in the same normalization. We claim
\[
                          B^*_{G,H}>H/5\qquad(H\ge3,\ r\ge1/2).
 \tag{3}
\]
The [rational checker](check_upper_500_and_225.py) proves this for \(3\le H\le17\). It forms the three free prefix polynomials from the \(A_j\) and \(U_{j-1}\) recurrences, removes the factor \(r\), uses even parity, and computes Bernstein coefficients in \(r^2\) on \([1/4,1]\). Exact bisection proves strict positivity on the leaves whenever a full interval needs subdivision. The 45 polynomials require 69 leaves and depth at most two.

For \(H\ge18\), write \(C^*_1=C^*_{\{1\},H}\) and \(D^*=\sum_{j=2}^H A_{j-2}U_{j-1}/r\). The [free prefix formulas](../../../phase-nine/schubert/large-rank-theorem.md#2-fixed-heights-and-the-infinite-rank-limit) give \(D^*\ge0,\ u^2D^*\le5,\ |C_1^*|\le d_0H\) for \(d_0=4/(3\pi)<3/7\). They also give the independent bound \(|C_1^*|\le 4/(\pi r u)\). Indeed the imaginary-part formula for \(C_1^*\) in that proof bounds it by \(\mathbb E(|2T-1|/T)/\sin(2\theta)\). The semicircle substitution gives \(\mathbb E(|2T-1|/T)=8/\pi\).

For the first mask, \(B^*_{\{1\},H}\ge(1-d_0)H-1\). For the two-mark mask,
\[
 B^*_{\{1,2\},H}=(1-u^2/2)(H-2)+C_1^*+(u^2/4)D^* .
\]
If \(X\le9\), then \(u\le1/2\) and this is at least \((7/8)(H-2)-(3/7)H>H/5\). If \(X\ge9\), use \(|C_1^*|\le 8/(\pi u)<2.55/u\) and the drift \(1-u^2/2\ge5/8\).

For the combined singleton mask, if \(b\le1/4\) use the [free lower bound](../../../phase-ten/schubert/free-frequency-cutoff.md#a-uniform-lower-bound-for-every-decorated-first-cut) \((1-d_0)H-2-25/12\). If \(b>1/4\), the second raw correction is \(S_H^*-1-bD^*\). This gives the lower bound \((1-d_0)H-2+b(2(H-2)-5/u^2)\). It suffices when the bracket is nonnegative. When the bracket is negative, \(u^2<5/[2(H-2)]\le5/32\), so \(b>4/5\). The alternative shift bound \((1+2b-3d_0)H-1-4b+d_0\) then proves (3).

## The forward range \(Y\ge225,\ K\le n/2\)

Now \(\nu\ge450\). The forward estimates for the reverse state and amplitude continue to hold with this rank-frequency bound. The step \(3.3/(n^2u)\) gives \(|E_D|<3.4D/(n^2u^2)\), and the secant of \((1-t)^{-3/2}\) through \(8/450\) is below \(1.6\). Thus the small-amplitude error bound \(6.4Du/\nu+87\sqrt{Du}/\nu^2\) for \(u^2|S_{D,n}-S_D^*|\) is valid whenever \(Du\le8\). Inserting this in (2) gives
\[
 r u^2S_{H,n}>
 \begin{cases}
  0.0467 X,&1.5\le X\le3.5,\\
  0.15,&3.5\le X\le4.5.
 \end{cases}
 \tag{4}
\]
For any first-half \(D\) with \(Du\ge4.5\), the weighted deficit \(3.35(1-D/n)^{-3/2}/\sqrt{Du}\) is below \(1.61\). This follows from its log-convexity in \(Du\) and the endpoint values at \(4.5,\nu/2\), bounded using \(\nu\ge450\). The negative part of the Abel sum is at most \(5/\nu\), and its state error at most \(87/(\sqrt2\,\nu^{3/2})\), as before. In particular \(r u^2 S_{D,n}>0.185\) throughout \(Du\ge4.5\).

The [same-oriented convolution bounds](upper-forward-450.md#empty-cuts) now give \(6X\) for the absolute empty three-piece term up to \(X=4.5\), and \(33\) globally, in units \(ru^3\). Indeed for \(X\le4.5\) their first right-hand side divided by \(X\) is at most
\[
 (1+1.7/\nu)\left[5.2+\frac{3.657}{\nu}(5.2(4.5)+4.5\sqrt Y)\right]<6 .
\]
For the global bound use \(\sqrt X\le\sqrt Y\le\sqrt{\nu/2}\) in the second right-hand side. The small-first row estimate still proves \(X<0.85\) since \(5(Y-0.85)/8>71\). For \(0.85\le X\le1.5\), \(r u^2 S_{H,n}>X^2/10\) as before. From \(X=0.85\) through \(4.5\), this and (4) show that \((Y-X-u)r u^2S_{H,n}\) alone beats \(6X\). For \(X\ge4.5\), the two singles exceed \(0.185(Y-u)>33\). This proves the empty group.

To transfer (3) use the improved first moment bound \(\sum_{j\le H}j|F_j|\le0.8(X+u)H\) when \(X\le8\) by \(|F_j|\le1.6u\). When \(X\ge8\) keep \(\sum_{j\le H}j|F_j|\le22\sqrt X/u\) and select the secant slopes \(c=1.68,2.16,3.657\) for \(H/n\le1/12,\ 1/12<H/n\le1/4,\ 1/4<H/n\le1/2\), respectively. The first-cut change per unit \(H\) is at most
\[
 \begin{cases}
 \displaystyle
 \frac{2(1.6)(0.8)(X+u)}{\nu}
 +\frac{2(2.83)(3.4)(0.8)(X+u)}{\nu^2}+\frac4n,&X\le8,\\[2mm]
 \displaystyle
 \frac{2c(22)}{\nu\sqrt X}
 +\frac{2(2.83)(3.4)(22)}{\nu^2\sqrt X}+\frac4n,&X\ge8 .
 \end{cases}
 \tag{5}
\]
In the three large ranges use \(X\ge8,\ X>\nu/12,\ X>\nu/4\), respectively, as lower bounds. At \(\nu\ge450\) the four losses are below \(1/5-1/8\), so \(B_{G,H,n}>H/8\).

For the second-cut comparison, the free tail estimate \(u|C^*_{G,K}-C^*_{G,\infty}|<13/\sqrt Y\) is still valid at \(Y\ge225\), because \(12.6+17.4/Y<13\). In the [forward Abel comparison](upper-forward-450.md#decorated-cuts-and-tails) insert \(Y\ge225,\ \nu\ge2Y\). It gives \(u C_{G,K,n}>-6.3\). Inserting the same parameters in the [decorated three-piece bound](upper-forward-450.md#decorated-mixed-signs), maximized at \(X=21.1/1.6\), gives \(|T_G|<20.3H/u\). The triangular drift gives the lower bound
\[
 H\big((K-1)/8-3/4-(6.3+20.3)/u\big)>0.766H/u>0 .
\]

## The reflected range \(Y\ge500,\ K>n/2\)

In this range \(\nu\ge500,\ n\ge576\). The [long reverse estimates](upper-reflected-1000.md#reverse-estimates-in-the-longer-orientation) hold unchanged with these thresholds. The coefficient bounds follow using \(k\ge n/3-2\) in the formulas for \(q_k,e_k,b_k\); the stretch product is bounded by \((1/3-2/576)^{-3}<28\). In particular the perturbation of the normalized state is at most \(7.2/(n^2u)\) per step through \(2n/3+2\), and the bounds \(5.5/u,\ 34\) on its indicated unnormalized values and differences still hold.

We first bound \(u^2 S_{D,n}<2.92\) whenever \(0\le D\le n/2\). If \(Du\ge2\), drop the nonpositive endpoint contribution in the Abel identity as in the [reflected empty-cut proof](upper-reflected-1000.md#empty-cuts). Its resulting upper bound \(2+2(1.6)(3.5)/\nu+3.35(4)/\sqrt\nu+87/(\sqrt2\,\nu^{3/2})\) is below \(2.92\). If \(Du<2,\ D\ge4\), then \(u\le1/2,\ r\ge\sqrt3/2\). Use \(|A_j|\le1,\ |U_{j-1}|\le j,\ |E_j|\le3.4j/\nu^2\), and \(\gamma_D\le1+3.2/\nu\) to get
\[
 u^2 S_{D,n}
 \le(1+3.2/\nu)(1+3.4/\nu^2)\frac{(Du)(Du+u)}{2r}<2.92 .
\]
For \(D=1,2,3\) in that small range, the free prefixes \(u^2S_D^*\) are at most \(3/4,\ 9/10,\ 9/10+3/7\), respectively. For the third, relative to \(D=2\) the extra term is \((1-w)(7w-3)(4w-1)/4\) for \(w=r^2\), at most \(3/7\). The small-amplitude error again gives the desired bound. Exact reflection now implies
\[
 r u^2 S_{D,n}>r(4-24/n-2.92)>0.51\qquad(D>n/2).
 \tag{6}
\]
On \(n/3<D\le n/2\) the forward deficit bound \(3.35(2.83)/\sqrt{\nu/3}\) and the usual Abel and state losses give \(r u^2 S_{D,n}>0.62\).

For \(H\le n/3\), the two orientations of the [reflected three-piece sum](upper-reflected-1000.md#empty-cuts) give an empty term below \(13.7X\) for \(X\le4.5\) and below \(82\) globally in units \(ru^3\). These bounds insert \(\nu\ge500\) and \(X\le4.5\) into the former small-\(X\) inequality, and \(\nu\ge500\) into the global inequality. The first single cut alone beats \(13.7X\) for \(0.85\le X\le4.5\) by (4) and \(r u^2S_{H,n}>X^2/10\) on \([0.85,1.5]\). For \(X<0.85\), the reflected small-first row estimate applies since \(5(Y-0.85)/8>274\). For \(X\ge4.5\), the two singles exceed \(0.185(Y-u)>82\) by (6) and the improved first-half estimate. Finally for \(H>n/3\), the three-region convolution costs less than \(123\), while the singles exceed \(0.51(Y-u)>123\). This proves the empty signs.

For decorated \(D>n/2\) the [reflected correction argument](upper-reflected-1000.md#reflected-decorated-corrections) gives
\[
                            uC_{G,D,n}>-18.8 .
 \tag{7}
\]
To check the constants with the smaller rank, the short normalized state through \(n/2+2\) has error at most \(1.72/\nu\) and amplitude at most \(2.85\), with derivative below \(9/n\). The exact neighboring difference still has \(|W_l-\gamma_lW_l^*|<14/\nu\). Including the shifted amplitude in the combined mask leaves \(|W_l^G-\gamma_l W_l^{G,*}|<55/\nu\). The free reflected limits and tails are unchanged. With \(\nu\ge500\), the endpoint bound for \(13.75\gamma_L/\sqrt{Lu}\) for a reflected prefix of length \(L\) is \(9.8\) rather than \(9.76\). The loss in (7), including the full signed correction, is therefore at most
\[
 5.5u+9.8+\frac{15.77(1.6)(2+u)}{\nu}
       +\frac{13.75(1.155)(4)}{\sqrt\nu}+\frac{572+37}{\nu}<18.8
\]
when \(Lu\ge2\). For \(Lu<2\) use the direct reflected sum bound \(11(1+3.2/\nu)\) plus \((572+37)/\nu\).

At \(H\le n/2\), the comparison (5) at \(\nu\ge500\) costs less than \((1/5-11/80)H\), so \(B_{G,H,n}>11H/80\). For \(H>n/2\), the same conclusion follows from the drift lower bound \(0.6(H-2)\), (7), and \(Hu>\nu/2\).

In the \(H\le n/3\) two-orientation sum, the remaining forward length \(\ell\) always satisfies \(\ell\le (n-j)/2\le n/2\). Thus in the [reflected decorated convolution estimate](upper-reflected-1000.md#decorated-mixed-signs) the term \(4.5\sqrt\nu\) in brackets can be replaced by \(4.5\sqrt{\nu/2}\). Maximizing at \(X=21.1/1.6\) and taking \(\nu=500\) gives \(|T_G|<48.3H/u\). For \(H>n/3\), the previous \(8040/u^2\) bound also gives this using \(Hu>\nu/3\ge500/3\). With (7) and the usual triangular drift, the full decorated quotient then exceeds
\[
 H\big((11/80)(K-1)-3/4-(18.8+48.3)/u\big)>0.88H/u>0 .
\]
This completes both frequency cutoffs.
