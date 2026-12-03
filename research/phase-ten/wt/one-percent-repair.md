# A sharp-size repair supported within \(1.99a+o(1)\)

For every sufficiently large core radius \(a\), the full window and both WT covers in the [one-sided core construction](positive-core-repair.md) can be realized with
\[
 \operatorname{rad}(V_a)\le \frac{199}{100}a+o(1),\qquad
 \|V_a-b_a\|_1+\|V_a-b_a\|_2=O(\delta_a),\qquad
 \varepsilon\asymp\delta_a,\quad T\asymp\inf\Delta\asymp a\delta_a .
\]
Thus for actual radius \(R\) the respective three quantities have orders
\(R^{-3/2}e^{-100\rho R/199}\), \(R^{-1/2}e^{-100\rho R/199}\), and \(R^{-1/2}e^{-100\rho R/199}\), with a deterministic symmetric table of declared radius \(O(R)\). The new exponent exceeds \(\rho/2\) by \(\rho/398\). Here are the rational interpolation and lag comparisons for this choice.

## Source positions and the actual cut

Retain \(J_0\), its two one-sided bounds, and \(u_c=41/40\) from the core proof. Its positive tilted norm is at most \(e^{a/30000}\) for all sufficiently large \(a\). In the [wide-cut method](wide-cut-interpolation.md), use
\[
 z_*=\tfrac{12}{5},\quad h(u)=(z_*-u)^{-1},\quad
 u_0=\tfrac98,\quad u_1=\tfrac{31}{25},\quad
 N=\lfloor a/28\rfloor,\quad S=\tfrac{37}{20}.
\]
Omit \(t<-a/40\) from the core only when forming the interpolation weights. The raw cutoff's omitted tilted norm is \(O(e^{-\rho a/20})\), and the added peaks' omitted norm is \(O(\delta_a)\) since \(t<0\). Thus the retained coordinates \(z=h(t/a)\) obey \(40/97\le z\le8/11\). Take two copies of the equispaced \(N+1\) nodes on \([113/100,123/100]\), rounding as before to carrier phases 0 and \(\pi/2\). The resulting coordinates \(h_j=h(v_j)\) lie in \([40/51,25/29]\), strictly to the right of every \(z\). Each rounded scaled gap is at least \((1/10-1/28)/N\); after \(h\) it is greater than \(1/(26N)\), since \((40/51)^2(1/10-1/28)>1/26\). Also \(|z-h_j|\le25/29-40/97<9/20\). Therefore the Lebesgue sum in total variation is at most
\[
          [\,2\cdot26\cdot(9/20)e\,]^N <64^N .
\]

For the analytic interpolant use the disk of center \(25/29\) and leftmost point \(1/200\). Its rightmost point is \(50/29-1/200\). The transformed kernel
\[
      h^{-3/2}\int_0^{a/3} w^{1/2}D(w/a)
                         \exp[-w(\xi-z_*+1/h)]\,dw
\]
is uniformly bounded on that closed disk for all \(\xi\ge S\). In fact \(\operatorname{Re}(1/h)\ge1/(50/29-1/200)>11/20=z_*-S\). For every boundary point \(\zeta\) of the disk and every node,
\[
 \frac{|z-h_j|}{|\zeta-h_j|}
 \le\frac{h_j-40/97}{h_j-1/200}
 \le\frac{25/29-40/97}{25/29-1/200}<\frac{21}{40}.
\]
The distance from the core interval to the contour is bounded below. The residue formula from the wide-cut proof bounds the interpolation error by \(O((21/40)^{N+1}e^{a/30000})\). Its decay exponent is strictly greater than \(11/500\), since \(\log(40/21)\ge38/61\) and \((38/61)/28-1/30000>11/500\).

Realize the two lists by real pulses as in that proof, here smoothing with radius \(e^{-5N}\) and reflecting. The tilted variation including the smoothing and reflection is \(O(64^N e^{a/30000})\le e^{4a/25}\), using \(\log64<4.2\). The smoothing error has exponential decay at least \((5-4.2)/28-1/30000>11/500\). The sum of the two unweighted norms is bounded by a constant times
\[
   \exp[-\rho u_0 a+(\log64+5/2)N+a/30000]\ \le\ e^{-(\rho+1/125)a},
\]
because \((4.2+2.5)/28+1/30000<0.24\) and \(\rho/8>1/4\). The top horizontal contour costs \(O(e^{a[4/25-(S-u_1)/3]})\) after extraction of \(e^{-\rho\xi a}\); its decay exponent exceeds \(11/500\) since \((S-u_1)/3-4/25=13/300\). Reflection and the omitted negative core tail have larger margins. Consequently \(C_a=J_0+E_a\) obeys
\[
 \begin{split}
 \|E_a\|_1+\|E_a\|_2&\le e^{-(\rho+1/125)a},\\
 \int e^{\rho t}|C_a(t)|dt&\le C e^{4a/25},\\
 |W*C_a(\xi a)|&\le e^{-(\rho\xi+11/500)a}\qquad(\xi\ge S).
 \end{split}                                                           \tag{1}
\]
In the one-sided core decomposition \(C_a-W=D_\infty+Z_a\), we can now take \(\|Z_a\|_1+\|Z_a\|_2=O(e^{-(\rho+1/150)a})\): the original peak trimming exponent \((\rho-1/1000)/40\) and the new \(1/125\) both exceed \(1/150\).

## Gaussian shoulder and the switch at its cutoff

Here \(B=199/100,\ H=5/4\). Prescribe
\[
   \zeta=1/10000,\qquad v=\frac{(B-H)^2}{2(\rho+\zeta)},\qquad
       I(t)=\frac{(|t|-H)_+^2}{2v},\qquad
       D(t)=\frac{(t-2H)_+^2}{4v}\quad(t\ge0).
\]
Thus \(I(B)=\rho+\zeta\), \(0.13<v<0.15\) and \(18v>\rho+1/10\) by \(2<\rho<2.1\). Use \(p=\delta_a\) and form \(J=C_a+p P_a\). The Gaussian rectangle estimate supplies a global negative bound \(W*G_a\ge-Ce^{-18va}\), and for \(0\le\xi\le B\) gives the additional positive term \(c a^{-3/2}e^{-I(\xi)a}\): here \(I(\xi)\le I(B)=\rho+\zeta<18v\). Trimming \(G_a\) costs supremum \(O(e^{-a(\rho+\zeta)})\), which is still exponentially smaller than \(p\). On \(0\le\xi\le2H\), the floor \(p^2P_a*P_a\ge c p^2a^{-3}\) absorbs these errors with the appropriate factor \(p\), and both negative error terms from the one-sided decomposition with residual exponent \(1/150\). On \(0\le\xi\le H\), the first one-sided core bound then gives nonnegativity and leaves density \(\gg\delta_a\) throughout \([a,a+1]\), exactly as in the core proof.

On \(H\le\xi\le S\), the crude tilted estimate from (1) costs \(e^{-a(\rho\xi-4/25)}\). The exponent comparison function \(\rho(\xi-1)-I(\xi)\) is concave. At \(H\) it is \(\rho/4>1/2\), and at \(S\) it is
\[
 \frac{17}{20}\rho -(\rho+\zeta)\left(\frac{30}{37}\right)^2
                 >2(17/20-900/1369)-\zeta>3/8 .
\]
Thus the positive mixed term absorbs the coarse estimate uniformly. From \(S\) to \(B\) use (1) and the concave function \(\rho(\xi-1)+11/500-I(\xi)\). It is positive at \(S\) by the preceding calculation, and its value at \(B\) is
\[
                 11/500-\rho/100-\zeta>9/10000 .
\]
From \(B\) to \(2H\) the cut term itself has exponent at least \(\rho B+11/500>2\rho+1/1000\). The positive square therefore pays it without a mixed-term estimate. Placing the switch at \(B\) is essential to this choice of parameters.

For \(2H\le\xi\le B+u_1\) the signed core square vanishes. Its nonnegative peak against \(P_a\) may be retained. The raw core contribution is handled by the concave function
\[
             \rho(\xi-H)-v\rho^2/2-\rho-D(\xi).
\]
It is bounded below on \([5/2,13/4]\) by its two positive endpoints. At \(5/2\) the lower bound is \(1/2-0.15(2.1)^2/2>0\); at \(13/4\) it is \(2-0.15(2.1)^2/2-(3/4)^2/(4\cdot0.13)>0\). This interval contains \(B+u_1=3.23\). The added exterior pulses have margin \(1/125\) since \(u_1<H\) gives \(I(\xi-u_1)\ge2D(\xi)\). Beyond \(B+u_1\) only the nonnegative Gaussian shoulder square remains. This proves the required signs at every lag.

The [positive-core normalization and cover proof](positive-core-repair.md) uses only the \(O(\delta_a)\) distance of \(J\) to \(W\), the radius bound \(Ba\), nonnegativity, and the fixed band with density \(\gg\delta_a\) at lag \(a+O(1)\). These have all been verified for the indicated rational parameter set. Taking \(a=(R-1)/B\) gives the asserted radius orders.
