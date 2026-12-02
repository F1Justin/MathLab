# The accumulated perturbation of the finite reverse Jacobi recurrence

Let \(r=\cos\theta\) be a positive zero of \(A_n\), let \(u=\sin\theta\), and use the monic factors \(V_k=\gamma_kW_{k-1}\) of the [true half-wave recurrence](true-first-half-wave.md). For every \(2\le k<n\),
\[
 |uW_{k-1}-\sin(k\theta)|
 \ \le\ \prod_{\ell=1}^{k-2}(1+\delta_\ell/u)-1
 \ \le\ e^{\sigma_k}-1,\qquad
 \sigma_k={3(k-2)\over u(2n-2k+5)(2n+1)}
 <{3k\over4un(n-k)}.                                    \tag{1}
\]
At \(k=1\) the error is zero as well. When \(\sigma_k<1\), the rational bound \(\sigma_k/(1-\sigma_k)\) also holds.

Indeed the perturbation of the free step \(W_{\ell+1}=2r W_\ell-W_{\ell-1}+\delta_\ell W_{\ell-1}\) has
\[
 \delta_\ell={3\over(2n-2\ell+1)(2n-2\ell+3)}
 =\tfrac32\left((2n-2\ell+1)^{-1}-(2n-2\ell+3)^{-1}\right).
\]
Variation from \(W_0=1,W_1=2r\) gives the perturbation convolution \(\sum_{\ell=1}^{k-2}\delta_\ell U_{k-\ell-2}W_{\ell-1}\) in \(W_{k-1}\). Since \(|uU_m|\le1\), the error at this index is at most \(\sum_{\ell\le k-2}(\delta_\ell/u)(1+|uW_{\ell-1}-\sin(\ell\theta)|)\). Induction and expansion of the product prove the first inequality in (1). The sum of the factors \(\delta_\ell/u\) telescopes to \(\sigma_k\), giving the rest. This estimate applies in every rank and angle without requiring small accumulated perturbation.


The first application [extends the two-half-wave theorem](../verification/true-third-wave-certificate.md) through \(K\theta\le900/128=7.03125\) for all \(1\le H\le K<n\) and every true positive node. Its comparison uses signed degree derivatives up to \(3\pi\); the first unproved cell begins at \(900/128\), so all preceding closed cells, including their final endpoint, pass. The first three true node indices and \(K\le25\) have their independent full-group theorems, and every other index with \(K\theta\le900/128,\ K\ge26\) has \(\theta<3/8\). The double-height induction and diagonal equality are the same as in the [second half-wave proof](true-second-wave.md).


The [integer-row proof for the complete third half-wave](true-third-wave.md) applies (1) together with its two-point difference bound and removes this pilot cutoff. The resulting true spectral window is \(K\theta\le3\pi\).
