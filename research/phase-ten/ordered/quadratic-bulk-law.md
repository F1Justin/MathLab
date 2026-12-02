# The threshold-two zero distribution at all fixed positive shapes

Fix two positive parameters \(a,\eta\) and put
\[
 U(v)=2(e^v-1-v)/v^2,\quad U(0)=1,\qquad
 P_n(x)=[w^n](1-w-xw^2 U(\eta w))^{-a},\quad d_n=\lfloor n/2\rfloor .
\]
There is a limiting probability measure \(\mu_\eta\) for the magnitudes of the \(d_n\) negative roots. It depends only on \(\eta\). The empirical distribution functions differ from the limiting one by \(O(1/n)\) in supremum norm, uniformly when \(a,\eta\) range over arbitrary fixed compact positive intervals.

Use the principal Lambert pair and lower crossing \(\alpha_0=\alpha_0(\eta)\) of the [two-singularity theorem](quadratic-all-shapes-asymptotic.md). On \(\alpha_0<\alpha<1\), let \(v=X+iY\) be the nearest upper root, and put
\[
   (v+\alpha)e^{-(v+\alpha)}
      =\frac{\eta+\alpha}{1+\eta}e^{-\alpha},\qquad
   \theta(\alpha)=\arg v,\qquad
   t(\alpha)=\frac{\eta(\eta+\alpha)}{2(1-\alpha)} .
\]
Then \(\theta\) is strictly increasing from 0 to \(\pi/2\). The measure is supported on \([t_*,\infty)\), \(t_*=t(\alpha_0)>0\), and its complete distribution function is
\[
                       \mu_\eta([t_*,t(\alpha)])=\frac{2}{\pi}\theta(\alpha).
\]
In the original \(\Gamma\) row take \(a=\eta=\kappa\) and multiply the root magnitudes by \(2/\kappa\).

## Monotonicity from the polynomial degree

Take finitely many consecutive subintervals with fixed endpoints in \((\alpha_0,1)\). On each of their closures the angle lies in a compact subset of \((0,\pi/2)\). The oscillatory estimate in the [bounded-shape theorem](quadratic-bounded-shapes.md) gives the sign \((-1)^k\) whenever the continuous phase \(\Psi_n=n\theta+\psi\) equals \(k\pi\), for all sufficiently large \(n\). Here \(\psi=a(\theta-\pi/2)+a\operatorname{Im}\log H(e^{i\theta})\) is uniformly bounded. Traversing an interval, the successive first crossings of all integer levels strictly between its two endpoint phases give at least
\[
         n|\theta_{\rm right}-\theta_{\rm left}|/\pi-O(1)
\]
distinct roots in its interior. The same first-crossing argument applies in descending order. The marking \(-t\) is strictly decreasing, so roots in different interiors are distinct. Summing and using the degree bound \(d_n\), then taking \(n\to\infty\), bounds the sum of absolute angular increments by \(\pi/2\). The end angles tend to 0 and \(\pi/2\), respectively. A downward increment anywhere would give a finite partition of variation strictly greater than \(\pi/2\), by taking the first and last endpoints sufficiently near the ends. Thus \(\theta\) is nondecreasing. It is real analytic in the open interval by the simple-root equation. A constant subinterval contradicts its two boundary limits, proving strict increase.

The implicit derivative now also gives a signed algebraic inequality throughout the curve:
\[
 \frac{d\theta}{d\alpha}
 =\frac{Y\bigl(|v|^2-2\eta X+\eta(1-\alpha)\bigr)}
        {(\eta+\alpha)|v|^2|1-\alpha-v|^2}\ \ge0 .
\]
Indeed \(v'=(v-\eta)/((\eta+\alpha)(1-\alpha-v))\), and the formula is the imaginary part of \(v'/v\). The density with respect to \(t\) is the continuous interior function \((2/\pi)(d\theta/d\alpha)/(dt/d\alpha)\).

## Uniform root counts

On a compact positive parameter rectangle there are constants \(L,M\) such that \(|\psi|\le M\) and the sign at every integral phase is correct for \(n\theta\ge L\). This follows from the error \(O((n\sin\theta)^{-1})\) up to \(\pi/2\). On any angular subinterval \([u,v]\), discard the portion below \(L/n\). The remaining interval gives at least \(n(v-u)/\pi-C\) roots in its interior by the preceding first-crossing construction, with a common \(C\) that includes the discarded bounded phase length. At the upper endpoint one may take the limit of finite marks. Every sufficiently large row has \(d_n\) distinct negative roots, all at finite marks strictly between the two endpoints by the separating proof. Apply the same lower estimate to the complementary interval for the upper count. Hence the number below any angle \(\theta\) differs from \(n\theta/\pi\) by a uniformly bounded number, including at the two ends. Division by \(d_n\) proves the claimed distributional estimate.

In particular the [two edge expansions](quadratic-two-edges.md) give
\[
 \mu_\eta([t_*,t_*+u])\sim \frac{2}{\pi}\sqrt{u/C_\eta}
 \quad(u\downarrow0),\qquad
 \mu_\eta((t,\infty))\sim \frac{\eta+3}{3\pi\sqrt t}
 \quad(t\to\infty),
\]
where \(C_\eta=\eta(1+\eta)/(4((\eta+\alpha_0)^{-1}-1))\). Its positive moments of order \(p\) are finite precisely for \(0<p<1/2\).

## Stieltjes transform and all inverse moments

For \(s>0\) let \(w=w(s)\) be the unique positive solution of
\[
                       w+s w^2 U(\eta w)=1.
\]
The transform has the independent real formula
\[
   \int\frac{d\mu_\eta(t)}{s+t}
    =-2\frac{w'(s)}{w(s)}
    =\frac{2wU(\eta w)}
          {1+s\{2wU(\eta w)+\eta w^2 U'(\eta w)\}}.                  \tag{1}
\]
For the proof, this is the unique smallest-modulus singularity at positive marking \(s\). Equality in the triangle inequality on \(|z|=w\) forces the degree-one term to have phase zero since the series on the left sums to 1; the derivative there is positive. Therefore the denominator factors as \((1-z/w)G(z)\) with analytic zero-free \(G\) on a disk of radius greater than \(w\) and
\[
                  G(w)=w[1+s\{2wU(\eta w)+\eta w^2U'(\eta w)\}]>0.
\]
For exponent \(c>0\), an analytic numerator \(F\) on that disk contributes coefficient asymptotic \(w^{-n}b_n(c)F(w)G(w)^{-c}(1+o(1))\) when \(F(w)\ne0\), with \(b_n(c)=(c)_n/n!\). This follows by convolving its exponentially summable analytic factor with \(b_{n-k}(c)\); the ratios tend to 1 for fixed \(k\) and are bounded by a polynomial in \(n\) on the exponentially small tail \(k>n/2\). Apply it to \(P_n(s)\) and to its differentiated generating function with exponent \(a+1\) and numerator \(az^2U(\eta z)\). Since \(b_n(a+1)/b_n(a)=(n+a)/a\), their ratio divided by \(d_n\) tends to (1). The same ratio is the empirical Stieltjes transform and the bounded continuous integrand passes to the distributional limit.

All inverse moments have positive coefficient formulae
\[
          \int t^{-m}\,d\mu_\eta(t)
          =2[z^{m-1}](1+z)^{2m-1}U(\eta(1+z))^m,\qquad m\ge1 .
\]
Indeed \(w(0)=1\), and integration of (1) gives \(-2\log w(s)=\int\log(1+s/t)\,d\mu_\eta(t)\) near zero. Apply Lagrange inversion to \(y=1-w=s(1-y)^2U(\eta(1-y))\) in \(-2\log(1-y)\), and then replace the coefficient variable by its negative. For example the first inverse moment is \(2U(\eta)\). At the unperturbed scale \(\eta=0\) the denominator is a quadratic and the same formula gives \(\binom{2m}{m}\).
