# A quarter of the ordinary-square roots in one fixed interval at every degree

For every integer \(n\ge1\), every real root of the ordinary Eulerian-square row \(H_n(x)\) in \([-1,-e^{-10}]\) is simple, and the open interval contains at least
\[
                    \max(0,\lfloor(n+1)/4\rfloor-1)
\]
distinct roots. For \(n\ge128\) the proof gives one simple root in each complete phase cell there, a uniform error less than \(0.0036\) in the normalized cosine approximation, and a derivative error less than \(0.0053(n+1)\). This bound has no unspecified starting degree. The [original Mao–Wang problem](https://arxiv.org/html/2607.01572v1) asks about all roots of every row.

Use the [factorial Eulerian polynomial](factorial_symbol.md)
\[
 G(z)=z\sum_{j=1}^n j! A(n,j)z^j=n!\prod_{i=1}^{n+1}(z+\lambda_i)
\]
with nonnegative \(\lambda_i\), exactly two of them zero. Write \(t=-T\in[-10,0]\). With \(z_l=-(1+e^t)/(t+i(2l+1)\pi)\), \(l\ge0\), the Eulerian pole expansion reads
\[
 H_n(-e^t)=2\Re\sum_{l\ge0}G(z_l),\qquad
 r=|z_0|,\quad \Phi(t)=\sum_i\arg(z_0+\lambda_i).
\]
All the displayed poles have nonnegative real parts and positive imaginary parts.

## Two estimates for the tilted factorial row

Put \(u_i=r/(r+\lambda_i)\) and let \(J\) have probabilities proportional to \(j!A(n,j)r^j\). Then \(\sum_i u_i=rG'(r)/G(r)=1+\mathbb EJ\). Here \(r\ge1/\sqrt{100+\pi^2}\). For \(j<(n+1)/2\), the ratio of the weight at \(n+1-j\) to the weight at \(j\) is
\[
    r^{n+1-2j}\prod_{h=j+1}^{n+1-j}h
       \ \ge\ (r\sqrt{2n})^{n+1-2j}.
\]
This uses symmetry of the Eulerian numbers and pairs the factors in the product from opposite ends. Their pairwise product is at least \((j+1)(n+1-j)\ge2n\). For \(n\ge128\) we have \(r\sqrt{2n}>1\). Pairing shows \(\mathbb E J\ge(n+1)/2\). Omitting the two zero factors and applying Cauchy–Schwarz gives
\[
 \sum_{\lambda_i>0}u_i^2\ge(n-1)/4,\qquad
 \sum_i u_i^2\ge(n+1)/4.                                          \tag{1}
\]

At \(t=0\), where \(r=2/\pi\), we need the stronger \(\sum_i u_i>0.7(n+1)\). Condition first on \(j\ge25\). The likelihood ratio of the factorial tilt to the ordinary tilt \(16^j A(n,j)\) is \(j!(r/16)^j\), increasing on this subinterval since \(26r>16\). Its conditional mean is therefore at least the corresponding ordinary conditional mean, which in turn is at least the ordinary unconditional mean. The latter is \(16 A'_n(16)/A_n(16)\). In
\[
 A_n(v)=n!\big((v-1)/\log v\big)^{n+1}(1+E(v))
\]
the pole series at \(v=16\) satisfies \(|E|<4\,2^{-(n+1)}\), \(|vE'|<4(n+1)2^{-(n+1)}\). Indeed the \(l\)-th ratio has modulus at most \(1/(2|l|)\) and logarithmic derivative against \(\log v\) bounded by \(1/\log16+1/(2\pi)<1\). The ordinary mean is thus at least
\[
 (n+1)\left(\frac{16}{15}-\frac1{\log16}-\frac{4\,2^{-(n+1)}}{1-4\,2^{-(n+1)}}\right)>0.702(n+1).
\]
The factorial probability of \(j<25\) is less than \(10^{-80}\) by the same reflected pair bound: here \(r\sqrt{2n}>10\) and \(n+1-2j\ge81\). Removing the conditioning gives the required lower bound.

## Pole and derivative errors

Let \(q_l=|z_l/z_0|\). Since \(\Re z_l\le\Re z_0\), the factorwise squared modulus ratio is at most \(1-(1-q_l^2)u_i^2\). Keeping the exact ratio for the two zero factors, (1) gives
\[
  |G(z_l)/G(z_0)|\le q_l^2\exp[-(n-1)(1-q_l^2)/8].
\]
For \(l\ge1\), \(q_l^2=(T^2+\pi^2)/(T^2+(2l+1)^2\pi^2)<0.583\). Also
\(\sum_{l\ge1}q_l^2\le(1+100/\pi^2)(\pi^2/8-1)<2.61\). Consequently the sum of the ratios in absolute value is below \(2.61e^{-0.417(127)/8}<0.0036\).

Write \(H_n(-e^t)/(2|G(z_0)|)=\cos\Phi(t)+\eta(t)\). The preceding estimate gives \(|\eta|<0.0036\). Since \(|z_l/(z_l+\lambda_i)|\le1\) and \(|z_l'/z_l|\le1/2+1/((2l+1)\pi)\), differentiation of \(G(z_l)/|G(z_0)|\) costs at most \((1+4/(3\pi))(n+1)\) times its absolute value, for \(l\ge1\). The summable bound gives \(|\eta'|<0.0053(n+1)\).

Put \(y=\Im z_0\), \(\theta=\arg z_0\). Both \(y'\) and \(\theta'\) are positive, by direct differentiation; \(\theta'=\pi/(t^2+\pi^2)\). Summing the identity
\[
 (\arg(z_0+\lambda))'
     =\frac{r^2\theta'+\lambda y'}{|z_0+\lambda|^2}\ge u^2\theta'
\]
and applying (1) gives \(\Phi'>0.007(n+1)\). At any real zero, \(|\sin\Phi|\ge\sqrt{1-0.0036^2}\), so its derivative sign is that of \(-\sin\Phi\). In each full phase cell between successive integer multiples of \(\pi\) the endpoint signs are opposite and all roots have the same crossing direction. The cell contains exactly one simple real root.

## Phase advance on the interval

At \(t=0\) write \(r_0=2/\pi\) and now fix \(u=r_0/(r_0+\lambda)\) for each individual factor. Its angle is \(f(u)=\arctan(u/(1-u))\), with \(f(1)=\pi/2\). On \([0,1/2]\) one has \(f'(u)=(1-2u+2u^2)^{-1}\ge1+2u\), so
\[
   f(u)\ge u+u^2\ge \pi u/2-(\pi/2-1)^2/4\ge \pi u/2-1/12.
\]
On \([1/2,1]\), \(f(u)\ge\pi u/2\), by concavity there and its endpoint values. At \(t=-10\), write \(z_0=a+ib\); \(0<a<r_0\) and \(b/a=\pi/10\). The angle of that same factor is at most \(b/(\lambda+a)\le(b/a)u\), including when \(\lambda=0\). The difference of the two angles is at least \((2\pi/5)u-1/12\). The stronger tilt estimate at zero now gives
\[
   \Phi(0)-\Phi(-10)>(n+1)(0.28\pi-1/12)>(n+1)\pi/4.
\]
Any interval of this phase length contains at least \(\lfloor(n+1)/4\rfloor-1\) complete cells. Their roots are interior to the original real interval.

For \(5\le n\le128\), the [exact rational isolation](check_effective_inner_ranks.py) verifies all roots are simple and real and counts sufficiently many strictly in \((-1,-1/20000)\), which lies inside the claimed interval. For \(n\le4\) the numerical lower bound is zero and simplicity follows from the respective rows \(x,\ 2x+x^2,\ 6x+8x^2+x^3,\ 24x+66x^2+22x^3+x^4\), or directly by the same integer-row check.

## Strict interlacing on the same interval at every degree

Between every two consecutive real roots of \(H_n\) in \([-1,-e^{-10}]\) there is exactly one root of \(H_{n+1}\), and it is simple. Thus the localized quarter-row count also gives a run of strict interlacing at every degree.

For \(n\ge128\), split off the first discarded conjugate pair. We have \(q_1^2<0.583\) and \(q_l^2<0.32\) for \(l\ge2\), uniformly in \(T\). Hence the normalized cosine error satisfies
\[
 |\eta_n|\le 0.583e^{-0.417(n-1)/8}+2.61e^{-0.68(n-1)/8}
      <\epsilon_n:=0.00084e^{-0.05(n-128)}.                        \tag{2}
\]

In the [exact row-ratio identity](left_row_interlacing.md), write \(z=z_0\), \(a_j=z/(z+\lambda_j)\), using here the \(n\) factors of \(G_n(z)/z\). Then
\[
 Q(z)=G_{n+1}(z)/G_n(z)=\sum_j a_j+(n+1)z+\sum_{j\ne k}\lambda_k a_ja_k .
\]
For \(0<\arg z\le\pi/2\) the individual \(a_j\) have arguments between zero and \(\arg z\), so every summand has nonnegative imaginary part. Consequently \(\Im Q\ge(n+1)r\sin\theta\), and \(|Q|\le n+(n^2+1)r\) since \(|a_j|\le1\) and \(\lambda_k|a_k|\le r\). Continue from the positive real axis to \(z\) through this sector. The strictly positive imaginary part ensures that \(\Delta=\Phi_{n+1}-\Phi_n\) is the argument of \(Q\) in \((0,\pi)\), including \(T=0\). We obtain
\[
 \sin\Delta\ge \frac{(n+1)r\sin\theta}{n+(n^2+1)r}
 >\frac{0.299}{n+11}>2\arcsin\epsilon_n .
\]
In the first strict inequality use \(r^{-1}<11\) and \(\sin\theta\ge\pi/\sqrt{100+\pi^2}>0.299\). For the last comparison use \(\arcsin\epsilon_n<1.001\epsilon_n\), check \(n=128\), and note that \((n+11)\epsilon_n\) decreases thereafter.

At a real zero of the old row, \(\Phi_n\) is within \(\arcsin\epsilon_n\) of the unique half-integer multiple of \(\pi\) in its cell. The new phase lies strictly between this half-integer multiple and the next one, at a distance greater than \(\arcsin\epsilon_{n+1}\) from both. At consecutive old roots these are consecutive such gaps. The new normalized cosine has opposite signs at the two endpoints by (2), and a new root in between can only correspond to the one intervening half-integer multiple. Its derivative has the unique crossing sign for that multiple by the preceding derivative estimate. Hence there is exactly one new root in between. For the lower degrees, run the [joint rational isolation of consecutive rows](check_bulk_row_interlacing.py) with \(\verb|--through 128|\).

## Absolute ranks of the bulk cells

For \(n\ge128\) and any integer phase point \(\Phi(-T)=h\pi\) in the same interval, the zero-free circle \(|x|=e^{-T}\) has exactly \(h\) roots of \(H_n\) inside, including its zero at zero. Consequently each complete cell counted above contains the \(h\)-th smallest nonzero root by **complex** modulus when its left phase is \(h\pi\). Between the first and last such circles every root is simple and negative.

Use the upper semicircle \(x=e^{-T+i\alpha}\), \(0\le\alpha\le\pi\), \(\zeta_l=(1-x)/(T-i(\alpha+2\pi l))\), \(l\in\mathbb Z\), and \(r=|\zeta_0|\), using the removable value at \(T=\alpha=0\). Its principal pole \(\zeta_0=\int_0^1x^v\,dv\) lies in the upper half-plane for \(\alpha>0\). For \(T\le1\), projecting along \(e^{i\alpha/2}\) yields \(r\ge2/(e\pi)\); for \(1\le T\le2\) use \(r\ge(1-e^{-1})/\sqrt{4+\pi^2}\); for \(2\le T\le10\) use \((1-e^{-2})/\sqrt{100+\pi^2}\). Thus \(r\sqrt{2n}>1\) and the symmetric-pair estimate (1) holds over every entire semicircle. Also \(\Re\zeta_l\le\Re\zeta_0\) by the [semicircle comparison](left_disk.md), whose proof uses only \(Te^{-T}\le1-e^{-T}\) and extends to \(T=0\) by continuity.

Write \(q_l=|\zeta_l/\zeta_0|\). The same factor argument therefore gives \(|G(\zeta_l)/G(\zeta_0)|\le q_l^2\exp[-(n-1)(1-q_l^2)/8]\). For the poles other than \(0,-1\), the squared ratios at \(l=1,-2\) are at most \(0.718,0.583\), respectively. All the others are at most \(0.389\). Indeed the maximum in \(T\) occurs at \(10\); for \(l=1,2\) the ratio then decreases in \(\alpha\) since \(\alpha(\alpha+2\pi l)<100\), and at negative \(l\) it increases in \(\alpha\). Further,
\[
 \sum_{l\ne 0,-1}q_l^2\le
 (100+\pi^2)\left[\frac1{24}+\frac{\pi^2/8-1}{\pi^2}\right]<7.2,
\]
by summation of the inverse squared denominators, using respectively \(|\alpha+2\pi l|\ge2\pi l\) and \(|\alpha+2\pi l|\ge(2|l|-1)\pi\). The total normalized contribution of the omitted poles is bounded by
\[
 0.718e^{-0.282(127)/8}+0.583e^{-0.417(127)/8}
       +7.2e^{-0.611(127)/8}<0.0094.
\]

Let \(Q=G(\zeta_{-1})/G(\zeta_0)\), \(y=\pi-\alpha\). When \(y\ge1/n\),
\[
 1-|Q|\ge1-\exp\left[-\frac{n-1}8\frac{4\pi y}{100+4\pi^2}\right]>0.011.
\]
At \(y=0\), \(Q=1\) by conjugation and the integer phase. For \(y\le1/n\) its unwrapped argument has zero derivative at \(y=0\), since reflection satisfies \(Q(\pi+y)=1/\overline{Q(\pi-y)}\) as a function of \(\alpha\). On \(|\alpha-\pi|\le1/n\) both principal numerators \(1-x\) have modulus at least one, first and second derivatives at most one, and both inverse denominators have modulus below \(1/3\). Thus \(|\zeta_l'/\zeta_l|\le4/3\), \(|\zeta_l''/\zeta_l|<1.9\) for \(l=0,-1\). Their arguments have absolute value at most \(\pi/2+1/n\), since \(|\arg(1-x)|\le1/n\). This gives \(|\zeta_l/(\zeta_l+\lambda)|\le2\) for every \(\lambda\ge0\). Differentiating the logarithm of each factor twice now gives a bound below 11 in absolute value. Hence \(|\arg Q|\le11(n+1)y^2<0.09\), so \(\Re Q>0\) on this segment.

In both segments the exact pole expansion gives \(\Re(H_n(x)/G(\zeta_0))>0\) by the omitted-pole bound. At both real endpoints the quotient is strictly positive real, with the series at \(x=1\) read by continuity. The upper-semicircle change in its argument is zero. The change for \(G(\zeta_0)\) is precisely \(h\pi\) by the sum of its factor arguments and the positive starting point. Reflecting gives total winding \(h\) for \(H_n\). Each consecutive pair of these disks therefore isolates its one real root counted with multiplicity and identifies its absolute rank.
