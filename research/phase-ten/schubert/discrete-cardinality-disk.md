# The exact Jacobi disk for a finite terminal interval

Let \(d>k\ge0\), \(0\le\theta\le\pi/2\), \(u=\sin\theta\), \(r=\cos\theta\), \(a=e^{i\theta}\), \(z_0=a^2\), and \(b=1-z_0\). The finite angular correction \(W_{d,k}\) for the terminal rule \(|D|\le k\) has the exact disk representation
\[
 \frac{\binom{d-1}{k}W_{d,k}+\binom dk}{(d+1)\binom{d+1}{k}}
 =\frac1\pi\iint_{|z-1|<1}
 \left(1-b\frac{\Re z}{2}\right)^d
 \frac{P_k^{(d+1-k,0)}(2|z-1|^2-1)}{P_k^{(d+1-k,0)}(1)}
                  \frac{1-|z-1|^2}{|z|^2}\,dA(z).                    \tag{1}
\]
In particular the continuum radial power \(|z-1|^{2k}\) has an explicit Jacobi replacement at finite \(d\). For odd \(k\) this radial factor is negative at \(z=1\), where it equals \(-1/\binom{d+1}{k}\). Positivity of the continuum area measure thus requires an additional argument before passing directly to all finite deficits.

## Finite Bernstein sampling

Put \(P(y)=\sum_{\ell\ge0}p_\ell y^\ell\), where \(p_\ell=a^\ell A_\ell(r)\). Expand the [cardinality transfer](terminal-cardinality-transfer.md) in full powers \(P^j\). The coefficient of \(P^j\), for \(1\le j\le k+1\), multiplied by \(\binom{d-1}{k}\), is
\[
  (-1)^{j-1}\sum_{m=0}^k\binom{m+1}{j}\binom{d-1-m}{d-1-k}
                 =(-1)^{j-1}\binom{d+1}{k+1-j}.
\]
This is the subset convolution with separator \(m+1\). At \(j=0\) its contribution is \(-\binom dk\) because the separator zero is excluded. Sum the resulting coefficient identity over degrees \(0\le\ell\le d\).

For \(j\ge1\), let \(x\) have the \({\rm Beta}(j+1/2,j+1/2)\) law. The finite Jacobi power identity in the same transfer gives
\[
 \sum_{\ell=0}^d[y^\ell]P^j
 =\binom{d+j}{j}j\int_0^1 v^{j-1}\mathbb E(1-bvx)^d\,dv.
\]
In fact the coefficient of \((-bx)^h\) on both sides after binomial expansion is \(\binom{d+j}{j}\binom dh j/(h+j)\). With \(m=j-1\), divide the whole expression by \((d+1)\binom{d+1}k\). The coefficient of the integral of \(v^m\mathbb E(1-bvx)^d\) becomes
\[
         (-1)^m\binom km\frac{(d+2)_m}{(d+2-k)_m}.
\]
The beta changes of variables in the [continuum disk integral](all-cardinality-disk.md) apply to any integrable test function of \(vx\). They send the integral at index \(m\) to the same disk measure weighted by \((1-|z-1|^2)^m\), with \(vx=\Re z/2\). The radial sum is thus \({}_2F_1(-k,d+2;d+2-k;1-|z-1|^2)\), the normalized Jacobi polynomial in (1).

## One missing terminal rank, at every deficit

For every \(d\ge1\), the selected law \(|D|\le d-1\) has all four strict actual-node signs at every sufficiently large rank, for every selected density and every present group of a nonempty feasible long-column selection. Its limiting correction satisfies
\[
      \Re W_{d,d-1}\ge0,\qquad
             0\le\frac{\Im W_{d,d-1}}{ru}\le 1                         \tag{2}
\]
including the removable endpoint values. In particular the limiting relative group margin is at least \(1/2\).

Every internal return is forbidden at a pivotal position for this ceiling. Hence \(W_{d,d-1}\) sums the first-return series through degree \(d\). This series has first coefficient \(1-b/2\), and subsequent coefficients \(b^2p_{\ell-2}/16\), by the excursion decomposition or \((P-1)/P\). Write \(T\sim{\rm Beta}(3/2,3/2)\); then \(p_\ell=\mathbb E(1-bT)^\ell\) and \(\mathbb E(1/T)=4\). Summing the geometric progression (empty when \(d=1\)) gives
\[
        W_{d,d-1}=1-\frac b4-\frac b4G(z_0),\qquad
 G(z_0)=\mathbb E(1-V+Vz_0)^{d-1},\quad V\sim{\rm Beta}(1/2,3/2).
                                                                         \tag{3}
\]
Thus \(\Re W\ge(3+\cos(2\theta))/4-u/2=1-(u^2+u)/2\ge0\). Write \(G(z)=\sum_{m=0}^{d-1}g_m z^m\). These are probabilities and are decreasing, since the ratio of consecutive beta-binomial coefficients is
\[
       g_m/g_{m-1}=\frac{m-1/2}{m}\frac{d-m}{d-m+1/2}\qquad(1\le m<d).
\]
For every \(M\ge0\) the absolute value of \(\sum_{m=0}^M\cos((2m+1)\theta)\) equals \(|\sin(2(M+1)\theta)|/(2u)\le(M+1)r\). Decomposing \((g_m)\) as a probability mixture of uniforms on initial integer intervals proves \(|\Re(aG(a^2))|\le r\). Since \(b=-2iua\), (3) gives \(\Im W/(ru)=(1+\Re(aG)/r)/2\), proving (2).

For the [full-group inequality](one-exceptional-full-height.md), the multiplier is \(1+\gamma W\) with \(0\le\gamma\le\tau\). Thus its relative signed value is at least \(1-(1+\tau)u^2/4\ge1/2\). For fixed \(d\), the usual positive-density transfer and the [dilute result](dilute-mixed-terminal-heights.md) give the assertion at true nodes.
