# All prefixes at the largest Jacobi node

**Theorem.** At the largest positive zero \(r\) of \(A_n=P_n^{(1,1)}/(n+1)\), every nonempty decorated long-column group for \(1^p,2^q,H\) has a strictly positive node quotient, for every allowed \(n,H\). Each of the three grouped prefixes increases and then decreases, with either part possibly empty. Thus its minimum on any interval of heights occurs at an endpoint.

We prove this directly on the finite sequence of Jacobi values. The endpoint sign at \(H=n-1\) is the known full-height sign. The positivity mechanism below uses no location estimate on the extreme zero.

Let \(u^2=1-r^2\), \(y=-u^2/4\), \(b=r^2+y\), \(R=r A_{n-1}>0\), and \(B_m=P_m^{(2,2)}(r)/P_m^{(2,2)}(1)\). By strict interlacing in degree, \(A_0,\ldots,A_{n-1}\) are positive at \(r\). The zeros of \(B_m\) are those of \(A'_{m+1}\), so \(B_0,\ldots,B_{n-2}\) are positive there as well. Normalized positive Gegenbauer values form a log-concave sequence through this first run. Indeed their ratios \(t_k=P_k/P_{k-1}\) start at \(t_1=r\) and obey
\[
 t_{k+1}=r+d_k(r-1/t_k),\qquad d_k=k/(k+2\lambda),
\]
for Gegenbauer parameter \(\lambda>0\). Since \(d_k\) increases and \(0<t_k\le r<1\), induction gives \(t_{k+1}<t_k\) while the ratios remain positive. This applies at \(\lambda=3/2,5/2\), to the \(A\) and \(B\) sequences respectively.

Jacobi differentiation and the parameter connection give
\[
 D_{j,1}=-\frac{u^2}{4}(j-1)B_{j-2},\qquad
 A_m=\frac{(m+4)B_m-mrB_{m-1}}4.                                      \tag{1}
\]
For the first identity use \(D_{j,1}=-u^2 A'_{j-1}/(j+2)\). For the second multiply the generating function \((1-2rt+t^2)^{-5/2}\) by \(1-2rt+t^2\), then use \((m+4)B_m=(2m+3)rB_{m-1}-(m-1)B_{m-2}\) when \(m\ge2\). The initial cases follow from \(A_0=B_0=1,A_1=B_1=r\).

Let \(m=j-2\). For \(j\ge3\), the three grouped masks, multiplied by \(-4/u^2\), in the order \(D_{j,1},D_{j,1}+D_{j,2},D_{j,12}\), are
\[
 (m+1)B_m,\qquad
 \frac{(7m+4)B_m+5mrB_{m-1}}4,\qquad
 \frac m4(3B_m+rB_{m-1}).                                               \tag{2}
\]
Here we used \(D_{j,2}=D_{j,1}+rD_{j-1,1}-yA_{j-2}\) and \(D_{j,12}=D_{j,1}-yA_{j-2}\). All three sequences in (2) are positive and log-concave. For the last one, the sum of adjacent terms \(3B_m+rB_{m-1}\) is log-concave since \(B_m B_{m-1}\ge B_{m-2}B_{m+1}\); multiplication by \(m\) preserves log-concavity. For the middle sequence write it up to scale as \(U_m+V_m=(m+c)B_m+tmB_{m-1}\), where \(c=4/7\) and \(t=5r/7\). Both summands are log-concave. The cross term in its Turán difference is
\[
 t\big[(m^2+cm-c+1)B_m B_{m-1}
       -(m-1)(m+1+c)B_{m-2}B_{m+1}\big]\ge0,
\]
because the coefficients differ by 2. Only interior indices \(m\ge2\) are needed on the range \(1\le m\le n-2\).

For each group, define \(p_j\) to be its corresponding expression in (2) multiplied by \(u^2A_{n-j}/(4R)\), for \(3\le j\le n\). Multiplication by the positive, reversed log-concave sequence \(A_{n-j}\) preserves log-concavity. Each exact quotient increment is \(c_G-p_j\), with respective constant drifts \(c_G=1,1+\alpha b,1+\alpha y\) and \(\alpha=(2n+1)/(n-1)\). The extension to \(j=n\) is decisive. Since \(A_n=0\) and \(A_{n-2}=\alpha R\), it gives exactly \(p_n=c_G\) for each group. A positive log-concave sequence has interval superlevel sets. Thus \(\{j:p_j\ge c_G\}\) is a terminal interval and the quotient increments are positive up to that interval, then nonpositive.

At \(H=2\) the first two quotients are both \(1+\alpha y>0\) when \(n\ge3\), and the last quotient is zero because the group is absent. At \(H=n-1\) all present quotients are positive by the [full-height formulas and their sign bounds](last-tenth.md). A sequence of increments with the sign pattern just proved attains its minimum at an endpoint. For the third group the positive full value forces the first increment at \(j=3\) to be strictly positive, so every later present prefix is positive too. The groups at \(H\le1\) and the small ranks only have the inherited present short-row terms. This proves the theorem. The other positive nodes, where these two Jacobi sequences change sign as the degree varies, remain outside this argument.
