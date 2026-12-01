# Proportional cutoffs at every Gamma shape

**Theorem.** For every \(0<\delta\le1\) there exists \(N_\delta\) such that for all \(n\ge N_\delta\), all integers \(\max(2,\delta n)\le j\le n\), and every real \(\kappa>0\), the Gamma row \(R_{n,j}^{(\kappa)}\) has exactly \(\lfloor n/j\rfloor\) simple negative zeros. The same assertion holds at the ordinary endpoint \(\kappa=\infty\). Equivalently, at any fixed upper bound on the degree there are only finitely many pairs \((n,j)\) that can have a multiple or nonreal zero anywhere on the whole positive shape axis.

Here is the estimate for shapes tending to infinity. Write
\[
 a_h=\frac{[v^h]R_{n,j}^{(\kappa)}(1+v)}{n!},\qquad d=\lfloor n/j\rfloor .
\]
Along every sequence with \(n\to\infty,\ j\ge\delta n,\ \kappa\to\infty\),
\[
 \min_{1\le k<d}\frac{a_k^2}{a_{k-1}a_{k+1}}\ \longrightarrow\ \infty .       \tag{1}
\]
The minimum over an empty set is \(+\infty\). The proof uses a negative binomial mixture of Poisson laws. The concentration needed in (1) can be proved directly from the probability mass functions.

## A radius for an interior coefficient

Let \(H(z)=1-(e^z-1)/\kappa\), \(U_j(z)=\sum_{s\ge0} j!z^s/(j+s)!\), \(p_h=\kappa+h\), and \(m_h=n-hj\). Expansion of the Gamma EGF in the translated mark gives
\[
 a_h=\frac{(\kappa)_h}{h!\,\kappa^h(j!)^h}
       [z^{m_h}]\,U_j(z)^h H(z)^{-p_h}.                             \tag{2}
\]
It suffices to consider a sequence with \(1\le k<d\) fixed, since \(d\le1/\delta\). Set \(p=p_k,\ m=m_k\), so \(j\le m\le n\). Choose \(0<r<\log(1+\kappa)\) by
\[
 m=\frac{p r e^r}{1+\kappa-e^r},\qquad
 q=\frac{e^r}{1+\kappa},\qquad \mu=\frac{pq}{1-q}=\frac{m}{r},
 \qquad \sigma^2=\mu+\frac{\mu^2}{p}.                              \tag{3}
\]
The first right-hand side is continuous and strictly increasing from zero to infinity. Since \(\kappa,m\to\infty\) and \(k\) is bounded, every fixed \(r\) eventually gives a bounded right-hand side, hence the selected \(r\to\infty\). Also \(m\ge r e^r/2\) for large \(\kappa\), so \(r\le\log(2n)\) eventually. In particular
\[
 \mu\longrightarrow\infty,\qquad
 \frac{r\sigma}{\mu}=r\sqrt{\frac1\mu+\frac1p}\ \longrightarrow0 .   \tag{4}
\]
Indeed \(r/\sqrt\mu\le(\log(2n))^{3/2}/\sqrt{\delta n}\) and \(r/\sqrt p\le\log(1+\kappa)/\sqrt\kappa\).

At this common radius take \(B_h\) negative binomial with probabilities
\[
 b_h(b)=\frac{\Gamma(p_h+b)}{\Gamma(p_h)b!}(1-q)^{p_h}q^b,
 \qquad b=0,1,\ldots .
\]
Conditionally on \(B_h=b\), let \(N_h\) be Poisson with mean \(rb\). Its probability generating function is
\[
 \mathbb E w^{N_h}=\left(\frac{1-q}{1-q\,e^{r(w-1)}}\right)^{p_h}
                 =\frac{H(rw)^{-p_h}}{H(r)^{-p_h}}.                \tag{5}
\]
Independently let \(T_h\) have probability generating function \(U_j(rw)^h/U_j(r)^h\). Put \(P_h=\Pr(N_h+T_h=m_h)\). By (2) and (5),
\[
 a_h=\frac{(\kappa)_h}{h!\,\kappa^h(j!)^h}
       r^{-m_h}U_j(r)^h H(r)^{-p_h}P_h .
\]
Hence
\[
 \frac{a_k^2}{a_{k-1}a_{k+1}}
 =\frac{(k+1)(\kappa+k-1)}{k(\kappa+k)}
   \frac{P_k^2}{P_{k-1}P_{k+1}}.                                   \tag{6}
\]

## Center and two tails

For some absolute \(c>0\) and all sufficiently late terms of the sequence,
\[
 P_k\ \ge\ \frac{c}{r\sigma}.
 \tag{7}
\]
Consider the integers \(|b-\mu|\le\sqrt{m}/r\). This interval contains at least \(c\sqrt m/r\) integers, since \(m\ge\delta n\) and \(r\le\log(2n)\). On it \(|b-\mu|\le\sqrt\mu\). Stirling's inequalities give \(b_k(b)\ge c/\sigma\) uniformly. In detail, up to absolute multiplicative constants the mass is
\[
 \sqrt{\frac p{b(p+b)}}\,
 \exp\!\left((p+b)\log\frac{p+b}{p+\mu}-b\log\frac b\mu\right).
\]
The exponent and its first derivative vanish at \(\mu\). Its second derivative at \(b\) is \(-p/(b(p+b))\), of magnitude at most \(C/\sigma^2\) throughout the indicated interval. The square-root factor is bounded below by \(c/\sigma\). Also \(|rb-m|\le\sqrt m\), so the Poisson mass at \(m\) with mean \(rb\) is at least \(c/\sqrt m\) by the same Stirling estimate. Summing their products proves (7) for \(N_k\). Since \(U_j(r)\le (1-r/(j+1))^{-1}=1+o(1)\), the factor \(\Pr(T_k=0)=U_j(r)^{-k}\) preserves (7).

For \(h=k-1,k+1\) we have
\[
 P_h=O_\delta(1/\mu).
 \tag{8}
\]
First take any nonnegative integer \(\ell\) with \(|\ell-m|\ge j/2\). Split the sum for \(\Pr(N_h=\ell)\) into \(|rb-m|\le j/4\) and its complement. In the first part \(rb\in[3m/4,5m/4]\), since \(j\le m\). The difference \(|\ell-rb|\ge j/4\ge\delta n/4\) implies that the conditional Poisson mass is at most \(2e^{-c_\delta n}\). For instance the usual exponential Markov bound for upper and lower Poisson tails gives this estimate on taking a fixed sufficiently small positive or negative tilt depending on \(\delta\), using \(rb\le5n/4\).

In the complement \(|b-\mu|>j/(4r)\ge\delta\mu/4\). The successive mass ratio \(b_h(b+1)/b_h(b)=q(p_h+b)/(b+1)\) places a mode at \(\lfloor (p_h-1)q/(1-q)\rfloor=\mu(1+o(1))\) and gives monotonicity on either side of it. Reading at least \(c_\delta\mu\) successive masses from \(b\) toward the mode shows \(b_h(b)\le C_\delta/\mu\). The Poisson kernel at a fixed integer \(\ell\), as a function of \(b\ge0\), is unimodal with supremum at most one and integral \(1/r\). Its lattice sum is at most \(2+1/r\), by bounding the two monotone sides by their integrals with at most two exceptional terms at the mode. This also holds for \(\ell=0\). Thus \(\Pr(N_h=\ell)\le C_\delta/\mu+2e^{-c_\delta n}\) uniformly over the stated integers.

Finally \(T_h\ge0\), and \(\mathbb E 2^{T_h}\le U_j(2r)^h=O_\delta(1)\) since \(2r/(j+1)\to0\). Except with probability \(O_\delta(2^{-j/2})\) we have \(T_h\le j/2\), in which case \(|m_h-T_h-m|\ge j/2\) for both neighbors. Negative indices have zero probability. Since \(\mu=m/r\le n\) for large \(n\), both exponential remainders are \(o(1/\mu)\). This proves (8), including the case \(m_{k+1}=0\). Now (4), (6), (7), and (8) give (1).

## Real zeros and quantifiers

If all the ratios in (1) exceed 16, at \(x_i=\sqrt{a_{i-1}/a_{i+1}}\), \(1\le i<d\), each term adjacent to \(a_i x_i^i\) is at most one quarter of it. The ratios \(a_h/a_{h-1}\) decrease strictly, so every subsequent step away from the \(i\)-th term gives at least the same geometric decrease. The sum of the magnitudes of the other terms is at most \(2\sum_{s\ge1}4^{-s}\,a_i x_i^i< a_i x_i^i\). Therefore the sign at \(v=-x_i\) is \((-1)^i\). The \(x_i\) increase strictly, and the signs at \(v=0\) and \(v=-\infty\) give the two exterior intervals as needed. All \(d\) zeros are real and simple. In the original argument \(t=1+v\), positivity of the partition weights, including the constant term, forces every real zero to be negative. Degrees zero and one follow directly.

A counterexample sequence to the theorem would have \(n\to\infty\). A bounded-shape subsequence is excluded by the [phase-nine proportional-cutoff theorem](../../phase-nine/ordered/proportional-cutoffs.md), which is uniform down to zero shape. An unbounded-shape subsequence has a further subsequence to which (1) applies. For the ordinary endpoint, at each fixed \(n,j\) the \(a_h\) converge to the ordinary positive coefficients as \(\kappa\to\infty\). If (1) failed along an ordinary sequence, for each of these finite rows choose a finite \(\kappa\ge n\) at which its finitely many coefficient ratios approximate their ordinary values within 1. This contradicts (1). The preceding sign argument then proves simple negative ordinary roots at every sufficiently late order. For degrees at most a fixed \(D\), take \(\delta=1/(D+1)\), since \(\lfloor n/j\rfloor\le D\) gives \(j>n/(D+1)\).

The onset \(N_\delta\) here is existential. The proof yields no fixed-cutoff theorem as \(n/j\to\infty\).
