# A positive dilation measure for all finite Jacobi degrees

Let \(g(x)=2J_1(x)/x,\ g(0)=1\), and \(A_j=P_j^{(1,1)}/(j+1)\). For every \(0<\theta<\pi\) there is one positive absolutely continuous measure \(\nu_\theta\) on \((0,1)\) such that, simultaneously for all \(j\ge0\),
\[
 A_j(\cos\theta)=\left(\frac{\theta}{\sin\theta}\right)^{3/2}
       F_\theta((j+3/2)\theta),\qquad
 F_\theta(x)=g(x)+\int_0^1g(x\sqrt t)\,\nu_\theta(dt).             \tag{1}
\]
Its mass is \(\theta^2/32+O(\theta^4)\) at zero and at most
\(\sqrt{\tan(\theta/2)/(\theta/2)}-1\) everywhere. Its density and all constants below are independent of the rank, the degree and the index of a spectral node.

At every positive true Jacobi node, put \(x=(n+3/2)\theta\), and let \(c\) be the positive zero of \(J_1\) of the same index. Put
\[
               k_\theta=\frac38(1-\theta\cot\theta).
\]
Then the following explicit two-sided enclosure holds:
\[
 \left|x-c-\frac{k_\theta}{c}\right|
     <16\,\frac{\theta^4}{c^3}\quad(0<\theta<\pi/2).
 \quad\text{For }\theta\le1/4\text{ the constant }5\text{ suffices}.                 \tag{2}
\]
In particular the uniform unshifted forward error has one extra power of decay in the degree frequency. The rank-dependent endpoint and every reflected factor use the same transform (1). The final section gives the exact finite double-cut formula in these coordinates.

## The inverse Abel transform

Write \(r=\cos\theta,\ u=\sin\theta,\ M_j=j+3/2\), and \(I_j=\int_0^\theta(\cos t-r)^{1/2}\cos(M_jt)\,dt\). Integrating \(\partial_t[(\cos t-r)^{3/2}\sin(M_jt)]\) gives
\[
          (j+3)I_{j+1}=(2j+3)r I_j-j I_{j-1}.
\]
With \(z=\sin(t/2)/\sin(\theta/2)\), \(\cos(3t/2)=\cos(t/2)(1-4\sin^2(t/2))\) gives \(I_0=\pi u^2/(4\sqrt2)\). These are the normalized Jacobi recurrence and its initial value after division by \(I_0\). This also proves directly the [Mehler–Dirichlet formula used in the single-height certificates](../../phase-nine/schubert/outer-continuum-certificate.md).

Upon setting \(t=\theta v\), complement the semicircle density by the multiplier \(H(1-v^2)\), where
\[
 H(y)^2=\frac{2[\cos(\theta\sqrt{1-y})-\cos\theta]}{\theta\sin\theta\,y},
 \qquad H(0)=1.
\]
Then \(A_j=(\theta/u)^{3/2}\mathbb E[H(1-V^2)\cos(M_j\theta V)]\) for a standard semicircle \(V\) on \([-1,1]\). The two sine factors of the cosine difference and the product for sinc give
\[
 H(y)=\prod_{m\ge1,\;\pm}(1+y/\gamma_{m,\pm})^{1/2},\qquad
 \gamma_{m,\pm}=(2\pi m/\theta)^2\pm2(2\pi m/\theta)>0.             \tag{3}
\]
Normalization follows by setting \(y=0\). The product and its logarithmic derivatives converge locally uniformly away from the negative zeros, since \(\sum1/\gamma_{m,\pm}<\infty\).

Define
\[
 \omega(y)=\frac2\pi\int_0^1\sqrt{\frac v{1-v}}\,
             [\,\tfrac32 H'(yv)+yv H''(yv)\,]\,dv .                  \tag{4}
\]
It is positive for every \(0\le y\le1\). In fact \(L=H'/H=\tfrac12\sum(\gamma+y)^{-1}>0\) and \(H''/H=L^2-\tfrac12\sum(\gamma+y)^{-2}\ge-L/(\min\gamma+y)\). Thus \(3H'/2+yH''>H'/2>0\). Abel inversion now yields exactly
\[
       \sqrt y\,[H(y)-1]=\int_0^y\sqrt{y-w}\,\omega(w)\,dw.         \tag{5}
\]
For a direct verification, apply the Abel operator with kernel \(y^{-1/2}\) to the derivative of either side. On the right the result is \((\pi/2)\int_0^y\omega(w)\,dw\), by the beta integral. On the left put \(w=yv\) and differentiate in \(y\); this gives precisely \((\pi/2)\omega(y)\) from (4). Both primitive values at zero vanish. The Abel operator is injective since its square is \(\pi\) times ordinary integration.

Take \(y=1-v^2,\ t=1-w\). The Fourier transform of the density \((2/\pi)\sqrt{t-v^2}_+\) is \(t g(x\sqrt t)\). Consequently (5) proves (1) with \(\nu_\theta(dt)=t\omega(1-t)\,dt\). Its mass equals \(\mathbb E[H(1-V^2)-1]\); \(1\le H(y)\le H(1)=\sqrt{\tan(\theta/2)/(\theta/2)}\) gives the stated bound. The sinc expansion gives \(H(y)=1+\theta^2 y/24+O(\theta^4)\) uniformly, and \(\mathbb E[1-V^2]=3/4\), giving the mass asymptotic.

## A simultaneous expansion at all degree frequencies

Assume \(0<\theta\le\pi/2\). From (3),
\[
 \max\gamma^{-1}\le\theta^2/(2\pi^2)<\theta^2/12,\qquad
 \tfrac12\sum\gamma^{-1}\le\theta^2/12.
\]
For the second inequality use \(\gamma_{m,\pm}\ge(2\pi m/\theta)^2/2\) and \(\sum_{m\ge1}m^{-2}=\pi^2/6\). Put \(a=\theta^2/12<0.206\). The Taylor coefficient majorant for \(\log H(y+v)-\log H(y)\) is \(\sum_{k\ge1}(a|v|)^k/k\), at every \(0\le y\le1\). Exponentiation and \(H(y)\le\sqrt{4/\pi}<1.13\) give \(|H^{(k)}(y)|\le1.13\,k! a^k\). In (4) the integration weight has mass one, including \(2/\pi\). Its \(l\)-th derivative has integrand \(v^l[(3/2+l)H^{(l+1)}(yv)+yv H^{(l+2)}(yv)]\). Hence
\[
 \|\omega\|_\infty<\theta^2/5,\quad \|\omega'\|_\infty<\theta^4/20,
 \quad\|\omega''\|_\infty<\theta^6/50,\quad
 \|\omega'''\|_\infty<\theta^8/100.                                 \tag{6}
\]
For example at \(l=1,2,3\) the upper constants before division by \(12^{l+1}\) are \(1.13(5+6a),1.13(21+24a),1.13(108+120a)\). In particular the mass of \(\nu_\theta\) is below \(\theta^2/10\) and on the real line \(|F_\theta^{(l)}-g^{(l)}|\le\theta^2/10\) for all integers \(l\ge0\), by the semicircle representation.

Write \(R=F_\theta-g\). Substituting \(t=s^2\) in (1) and using \((s^m J_m(xs))'=xs^m J_{m-1}(xs)\) gives
\[
 R(x)=\frac4{x^2}\left[\omega(0)J_2(x)
             +2\int_0^1s^3\omega'(1-s^2)J_2(xs)\,ds\right].         \tag{7}
\]
There is no boundary term at zero. The Bessel envelopes \(|g(x)|\le2x^{-3/2}, |g'(x)|\le3x^{-3/2}\) at \(x\ge2\), \(J_2(x)=-xg'(x)/2\), and the unit bounds from the Bessel integral show \(|J_2(x)|\le2(1+x)^{-1/2}\). Also \(|J_3(x)|\le4(1+x)^{-1/2},\ |J_4(x)|\le8(1+x)^{-1/2}\), by the recurrence from \(x=4\) onwards and the integral bound below \(4\). For \(x\ge1\) use \(1+xs\ge s(1+x)\) in (7) and (6). Together with the small-\(x\) mass bound this yields
\[
                     |F_\theta(x)-g(x)|\le12\theta^2(1+x)^{-5/2}
                           \qquad(x\ge0).                            \tag{8}
\]
For clarity, (7) bounds its right side before replacing \(x^{-2}\) by \(4/(1+x)^2\) by \(4[2\theta^2/5+(4\theta^4/20)(2/7)]/(x^2\sqrt{1+x})\). A derivative version follows by differentiating (7), since \(J_2'=J_1-2J_2/x\) has the same decay for \(x\ge1\).

Integrating (7) twice more gives
\[
 F_\theta(x)=\left(1-\frac{4\omega'(0)}{x^2}\right)g(x)
      -\left(\frac{k_\theta}{x}+\frac{16\omega'(0)}{x^3}\right)g'(x)
                  +R_3(x),\qquad
 |R_3(x)|<\frac{4\theta^6}{x^4\sqrt{1+x}}\quad(x>0).               \tag{9}
\]
Indeed \(\omega(0)=3H'(0)/2=3(1-\theta\cot\theta)/16\); \(J_3=-2g'-xg/2\) accounts for the two \(\omega'(0)\) terms. The residual is \(16/x^4\) times
\[
       \omega''(0)J_4(x)+2\int_0^1s^5\omega'''(1-s^2)J_4(xs)\,ds.
\]
The \(J_4\) estimate, \(\int_0^1s^{9/2}ds=2/11\) and (6) give the stated bound as \(16[8/50+(16/100)(2/11)(\pi/2)^2]<4\).

## At the actual node

Put \(d=x-c\). The [same-index Sturm theorem](../../phase-nine/schubert/sturm-transfer.md) gives \(0\le d\le\theta^2/x\). The decreasing Bessel energy \(g^2+g'^2\) on \([c,x]\) gives \(|g'(t)|\le|g'(c)|\) and \(|g(t)|\le(t-c)|g'(c)|\). Thus \(g''=-g-3g'/t\) gives
\[
 \left|g'(x)/g'(c)-1\right|\le3d/c+d^2/2,\qquad
 \left|g(x)/g'(c)-d\right|\le3d^2/(2c)+d^3/6.
\]
Apply (9) at \(F_\theta(x)=0\). The [node derivative bound](interior-triangle.md) is \(1/|g'(c)|\le c^{3/2}\). Also \(k_\theta\le\pi\theta^2/16<\theta^2/5\) since \(\sin\theta-\theta\cos\theta\le\theta^3/3\). In units \(\theta^4/c^3\), the \(g(x)\) approximation costs at most \(3/2+\theta^2/6\). Replacing \(k_\theta g'(x)/(xg'(c))\) by \(k_\theta/c\) costs at most \((4+\theta^2/2)/5\). The two \(\omega'(0)\) terms cost at most \(\theta^2/5+4/5\), and the last remainder costs at most \(4\theta^2\). Their sum is less than 16 throughout and less than 5 at \(\theta\le1/4\). This proves (2).

For the mixed empty coefficient, set \(T=(\theta/u)^{3/2},\ a=3\theta/2,\ s=j\theta,\ t=k\theta\). There is no need to estimate an inverse Jacobi derivative to study its sign. At a true node \(\xi=(n+3/2)\theta\) it has exactly the sign of the sum over its allowed pairs of
\[
 -\frac{ F_\theta(s+a)F_\theta(\xi-s)
              +F_\theta(t+a)F_\theta(\xi-t)
       -T F_\theta(s+a)F_\theta(t-s+a)F_\theta(\xi-t)}{g'(c)}.       \tag{10}
\]
The [finite mixed quotient](../../phase-nine/schubert/two-flag-theorem.md) is obtained from this sum by multiplication by the positive number \(-T^2g'(c)/(rA_{n-1})\). Positivity of that number uses the index signs of \(g'(c)\) and \(A_{n-1}\). Each marked forward factor is an explicit one- or two-step finite difference of the same \(T F_\theta\) via its raw short mask, and its full-rank drift can be kept exactly. Thus (7)–(10) apply at arbitrarily high Bessel index with no condition on \(\theta\sqrt c\). Proving the aggregate sign in (10) for the remaining finite ranks still requires control of both permitted cuts.

## All Gegenbauer parameters \(\lambda\ge1\) and monotonicity of the measure

For \(\alpha\ge0\) put \(g_\alpha(x)=\mathbb E_\alpha\cos(xV)\), using density proportional to \((1-v^2)^\alpha\) on \([-1,1]\). For \(\lambda=\alpha+1\) and every \(j\ge0\),
\[
 \frac{C_j^\lambda(\cos\theta)}{C_j^\lambda(1)}
   =(\theta/\sin\theta)^\lambda\int_{[0,1]}
      g_\alpha((j+\lambda)\theta\sqrt t)\,\mu_{\theta,\alpha}(dt).   \tag{11}
\]
Here \(\mu_{\theta,\alpha}=\delta_1+\nu_{\theta,\alpha}\) is finite and positive. The second term is absolutely continuous and supported in \((0,1)\). For \(\alpha>0\) and \(0<\theta_1<\theta_2<\pi\) the difference \(\nu_{\theta_2,\alpha}-\nu_{\theta_1,\alpha}\) is a positive nonzero measure. For \(\alpha=0\) the extra measure vanishes. Formula (11) includes both the original \(\lambda=3/2\) and all the raised \(\lambda=5/2\) short-mask polynomials.

For the angle representation replace \(1/2\) in the earlier trigonometric integral by \(\alpha\), and replace \(M_j\) by \(j+\alpha+1\). Integrating the derivative of \((\cos t-r)^{\alpha+1}\sin((j+\lambda)t)\) gives the normalized Gegenbauer recurrence. The normalization at \(j=0\) also has an elementary integral evaluation. On the arc \(z=e^{it}\), \(-\theta\le t\le\theta\), the differential
\[
  (\cos t-r)^\alpha e^{i(\alpha+1)t}\,dt
       =\frac{[(z-e^{i\theta})(z-e^{-i\theta})]^\alpha}{i2^\alpha}\,dz
\]
uses the branch positive at \(z=1\). Deform the unit arc to its vertical chord \(z=r+iv,\ -u\le v\le u\). The branch is positive on the open chord where its argument is \(u^2-v^2\); the integrable endpoint singularities give no added terms. The full integral equals \(2^{-\alpha}u^{2\alpha+1}\int_{-1}^1(1-v^2)^\alpha dv\). Thus the transformed density at \(x=(j+\lambda)\theta\) is exactly the original normalized density times \(H(1-v^2)^{2\alpha}\), with outside factor \((\theta/u)^\lambda\).

It remains to prove a positivity-preserving multiplication rule. Write \(z=t-v^2,\ b=1-t\). For any \(\sigma\ge0\), multiplication of the density \((t-v^2)_+^\alpha\) by \((1-v^2)/(1+\sigma(1-v^2))\) yields a nonnegative mixture of the same densities with scale at most \(t\). Indeed on its support
\[
 \frac{b+z}{1+\sigma(b+z)}
   =\frac{b}{1+\sigma b}+
     \frac{z}{(1+\sigma b)^2(1+\sigma z/(1+\sigma b))}.
\]
The first summand preserves the original scale. For the second use the identity
\[
 \frac{z^{\alpha+1}}{1+\tau z}
       =(\alpha+1)\int_0^z
            \frac{(z-w)^\alpha}{(1+\tau w)^{\alpha+2}}\,dw           \tag{12}
\]
with \(\tau=\sigma/(1+\sigma b)\). It follows by integrating the derivative of \(((z-w)/(1+\tau w))^{\alpha+1}\). The density at \(z-w\) has exactly the new scale \(t-w\).

For \(0\le\rho_1\le\rho_2\) and \(\beta>0\), the multiplier
\[
 \left(\frac{1+\rho_2 y}{1+\rho_1y}\right)^\beta
   =\exp\left(\beta\int_{\rho_1}^{\rho_2}\frac{y}{1+\sigma y}\,d\sigma\right),
                   \qquad y=1-v^2,
\]
therefore preserves the old mixture and adds a nonnegative one, by the exponential series and (12). The addition to a unit mass at \(t=1\) is absolutely continuous and is nonzero when \(\rho_2>\rho_1\). For an old density in \(t\) the preserved-scale term is a multiplication by a function, and all smaller-scale contributions are again absolutely continuous. The passage from the unnormalized density at \(t\) to the probability scale \(g_\alpha(x\sqrt t)\) requires the positive factor \(t^{\alpha+1/2}\).

Apply this rule to the factors in (3), each taken to power \(2\alpha\), starting at the unit atom. Their partial products increase uniformly to \(H^{2\alpha}\). The increasing measures have total mass bounded by \(H(1)^{2\alpha}\), as follows by integrating their Fourier densities at \(x=0\). Monotone convergence proves (11) with unchanged atom at one, no atom at zero, and an absolutely continuous remainder. Uniqueness also follows from compact support: the coefficient of \(x^{2k}\) in the transform is a nonzero constant times the \(k\)-th moment in \(t\). Finally, every \(\gamma_{m,\pm}(\theta)^{-1}\) grows strictly with \(\theta\) on \((0,\pi)\). Applying the same positive multiplication rule to the ratio of the two products proves the asserted ordering at every Borel set.

For \(0<\lambda<1\), the same trigonometric integral and chord proof remain valid since \(\alpha=\lambda-1>-1\). The normalized transform has value \(\mathbb E_\alpha H(1-V^2)^{2\alpha}<1\) at \(x=0\). It cannot have the unit atom at dilation one plus an additional nonnegative measure as an identity in the continuous frequency. Thus \(\lambda=1\) is the exact threshold for this form of the transform.

## One elementary bracket for the entire genuine Jacobi spectrum

At any fixed \(0<\theta\le\pi/2\), let \(\xi_i(\theta)\) be the \(i\)-th positive zero of the continuous-frequency \(F_\theta\) in (1), \(i\ge1\), and \(b_i=(i+1/4)\pi\). Then
\[
 \frac14\left(\frac{\pi^2}4-\theta^2\right)
 \ \le\ b_i^2-\xi_i(\theta)^2
 \ \le\ \frac34\left(\frac{\pi^2}4-\frac{\theta^2}{\sin^2\theta}\right)
 <1.101 .                                                          \tag{13}
\]
In particular \(\xi_i(\pi/2)=b_i\). At the \(i\)-th positive node from the right of every integer rank \(n\), one has \(\xi_i(\theta)=(n+3/2)\theta\). The \(\theta\downarrow0\) limit of (13) encloses all Bessel zeros \(c_i\) simultaneously with constants independent of \(i\). The width of the interval for the squared parameter stays bounded and its width for the phase is \(O(i^{-1})\), without evaluating an individual root.

To prove this, the regular solution on \(0<v\le1\) is
\[
  \Phi_z(v)=v^{3/2}F_{\theta v}(zv),\qquad
  -\Phi_z''+U_\theta(v)\Phi_z=z^2\Phi_z,\qquad
          U_\theta(v)=\frac{3\theta^2}{4\sin^2(\theta v)}.           \tag{14}
\]
Here \(F_0=g\) and \(\Phi_z/v^{3/2}\to1\). For a direct derivation for every real or complex \(z\), first use \(\theta<\pi/2\). Put \(\beta=z/\theta-3/2\). The chord deformation in (11), now with the analytic additional factor \(z_0^\beta\) in the chord variable \(z_0\), gives the continuous-degree Jacobi function \(\mathbb E(\cos t+iV\sin t)^\beta\). Write \(Z=\cos t+iV\sin t\), so \(Z'^2+Z^2=1-V^2\) and \(Z+\cot(t)Z'=iV/\sin t\). Twice differentiating and applying \(\mathbb E[(1-V^2)f'(V)]=3\mathbb E[Vf(V)]\) to \(f(V)=Z^{\beta-1}\) gives the angular Jacobi equation with eigenvalue \(\beta(\beta+3)\). Multiplication by \((\sin t)^{3/2}\) and \(t=\theta v\) give precisely (14). The Fourier side and its differential equation have continuous limits at \(\theta=\pi/2\) up to the ordinary right endpoint.

The positive zeros of \(F_\theta\) are consequently the square roots of the simple Dirichlet eigenvalues of (14), with its regular left endpoint condition. The potential is positive and the second branch at zero behaves as a non-square-integrable multiple of \(v^{-1/2}\). At the right endpoint \(\theta=\pi/2\), all odd Jacobi rows \(A_{2i-1}\) vanish and each has exactly \(i-1\) zeros at smaller angles, identifying the complete spectrum there as \(b_i^2\). The same zero count identifies the index of every actual finite node.

The continuous function \(D(v)=U_{\pi/2}(v)-U_\theta(v)\) is nondecreasing on \([0,1]\). To see this, expand \(x^2\csc^2x\) at zero using the sine product or its logarithmic derivative. Pairing the poles at \(\pm m\pi\) shows that every positive even power has a positive coefficient and the first two terms are \(1+x^2/3\). Subtraction at \(\pi v/2,\theta v\) and division by \(v^2\) proves the assertion, with endpoints \(D(0),D(1)\) exactly the two quantities in (13). The forms have the same domain since their difference is bounded. Min–max comparison with these two constants proves (13). This also shows that \(\xi_i(\theta)^2\) increases strictly with \(\theta\) for every fixed \(i\). The exact mean of the comparison potential is \(\int_0^1 D(v)\,dv=3\theta\cot\theta/4\), by integrating the two cotangent derivatives and taking their common limit at zero.

Combining the elementary center with the all-frequency expansion removes the Bessel zeros even from the leading phase correction. For all \(i\ge1\) and \(0\le\theta\le\pi/2\),
\[
 \left|\xi_i(\theta)-b_i+\frac{3\theta\cot\theta}{8b_i}\right|
       <\frac{196}{(i\pi)^3},\qquad
 \left|b_i^2-\xi_i(\theta)^2-\frac34\theta\cot\theta\right|
       <\frac{420}{(i\pi)^2}.                                      \tag{16}
\]
Use the removable value at zero. At a general \(\xi_i(\theta)\), the Sturm comparison with \(U_0(v)=3/(4v^2)\) gives \(0\le\xi_i-c_i\le\theta^2/\xi_i\) exactly as for integer ranks in (2). Indeed \(0\le U_\theta-U_0\le\theta^2\), so \(\xi_i^2-c_i^2\le\theta^2\). The proof of (2) used only this bound and \(F_\theta(\xi_i)=0\), and so applies on the full continuous spectrum, including \(\theta=\pi/2\). Subtract it at that angle and at \(\theta\). The two remainders total less than \(32(\pi/2)^4/c_i^3<195/c_i^3\), and \(k_{\pi/2}-k_\theta=3\theta\cot\theta/8\). Equation (13) at zero gives \(0<b_i-c_i<0.551/c_i\). Replacing \(1/c_i\) by \(1/b_i\) costs less than \(0.21/c_i^3\). This proves the first bound since \(c_i>i\pi\). Multiplying by \(b_i+\xi_i\le2b_i<2.112c_i\), and allowing the additional \(0.21/c_i^2\) from the leading correction, proves the second.

The same representation gives a positive Christoffel–Darboux kernel. For \(B_\theta(z)=\partial_v\Phi_z(1)\), real \(s,t\), set
\[
 {\cal K}_\theta(s,t)=\int_0^1\Phi_s(v)\Phi_t(v)\,dv
   =\frac{B_\theta(s)F_\theta(t)-F_\theta(s)B_\theta(t)}
                {t^2-s^2}.
\]
The removable diagonal is understood. Integration of the Wronskian proves the identity, and the resulting kernel matrices are positive semidefinite. Writing \(\xi=\xi_i(\theta)\) and \(L_i(t)={\cal K}_\theta(\xi,t)/{\cal K}_\theta(\xi,\xi)\) gives the exact reverse factor
\[
   -\frac{F_\theta(\xi-s)}{F_\theta'(\xi)}
              =s\left(1-\frac{s}{2\xi}\right)L_i(\xi-s),\qquad
   L_i(t)=\frac{2\xi F_\theta(t)}{(t^2-\xi^2)F_\theta'(\xi)}.       \tag{15}
\]
Indeed \(\|\Phi_\xi\|_2^2=B_\theta(\xi)F_\theta'(\xi)/(2\xi)>0\). Completeness of the Dirichlet eigenfunctions further gives the Gram expansion
\({\cal K}_\theta(s,t)=\sum_i\|\Phi_{\xi_i}\|_2^2L_i(s)L_i(t)\), by Parseval. Formula (15) exhibits the linear first-cut weight of the [mass-preserving quadrature](weighted-first-cell.md) directly at every finite Jacobi node, with its complementary factor \(1-s/(2\xi)\).
