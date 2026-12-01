# An effective proportional-cutoff criterion for all shapes through one

Let \(D\ge2\) be an integer, \(2\le x=n/j\le D\) and \(0<\kappa\le1\). Write \(c_k\) for the normalized coefficient on the left of (3) in the [proportional-cutoff theorem](proportional-cutoffs.md) and \(e_k=[s^k]E_\kappa(x,s)\) for its continuum counterpart. With \(B=D+2\) one has the explicit estimate
\[
       \max_{0\le k\le D}|c_k-e_k|\le L_D/j,
       \qquad L_D=10^5(1000 B^2)^B.                                     \tag{1}
\]
The constants here favor short bounds. A finite sign certificate involving polynomials of degree at most \(D\) converts (1) into an onset for every \(n,j\) in a proportional interval, independent of how close the shape is to zero.

## Uniform one-step error

Use \(p=\kappa+k,\ m=n-jk,\ h=h_\kappa(1),\ J(w)=U_j(\rho w)^k h_\kappa(w)^{-p}\) from the coefficient proof. We have \(1\le h\le2\). On \(|w|\le3/2\),
\[
 h_\kappa(w)=h\int_0^1 e^{v\rho(w-1)}dv,
 \qquad \Re h_\kappa(w)\ge2^{-5/2}\cos(3\log(2)/2)>1/20.
\]
Also \(|h_\kappa(w)|\le 2\sqrt2<3\), \(|U_j(\rho w)|\le e^{3\rho/2}<3\). In the positive-real-part half-plane \(|\log h_\kappa(w)|<5\). Thus for \(J_l=[w^l]J\),
\[
 |J_l|\le C_0(2/3)^l,\qquad C_0=3^D20^B.
\]
When \(k=0,l\ge1\) the same bound holds with a factor \(\kappa\), by \(|h_\kappa^{-\kappa}-1|\le5e^5\kappa\le C_0\kappa\).

Put \(d_q(p)=\Gamma(q+p)/\Gamma(q+1)\), \(q\ge1\), and \(A_B=(1+B)^B\). Then
\[
      |d_q(p)/q^{p-1}-1|\le A_B/q\qquad(0<p\le B).
\]
Indeed for \(0\le\theta\le1\), log convexity yields \(\Gamma(q+\theta)/\Gamma(q)\le q^\theta\), and applying this bound with \((q+\theta,1-\theta)\) gives the lower factor \((1+\theta/q)^{\theta-1}\). The \(\lfloor p\rfloor\) further linear factors normalize between 1 and \((1+B/q)^B\le1+(A_B-1)/q\).

For \(m\ge1\) this gives the absolute error
\[
 \left|\Gamma(p)[w^m]J(w)(1-w)^{-p}-m^{p-1}J(1)\right|
 \le 10^4 C_0 A_B\, m^{p-2}.                                           \tag{2}
\]
For \(l\le m/2\), the mean-value bound for \((1-l/m)^{p-1}\) gives \(|d_{m-l}-m^{p-1}|\le4(A_B+Bl)m^{p-2}\). The geometric weights sum to 3 and their first moment is 6. On \(m/2<l<m\), \(|d_{m-l}-m^{p-1}|/m^{p-2}\le(2+A_B)m^2\), while \(\sum_{l>m/2}(2/3)^l\le3(2/3)^{m/2}\) and \(m^2(2/3)^{m/2}\le100\). At \(l=m\), the unnormalized factor is \(\Gamma(p)\le (B-1)!\) when \(k\ge1\). For \(k=0\) use the improved coefficient estimate and \(\kappa\Gamma(\kappa)=\Gamma(1+\kappa)\le1\). The remaining comparison tail \(m^{p-1}\sum_{l\ge m}J_l\) is bounded by \(3C_0m^{p-1}(2/3)^m\). These estimates fit inside (2).

Multiply (2) by \(h^p/(k!j^{p-1})\). If \(k\le1\), then \(m/j\ge1\). If \(k\ge2\), then \(p-2\ge0\). In both cases \((m/j)^{p-2}\le D^B\), so the error after normalization is bounded by \(2^B10^4 C_0 A_B D^B/j\). The leading coefficient is \((m/j)^{p-1}U_j(\rho)^k/k!\). The positive series gives \(1\le U_j(\rho)\le(1-\rho/(j+1))^{-1}\le1+1/j\), hence \(0\le U_j(\rho)^k-1\le2^D/j\). When \(m=0\), necessarily \(k\ge2\); the discrete coefficient is bounded by \(2^B(B-1)!/j\) and its continuum counterpart is zero. If \(m<0\), both vanish. These estimates imply (1).

## Finite sign margins

For each integer \(2\le d\le D\), consider \((x,a)\) in \([d,d+1]\cap[2,D]\) times \([0,1]\). The coefficient functions of \(E_a\) are continuous on this closed rectangle, with zero entering coefficient at an integer. The finite degree in its half-open strip \(d\le n/j<d+1\) is \(d\). At every point of the closed rectangle the limit polynomial has at least \(d-1\) simple negative roots by the [weighted-rod theorem](proportional-cutoffs.md). Around \(d-1\) of them choose disjoint negative rational intervals, with opposite nonzero signs at the endpoints of each. On a sufficiently small parameter box about this point those signs persist, with a common strictly positive rational margin \(\mu\). A finite cover of the rectangle exists by compactness. If \(W\) runs over the finitely many chosen rational endpoints, define
\[
       J_* = 1+\left\lceil L_D\max_{\mathrm{boxes},W}
                       \frac{\sum_{k=0}^{D}|W|^k}{\mu_{\mathrm{box}}}\right\rceil.
\]
Then every \(j\ge J_*\) satisfies the same signs, and every one of these rows has \(d\) simple negative roots in its original variable. Indeed there are at least \(d-1\) disjoint real sign changes. If one of these intervals contained a nonsimple sign-changing root its multiplicity would be at least three; that would exceed the degree. The remaining single root is real, cannot coincide with a crossing without changing its parity, and is negative in the original variable by coefficient positivity.

Such a sign cover can be obtained by enumerating finite rational box covers, rational endpoint pairs, and positive rational margins. The entries are elementary functions \((x-k)_+^{k+a-1}\), divided by \(k!\); the terms for \(k=0,1\) have positive bases on these strips, and for \(k\ge2\) the exponent is at least one. Interval enclosures converge also on the integer boundary where the base is zero. Dovetail the enumerations and precisions. The existence of strict margins proves finite termination. Any resulting cover gives the stated, independently checkable value of \(J_*\). Thus one can compute a threshold using bounded-degree functions instead of testing rows through that threshold.

For example, a single explicit probe suffices on \(2\le n/j<3\). There \(a_0=x^{\kappa-1}\ge1/3\), \(a_1=(x-1)^\kappa\ge1\), \(a_2=(x-2)^{\kappa+1}/2\), and \(E=a_0+a_1s+a_2s^2\). Where \(a_2>0\), putting \(y=x-1\le2\) gives
\[
 \frac{a_1^2}{a_0a_2}=2\frac{y+1}{y-1}
      \left(\frac{y^2}{y^2-1}\right)^\kappa\ge6.
\]
At \(s=-2a_0/a_1\), of magnitude at most 2, \(E(s)\le-a_0/3\le-1/9\), also when \(a_2=0\). Therefore \(j\ge64L_3\) ensures that the normalized quadratic is negative there, since its evaluation error is at most \(7L_3/j<1/9\). Its positive leading and constant coefficients give two simple roots. For \(n<2j\) the original row is linear or constant. This explicit bound illustrates the general proof; smaller sharp thresholds are open.
