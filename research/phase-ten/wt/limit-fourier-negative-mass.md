# The exact limiting value of the Fourier negative-mass tests

Let \(W\) be the mass-one even canonical ramp root, with \(g=\widehat W=\sqrt{\widehat A}>0\) on the real axis. Its negative mass is \(N=\int W_-=(\|W\|_1-1)/2\). For every real even integrable mass-one \(V\) with \(\epsilon=\|V*V-A\|_1\) small,
\[
               \int V_-\ge N-C\epsilon^{1/4}\sqrt{\log(1/\epsilon)}.   \tag{1}
\]
This requires neither a support bound nor a sign condition on \(V*V\). The infimum of limiting negative mass along complete normalized WT windows with \(\Delta\to0\) equals **exactly \(N\)**. Their admissible tables have no effect on this constant once the limiting cost is zero. The earlier [joint rational certificate](reflected-fourier.md) gives \(N\ge453754299/40000000000\), by putting \(V=W\), \(E=0\) into its chord and tangent inequality.

## Optimal tests on a Fourier grid

For period \(P\ge1\) and positive integer \(d\) let \(N_{P,d}\) be the supremum of \(-\int\phi W\) over all real even trigonometric polynomials of degree at most \(d\) on the grid \(2\pi\mathbb Z/P\) with \(0\le\phi\le1\). With \(W_P(t)=\sum_{l\in\mathbb Z}W(t+lP)\) on \([-P/2,P/2]\) and \(d\ge P\),
\[
  \lim_{d\to\infty} N_{P,d}=\int_{-P/2}^{P/2}(W_P)_-,\qquad
  0\le N-N_{P,d}\le C\big(P^{-3/2}e^{-\rho P/2}+P/\sqrt d\big).       \tag{2}
\]
The periodic sum exists in \(L^1\) and \(L^2\) on this interval by the ramp tail and the local square integrability of \(W\). Pairing a periodic test with \(W\) pairs it with this sum. The optimal value for unrestricted measurable tests in \([0,1]\) is attained by \(h=\mathbf1_{W_P<0}\). Convolve \(h\) on the period with the normalized Fejér kernel of degree \(d\). The resulting test \(\phi\) is even, of finite degree, with the same pointwise bounds. Its deficit from the measurable optimum is at most \(\|W_P-F_d*W_P\|_{L^1[-P/2,P/2]}\).

By Parseval and Cauchy–Schwarz that deficit is at most
\[
  \left(\sum_{k\in\mathbb Z}
       \min(1,|k|/(d+1))^2 |g(2\pi k/P)|^2\right)^{1/2}.
\]
Here the Fourier coefficient on the period is \(g(2\pi k/P)/P\), so the factors of \(P\) cancel. Since \(g(x)\le C/(1+|x|)\), the sums over \(|k|\le P\), \(P<|k|\le d\), and \(|k|>d\) are \(O(P^3/d^2)\), \(O(P^2/d)\), and \(O(P^2/d)\). Finally periodization can reduce the negative mass by at most \(\int_{|t|>P/2}|W(t)|dt=O(P^{-3/2}e^{-\rho P/2})\), by the triangle inequality and equality of masses. This proves (2). For each fixed \(P,d\), arbitrary real coefficient tests may be approximated by rational ones while retaining the two inequalities: mix with the constant \(1/2\) by an arbitrarily small positive weight and approximate the resulting finite coefficients inside its uniform margin. Thus permitting rational coefficients gives the same supremum.

## Stability under autocorrelation error

On the real axis \(|\widehat V^2-g^2|\le\epsilon\), and \(g(x)\ge c/(1+|x|)\) by the explicit ramp transform. Therefore on \(|x|\le c_0\epsilon^{-1/2}\), with fixed sufficiently small \(c_0\), continuity from \(\widehat V(0)=1\) selects the positive sign. Throughout this band \(|\widehat V-g|\le C\epsilon(1+|x|)\). A trigonometric polynomial of degree \(d\) and sup norm at most one has complex Fourier coefficient sum in absolute value at most \(\sqrt{2d+1}\), by Parseval on the normalized period. Applying any admissible test from (2) therefore gives
\[
 \int V_-\ge N_{P,d}-C\epsilon(1+2\pi d/P)\sqrt{2d+1},
                      \qquad 2\pi d/P\le c_0\epsilon^{-1/2}.           \tag{3}
\]
Take \(P=\log(1/\epsilon)/(2\rho)\) and \(d=\lfloor c_0 P\epsilon^{-1/2}/(2\pi)\rfloor\). For small \(\epsilon\), (2) and (3) give (1). The complete-cost stability estimate forces \(\epsilon\to0\) as \(\Delta\to0\). Conversely the [complete sharp repair](green-radius-1966.md) converges to \(W\) in \(L^1\), hence its negative mass tends to \(N\) while its admissible costs tend to zero. This proves the precise limiting floor. The optimal error modulus in (1), and the optimal test at a specified positive cost, are separate open problems.
