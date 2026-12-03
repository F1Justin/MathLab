# All sufficiently large terminal cardinality ceilings

There is an integer \(k_*\) such that **every** \(k\ge k_*\) satisfies
\[
         \Re L_k(X)>0,\qquad 0<\Im L_k(X)<4\qquad(X>0),               \tag{1}
\]
for the [single-ceiling Bessel function](fixed-cardinality-bessel.md). Consequently, for every such fixed \(k\) and all sufficiently large fixed deficits \(d\), all sufficiently large ranks have the four strict actual-node signs for a selected terminal rule \(|D|\le k\) on the last \(d\) rows, at every selection density. Combined with the explicit ceilings \(0,\ldots,8\), only finitely many ceilings remain to establish the full family criterion. The proof here gives an existential \(k_*\). To infer a board statement for *at most* a prescribed number of full columns requires every selection ceiling up to that number.

The different large-frequency limits are
\[
 \begin{aligned}
 L_k(X)&=\frac{2i}{1+2i\,k/X}+o(1)
      &&\bigl(k\to\infty,\ k/X\text{ in a compact subset of }(0,\infty)\bigr),\\
 L_k(X)&=\frac{X}{k+1}
     +\frac{X^2}{(k+1)(k+2)}\left(i-\frac{Z(X)}4\right)
     +O((X/k)^3)+O(X\sqrt k\,e^{-c k})
      &&\bigl(k/X\to\infty,\ X\ge1\bigr).
 \end{aligned}                                                        \tag{2}
\]
Here \(Z(X)=\int_0^X e^{it}g(t)\,dt\) is the unrestricted semicircle primitive. The second estimate retains the smaller imaginary scale.

## Exact Poisson transform and its complex arcs

Let \(V\) denote multiplication by the coordinate on \(L^2\) of the centered radius-one semicircle probability measure. Write \(\mathbf1\) for its unit constant and \(P\) for orthogonal projection onto that vector. Set \(A=i(I+V)\) and \(z_0(t)=\langle e^{tA}\mathbf1,\mathbf1\rangle=e^{it}g(t)\), taking the inner product linear in the first argument. For complex \(\lambda\) put
\[
 z_\lambda(t)=\langle e^{(A-\lambda P)t}\mathbf1,\mathbf1\rangle,\qquad
 Z_\lambda(X)=\int_0^X z_\lambda(t)\,dt .
\]
Duhamel's identity gives \(z_\lambda=z_0-\lambda z_0*z_\lambda\). Iterating on \([0,X]\) gives \(Z_\lambda(X)=\sum_{m\ge0}(-\lambda)^m H_{m+1}(X)\), absolutely and locally uniformly since \(|H_{m+1}(X)|\le X^{m+1}/(m+1)!\). The factorial weights in \(L_k\) yield the exact entire identity
\[
             e^{z} Z_{z/X}(X)=\sum_{k\ge0} L_k(X)\frac{z^k}{k!}.
 \tag{3}
\]
Because \(A\) is skew-adjoint and \(P\) is an orthogonal projection, differentiating the squared norm of any solution bounds \(\|e^{(A-\lambda P)t}\|\le\exp(t\max(0,-\Re\lambda))\). Thus on \(|z|=k\),
\[
          |e^z Z_{z/X}(X)|\le X\exp(\max(0,\Re z)).
 \tag{4}
\]
Coefficient extraction at radius \(k\) costs \(k!k^{-k}=O(\sqrt k e^{-k})\). On any fixed complementary arc \(|\arg z|\ge\theta_0>0\), (4) gives \(O(X\sqrt k e^{-c_{\theta_0}k})\). On \(|\theta|\le\pi/2\), the integral of the normalized absolute scalar weight is \(O(1)\), since \(1-\cos\theta\gg\theta^2\). These estimates also control the portions \(|\theta|>k^{-2/5}\) by \(O(X\sqrt k e^{-c k^{1/5}})\) when \(X=O(k)\).

## Uniform relaxation at fixed positive damping

For \(\Re s>0\) let \(G(s)=\int_0^\infty e^{-st}g(t)\,dt=2(\sqrt{1+s^2}-s)\), with the square root selected from the positive real axis. For example the semicircle Stieltjes integral gives \(1/G(s)=s+G(s)/4\), and \(sG(s)\to1\) determines the displayed solution. It follows that
\[
 R_\lambda(s)=\int_0^\infty e^{-st}z_\lambda(t)\,dt
      =\frac{1}{s-i+\lambda+G(s-i)/4},\qquad
 R_\lambda(0)=\frac{2i}{1+2i\lambda}.
 \tag{5}
\]
For \(\lambda\) in any compact subset of \(\Re\lambda>0\), \(Z_\lambda(X)-R_\lambda(0)\to0\) uniformly as \(X\to\infty\). Here is a direct Fourier justification at the spectral endpoint \(s=0\). The real part of \(G(s-i)\) is nonnegative on the closed right half-plane by its Stieltjes representation and continuous boundary values. Hence the denominator in (5) has real part at least \(\Re\lambda>0\). The boundary value \(G(s-i)\) is locally \(1/2\)-Hölder at zero by the explicit square root. Uniformly over this compact set, \(|R_\lambda(s)-R_\lambda(0)|=O(|s|^{1/2})\) near zero. Also \(R_\lambda(s)=O(1/|s|)\) high on the vertical lines \(0\le\Re s\le1\). Consequently
\[
   D_\lambda(s)=\frac{R_\lambda(s)-R_\lambda(0)/(1+s)}s
\]
has an integrable boundary majorant \(O(|\omega|^{-1/2})\) near \(\omega=0\) and \(O(|\omega|^{-2})\) at infinity on \(s=\sigma+i\omega,\ 0\le\sigma\le1\). Away from those two ends the functions are uniformly bounded, including the other square-root endpoint. Laplace inversion first at \(\sigma>0\), followed by dominated convergence to \(\sigma=0\), represents \(Z_\lambda(X)-R_\lambda(0)(1-e^{-X})\) as the Fourier inverse of \(D_\lambda(i\omega)\). These boundary functions vary continuously in \(L^1\) with \(\lambda\). The compact-family Riemann–Lebesgue conclusion follows by taking a finite \(L^1\) net. This proves uniform relaxation.

If \(k/X\) is in a fixed compact positive interval and \(|\arg z|\le k^{-2/5}\), this relaxation applies to \(\lambda=z/X\), and \(R_\lambda(0)=R_{k/X}(0)+o(1)\). The normalized absolute coefficient weights are uniformly integrable as above. The complementary arc contributes \(o(1)\), since \(X=O(k)\). The constant in place of \(Z_{z/X}(X)\) is extracted exactly by the coefficient of \(e^z\). This proves the first line of (2).

## Large damping and precise coefficient extraction

Consider \(\lambda=z/X\) on the central arc \(|\arg z|\le\pi/3\), with \(\lambda_0=k/X\to\infty\). Then \(\Re\lambda\ge\lambda_0/2\). Let \(b(t)=\exp(-(\lambda-i)t)\). Equation (5) gives the convolution equation \(z_\lambda=b-b*z_0*z_\lambda/4\). Since \(\|z_0\|_1<5\) by the Bessel envelope and \(\|b\|_1=1/\Re\lambda\), its convergent \(L^1\) Neumann expansion has
\[
           z_\lambda=b-\tfrac14 b*b*z_0+O_{L^1}(\lambda_0^{-3}).
\]
With \(h=\lambda-i\), integration of \(b*b\) through \(v\) gives \((1-(1+hv)e^{-hv})/h^2\). As \(\|z_0\|_\infty\le1\), the boundary error in replacing \(\int_0^X b*b*z_0\) by \(Z(X)/h^2\) is at most
\[
 |h|^{-2}\int_0^\infty (1+|h|v)e^{-v\Re h}\,dv=O(\lambda_0^{-3}).
\]
Also \(\int_0^X b=(1-e^{-hX})/h\) and \(\Re(hX)\ge k/2\). Expanding \(1/h\) and \(1/h^2\) at \(1/\lambda\), uniformly on the central arc, proves
\[
 Z_{z/X}(X)=\frac Xz+\left(i-\frac{Z(X)}4\right)\frac{X^2}{z^2}
        +O(\lambda_0^{-3}+\lambda_0^{-1}e^{-k/2}).
 \tag{6}
\]
The integrated central-arc error stays of this order by the normalized scalar Gaussian bound. For the two Laurent terms in (6) one may restore the full circle, with exponentially small errors; their coefficients in \(e^z\) are exactly \(X/(k+1)\) and \(X^2/((k+1)(k+2))\) after multiplying by \(k!\). The true complementary arc satisfies (4). This proves the second line of (2).

Finally the [uniform endpoint ranges](fixed-cardinality-bessel.md) cover \(X\le1\) and \(X\ge8k\) for \(k\ge8\). In the remaining interval \(1\le X\le8k\), a sequence with \(k\to\infty\) has a subsequence where \(k/X\) approaches a finite positive value or tends to infinity. In the former case the real and imaginary parts of the first limit in (2) are \(4\lambda/(1+4\lambda^2)\) and \(2/(1+4\lambda^2)\). In the latter case \(\Re L_k\sim X/k\), and the coefficient of the smaller imaginary scale is \(1-\Im Z(X)/4\ge1/4\) by the [uniform bound](arbitrary-exceptional-height.md) \(\Im Z(X)\le3\). The two errors are \(o((X/k)^2)\) because \(X\ge1\). The imaginary part then tends to zero from above. Every potential failure sequence is excluded, proving (1).
