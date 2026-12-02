# Logarithmic spread at every positive shape and an exact angular correction

Let \(Z\) have the limiting complex-zero law at any fixed cutoff \(j\ge2\) and any fixed Gamma shape \(\kappa>0\). Use the [unit geometric mean scaling](cutoff-mellin-contraction.md), so \(T=-\eta^j Z/(j!\kappa)\), where the variable \(Z\) here has the original physical marking and \(X(\eta)=\kappa\). Use the principal argument \(\arg T\). Then
\[
 \mathbb E\log |T|=0,\qquad
 \operatorname{Var}\log |T|
  = V_j(\eta)+\mathbb E[(\arg T)^2],\qquad
 V_j(\eta)=\frac{(j-1)\pi^2}{3}
       +2j\int_0^1\log\frac{U_j(\eta v)(1-v)}
          {1-X(\eta v)/X(\eta)}\,\frac{dv}{v}.                         \tag{1}
\]
In particular \(0\le\operatorname{Var}\log |T|-V_j(\eta)\le\pi^2\Pr(T\notin\mathbb R)\). The lower equality is equivalent to a limiting law supported on the negative real marking axis. The identity concerns the limiting proportion of roots; a finite row can have an exceptional conjugate pair of vanishing relative mass.

At every cutoff the physical shape can grow without bound. In the coordinate \(\eta=X^{-1}(\kappa)\), the actual logarithmic variance obeys
\[
 \operatorname{Var}\log |T|=2j\eta-j^2(\log\eta)^2
                    +2j\log(j!)\log\eta+O_j(1).
\]
For **every** \(j\ge3\) this variance attains a global minimum at a finite, strictly positive shape. At \(j=3\), the explicit function \(V_3\) is strictly convex on the entire positive \(\eta\)-axis and has exactly one critical point. Uniqueness here concerns \(V_3\); equality with the actual spread at a given shape is determined by (1).

## Principal logarithms in the zero potential

The [fixed-cutoff zero law](fixed-cutoff-zero-measure.md) gives \(\int(s+T)^{-1}\,d\mu=-jv'(s)/v(s)\) for \(s>0\), with the same positive root \(v(s)\) as in the real-rooted calculation. The largest-magnitude zeros belong to the negative real marking axis, the zero law has a gap about the origin, and \(\mu\{|T|>t\}=O(t^{-1/j})\) by the [exterior theorem](fixed-cutoff-exterior.md). Every compact interval of positive real markings has a zero-free neighborhood: the positive simple minimizer of the denominator is isolated there and remains strictly dominant locally. Hence the support of \(T\) lies in a sector \(|\arg T|\le\pi-\delta\), for some \(\delta>0\) depending on the fixed parameters. The law is invariant under conjugation.

For real \(0<p<1\), integrate \(s^{-p}/(s+T)\) on the positive axis. The result is \(\pi T^{-p}/\sin(\pi p)\) with the principal power, first for positive \(T\), then by analytic continuation off the negative ray. The angular gap bounds the absolute integral by a constant times \(|T|^{-p}\), which allows integration against the measure. The same change of variables consequently gives
\[
 \mathbb E e^{-p(\log|T|+i\arg T)}
    =\frac{j\sin(\pi p)}{\pi}
      \int_0^1 v^{jp-1}(1-v)^{-p}H_\eta(v)^p\,dv,\qquad
 H_\eta(v)=\frac{(1-v)U_j(\eta v)}{1-X(\eta v)/X(\eta)} .
\]
Subtract the rod instance. Since \(H_\eta(v)=1+O(v)\) uniformly in \(v\) near zero for each shape, the difference extends holomorphically through \(p=0\) to \(-1/j<\Re p<1\). Its linear term vanishes. Its quadratic coefficient is \(j\int_0^1(\log H_\eta(v))dv/v\). Conjugation removes the imaginary expectation, and \(\Re(\log|T|+i\arg T)^2=(\log|T|)^2-(\arg T)^2\), proving (1).

## Shape dependence

Put \(B_\eta=(1-X(\eta v)/X(\eta))/(1-v)\). This is a convex combination of \(1+v+\cdots+v^{k-1}\), with weights \((\eta^k/k!)/X(\eta)\), \(1\le k\le j-1\). Thus \(0\le\log B_\eta(v)\le(j-2)v\). In particular its contribution to (1) stays bounded. The other integral is \(\int_0^\eta \log U_j(t)\,dt/t\). For \(t\ge1\),
\[
 \log U_j(t)=t-j\log t+\log(j!)+O_j((1+t^{j-1})e^{-t})
\]
as \(t\to\infty\), giving the stated growth after integration and the bounded angular correction.

The zero measures vary weakly continuously in positive shape. Indeed the minimum denominator modulus in their Laplacian formula is jointly continuous in marking and shape by the local disk exclusion and root persistence argument of the fixed-cutoff proof. Its logarithm therefore converges uniformly on compact marking sets, giving distributional and hence vague convergence of the measures. The limiting measure has total mass one. Uniform integrability of \((\log |T|)^2\) on each compact positive shape interval follows from the uniform exterior count and its analytic angle expansion there, yielding the common bound \(Ct^{-1/j}\), and from the common inner gap. Normalizing the marking multiplies it by a positive continuous function. Thus the actual variance is continuous on the positive shape axis. At the rod end [Mellin contraction](cutoff-mellin-contraction.md) supplies continuous extension to zero and strictly negative derivative at every \(j\ge3\). Together with divergence at infinity this gives the interior global minimum.

At \(j=3\) one has \(B_\eta(v)=1+v\eta/(2+\eta)\). For \(v>0\) its logarithm is strictly concave in \(\eta\), since the inner function is positive, increasing and strictly concave. On the other hand \(U_j(t)=\int_0^1 j(1-y)^{j-1}e^{ty}\,dy\); its logarithm is strictly convex, with second derivative the variance in the exponentially tilted beta law. Their difference in (1) is strictly convex in \(\eta\). The initial decreasing derivative and eventual growth give exactly one stationary point of \(V_3\).
