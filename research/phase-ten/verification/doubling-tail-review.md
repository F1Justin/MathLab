# Independent proof of the weighted doubling obstruction and a polynomial lower bound

Fix \(1<B<2\). Suppose the real even repairs \(V_a\) have support radius at most \(Ba\), nonnegative square, and \(\|V_a-b_a\|_2\le K a^{-3/2}e^{-\rho a}\). Put
\[
 M_a=\sqrt a\int_a^{Ba}e^{\rho t}|V_a(t)|\,dt .
\]
The conclusion \(M_a\to\infty\) and the matching radius factor two in the [doubling theorem](../wt/doubling-tail-rigidity.md) hold. In fact there are \(\sigma_B>0\) and \(c>0\) with
\[
                  M_a\ \ge\ c\,a^{\sigma_B}/\sqrt{\log a}              \tag{1}
\]
for all sufficiently large \(a\) along such a family. The exponent can be chosen depending only on \(B\). Constants in the bound can also depend on the fixed root and \(K\).

## Macro-scale oscillation and the limiting support

Choose a compact nondegenerate interval \(I_\xi\subset(B,2)\), and let \(x=\xi a+h\), \(0\le h\le 2\pi/y\), where \(y\) is the frequency of the first tail pair. For both hard factors to be present their arguments must lie in \([x-a,a]\), bounded below by a positive multiple of \(a\). Write the leading tail as \(t^{-3/2}e^{-\rho t}(ce^{iyt}+\bar c e^{-iyt})\). The terms with equal frequencies yield
\[
 a^2 e^{\rho x}(b_a*b_a)(x)
      =2\Re\{c^2 e^{iyx}I(\xi)\}+O(1/a),\qquad
 I(\xi)=\frac{4(2-\xi)}{\xi^2\sqrt{\xi-1}} .
\]
The error is uniform in both parameters. The opposite frequencies give oscillatory integrals with phase derivative \(2ya\) after rescaling by \(a\). Their amplitudes and first derivatives are bounded on the full overlap, so integration by parts gives \(O(1/a)\). The next pointwise tail term and the perturbation \(\xi\mapsto\xi+h/a\) cost the same. The normalization of the hard cutoff is \(1+O(a^{-3/2}e^{-\rho a})\) by the absolute tail bound. The primitive of \([u(\xi-u)]^{-3/2}\) is \(2(2u-\xi)/(\xi^2\sqrt{u(\xi-u)})\), giving the displayed sign.

Let \(E=V_a-b_a\). In \(b_a*E\) with \(|t|\le a\) on the \(E\)-factor, the other factor has \(L^2\)-norm \(O(a^{-3/2}e^{-\rho(x-a)})\) over its possible range. With \(\|E\|_2\le K a^{-3/2}e^{-\rho a}\) this costs \(O(1/a)\) in the same normalization. The whole \(E*E\) costs \(O(a^{-1}e^{-\rho(2-\xi)a})\). The negative exterior gives zero since \(x-t>a\). On the positive exterior only the hard factor is expanded: \(x-t\) stays a positive proportion away from both zero and \(a\). Define \(d\mu_a\) by pushing \(\sqrt a\,e^{(\rho-iy)t}V_a(t)\,dt\), \(a\le t\le Ba\), to \(u=t/a\). Its variation is \(M_a\). The mixed term is
\[
 a^2e^{\rho x}(b_a*E)(x)
     =2\Re\!\left\{c e^{iyx}\int_1^B(\xi-u)^{-3/2}d\mu_a(u)\right\}
          +O((1+M_a)/a).
\]
Both the tail remainder and changing the denominator by \(h/a\) satisfy the displayed bound. There are two mixed terms in the full square. Select \(h\) in the indicated period to make the real part of the combined amplitude as negative as possible. Nonnegativity gives, uniformly for \(\xi\in I_\xi\),
\[
 \left|\int_1^B(\xi-u)^{-3/2}d\mu_a(u)
          -2c\,\frac{\xi-2}{\xi^2\sqrt{\xi-1}}\right|
               \le C(1+M_a)/a .                                       \tag{2}
\]
If \(M_a\) stays bounded on a subsequence, compactness of complex measures gives a weak limit on \([1,B]\). Both sides of the limiting equality are real analytic for \(\xi>B\); equality extends to infinity. With \(b_k=\binom{2k}{k}4^{-k}\), the coefficient of \(z^k\) in the normalized left transform, \(z=1/\xi\), is \((2k+1)b_k\int u^k d\mu\). For \(k\ge1\) the target coefficient is \(2c(b_k-2b_{k-1})=-2c(2k+1)b_k/(2k-1)\). Thus \(u\,d\mu\) and \(-c\,u^{-1/2}du\) on \((0,1)\) have the same polynomial moments on the common compact interval \([0,B]\). Polynomial density contradicts the disjoint interiors of their supports since \(c\ne0\). This independently recovers the claimed divergence.

## Quantitative separation by compactly supported moments

To obtain (1) use the prelimit analytic function
\[
 G_a(z)=\int_1^B(1-zu)^{-3/2}d\mu_a(u)
                   -2c(1-2z)(1-z)^{-1/2}.
\]
Fix \(1/2<d_0<d_1<d_2<1/B\); in (2) choose \(I_\xi=[1/d_1,1/d_0]\). The normalized \(G_a\) is bounded on \(|z|\le d_2\) by \(C(1+M_a)\) and on \([d_0,d_1]\) by \(C(1+M_a)/a\). In the disk \(|z|<d_2\) slit along \([d_0,d_1]\), the harmonic measure of the slit has a positive lower bound \(\theta_B\) on \(|z|\le d_0/2\), by the maximum principle and compactness. Applying the subharmonic maximum principle to \(\log|G_a|\) with these two boundary bounds gives
\[
        \sup_{|z|\le d_0/2}|G_a(z)|\le C(1+M_a)a^{-\theta_B}.
\]
Write \(d=d_0/2\), \(m_k=\int u^k d\mu_a\). Cauchy's estimate and the above coefficient identities give
\[
     |m_{k+1}+2c/(2k+1)|\le C(1+M_a)a^{-\theta_B}d^{-k-1}
             \qquad(k\ge0).
\]
Indeed \((2k+3)b_{k+1}\ge1\), by the Taylor coefficients of \((1-z)^{-3/2}\).

Test these moment bounds on \(p_k(u)=(1-u/B)^k\). On \([1,B]\) its absolute value is at most \((1-1/B)^k\). On \([0,1]\), \(\int_0^1p_k(u)u^{-1/2}du\ge c_B/\sqrt k\): integrate only up to \(B/(2k)\le1\), where \(p_k\ge1/2\) by Bernoulli's inequality. Summing the coefficient errors gives
\[
  \frac{c'}{\sqrt k}
      \le B M_a(1-1/B)^k
           +C(1+M_a)a^{-\theta_B}(1+1/(Bd))^k .
\]
Set \(k=\lfloor\theta_B\log a/(2\log(1+1/(Bd)))\rfloor\). Both weights on the right are \(O(a^{-\sigma_B})\) for some \(\sigma_B>0\) independent of \(a\). This proves (1).

## Sharpness at radius two

The double-radius repair has \(p=K a^{-3/2}e^{-\rho a}\) multiplying the two peaks. On \(a\le t\le2a\) their weighted envelope is bounded by \(Ca^{-3/2}(1+t-a)^{-1/2}\): the taper \((D+2a-t)/a\) is bounded and the peak at \(-a\) has an additional exponential loss. Its integral is \(O(a^{-1})\). The nonnegative smoothing kernel has support radius at most \(p\), so its weighted positive exterior mass is bounded by \(e^{\rho p}\) times the absolute weighted integral starting at \(a-p\) before smoothing. The additional core strip contributes \(O(pa^{-3/2})\). The final dilation differs from one by \(O(p)\). Its exponential weight changes by \(e^{O(ap)}=O(1)\) throughout the support; shifting the lower endpoint of integration by \(O(ap)\) adds \(O(ap\,a^{-3/2})\). Both changes preserve \(O(a^{-1})\). The final support has radius \(2a+O(1)\), the \(L^2\) repair size is \(O(a^{-3/2}e^{-\rho a})\), and the full WT constraints were checked in the original construction. Together with the obstruction this gives the exact least asymptotic ratio two in the weighted class. [Construction](../wt/optimal-cutoff-repair.md) · [Independent full-constraint review](tapered-peaks-review.md)
