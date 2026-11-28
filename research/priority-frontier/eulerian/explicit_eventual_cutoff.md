# A numerical upper cutoff for the ordinary Eulerian-square conjecture

For every integer \(n\) with \(\log n\ge 2\,000\,000\), the ordinary Eulerian-square row \(H_n(x)=\sum_j E(n,j-1)A_j(x)\) has \(n\) simple real zeros. The origin is one of these and all the others are negative. The explicit starting degree leaves a large finite range; it does not settle the all-row conjecture. We make the [eventual theorem](cube_root_transition.md) effective using the [square-root disk](effective_real_phase_counts.md) and a uniform Jacobi product estimate in the intervening annulus.

By the [exterior theorem](effective_square_root_exterior.md), it suffices to treat \(T=\log|x|\) satisfying
\[
               \sqrt n/51\le T\le100\sqrt n ;
\]
the disk theorem covers \(T\le\sqrt n/50-1\), and these ranges overlap. Put \(s=n/T,\ R_n(w)=w^nH_n(1/w)\). We analyze every zero of \(R_n(e^{-T}z)\) on \(|z|=1\).

## Quantitative scalar comparisons

Use the [exact reciprocal double sum](exterior.md). Choose an integer maximum \((P,Q)\) of
\[
 W(A,B)= A^n B^{n-A+1}e^{-T(A+B-2)}
\]
on \(A,B\ge1,\ A+B\le n+1\). The coordinate comparisons in that proof give \(P,Q\le s+1,\ P+1\ge n/(T+\log Q),\ Q+1\ge (n-P+1)/T\), since both forward steps are feasible. In particular \(0.99s<P,Q<1.01s\) because \(T\ge\sqrt n/51,\ s\ge\sqrt n/100,\ \log n\ge2\,000\,000\). Define the two Laurent series and a normalized polynomial
\[
 U(z)=\sum_{i\ge1-P}(1+i/P)^n e^{-(T+\log Q)i}z^i,\quad
 V(z)=\sum_{j\ge1-Q}(1+j/Q)^{n-P+1}e^{-Tj}z^j,\quad
 F(z)=\frac{R_n(e^{-T}z)}{W(P,Q)z^{P+Q-2}} .
\]
Primes below are derivatives in \(y\) at \(z=-e^y\). For either series, with \((p,m,L)=(P,n,T+\log Q)\) or \((Q,n-P+1,T)\), put \(d=m/p^2,\ t=m/p-L\) and
\[
        \Theta(y)=\sum_{k\in\mathbb Z}(-1)^k
                       \exp((t+y)k-d k^2/2).
\]
The separate integer mode comparisons at \(p\), using the two adjacent logarithms, imply \(|t|\le d/[2(1-1/p)]<0.51d\). Also \(1/4000\le d\le 20000\). We will use, throughout \(|\Re y|\le1\), the bounds
\[
 \begin{split}
       |U-\Theta_U|+|U'-\Theta_U'|&\le e^{100000}/P,\qquad
       |U|+|U'|+|U''|< e^{100000},\\
       |F-UV+Q^{-1}U'V'|&\le e^{300000}/Q^2.                    \tag{1}
 \end{split}
\]
The first line applies to \(V,Q\) as well.

Here are details of the constants. On \(s/2\le A,B\le2s\) and within two further lattice steps the scalar continuous log-curvatures are at least \(n/(5s^2)>1/14000\). The scalar integer modes have weight one at offset zero. Their weights on this rectangle are thus at most \(\exp(-|k|(|k|-1)/28000)\), by summing the neighboring log ratios. For the Gaussian coefficients the same envelope multiplied by \(e^{201}\) suffices: at \(|k|\le1\) use \(|t|<0.51d\), and at \(|k|\ge2\) use \(-d k^2/2+0.51d|k|\le -|k|(|k|-1)/28000\). For either envelope the weighted sum with multiplier \((1+|k|^4)\exp(|k|+k^2/100000)\) is less than \(e^{30000}\). Indeed on \(|k|\le10^6\) completing the square bounds the quadratic exponent including \(201\) by \(11000\), and on \(|k|>10^6\) it is below \(-2|k|\). For the true scalar series, tails beyond the rectangle already have weight at most \(\exp(-s^2/300000)\) at its boundary and subsequent outward ratios at most \(\exp(-s/50000)\) by log-concavity. In those exterior tails use only the factor \((1+|k|^4)e^{|k|}\), so their total is below \(e^{-s}\). The Gaussian shares these bounds without the support restriction on its left.

On \(|k|\le p/4\), the difference of the real log-coefficients of the scalar and its Gaussian is at most \(2d|k|^3/p\) by Taylor expansion of \(m\log(1+k/p)\). By the mean-value theorem the coefficient difference is bounded by this times the larger coefficient. With the weighted fourth moment just bounded, this proves the scalar approximation including its first derivative. The offsets \(|k|>p/4\) inside the rectangle have total smaller than \(e^{-s}\) even with the polynomial and the factor \(e^{|k|}\), by the two Gaussian envelopes. The second-derivative and modulus estimates follow from the same moments.

On the rectangle the normalized model mixed factor is \(\exp[-i\log(1+j/Q)]\), where \(i,j\) are the offsets. Its difference from \(1-ij/Q\) is at most
\[
   10Q^{-2}(|i|j^2+i^2j^2)e^{3|ij|/Q}
\]
by the real Taylor remainders and \(B/Q>0.49\). The quadratic in this exponential is absorbed by the \(1/100000\) terms above. Hence its summed error is less than \(e^{70000}/Q^2\). The Eulerian-bin error of replacing the actual double factors by powers on the rectangle is relatively at most \(4(n+1)e^{-0.45T}\), by the alternating-sum bound, and its weighted sum is less than \(1/Q^2\). For the actual exterior of the rectangle, bound by powers and use \(B^{1-A}\le1\). With \(|\Re y|\le1\) absorb the Laurent factor using \(T'=T-1\), at cost \(e^{P+Q+2T}\) for powers \(A^nB^ne^{-T'(A+B)}\). At a real maximizer \(s'=n/T'\), moving a coordinate to \(v s'\) loses \(n(v-1-\log v)\); some outside coordinate has \(v\le0.501\) or \(v\ge1.99\), with loss \(>0.18n\). Returning both scalar maxima to \(T\) costs \(2n\log(T/T')<3s\). The rounded candidate \(A=B\) nearest to \(s\) lower bounds \(W(P,Q)\) within a log loss \(2n/s^2+2s\log(2s)\) of the squared real maximum times \(e^{2T}\), by the second derivative of \(n\log A-TA\) and the factor \(B^{1-A}\). These losses together with \(P+Q+3s\) are below \(0.03n\); there are at most \(n^2\) terms. Thus the entire normalized exterior costs less than \(n^2e^{-0.15n}<1/Q^2\). Extending the separate \(UV,U'V'\) sums beyond the rectangle costs at most \(4e^{30000-s}<1/Q^2\). This proves (1).

## Absolute theta-function lower bounds

Let \(\mathcal L=\{d(k+1/2)-t:k\in\mathbb Z\}\). On \(|\Im y|\le\pi\),
\[
        |\Theta(y)|\ge e^{-40000}\min(1,\operatorname{dist}(y,\mathcal L)).
                                                                    \tag{2}
\]
The Jacobi triple product gives factors \(1-e^{-jd}\) for \(j\ge1\), and one factor \(1-\exp(\pm(y-c))\) for every \(c\in\mathcal L\), with the sign determined by which half of the lattice supplies it. Their absolute values are at least \(1-e^{-|\Re y-c|}\). Preserve the closest factor to \(\Re y\); its modulus is at least \(0.1\min(1,|y-c|)\), from \( |1-e^{a+ib}|^2=(1-e^a)^2+4e^a\sin^2(b/2)\) for \(|a|\le1,\ |b|\le\pi\), and directly when \(|a|>1\). The remaining distances on the two sides are bounded below in pairs by \((j-1/2)d,\ j\ge1\). Since for \(\delta>0\)
\[
 \sum_{j\ge1}-\log(1-e^{-j\delta})\le
 \delta^{-1}\int_0^\infty-\log(1-e^{-a})\,da
   =\frac{\pi^2}{6\delta},
\]
the product apart from the closest zero has modulus at least \(\exp[-5\pi^2/(6d)]\), using \((j-1/2)d\ge jd/2\). With \(d\ge1/4000\) this proves (2), including \(|\Theta'(c)|\ge e^{-40000}\) at every lattice zero \(c\).

Set \(b=e^{-40000},\ \eta=e^{-200000}\). For a lattice zero \(c\) within \(11\eta\) of the origin, the actual scalar function has exactly one zero \(a\) in \(|y-c|<\eta/100\), real and simple. Indeed (1), (2) give the Rouché comparison on that circle and reality gives the assertion. On \(|y|\le30\eta\) the derivative of this scalar function differs from its real \(\Theta'(c)\) by at most \(e^{100000}/p+41\eta e^{100000}<0.01b\), using (1) and integrating its second derivative from \(c\). In particular its signed derivative is at least \(0.99b\) on the real interval. The numerical comparisons here and below hold since \(P,Q>e^{999990}\).

Suppose now that \(F(-e^{i\theta})=0,\ |\theta|\le\pi\), writing \(y=i\theta\). By (1) one scalar has modulus at most \((e^{300000}/Q)^{1/2}\); denote it by \(U\) and its lattice by \(\mathcal L_U\), interchanging the two scalar names if needed while retaining the original \(Q\) in the mixed coefficient. Equations (1), (2) give \(|y-c|<\eta/100\) for some \(c\in\mathcal L_U\). In particular \(|y|,|c|<\eta/100\).

If every zero of \(\Theta_V\) has real distance at least \(10\eta\) from zero, take the circle \(|y-c|=\eta\). Equations (1), (2) give \(|U|\ge b\eta/2,\ |V|\ge b\eta/2\) there, and \(UV\) has exactly one zero inside, by comparison of each scalar to its theta function. Here and on the circles below, \(|F-UV|< e^{300000}/Q < (b\eta/2)^2\). The resulting unique zero is real and simple and must be the proposed zero.

Otherwise the two theta lattices have real zeros \(c_U,c_V\) within \(10\eta\) of zero, and each scalar has one real simple zero \(a_U,a_V\) close to the corresponding lattice point. On \(|y|=30\eta\), both \(|U|,|V|\ge b\eta/2\) by (1), (2). Rouché counts exactly two zeros of \(F\) inside. On the real interval multiply \(F\) by the product of the signs of the two scalar derivatives. The normalized \(UV\) is positive at \(\pm30\eta\), with modulus at least \((b\eta/2)^2\); it is nonpositive at the midpoint of \(a_U,a_V\) by monotonicity, including when they coincide. At that midpoint the normalized mixed correction is at most \(-0.99^2 b^2/Q\), which dominates the error \(e^{300000}/Q^2\) in (1). There are therefore two distinct real crossings. The local count proves that both are simple and exhaust the possible zeros in this disk. The entire compact transition annulus is covered.
