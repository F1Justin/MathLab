# Independent review of the two free prefixes

The [two-column free identity](../schubert/free-double-endpoints.md) holds for every listed original mask and $K\ge H>s$. It has no sum whose length grows with either height.

For $D_x=d(x),D_y=d(y)$, the divided difference of the $G$ coefficients followed by convolution with $F(x)$ gives $(xF(x)G(x)-yF(x)G(y))/(x-y)$. The identity $F(x)G(x)=1-\omega x$ makes its diagonal term radial degree at most one. Writing $A=xD_y$, $B=yD_x$, the numerator after two radial derivatives in the other term is
\[
 -b(A-B)(A+B)+2B\{d'(x)(A-B)+B(d'(x)-d'(y))\}.
\]
Inserting $A-B=(x-y)(1-\omega xy)$ and $d'(x)-d'(y)=2\omega(x-y)$ gives precisely $-(x-y)P$ in (1). The preceding minus sign in the divided difference cancels it. The remaining density is $D_x^{-3/2}(1-\omega y)D_y^{-5/2}$ since $G(y)=(1-\omega y)/\sqrt{D_y}$. This also checks the factor $N(N-1)$, and all subsequent Gegenbauer coefficient extractions.

The second removal uses $p_m=\alpha f_{m+2}$, $p_0=1$, and $f_l=g_l-g_{l-1}$. Thus the inner prefix over positive $l$ equals $\alpha(g_{K-j+2}-\delta)-1$. For an outer shift $v$ the residual partial convolution has degree $(j+2-v)+(K-j+2)=K+4-v$; its two endpoints of subtraction are exactly $H+2-v$ and $s+2-v$. Each allowed $i\le H$ occurs $K-i$ times in the first single cut and $i-s-1$ in the second. Each $H<i\le K$ occurs $H-s$ times. Summing and subtracting the residual triple term gives the coefficient $K-H+\alpha\delta$ in (2), including when $H=K$. The count $N_s$ includes all pairs $s<j<k\le K$, while the second short group retains two different lower endpoints. The free input drifts agree with the original four single-mask drifts on substituting the free reverse multiplier $2$.

At $r=0,1$ the polynomial definition gives the continuation. The proof addresses the free transfer $U_{j-1}$, with its common complex phase at every depth. Replacing it with a positive spectral average at a finite Jacobi node has the obstruction proved in [the reverse transfer note](../schubert/reverse-chebyshev-measure.md).
