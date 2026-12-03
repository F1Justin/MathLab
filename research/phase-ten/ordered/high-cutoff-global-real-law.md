# The entire typical Gamma zero law is negative real at sufficiently high cutoff

For each sufficiently large integer \(j\), the [typical zero law](typical-large-shape-law.md) \(\nu_j\) has support exactly \((-\infty,0]\). In fact the fraction of nonreal zeros of the physical Gamma rows satisfies
\[
 \lim_{\kappa\to\infty}\limsup_{n\to\infty}
   \frac{N_{n,j,\kappa}}{\lfloor n/j\rfloor}=0 .
\]
Here the order of limits matters. At each sufficiently large **finite** \(\kappa\) and fixed \(j\ge6\), a [nonreal boundary layer](large-shape-complex-edge.md) still has positive limiting mass.

Let \(Y(w)=\sum_{k\ge j}w^k/k!\). For \(r>0\) choose an integer \(K\) with probability \(r^k/(k!Y(r))\), \(k\ge j\), and write \(\mu=\mathbb E K,\ \sigma^2=\operatorname{Var}K\). For every \(r\) there is a unique first positive angle \(\theta(r)\) at which \(Y(r e^{i\theta(r)})\) is negative real. The maps
\[
 v(r)=|Y(r e^{i\theta(r)})|,\qquad
  \Pr_{\nu_j}\{|s|\le v(r)^{-1}\}=\frac{j}{\pi}\theta(r)
\]
give a parametrization at all radii. Here \(v\) increases from zero to infinity, and \(\theta\) decreases strictly from \(\pi/j\) to zero.

## A uniform characteristic-function inequality

For any log-concave probability mass function with interval support on the integers and finite positive variance \(\sigma^2\), let \(\varphi(t)=\mathbb E e^{itK}\). There are absolute \(c,C>0\) such that, for independent copies \(K,K'\), \(D=K-K'\) satisfies
\[
 \mathbb E D^4\le C\sigma^2(1+\sigma^2),\qquad
 1-|\varphi(t)|^2\ge
     \frac{c\,\sigma^2 t^2}{1+(1+\sigma^2)t^2},\quad |t|\le\pi .       \tag{1}
\]
For completeness its symmetric mass function \(q_l\) is log-concave. A log-concave interval-supported sequence has nonnegative order-two Toeplitz minors by the monotonicity of adjacent ratios. The Cauchy–Binet formula for the product with the reversed sequence gives the same property for its convolution (truncate the intermediate index and pass to the limit). Symmetry makes \(q_l\) decreasing for \(l\ge0\). Its tails \(T_k=\sum_{l\ge k}q_l\) are log-concave too, by the same Toeplitz argument with a half-line indicator, or by summing \(q_{k+h}/q_k\). Put \(d^2=\mathbb E D^2=2\sigma^2\), \(m=\max(2,\lceil 2d\rceil)\). Then \(T_m\le1/4\le T_0/2\), so \(T_{1+lm}\le 2^{-l}T_1\) by the decreasing tail ratios. Summing the fourth-moment layer increments over these blocks gives \(\mathbb E D^4\le C m^4T_1\). Use \(T_1\le\min(1,d^2)/2\) to obtain the first bound in (1).

The law \(q\) is the mixture of the uniform laws on \(\{-h,\ldots,h\}\) with weights \((2h+1)(q_h-q_{h+1})\), \(h\ge0\), by telescoping. For a uniform summand the characteristic deficit is at least \(c\min(h(h+1)t^2,1)\). For \(h|t|\le2\) use \(1-\cos(lt)\ge c l^2t^2\) inside the uniform average. For \(h|t|\ge2\) the normalized Dirichlet kernel has absolute value at most \(\pi/((2h+1)|t|)\le\pi/4\). Under the mixing law let \(M=h(h+1)\). The uniform second moment is \(M/3\), its fourth moment is at least \(M^2/9\) by Jensen, so \(\mathbb E M=6\sigma^2\), \(\mathbb E M^2\le9\mathbb E D^4\). Finally
\[
 \mathbb E\min(Mt^2,1)\ge
 t^2\mathbb E\frac{M}{1+Mt^2}\ge
 \frac{t^2(\mathbb E M)^2}{\mathbb E M+t^2\mathbb E M^2}.
\]
The last inequality is Cauchy–Schwarz. Since \(\mathbb E e^{itD}=|\varphi(t)|^2\), this proves (1), including the regime of arbitrarily small variance.

## The angular maximum on each circle

For the cutoff Poisson law let \(a=j\Pr(K=j)\). From \(Y'=Y+r^{j-1}/(j-1)!\) and logarithmic differentiation,
\[
       \mu=r+a,\qquad \sigma^2=r\,\partial_r\mu=r+a(j-\mu)\le r\le\mu .
\]
Moreover \(\mu\ge j\), so \(\inf_r \mu/(1+\sigma)\to\infty\) as \(j\to\infty\). Only this last separation and (1) enter the angular argument.

Fix an absolute constant \(B>2\pi\), to be chosen large first, then take \(j\) sufficiently large. On \(|t|\le B/\mu\), the centered characteristic function differs from one by at most \(\sigma^2 t^2/2\). Its derivative has modulus at most \(\sigma^2|t|\), since \(\mathbb E(K-\mu)=0\). Thus the continuous argument \(\gamma(t)=\arg Y(re^{it})\), measured from zero, satisfies
\[
        |\gamma'(t)-\mu|\le2\sigma^2|t| .
\]
It is strictly increasing and \(\gamma(2\pi/\mu)>\pi\). On \(0<t\le B/\mu\), the modulus strictly decreases. Indeed
\[
 -\frac{d}{dt}|\varphi(t)|^2
   =\mathbb E[D\sin(tD)]
   \ge 2\sigma^2 t-\tfrac16\mathbb E[D^4]t^3>0
\]
by (1). In particular every \(-\pi\le\psi\le\pi\) is attained at its principal signed angle \(t_\psi(r)\) with \(|t_\psi|\le2\pi/\mu\). The endpoints \(\psi=\pm\pi\) have opposite angles.

For each principal angle \(1-|\varphi(t_\psi)|^2\le\sigma^2(2\pi/\mu)^2\) by \(1-\cos x\le x^2/2\). On \(B/\mu\le |t|\le\pi\), (1) instead gives a deficit of at least \(c \sigma^2 B^2/(2\mu^2)\), since its right hand side increases in \(|t|\) and \((1+\sigma^2) B^2/\mu^2\le1\). Choose \(cB^2/2>4\pi^2\). Inside the smaller arc, every other angle giving the same direction modulo \(2\pi\) has larger absolute angle by strict angular increase and symmetry, except for the conjugate tie at \(\psi=\pm\pi\). Strict modulus decrease there finishes the comparison. Consequently, on each circle the principal branch gives the unique **largest modulus at a prescribed image direction**, with exactly two conjugate maximizers for the negative direction.

## From circle maxima to true minimum-modulus roots

Write \(u=\log|Y|\), \(\gamma=\arg Y\), \(x=\log r\) on the principal sector. The Cauchy–Riemann equations and \(\gamma_t>0\) give
\[
 \frac{d}{dx}u(x,t_\psi(e^x))=\gamma_t+\frac{u_t^2}{\gamma_t}>0,\qquad
 \frac{d}{dx}t_\psi(e^x)=\frac{u_t}{\gamma_t}.
\]
Thus the maximal image radius at fixed direction increases strictly. As \(r\downarrow0\) it tends to zero since \(Y(r)\to0\); as \(r\to\infty\) it tends to infinity, because the principal angular deficit is \(O(\sigma^2/\mu^2)=o(1)\) and \(Y(r)\to\infty\). Hence for any nonzero complex target the first preimage radius is reached precisely at its principal angle, with the conjugate tie just on the negative axis. Each such preimage is simple since \(\gamma_t>0\). At \(\psi=\pi\), strict modulus decrease makes \(u_t<0\), hence \(\theta=t_\pi\) strictly decreases. Its limits follow from the leading monomial \(w^j/j!\) at zero and the bound \(2\pi/\mu\) at infinity. Simplicity, strict angular comparison and monotone variation give a transverse tie along the negative ray (the two branch angles have opposite nonzero tangential derivatives in log target radius).

Off the ray, the logarithm of the minimum modulus is harmonic. On the ray the jump gives mass \((j/\pi)|d\theta|\), by the two-branch density formula. This proves the displayed distribution and the support assertion. For finite rows take any compact \(0<r_1<r_2<\infty\) along the limiting negative ray in its mark parametrization. The pair persists there for all sufficiently large finite shapes, remains uniformly separated from every other denominator root, and its angle and first derivative converge uniformly. The [two-singularity sign-change argument](high-cutoff-typical-pareto.md) gives a lower bound \(j(\theta(r_1)-\theta(r_2))/\pi\) for the iterated lower real-root fraction. Let \(r_1\downarrow0,\ r_2\uparrow\infty\). The bound tends to one.
