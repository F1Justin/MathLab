# The full three-shift window at cutoff three

**Theorem.** For \(0<a\le1,\ n\ge0,\ r\in\{1,2,3\}\), the rows
\(R_{n,3}^{(a)}\) and \(R_{n+r,3}^{(a)}\) have simple negative roots
and strictly interlace with the later rightmost root farther right.
Constants use the empty-root convention. At \(n\ge40\) this holds
throughout the independent rectangle \(0<a,s\le1\) for the polynomials
\(P_n(a,s,x)\) defined in the [consecutive proof](three.md).

Keep the notation and equation numbers of that proof. We need to
exclude common zeros for shifts \(r=2,3\). The circular rod rows have
both strict shifts at the origin of the deformation. The arguments at
a positive denominator zero, at \(nV\le4/5\), and at
\(\theta\le n^{-2}\) each exclude a zero of the earlier row alone.
We take \(n\ge40,\ nV>4/5,\ \theta>n^{-2}\) below.

## Small angles

For \(V>4/5\), put \(M=M_n\) and
\[
 L_r=\int_{[1,R]} B(u)u^{-r}\,d\nu_n,\qquad Z_r=\zeta^{-r}L_r/M .
\]
Repeating (10) with the Lipschitz bound \(r\) for \(u^{-r}\) gives
\[
 |L_r/M-1|\le\frac{r\sqrt2}{n-1},\qquad
 \Im(L_r\bar M)\le\frac{6r W^2\sin\theta}{(n-1)(n-2)}.
\]
Here \(W=\int_{[1,R]} |B|\,d\nu_n\) and \(|M|\ge W/\sqrt2\).
Since \(r\theta<3(0.452)<\pi/2\), it follows that
\[
 |Z_r|<1.11,\quad
 \Im Z_r\le-\sin(r\theta)\left(1-\frac{r\sqrt2}{n-1}
                   -\frac{12r}{(n-1)(n-2)}\right)<-0.86\sin(r\theta).
\]
At a common zero (7) gives
\(|\Re A|,|\Re(Z_r A)|\le\eta/2\), where
\(A=\zeta^{-n}M\) and \(\eta=(27/35)^n+200n\,1.85^{-n}\).
Indeed the later equation is multiplied by
\(\int u^{-r}\,d\nu_n=(n+a)_r/(n+1)_r\le1\).
Solving the two inequalities gives
\[
 |M|\le1.4\,\eta/\sin(r\theta)<0.09
\]
by \(n^2\eta<0.06,\ \sin(r\theta)\ge\sin\theta>0.95/n^2\).
This contradicts \(|M|\ge(1-1.1^{-n})/(4\sqrt2)\).

## Separated phases

For \(V\le4/5\), (7)–(8) approximate each normalized coefficient
at \(m=n,n+r\) by \(2\Re(\zeta^{-m}B(1))\), with absolute error
less than \(0.81|B(1)|\) for \(V\le1/4\) and \(0.41|B(1)|\)
otherwise. These estimates in the consecutive proof hold for every
\(m\ge n\). The larger absolute model value divided by \(|B(1)|\)
is at least \(2\min(\sin(r\theta/2),\cos(r\theta/2))\), by the
sum of squares of the two cosines.

For \(r=2\), this lower bound is at least 1 when \(V\le1/4\)
and at least \(2\sqrt{0.19}\) when \(1/4<V\le4/5\).
For \(r=3,\ 1/4<V\le4/5\), use
\[
  2\cos(3\theta/2)=V\sqrt{3+V},\qquad
  2\sin(3\theta/2)=\sqrt{4-V^2(3+V)} .
\]
Both exceed \(0.41\). This leaves the case \(r=3,\ V\le1/4\),
where the model phase difference approaches \(\pi\).

## Cancellation at the three-step shift

Put \(B_0=|B(1)|,\ A=\zeta^{-n}M_n\). By (8),
\[
 |A|>0.92 B_0,\qquad
 \lambda^n N_n/B_0\le\lambda^n e^{2V}<0.65 .
\]
At a zero of the earlier row (7) gives
\(|\Re A|<0.36|A|\) and hence \(|\Im A|>0.93|A|\).
For \(\delta=\pi-3\theta\), the bounds (5) imply
\[
 \sin\delta=(2+V)V\sin\theta\ge1.7V,\qquad
 0\le\cos\delta-\lambda^3\le3V .
\]
Indeed \((2+V)^2(3-2V-V^2)=12+V(4-9V-6V^2-V^3)\ge12\)
on this interval. Also \(\cos\delta=1-V^2(3+V)/2\)
and \(1/(1+V)\le\lambda\le1-3V/5\).
In particular \(\lambda^3\le1-3V/5\le\cos\delta\). Thus
\[
 \left|2\Re\{(\zeta^{-3}+\lambda^3)A\}\right|
  > 2(0.92)\big(1.7(0.93)-3(0.36)\big)V B_0>0.92 V B_0.           \tag{11}
\]

Add \(\lambda^3\) times the normalized coefficient at \(n\) in (7)
to the one at \(n+3\). The negative real singularity now contributes only
\((-\lambda)^{n+3}(N_{n+3}-N_n)\). The difference of this sum from
the real quantity inside the absolute value in (11) is bounded by
\[
 2|M_{n+3}-M_n|+\lambda^{n+3}|N_{n+3}-N_n|+
                    |E_{n+3}|+\lambda^3|E_n|.                     \tag{12}
\]

For a bounded Lipschitz function \(f\) on \([1,\infty)\),
\[
 \left|\int f\,d\nu_{n+3}-\int f\,d\nu_n\right|
 \le 3\,\mathrm{Lip}(f)\,\frac{n+3}{(n-1)^2(n-2)} .
\]
In fact the difference is the covariance with \(u^{-3}\) divided
by \(\int u^{-3}\,d\nu_n\ge n/(n+3)\). Use two independent copies
and \(\operatorname{Var}_{\nu_n}(u)
 =n(1-a)/((n+a-1)^2(n+a-2))\). At \(a=1\) the variance is zero.

Extend each integrand in \(M_m,N_m\) constantly after its upper
endpoint. For \(M_m\) the Lipschitz constant is at most \(3B_0\)
by the derivative estimate in (8), and the extended modulus is at
most \(5B_0\). For \(N_m\) the extended modulus is at most \(e^{2V}B_0\)
and the absolute logarithmic derivative on the original interval is
at most \(2/u+h/\lambda<3\), since \(Q(-u/\lambda)\) is a quadratic
with positive coefficients and \(|H'(-u/\lambda)|\le hH(-u/\lambda)\).
This interval is nonempty since \(\lambda R\ge(4/5)1.85=1.48\).

By the tail bound (6), (7), \(B_0\ge1/7\), and
\(\lambda^n e^{2V}<0.65\), (12) divided by \(B_0\) is at most
\[
 9(2+0.65)\frac{n+3}{(n-1)^2(n-2)}
 +(20+2800n)1.85^{-n}+4(1.48)^{-n}
 <0.91 V .
\]
For the last inequality multiply the upper bound by \(5n/4\)
and use \(nV>4/5\). Each resulting summand decreases for \(n\ge40\)
and their sum at 40 is below \(0.91\). This contradicts (11) at
a common zero and proves the remaining shift.

## Finite orders

The [same resultant checker](check_three.py) tests \(m=n+r\),
\(r=1,2,3\), for \(3\le n\le39\) on \(s=a\). The degree bound
\(e(n-1)+d(m-1)-2de\), with \(d=\lfloor n/3\rfloor\) and
\(e=\lfloor m/3\rfloor\), is independent of the shift argument.
The [full-window replay](../verification/three-window.log) records
one strict sign for the transformed resultant coefficients of each
pair. The cases \(n<3\) involve at most one linear row. The same
first-contact argument now gives all three shifts in every Gamma row.

The [rational bounds checker](check_three_bounds.py) covers the
numerical inequalities in the two analytic proofs.
