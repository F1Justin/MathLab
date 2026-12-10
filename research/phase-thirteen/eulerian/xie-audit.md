# Audit of the all-orders Eulerian square claim in Zenodo 24630779

Qihang Xie's *Real-Rootedness of Squares and Powers of the Delannoy and Eulerian Triangles*, v1, claims real-rootedness of the Eulerian matrix square in Theorem 1.6. The argument in §§6–8 does not establish every order. This audit gives a false seam estimate in Lemma 6.2 and a divergent majorant in the proof of Lemma 6.3. [Pinned preprint](https://doi.org/10.5281/zenodo.24630779)

The examined PDF has SHA-256 \(\texttt{3d6aa1033a70985300a763729a8aca31182ca6dbe5147da9d0375f7971da7cb4}\). The finite checks use the convention \(A(n,j)=\#\{\pi\in S_n:\operatorname{des}(\pi)+1=j\}\) and \(c_{n,j}=\sum_k A(n,k)A(k,j)\), as in the source.

## The lower seam eventually exits the claimed overlap

Write \(j=\lfloor .55\sqrt n\rfloor\) and \(\tau_j=\sqrt{c_{n,j-1}/c_{n,j+1}}\) as in Lemma 6.2, pages 10–11. The lemma puts \(-\log\tau_j\) between \(\sqrt n\) and \(1.35\sqrt n\). The actual limit is
\[
                       \lim_{n\to\infty}\frac{-\log\tau_j}{\sqrt n}
                              =\frac{20}{11}.                       \tag{1}
\]
Here is an independent calculation using two identities in the preprint. For an integer \(i=j+O(1)\), the Eulerian pole formula (21), with \(\phi(x)=\log((x-1)/\log x)\), gives
\[
 A_n(i)=n!\exp((n+1)\phi(i))(1+o(1)).
\]
The relative tail is at most \(2\sum_{k\ge1}(1+4\pi^2 k^2/\log^2 i)^{-(n+1)/2}=o(1)\). To justify the bound on the entire sum, retain the first-pole attenuation with exponent \((n-3)/2\) and bound the residual sum with exponent two by \(O(1+\log i)\). The attenuation is \(\exp(-\Omega(n/\log^2 n))\). The alternating Eulerian inclusion–exclusion bound then gives
\[
 A_n(i)-(n+1)A_n(i-1)\le c_{n,i}\le A_n(i).
\]
The termwise bound \(i^k-(k+1)(i-1)^k\le A(k,i)\le i^k\) also follows geometrically. The Eulerian volume is the simplex \(\{x\ge0:\sum x_\ell\le i\}\) with the \(k\) coordinate regions \(x_\ell>1\) and the region \(\sum x_\ell<i-1\) removed, scaled by \(k!\). Each removed region has scaled volume \((i-1)^k\). Since \(i\phi'(i)\to1\), the relative loss \((n+1)A_n(i-1)/A_n(i)\) tends to zero for \(i=j\pm1\). Consequently
\[
 -\log \tau_j=\frac{n+1}{2}\bigl(\phi(j+1)-\phi(j-1)\bigr)+o(1)
                    \sim n/j ,
\]
which proves (1). In particular the endpoint in Lemma 6.2 eventually lies strictly to the left of the interval on which Lemma 6.3 asserts dominance.

At \(n=2500,\ j=27\) an integer replay gives \(25^{135}c_{2500,28}>68^{135}c_{2500,26}\). Since \(e<68/25\), this proves \(-\log\tau_{27}>67.5=1.35\sqrt{2500}\) with no numerical logarithm comparisons. The bound \(e<68/25\) follows from the exponential series, taking terms through \(1/6!\) and bounding subsequent terms by a geometric tail. [Replay](check_xie.py) · [Run receipt](../verification/audit-xie.log)

## The displayed upper bound for the interior tail is infinite

In Case 3 of the proof of Lemma 6.3, page 12, the summand used to majorize \(S_n(u)\) contains the prefactor \((2m+1)(u^2+\pi^2)/(u^2+(2m+1)^2\pi^2)\). At any fixed \(n\ge100\) and \(u\in[5,2\sqrt n]\), formula (25) gives
\[
 \lim_{m\to\infty} g_m(1/(4u);u)=\frac{u^2+\pi^2}{9u^2+\pi^2}>0.
\]
The exponential correction in the displayed summand tends to \(\exp(2\sqrt n)\). The prefactor is asymptotic to \((u^2+\pi^2)/(2m\pi^2)\), so the series in that display diverges by comparison with the harmonic series. In particular its claimed value below \(0.20\) cannot hold. The exact pole series (24) itself still converges: for fixed \(u\), each actual evaluation is \(O(m^{-2})\). A repair would have to retain an \(m\)-uniform estimate on the resonant factor in the tail, in addition to replacing the lower seam estimate.

The Arb probes of the first eight terms of the actual absolute tail at ranks 100, 200 and 400 produce no violation of Lemma 6.3. They cover selected points only, and a small partial sum supplies no upper bound on the full tail. Likewise, selected exact checks of Lemma 7.1 for ranks below 10,000 produce no violation in their searched ranges.

## The row log-concavity step needs a separate argument

The proof of Lemma 6.2 invokes total positivity of the Eulerian matrix as a proved fact. The [order-three theorem](https://arxiv.org/abs/2608.29224) treats unrestricted total positivity as Brenti's conjecture. Even under that conjecture, taking a matrix square by Cauchy–Binet only controls minors of the product. The lower triangular totally nonnegative matrix with rows \((1,0,0),(1,1,0),(1,1,2)\) has square with last row \((4,3,4)\). Thus row log-concavity does not follow from that general matrix argument. The actual Eulerian square would need its own extra information to justify the decreasing tail used there.

## Independently reproducible obstruction

The same replay confirms that the homogeneous lift in the preprint's Proposition 9.1(1) has a conjugate nonreal pair at \(H_{13}(50,1,q)\). Complex root isolations of the exact degree-twelve integer polynomial give two roots with imaginary intervals separated from zero. This obstruction concerns the three-variable lift. The row specialization \(H_n(x,1,1)\) is a different claim.

The [finite certificate through row 1200](../../phase-eleven/eulerian/finite-extension.md) and the [effective large-rank theorem](../../harvest/2026-12-09/eulerian/eulerian-audit.md) still apply on their own domains. The intervening ranks of [Mao and Wang's conjecture](https://arxiv.org/html/2607.01572v1#S4) remain open in this review.
