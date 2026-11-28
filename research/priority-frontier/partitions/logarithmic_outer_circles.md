# Outer rank counts when the block threshold exceeds a power of the logarithm

For the unrestricted large-block partition polynomials, let \(N\to\infty\), \(j/(\log N)^{3/2}\to\infty\), \(D=\lfloor N/j\rfloor\), and \(1\le k<D\). If
\[
                       k j^2/(N\log N)\longrightarrow\infty ,
\]
there is a zero-free circle in the shifted variable \(x=t-1\) containing exactly \(k\) roots of \(P_{N,j}(1+x)\). In particular, for any family of indices above a cutoff \(K=K(N)\) with \(Kj^2/(N\log N)\to\infty\), all consecutive counts from \(K\) to \(D-1\) are available uniformly. They isolate \(D-K\) simple negative roots of the original polynomial. The [fixed-positive-power theorem](all_power_thresholds.md) covers every rank in its own range.

The large-threshold and high-curvature theorems already give the circles when \(j>2\sqrt{N\log N}\) or \(m=N-jk\le j^2/(20\log j)\), respectively. Otherwise put \(w=1+\log(2+m)\) and retain \(r_0,\sigma_0^2,\nu\) from the [full-saddle interpolation](fifth_power_threshold.md). Uniformly, \(r_0\le w\), \(cm\le\sigma_0^2\le Cmw\) and \(d=(j+\nu(r_0))^2/\sigma_0^2\asymp j^2/\sigma_0^2\). The rank assumption gives \(kd\to\infty\); also \((D-k)d\gg j/w\to\infty\).

Only a disk of radius \(T=300(1+1/d)\) in the coefficient index is needed. On this disk,
\[
        w j T/\sigma_0^2\longrightarrow0,\qquad jT/m=o(1).
\]
Indeed \(jT/\sigma_0^2\ll j/m+1/j\) and \(jT/m\ll j/m+w/j\); the logarithmic factors times \(j/m\) tend uniformly to zero since \(m>j^2/(20\log j)\). For the complex shift the inverse contraction can use its natural disk \(|\log(r/r_0)|<c/w\): the value at zero is \(O(jT/\sigma_0^2)=o(1/w)\) and its Lipschitz constant is \(O(c+T r_0/(j\sigma_0^2))<1/2\). This yields \(|\log(r(s)/r_0)|\ll jT/\sigma_0^2\) and \(\sigma^2(s)/\sigma_0^2=1+o(1)\).

Use only the **central angular arc** \(|\theta|\le c_1/w\) of the coefficient interpolation at the complex saddle \(r(s)\), with a fixed small \(c_1>0\). Denote the result by \(C_{\mathrm{loc}}(s)\). Its Gaussian integral applies with the local \(w\) throughout: on \(|\theta|\le w/\sqrt m\) the cubic remainder is \(O(w^5/\sqrt m)=o(1)\), and up to \(c_1/w\) the negative real quadratic part dominates the complex cubic remainder. The bound on the third angular derivative is \(O(w\sigma_0^2)\) as in the full-saddle proof, also when \(r_0\to0\). Hence the holomorphic central interpolation has
\[
 U_0(s):=\log C_{\mathrm{loc}}(s)-\Lambda(s)
          =-\tfrac12\log(2\pi\sigma_0^2)+o(1)
\]
on that disk. Subtracting this constant before Cauchy's inequality gives \(\sup_{|s|\le T/2}|U_0''(s)|=o(T^{-2})=o(d)\).

For every supported integer offset \(|h|\le T\), the saddle \(r(h)\) is positive. The omitted angular arc of the *real* coefficient integral is exponentially small. Explicitly the loss is at least \(c m\theta^2/(1+r(h)\theta^2)\) up to absolute constants, by the Bell modulus and the first two masses of the \(H\) tilt in the [outer-curvature proof](uniform_outer_curvature.md). Since \(m-jh\sim m\) and \(r(h)\le 2w\), throughout \(|\theta|\ge c_1/w\) this is at least \(c' m/w^2\). Relative to the Gaussian central integral the discarded term is \(O(\sqrt{mw}\exp(-c'm/w^2))\), which is bounded by \(\exp(-c''m/w^2)\). No complex-parameter estimate on the discarded arc is required.

The exact identity \(\Lambda''=-(j+\nu)^2/\sigma^2\) now yields \(\Lambda''=-d(1+o(1))\) on the smaller disk. The coefficient factorial contributes \(O(1/k)=o(d)\) there because \(T/k\to0\) (if \(d\to\infty\) and \(k\) stays bounded, see below). The [two-frequency lemma](discrete_saddle_circles.md) applies when \(d\to0\); for \(d\to d_*\in(0,\infty)\) the centred Gaussian Fourier series gives the count as in the all-power theorem. If \(d\to\infty\), only the two real adjacent offsets are needed. The \(\log\Gamma\) term contributes **nonnegative** discrete curvature to \(\log(a_k^2/(a_{k-1}a_{k+1}))\), including \(k=1\). The full-saddle estimate supplies curvature \((1+o(1))d\) from \(C\), so the single-centre-term bound gives the circle even if \(k\) stays bounded. This proves the assertion by subsequences.

Here is why the approximate interpolation suffices in those three applications. For \(d\to0\), \(d m/w^2\gg j^2/w^3\to\infty\). On every required central integer the logarithmic error is consequently \(O(e^{-B/d})\) for every fixed \(B\), including after normalization at the centre. For the cut \(|h|\le30/d+1\) used in the two-frequency proof and \(|b|\le1/4\), the sum of the positive central weights is \(O(d^{-1}\exp[(b^2/2+o(1))/d])\) by completing the square with the relative curvature bound. Replacing the exact coefficients there therefore costs \(o(e^{\Re E_\theta})\) uniformly on the circle. At the two cutoffs the outward ratios of the true coefficients retain the geometric bound with any fixed factor of slack, and their log-concavity bounds the true tails. For \(d\to d_*>0\) or \(d\to\infty\), the real coefficient logarithm errors at fixed offsets are \(o(1)\), sufficient for the Gaussian limit or the adjacent curvature inequality, respectively.

For the last conclusion, count successive annuli from \(K\) and include the degree at infinity. Each contains one simple root by conjugation and the positive coefficients of the original polynomial place it on the negative real axis. This statement counts the exhibited negative roots without imposing an order in the original coordinate on any remaining complex roots.
