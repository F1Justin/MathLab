# A common explicit Gamma shape \(1/16\) at threshold two

For every \(n\ge2\) and \(0<\kappa\le1/16\), the row \(R_{n,2}^{(\kappa)}\) has exactly \(\lfloor n/2\rfloor\) simple negative roots. The same conclusion holds for \(P_n(x)=[w^n](1-w-xw^2 U(\eta w))^{-a}\) with \(U(v)=2(e^v-1-v)/v^2\) and independent \(0<a\le1/16,\ |\eta|\le1/16\). The interval and all estimates below are independent of the row. [General analytic perturbation theorem](quadratic-denominator-stability.md)

## The two-pole parametrization

Write \(g_m=2/(m+2)!,\ U(v)=\sum g_m v^m\). Use \(\mathcal U_m(c)\) for the second-kind Chebyshev polynomials and put
\[
 T(c,h)=\sum_{m\ge0}g_m h^m\mathcal U_m(c),\qquad
 S(c,h)=\sum_{m\ge0}g_m h^m\mathcal U_{m+1}(c),\qquad F=S/T.
\]
For \(c=\cos\theta\in[0,1]\) we solve \(A=F(c,\eta A),\ h=\eta A,\ B=1/T(c,h)\). These identities force \(1-Az+Bz^2U(hz)\) to be divisible by \(Q_c(z)=1-2cz+z^2\). Indeed the imaginary part at \(z=e^{i\theta}\), after multiplication by \(e^{-i\theta}\) and division by \(\sin\theta\), gives \(BT=1\). Its real part then gives \(A=S/T\) by \(c\mathcal U_m(c)+\cos((m+1)\theta)=\mathcal U_{m+1}(c)\). At \(c=1\) divisibility still holds by the two exact polynomial remainder identities, or by continuity of those remainders.

On \(|A|\le5/2\), write \(d=|h|/4\le5/128<1/25\). We have \(g_m\le4^{1-m}/3\) for \(m\ge1\), \(|\mathcal U_m|\le m+1\), and \(|\mathcal U'_m|\le m(m+1)(m+2)/3\). The last estimate follows from the finite sum of cosines with frequencies \(-m,-m+2,\ldots,m\) and \(|\sin(k\theta)|\le |k|\sin\theta\). Summing the geometric majorants gives
\[
\begin{array}{ll}
 |T-1|\le |h|(2-d)/(3(1-d)^2)<1/8,
 & |S-2c|\le |h|(3-2d)/(3(1-d)^2)<17/100,\\
 |T_h|\le 2/(3(1-d)^3)<4/5,
 & |S_h|\le(3-d)/(3(1-d)^3)<6/5,\\
 |T_c|\le 2|h|/(3(1-d)^4)<1/8,
 & |S_c-2|\le8|h|/(3(1-d)^5)<3/5.
\end{array}
\]
For example in the last sum one uses \(((1-d)^{-4}-1)/d\le4/(1-d)^5\). It follows that \(|F|<(2+17/100)/(7/8)<5/2\) and \(|F_h|<(6/5+(5/2)(4/5))/(7/8)<4\). The map on \(A\) is a contraction with Lipschitz constant at most \(1/4\). Its fixed point is analytic in \(c\) about the interval and equals zero at \(c=0\). Since \(A'=(S_c-F T_c)/(T(1-\eta F_h))\), the displayed bounds give \(3/4<A'<9/2\). Thus \(A>0\) for \(c>0\), and \(|d\log T(c,\eta A(c))/dc|\le(1/8+(4/5)(9/2)/16)/(7/8)=2/5\). The physical coordinate \(x(c)=-1/(TA^2)\) increases strictly because \(2A'/A\ge3/5\); it tends to \(-\infty\) as \(c\downarrow0\).

## The exact analytic cofactor on radius eight

For \(D=1-Az+Bz^2U(hz)\), polynomial division of each \(z^{m+2}\) by \(Q_c\) gives its quotient \(\sum_{k=0}^m\mathcal U_k(c)z^{m-k}\) by the Chebyshev recurrence. The remainders cancel by the chosen \(A,B\). Hence \(H=D/Q_c\) is the series
\[
       H(z)=B\sum_{m\ge0}g_mh^m\sum_{k=0}^m\mathcal U_k(c)z^{m-k},
                       \qquad H(0)=BT=1 .
\]
For each \(j\ge1\), \(g_{j+k}\le g_j4^{-k}\). On \(|z|\le8\),
\[
 |H-1|\le\frac{B}{(1-d)^2}\sum_{j\ge1}g_j(8|h|)^j
 \le \frac87\left(\frac{25}{24}\right)^2\frac{(5/4)/3}{1-(5/4)/4}
 <\frac45 .
\]
The coefficients of \((1-z)^{-a}\) beyond the constant are all at most \(a\) for \(0<a\le1\). Expanding at \(H=1\) and applying Cauchy's bound therefore gives
\[
          |[z^k](H^{-a}-1)|\le 4a\,8^{-k},\qquad k\ge1.                \tag{1}
\]

## Summing all shifted Gegenbauer coefficients

Use \(G_m=[z^m]Q_c^{-a}\) and the separating angles \(\theta=l\pi/n\) of the general theorem. Its beta representation gives \(T_n=(-1)^lG_n\ge(a)_n/(2n!)\ge a/(2n)\). Put \(m=n-k\ge1\), write \(s=\max(X,Y)\) for two independent beta \((a,1-a)\) variables and \(t=\min(X,Y)/s\). On \(s\ge1/2\), the elementary geometric-sum estimate there gives a contribution to \(|G_m|\) at most \(2^k(1+3k)T_n\). On \(s<1/2\) the geometric sum has modulus at most \(m+1\). Here
\[
 \mathbb E[s^m\mathbf1_{s<1/2}]\le2\,\mathbb E[X^m\mathbf1_{X<1/2}]
 \le 2a\,2^a\int_0^{1/2}x^{m+a-1}dx
 \le 2a\,2^{-m}/m
\]
by the beta normalization \(\sin(\pi a)/\pi\le a\). The low-\(s\) contribution divided by \(T_n\) is at most \(8n2^{-m}\le4(k+1)\). Consequently (1) bounds the sum for \(1\le k<n\), divided by \(T_n\), by
\[
    4a\sum_{k\ge1}\frac{2^k(1+3k)+4(k+1)}{8^k}
        =4a(5/3+60/49).
\]
At \(k=n\) the remaining term divided by \(T_n\) is at most \(8n8^{-n}\le1/4\). For \(a\le1/16\) the combined upper bound is \( (5/3+60/49)/4+1/4<1\). Thus every unperturbed alternating sign is preserved. The increasing negative coordinate \(x(c)\) yields exactly \(\lfloor n/2\rfloor\) disjoint sign changes, with an arbitrarily small positive \(c\) replacing the even-row separator at \(c=0\). The coefficient degree is at most \(\lfloor n/2\rfloor\), concluding the proof.

Taking \(a=\eta=\kappa\) gives \(P_n(x)=\kappa^n R_{n,2}^{(\kappa)}(2x/\kappa)/n!\). The endpoint \(\kappa=1\) already has an all-order interlacing theorem of Schubr. The argument here supplies a full interval of smaller shapes, with no row cutoff; it does not connect the two proved parameter sets. [Scope of Schubr's Theorem 1.4](../../phase-nine/ordered/schubr-audit.md)
