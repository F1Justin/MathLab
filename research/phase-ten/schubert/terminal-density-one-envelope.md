# The sharp two-weight critical-point region whenever \(K/n\to1\)

Let \(H=o(n)\) and write \(K=n-1-d\) with \(d=o(n)\). Give the first column arbitrary nonnegative cell weights \(a_i\) and the second a common finite weight \(b\ge0\). There are no other columns. For all sufficiently large \(n\) along these sequences, every such row has strict ordinary critical-point interlacing if and only if its normalized value at the outermost critical point is positive. This is a separate equivalence for each weight profile and each \(b\), simultaneously at that rank. The outermost pair strictly minimizes the ratio to the board with the first column removed whenever at least one first-column weight is positive.

For a fixed nonzero profile \(a_i=w h_i\), \(\mu_j=\sum h_i i^j,\ m=\mu_2/\mu_1,\ c=j_{2,1}\), the largest strong weight \(w_*\) permitting **every** \(b\ge0\) satisfies
\[
 w_*\mu_1
 =\frac n3+\frac{(5c^2/8-6)m+3c^2/8+9+
                       (c^2/2)d(d+1)/n}{9}
                +o(m+d^2/n).                                        \tag{1}
\]
The new term first contributes at order one for \(d\) of order \(\sqrt n\) and bounded \(m\). The [subsquare-root proof](near-terminal-critical-envelope.md) gives the weight test by elementary absolute bounds at smaller deficits. Here the sign of the removed terminal sum is also needed.

Use the exact notation of that proof: \(R_i=A_{n-i}/A_n,\ S_i=1-A_iR_i\), \(T_i\) the full terminal mixed row, \(C=n(n+1)/(n+4)\), and
\[
 B=C-\sum_{l\le d}S_l,\qquad U_i=T_i-\sum_{l\le d}M_{i,l},\qquad
 M_{i,l}=S_i+(A_iR_{i+l}-R_l)A_l .                                 \tag{2}
\]
All sums over \(l\) start at one. Parity permits \(x=\cos\theta\ge0,\ u=\sin\theta,\ \rho=1-x\). Since \(H+d=o(n)\), the [terminal one-cut comparison](terminal-column-critical-envelope.md) gives \(B_1\ge B>0\), with subscript \(1\) denoting evaluation at the outermost positive critical point. All finite-rank asymptotic estimates below are uniform in \(1\le i\le H\) in the indicated regimes.

## The sign of the removed edge

Whenever \(iu\to0\) and \(du\to0\),
\[
      -\sum_{l\le d}M_{i,l}
      =\rho i\,d(d+1)+o\big(\rho i^2 d+\rho i d^2\big).              \tag{3}
\]
The equality is exact at \(d=0\). For \(j\le i+d\), the [short-prefix recurrence](terminal-column-critical-envelope.md) gives \(R_{j-1}-R_j=(2j-1)\rho+O(\rho j^2/n+\rho^2 j^3)\). Its relative error on the \(j\rho\) scale tends uniformly to zero. Summing from \(j=l+1\) to \(l+i\) gives \(R_{l+i}-R_l=-\rho(i^2+2il)+o(\rho(i^2+il))\). Also \(A_i=1-i(i+3)\rho/4+O(\rho^2 i^4)\), \(R_{l+i},A_l=1+o(1)\), and \(S_i=(5i^2+3i)\rho/4+o(\rho i^2)\). The two terms of order \(\rho(5i^2+3i)/4\) cancel in \(M_{i,l}\), leaving \(-2\rho il+o(\rho(i^2+il))\). This proves (3).

Now suppose \(nu\to\infty,\ iu\to0\), with \(du\) bounded below by a positive constant. Then \(u\to0\) and
\[
 -\sum_{l\le d} M_{i,l}=-dS_i+i J_d+o(i),\qquad
       J_d=u\sum_{l=1}^d A_l\sin(l\theta),\qquad \liminf J_d>0.      \tag{4}
\]
To see the finite approximation, initialize the exact reverse state
\[
 ((xR_l-R_{l-1})/u,\ R_l)
\]
at \(l=1\) with \((-\sin\theta,\cos\theta)\). The same rotation after first-coordinate stretch as in the [reverse transfer](angular-two-cut.md) compares it to \((-\sin(l\theta),\cos(l\theta))\) with norm error \(O((H+d)/n)=o(1)\) through \(H+d\). Consequently \((R_j-R_{j-1})/u=-\sin(j\theta)+o(1)\) there, since \(\rho/u=O(u)\). Summation over \(i\) steps, \(i\theta=o(1)\), gives \((A_iR_{l+i}-R_l)/(iu)=-\sin(l\theta)+o(1)\) uniformly in \(l\), using \(1-A_i=O((iu)^2)\). Multiplying by \(A_l\) and summing preserves a uniform \(o(i)\) error by \(u\sum_l|A_l|<5.2\).

After extraction, \(du\to s\in(0,\infty]\). At finite \(s\), the bounded-scale Jacobi limit turns \(J_d\) into \(\int_0^s g(t)\sin t\,dt\), \(g(t)=2J_1(t)/t\). One elementary proof of the compact limit uses \(A_l=\mathbb E(\cos\theta+\mathrm i V\sin\theta)^l\), with \(V\) semicircular. The logarithm differs from \(\mathrm i V\theta\) by \(O(\theta^2)\) uniformly in \(V\), so for bounded \(l\theta\) the characteristic function converges uniformly to \(g(l\theta)\). At \(s=\infty\) the same conclusion follows by truncation since \(u\sum_{lu>L}|A_l|=O(L^{-1/2})\) by the forward energy envelope. The finite integrals are strictly positive: their semicircle representation is
\[
 \frac12\mathbb E\!\left[
 \frac{1-\cos((1+V)s)}{1+V}
 +\frac{1-\cos((1-V)s)}{1-V}\right]>0 .
\]
At infinity the cosines vanish after integration by the Riemann–Lebesgue lemma. The remaining value is \(\mathbb E(1+V)^{-1}=2\), by \(V=\cos t\) in the semicircle integral. The same integrable weights justify all interchanges. This proves (4).

## Comparison of every critical point

At any fixed index \(\ell\), write \(c_\ell=j_{2,\ell}\), so \(n^2\rho\to c_\ell^2/2\). The [full terminal expansion](terminal-column-critical-envelope.md) and (3) yield
\[
 U_i=-3i+
 \frac{(5c_\ell^2/8-6)i^2+(3c_\ell^2/8+18)i}{n}
 +\frac{c_\ell^2 i d(d+1)}{2n^2}
 +o(i^2/n+i d^2/n^2).                                               \tag{5}
\]
Here the term \(o(\rho i^2d)\) in (3) is \(o(i^2/n)\). Also \(B=C+O_\ell(d^3/n^2)\), and \(B_1\sim n,\ U_{i,1}=-3i+o(i)\). For every fixed \(\ell>1\), the gap \(U_i-U_{i,1}\) has positive leading terms on both scales in (5), while \(S_i-S_{i,1}\asymp_\ell i^2/n^2\). The product \(i(B_1-B)/n\) is \(o(i^2/n+i d^2/n^2)\), using \(d/n\to0\).

Along \(nu\to\infty\), if \(iu\) is bounded below, the terminal theorem gives \(S_i\ge c'>0,\ T_i\ge c'n-o(n)\). Each deleted term is \(O(1)\) since the reverse indices are \(o(n)\) and their state norms stay bounded. Thus \(U_i\ge c'n-o(n)\), while \(i(B_1-B)/n=O(id/n)=o(n)\). If \(iu\to0,\ du\to0\), (3) and \(T_i+3i\sim n\rho(5i^2+3i)/4\) show
\[
 U_i+3i\ \ge\ c'\rho(ni^2+i d^2)
\]
eventually for some absolute \(c'>0\). The error \(o(\rho i^2d)\) can be absorbed into \(n\rho i^2\). Also \(B_1-B\le C'\rho d^3+O(d^3/n^2)\) since \(S_l=O(\rho l^2)\) through this short prefix. Hence \(i(B_1-B)/n=o(\rho(ni^2+i d^2))\). The outer correction in (5) is smaller on both scales since \(n^2\rho\to\infty\).

Finally suppose \(iu\to0,\ du\) is bounded below. Equation (4) gives \(U_i+3i\ge c'(n\rho i^2+i)\), since \(dS_i=O(d\rho i^2)=o(n\rho i^2)\). Both the outer correction in (5) and \(i(B_1-B)/n=O(id/n)\) are \(o(i)\). In both small-\(iu\) alternatives \(S_i\sim (5i^2+3i)\rho/4\), strictly larger than \(S_{i,1}\) along the sequence.

In all cases we have obtained \(S_i>S_{i,1}\), \(U_i>U_{i,1}\), and
\[
       B_1(U_i-U_{i,1})+(B_1-B)U_{i,1}>0 .
\]
Bounded \(nu\) can always be reduced to a fixed outer index by compact convergence of the raised Jacobi row and its derivative. Thus any sequence violating one of the inequalities away from the outermost pair leads to a contradiction. The three coefficients of the cross-multiplied difference of \((S_i+bU_i)/(1+bB)\) and its value at \(x_1\) are all positive, since the linear one is \(U_i-U_{i,1}+B_1S_i-B S_{i,1}\). Taking the weighted sum in [the exact board ratio](near-terminal-critical-envelope.md) gives the single-point criterion on the entire nonnegative weight space.

Its exact strong onset is \(B_1/(-\sum h_i U_{i,1})\). Divide the denominator by \(\mu_1\) and use (5), whose resulting error is \(o(m/n+d^2/n^2)\). The numerator is \(n-3+O(1/n+d^3/n^2)=n-3+o(m+d^2/n)\). Expansion of the positive reciprocal gives (1) since \(m/n+d^2/n^2=o(1)\). The exact finite sign inequality still applies arbitrarily close to onset. A fixed limiting proportion \(K/n<1\) has a different critical-index competition.
