# The outer coefficient circles above the sharp critical constant

Let \(R=W(n)\), and fix \(b>1/2\). For \(bR^{3/2}\le j\le n\) and \(1\le k<\lfloor n/j\rfloor\), if
\[
                 k j^2/(n\log n)\longrightarrow\infty ,
\]
the shifted polynomial \(P_{n,j}(1+x)\) has a zero-free circle about \(x=0\) containing exactly \(k\) roots counted with multiplicity for all sufficiently late members of the sequence. In particular consecutive indices in this range isolate their intervening simple negative roots. This replaces the growth condition \(j/R^{3/2}\to\infty\) in the [previous outer theorem](logarithmic_outer_circles.md) by the constant condition \(b>1/2\).

The [all-power theorem](all_power_thresholds.md) already supplies every possible circle when \(j\ge n^{1/3}\); the simple negative roots in the original variable remain simple negative roots after the translation. The [outer curvature bound](uniform_outer_curvature.md) gives the desired count whenever \(m=n-jk\le j^2/(20\log j)\). Hence assume \(j<n^{1/3}\) and \(m>j^2/(20\log j)\). Write
\[
 C(m,k)=[z^m]\exp(e^z-1)H(z)^k,\qquad
 H(z)=\sum_{p\ge0} j!z^p/(j+p)!,\quad \mathcal D=z\,d/dz .
\]
Let \(s>0\) be the unique solution \(se^s+k\nu(s)=m\), with \(\nu=\mathcal D\log H,\ V=\mathcal D\nu\). Thus \(s\le W(m)\le R\). Put
\[
 \sigma^2=s(1+s)e^s+kV(s),\qquad d=(j+\nu(s))^2/\sigma^2 .
\]
Since \(s/j\to0\), at these positive real saddles \(\nu(s),V(s)=\xi(1+O(\xi))\) with \(\xi=s/(j+1)\), also if \(s\to0\). In particular \(c m\le\sigma^2\le C(1+s)m\), \(dk\to\infty\), and \(d(\lfloor n/j\rfloor-k)\gg j/(1+s)\to\infty\).

## The first unmarked angular period gives the sharp constant

Use the central angular arc \(|\theta|\le \varepsilon/(1+s)\), for a fixed sufficiently small \(\varepsilon>0\). For the relative error at real integer offsets we shall prove the following estimate for its complement. Suppose the real saddle radius at the indicated offset is \(s_1\), the corresponding number of \(H\)-factors is \(K\ge0\), and \(s_1/s=1+o(1)\) with \(\sigma_1^2/\sigma^2=1+o(1)\). Denote the loss in real log modulus of the tilted integrand relative to \(\theta=0\) by \(\mathcal L(\theta)\). If \(s\to\infty\), uniformly on the complement one has
\[
               \mathcal L(\theta)\ge
                      (2\pi^2-o(1))\,\sigma_1^2/s_1^3.             \tag{1}
\]
If \(s\) stays bounded, the uniform bound is \(\mathcal L(\theta)\gg\sigma_1^2\), with constants depending on its upper bound.

For (1) put \(S=s_1\). When \(S\to\infty\) split the real complement at \(|\theta|=(2\pi-S^{-1/4})/S\). Between the central arc and this point, \(S|\sin\theta|=S|\theta|+O(S^{-2})\) lies between \(\varepsilon/2\) and \(2\pi-\tfrac12 S^{-1/4}\). Thus \(1-\cos(S\sin\theta)\gg S^{-1/2}\). The Bell contribution to the loss is
\[
 e^S\{1-\exp[-S(1-\cos\theta)]\cos(S\sin\theta)\}.
\]
It is \(\gg e^S/\sqrt S\) on this first portion, since the multiplying exponential is \(1+O(1/S)\). On the second portion, the radial part alone provides at least \((2\pi^2-o(1))e^S/S\), by monotonicity of \(1-\cos\theta\) on \([0,\pi]\). The full complement therefore has Bell loss at least \((2\pi^2-o(1))\,S(1+S)e^S/S^3\).

The positive tilt of one \(H\)-factor at \(S\) has probabilities \(p_0=1/H(S)\), \(p_1=\xi_1/H(S)\), with \(\xi_1=S/(j+1)\). Its log-modulus loss is at least \(p_0p_1(1-\cos\theta)\), by expanding the squared modulus and using \(-\log u\ge(1-u^2)/2\). Since \(p_0p_1=(1+o(1))V(S)\), on the entire complement the total \(H\) loss is \(\gg_\varepsilon K V(S)/S^2\), larger than \(2\pi^2 K V(S)/S^3\) for sufficiently large \(S\). Adding the two contributions proves (1). If \(S\) stays bounded, the cutoff on \(|\theta|\) is bounded away from zero. The radial Bell loss is then \(\gg S(1+S)e^S\), including as \(S\downarrow0\), and the same two probabilities give \(H\) loss \(\gg K V(S)\). This proves the stated bounded-radius case.

## Applying the local interpolation with the sharp error

Only the real coefficient integrals at integer offsets require (1). For the analytic interpolation take a disk of radius \(T=300(1+1/d)\) in the coefficient index, and for every complex parameter use the same central angular arc \(|\theta|\le\varepsilon/(1+s)\). The [central-arc construction](logarithmic_outer_circles.md) and its curvature estimates apply on this disk. We detail why their preliminary hypotheses remain valid here. With \(w=1+\log(2+m)\) we have
\[
   w jT/\sigma^2\ll wj/m+w/j=o(1),\qquad jT/m\ll j/m+w/j=o(1).
\]
Indeed \(w/j\le(1+\log(2+n))/j\to0\), and \(w/m\) decreases in \(m\) so the lower bound on \(m\) gives \(wj/m=O((1+\log j)^2/j)\). The complex saddle inverse consequently obeys \(|\log(s(h)/s)|\ll jT/\sigma^2=o(1/w)\) throughout the disk, and \(\sigma^2(h)/\sigma^2=1+o(1)\). In particular (1) applies at all supported integer offsets in this disk with \(s_1=s(h)\), \(K=k+h\), when \(d\to0\) or to a positive finite limit, because \(T=o(k)\) and \(T=o(\lfloor n/j\rfloor-k)\). When \(d\to\infty\), only the supported real offsets \(-1,0,1\) are needed, with no interpolation of their factorials at negative indices.

The central construction permits the wider angular cut used here: throughout \(|\theta|\le\varepsilon/(1+s)\) the third derivative of the log integrand is \(O((1+s)\sigma^2)\), also for the complex saddle perturbations above. For the Bell term this follows by its first three derivatives and \(|\log(s(h)/s)|=o(1/w)\); for \((k+h)\log H\) each of these angular derivatives is \(O((k+|h|)s/j)\). The extra term \(|h|s/j\) is \(o(\sigma^2)\), even if \(k\) stays bounded, by \(T=O(1+\sigma^2/j^2)\). Hence the negative real quadratic controls the cubic remainder on this arc. On the narrower central neighborhood the usual Gaussian evaluation is uniform since \((1+s)^5/\sqrt m=o(1)\), using \(s\le\log(2+m)\) and \(m\to\infty\). The local log-normalization after subtraction of \(-\log(2\pi\sigma^2)/2\) is \(o(1)\) on the complex disk. Cauchy's bound on the disk of half this radius gives second derivative \(o(T^{-2})=o(d)\). The saddle exponent has second derivative \(-(j+\nu(s(h)))^2/\sigma^2(h)=-d(1+o(1))\). For \(d\to0\) or finite positive \(d\), the coefficient factorial contributes \(O(1/k)=o(d)\). This supplies the locally quadratic analytic interpolation of the logarithms of the shifted coefficients, up to the omission of the complementary real angular integral.

Suppose \(d\to0\). If \(s\to\infty\), (1) and \(s(h)\le R\) at every supported integral offset yield
\[
        d\,\inf_{\text{complement}}\mathcal L(\theta)
                   \ \ge\ (2\pi^2-o(1))j^2/R^3
                   \ \ge\ 2\pi^2 b^2-o(1).
\]
For \(j^2/R^3\) unbounded, the first inequality is read relatively, and implies an arbitrarily large constant lower bound. If \(s\) is bounded, the product is instead \(\gg j^2\to\infty\). The Gaussian normalizing factor contributing to the relative error costs \(O(\log(2+\sigma^2))=o(\inf\mathcal L)\). In the unbounded-radius case use \(\sigma^2\ge s(1+s)e^s\), which gives \(\log(2+\sigma^2)=o(\sigma^2/s^3)\) uniformly; in the bounded-radius case \(\sigma^2\gg m\to\infty\). Since \(2\pi^2b^2>\pi^2/2\), the relative discrepancy at each integer offset, including after normalization at the central index, is
\[
                  O\big(\exp[-(\pi^2/2+\gamma_b)/d]\big)           \tag{2}
\]
for a fixed \(\gamma_b>0\), uniformly by passing to subsequences in \(s\).

In the [two-frequency circle argument](discrete_saddle_circles.md), the sum of the absolute central weights on the real tilt \(\beta\) is at most \(O(d^{-1})\exp[(\beta^2/2+o(1))/d]\) by local curvature and completing the square. The modulus of the primary complex exponential in the semicircle has log at least \((\beta^2/2-\pi^2/2+o(1))/d\). Thus (2) suffices even at the negative real endpoint. The true two cutoff ratios preserve the geometric tail bounds of the circle proof, by real log-concavity and (2) at adjacent offsets. This gives the count \(k\).

For \(d\) tending to a positive finite limit or to infinity, (1) and its bounded-radius version still give an \(o(1)\) logarithmic error at the needed real offsets. The former case uses Gaussian Fourier convergence exactly as in the [outer-circle proof](logarithmic_outer_circles.md). In the latter the curvature of \(\log C\) at neighboring integral offsets is \((1+o(1))d\), and the factorial adds nonnegative discrete curvature even if \(k\) is bounded. Domination by the central monomial again gives count \(k\). The three cases exhaust all sequences.
