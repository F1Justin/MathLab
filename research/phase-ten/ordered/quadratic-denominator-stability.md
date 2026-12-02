# A common shape interval for every row at threshold two

There exists an absolute \(\kappa_0>0\) such that, for every \(n\ge2\) and \(0<\kappa\le\kappa_0\), the large-block Gamma row \(R_{n,2}^{(\kappa)}\) has exactly \(\lfloor n/2\rfloor\) distinct negative roots. The same parameter works simultaneously for arbitrarily large rows. The previous [finite-window bound](../../phase-nine/ordered/strong-mixing.md) also controlled interlacing, but its shape interval shrank with the largest row.

We prove a two-parameter statement. Let \(U\) be any real power series analytic at zero, \(U(0)=1\). Write
\[
 P_n(x)=[w^n](1-w-xw^2U(\eta w))^{-a}.
\]
There exists \(\eta_0(U)>0\) such that, for every real \(|\eta|\le\eta_0(U)\), every \(0<a\le1\), and every \(n\ge2\), \(P_n\) has exactly \(\lfloor n/2\rfloor\) distinct negative roots. Its coefficients need not be assumed nonnegative. The statement concerns simplicity in a single row.

## Keeping the two poles at a prescribed angle

For \(0\le c\le1\) set \(Q_c(z)=1-2cz+z^2\). Choose real \(A,B\) near \(2c,1\) so that \(Q_c\) divides
\[
 D(z)=1-Az+Bz^2U(\eta Az).
\]
This means that both coefficients of the remainder vanish, including at \(c=1\), where divisibility imposes a double zero. The coefficients are real analytic in \(A,B,c,\eta\) in a neighborhood of the compact parameter interval. Indeed the remainder of \(z^m\) modulo \(Q_c\) obeys the same fixed second-order recursion \(z^m=2cz^{m-1}-z^{m-2}\) in the quotient. Its coefficients grow at most geometrically on a fixed complex neighborhood, giving normal convergence after shrinking \(|\eta|\). At \(\eta=0\) the remainder is \((1-B)+(2cB-A)z\), with invertible derivative in \(A,B\) for every \(c\). The implicit function theorem and compactness give a common interval and a unique nearby analytic pair. At \(c=0\) this pair is exactly \(A=0,B=1\). Hence \(A=cA_1\) with \(A_1\to2,\ B\to1\) in \(C^1[0,1]\). For \(c>0\),
\[
 x(c)=-B/A^2=-J(c)/c^2,\qquad J=B/A_1^2.
\]
Since \(J\to1/4\) in \(C^1\), \(x(c)<0\), \(x'(c)=(2J-cJ')/c^3>0\), and \(x(c)\to-\infty\) at \(c=0\).

Take \(|\eta|\) small enough for \(D\) to be analytic beyond \(|z|=16\), uniformly in \(c\). Exact divisibility makes \(H=D/Q_c\) holomorphic there. On \(|z|=16\), \(|Q_c|\ge15^2\) and \(D-Q_c=O_U(|\eta|)\). By the maximum principle, \(H=1+O_U(|\eta|)\) on the closed disk and \(H(0)=1\). Its analytic branch \(H^{-a}=1+\sum_{k\ge1}h_kz^k\) thus satisfies
\[
 |h_k|\le C_U a|\eta|\,16^{-k},\qquad 0<a\le1.                 \tag{1}
\]
The only other factor in \(D^{-a}\) is \(Q_c^{-a}\).

## A relative coefficient estimate at every separating angle

Let \(G_m(c)=[z^m]Q_c(z)^{-a}\), \(b_m=(a)_m/m!\). At \(\theta=l\pi/n\), \(0\le l\le\lfloor n/2\rfloor,\ c=\cos\theta\), put \(T_n=(-1)^lG_n(c)\). We show
\[
 T_n\ge b_n/2,\qquad
 |G_{n-k}(c)|\le C(1+k)2^k T_n\quad(1\le k<n).                \tag{2}
\]
The constant is independent of \(a,n,l\). For \(0<a<1\), \(b_m\) is the \(m\)th moment of a beta \((a,1-a)\) variable by the beta integral. For \(a=1\) take the unit point mass. Let \(X,Y\) be independent with this law, \(s=\max(X,Y)\), \(t=\min(X,Y)/s\). The product generating function gives
\[
 G_m(c)=\mathbb E\,s^m\operatorname{Re}
       \left(e^{im\theta}L_m(t)\right),\qquad
 L_m(t)=\sum_{h=0}^m t^he^{-2ih\theta}.
\]
Swapping \(X,Y\) conjugates the original sum and leaves its real part unchanged. At a separating angle write \(S=\operatorname{Re}L_n(t)\). Summing the geometric series gives
\[
 S=\frac{(1-t)(1-t^{n+1})+(t+t^{n+1})(1-\cos 2\theta)}
          {(1-t)^2+2t(1-\cos 2\theta)}\ge\tfrac12 .
\]
At \(t=1,\theta=0\) its value is \(n+1\). The imaginary part has absolute numerator \(t(1-t^n)|\sin 2\theta|\) with the same denominator. Consequently \(|\operatorname{Im}L_n|\le|\cot\theta|S\) for \(\theta>0\); at \(\theta=0\) it vanishes. Thus \(T_n=\mathbb E s^nS\ge b_n/2\).

With \(m=n-k\), \(|\sin k\theta|\le k\sin\theta\) and \(|L_m-L_n|\le k\) give
\[
 |\operatorname{Re}(e^{-ik\theta}L_m)|\le(1+3k)S .
\]
On \(s\ge1/2\) this bounds the contribution to \(|G_m|\) by \(2^k(1+3k)T_n\). On \(s<1/2\), put \(u=\lceil m/2\rceil\ge1\). Since \(\mathbb E s^u\le2b_u\) and \(b_u/b_n\le n/u\) by telescoping \(i/(i-1+a)\le i/(i-1)\), the absolute contribution is at most
\[
 2(m+1)2^{-\lfloor m/2\rfloor}(n/u)b_n\le C(1+k)b_n .
\]
Here \(n=m+k\) and \(m2^{-\lfloor m/2\rfloor}\) is bounded. This proves (2) on the entire interval of angles, including both endpoints.

## All rows

Convolve (1) with (2). The terms \(1\le k<n\) in \([z^n](H^{-a}-1)Q_c^{-a}\) have absolute sum at most \(C'_U|\eta|T_n\). For \(k=n\), \(G_0=1\) and \(T_n\ge b_n/2\ge a/(2n)\), so this last term has the same bound. Shrinking \(\eta_0\) once gives \((-1)^l[z^n]D^{-a}>0\) for all rows and all separating angles. For \(c>0\), the coefficient is \(A^n P_n(x(c))\) with \(A>0\). For even \(n\) the last angle is \(\pi/2\); continuity of the strict sign at \(c=0\) gives a finite negative final separator by taking \(c>0\) sufficiently small. There are \(\lfloor n/2\rfloor\) disjoint sign-change intervals on the negative axis. The defining series has degree at most \(\lfloor n/2\rfloor\) in \(x\), proving exact degree and simplicity.

For the Gamma model use \(U(v)=2(e^v-1-v)/v^2\), with its removable value 1 at zero. In the Gamma exponential generating series put the exponential variable equal to \(\kappa w\) and the large-block mark equal to \(2x/\kappa\). Its \(w^n\) coefficient becomes \(P_n(x)=\kappa^n R_{n,2}^{(\kappa)}(2x/\kappa)/n!\) with \(a=\eta=\kappa\). This gives the claimed common positive shape interval. The value of the common interval and the intervening shapes up to one require further control. At the ordered endpoint \(\kappa=1\), Schubr's Theorem 1.4 already proves all rows and the full interlacing window for thresholds two through four. [Scope of the ordered endpoint](../../phase-nine/ordered/schubr-audit.md)
