# The full negative half-line belongs to the typical zero support at every cutoff

For every integer \(j\ge2\), the limiting typical Gamma zero law \(\nu_j\) has
\[
                    (-\infty,0]\ \subseteq\ \operatorname{supp}\nu_j .
\]
Every negative marking has at least two nonreal, conjugate, minimum-modulus preimages under \(Y_j(w)=1/s\), with \(Y_j(w)=e^w-\sum_{k<j}w^k/k!\). The inclusion uses no finite polynomial or angular-grid certificate. For \(j=2\), the [positive-magnitude limiting law](quadratic-large-shape.md) therefore has support exactly \([0,\infty)\).

For even \(j\), \(Y_j(u)=u^jF_j(u)/j!\ge0\) on the real line by the positive beta remainder \(F_j(u)\). No real preimage of a negative target exists.

For odd \(j\ge3\), at each radius \(r>0\) choose its first negative-direction point \(w_*(r)=r e^{it_*(r)}\) in the upper half-plane. By the [first-strip theorem and its cutoff-three left-half bound](first-angular-strip.md), this point exists, is simple, depends continuously on \(r\), and satisfies \(|F_j(w_*)|>1\). Continuity follows also directly from the implicit theorem since the angular derivative of the argument is strictly positive. Its image modulus tends to zero as \(r\downarrow0\) and to infinity as \(r\to\infty\), the latter since \(|Y_j(w_*)|>r^j/j!\). It is strictly increasing: writing \(L=\log|Y_j|\), \(\gamma=\arg Y_j\), the Cauchy–Riemann equations along \(\gamma=\pi\) give
\[
             \frac{dL}{d\log r}=\gamma_t+\frac{L_t^2}{\gamma_t}>0 .
\]
Thus each negative target occurs on this arc. For every real \(u\in[-r,0]\), \(|Y_j(u)|\le r^j/j!\) since \(F_j(u)\le1\); positive \(u\) have positive image. Hence no real preimage has modulus at most \(|w_*|\); in particular every minimizer is nonreal. Real Taylor coefficients give its distinct conjugate minimizer.

Fix any negative mark \(s_0\) for which the target \(1/s_0\) is not a critical value of \(Y_j\). Near \(s_0\) each chosen smallest preimage and its conjugate continue to simple holomorphic branches \(w_1,w_2\). The [typical potential](typical-large-shape-law.md) is \(U(s)=-j\log h_j(s)\), with \(h_j=\min\{|w|:Y_j(w)=1/s\}\). If \(s_0\) were outside its Riesz support, \(U\) would be harmonic on a neighborhood. Each \(U+j\log|w_i|\) would then be nonnegative harmonic, vanishing at \(s_0\), hence identically zero locally. Consequently the holomorphic ratio \(w_1/w_2\) has constant modulus one and is a constant \(c\). Both branches have open image, so \(Y_j(cw)=Y_j(w)\) identically by analytic continuation. Its two consecutive Taylor coefficients of degree \(j,j+1\) imply \(c^j=c^{j+1}=1\), hence \(c=1\), contradicting their distinct values. Thus \(s_0\) belongs to the support. The critical values are countable, being images of the discrete zeros of \(Y_j'\). The ordinary negative marks are dense throughout the ray, and the support is closed, including at zero.
