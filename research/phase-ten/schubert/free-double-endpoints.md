# A sum-free endpoint identity for every double-column free quotient

Fix \(0<r=\cos\theta<1,\ u=\sin\theta,\ a=e^{\mathrm i\theta},\ \omega=a^2\), and write
\[
 d(z)=(1-z)(1-\omega z),\quad F(z)=\sqrt{d(z)},\quad
 G(z)=F(z)/(1-z),\quad f_i=[z^i]F,\quad g_i=[z^i]G .
\]
Use square roots with constant term one. The free tail \(U_{k-1}=\sin(k\theta)/u\) converts the second cut into a partial sum of \(a^j A_j(r)\); its generating root \(G\) satisfies \(F(z)G(z)=1-\omega z\). This linear diagonal product gives a finite endpoint formula even with both heights free to vary independently.

## A two-derivative primitive

Let \(R_{h,N-h}=\sum_{j=0}^h f_j g_{N-j}\), \(0\le h\le N\), \(N\ge2\). Put \(b=1-\omega\), \(D_x=d(x),D_y=d(y)\), and
\[
 P(x,y)=(1-\omega xy)\{b(xD_y+yD_x)-2yD_x d'(x)\}
                  -4\omega y^2 D_x^2 .
\]
Then
\[
 N(N-1)R_{h,N-h}=\frac b4[x^h y^{N-h}]
       yP(x,y)\,D_x^{-3/2}(1-\omega y)D_y^{-5/2}.                  \tag{1}
\]
The numerator degree is independent of \(h,N\). In particular the coefficient in (1) uses a bounded number of products of \(a^i C_i^{3/2}(r)\) and \(a^i C_i^{5/2}(r)\), with negative subscripts assigned zero.

The bivariate prefix series is \((xF(x)G(x)-yF(x)G(y))/(x-y)\). Applying \(E(E-1)\), \(E=x\partial_x+y\partial_y\), kills \(x(1-\omega x)/(x-y)\). In the other term it differentiates \(F(\lambda x)G(\lambda y)\) twice at \(\lambda=1\). The derivatives obey
\[
 F'/F=d'/(2d),\quad F''/F=-b^2/(4d^2),\qquad
 G'/G=b/(2d),\quad G''/G=b(b-2d')/(4d^2).
\]
After extracting \(bF(x)G(y)/(4D_x^2D_y^2)\), the numerator of the radial derivative is
\[
 -b(xD_y)^2+2(xD_y)(yD_x)d'(x)+(yD_x)^2(b-2d'(y)).
\]
It equals \(-(x-y)P(x,y)\) since \(xD_y-yD_x=(x-y)(1-\omega xy)\) and \(d'(x)-d'(y)=2\omega(x-y)\). The remaining factor \(-y/(x-y)\) yields (1).

## The four Schubert groups

Let \(S\) be one original short mask, \(s=\max S\) with \(s=0\) for the empty mask, and write \(F_{m,S}=\sum_{v=0}^s t_v(r) A_{m-v}\) for \(m>s\). The four choices of the coefficient polynomial \(\sum_v t_v z^v\) are \(1,\ 1-rz,\ 1-(5r^2-1)z^2/4,\ 1-rz-(r^2-1)z^2/4\). Their free drifts \(C_S\) are \(0,1,(5r^2-1)/2,1+(r^2-1)/2\). For \(H>s,\ K\ge H\) let \(N_s=\sum_{j=s+1}^H(K-j)=(H-s)[K-(s+H+1)/2]\).

Put \(\alpha=2/(u^2 a^2),\ \delta=f_0+f_1=(1-\omega)/2\), and
\[
 V_v(J)=\alpha(g_{J+2-v}-g_{s+2-v}),\quad N_v=K+4-v,\quad
 \mathcal R_v(J)=R_{J+2-v,N_v-(J+2-v)} .
\]
The exact free quotient for the chosen mask is
\[
 \boxed{\quad
 Q^*_{S,H,K}=N_s C_S+
 \frac{1}{ru}\Im\sum_{v=0}^s t_v a^v
  \big[(K-H+\alpha\delta)V_v(H)+(H-s)V_v(K)
                           -\alpha^2(\mathcal R_v(H)-\mathcal R_v(s))\big].
 \quad}                                                               \tag{2}
\]
For the combined short group add the two original mask quotients with their own lower endpoint \(s\); this includes only the first mask at \(j=2\). Besides the two Gegenbauer sequences in (1), the boundary terms in (2) use \(g_i=[z^i](1-\omega z)d(z)^{-1/2}=a^i(P_i(r)-aP_{i-1}(r))\), where \(P_i\) is the Legendre polynomial. Thus (2) requires no summation growing with either height. At \(r=0,1\) the original quotient is evaluated by polynomial continuity.

To verify it let \(p_m=a^m A_m=\alpha f_{m+2}\), by the excursion generating function. Then \(V_v(J)=\sum_{i=s+1}^J p_{i-v}\). In the two single-cut sums the combined coefficient of \(F_{m,S}U_{m-1}/r\) is \(K-s-1\) through \(H\), and \(H-s\) afterwards. Their complex sum before taking \(\Im/(ru)\) is therefore \(\sum_v t_v a^v[(K-H-1)V_v(H)+(H-s)V_v(K)]\). For the triple term with shift \(v\),
\[
 \sum_{j=s+1}^H p_{j-v}\sum_{l=1}^{K-j}p_l
   =\alpha^2(\mathcal R_v(H)-\mathcal R_v(s))
                     -(\alpha\delta+1)V_v(H),
\]
since \(\sum_{l=1}^{K-j}p_l=\alpha(g_{K-j+2}-\delta)-1\). Subtraction proves (2). Positivity of the resulting finite endpoint expression throughout the intermediate spectral interval is a remaining question.
