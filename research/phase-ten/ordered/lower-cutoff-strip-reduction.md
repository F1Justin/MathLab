# The three remaining angular comparisons reduce to fixed rational inequalities

For \(j=3,4,5\) use the exact parameters

| \(j\) | right-strip width \(A\) | outer radius \(R\) | log loss \(q\) |
| --- | --- | --- | --- |
| 3 | \(19/4\) | \(29/4\) | \(8/15\) |
| 4 | \(21/4\) | \(33/4\) | \(9/20\) |
| 5 | \(11/2\) | \(33/4\) | \(9/20\) |

At each cutoff, the entire typical law has support exactly the negative half-line and the iterated physical nonreal fraction is zero. The [directed binary64 receipt](../verification/low-cutoff-binary64.log) verifies the two inequalities below on the continuous parameter intervals, with a [separate arithmetic audit](../verification/low-cutoff-binary64-independent-review.md). The [alternative rational checker](check_lower_cutoff_strips.py) gives Bernstein recursions for the three degree-at-most-22 polynomials and short one-dimensional real-mean comparisons. There is also a [calculation-free proof at all three cutoffs](negative-mark-comparison.md). The reverse inclusion of the negative half-line in the support has its [independent all-cutoff proof](negative-ray-support.md).

## The two inequalities

Put \(m=j-1\); require, for \(1/2\le b\le1\),
\[
  \sum_{k=0}^7\frac{(-1)^k(Ab)^{2k}}{(2k)!}
       \sum_{\ell=0}^{m}\binom m\ell
           \frac{(-1)^\ell b^{2\ell}(2-b)^{2m-2\ell}}{2k+2\ell+1}>0 .
 \tag{1}
\]
Also require \(d\,\alpha(X)>q\) for \(0\le X\le\sqrt{R^2-A^2}\), with
\[
 d=\sqrt{X^2+A^2-10}-X,\qquad
 \alpha(X)=\big(\log F_j(X)\big)',\quad F_j(X)=\sum_{l=0}^\infty X^l/(j+1)_l.
 \tag{2}
\]
For (2), on each cell of length \(1/40\) starting at \(x\) take \(\alpha(x)\) as lower bound by the monotonicity of the tilted mean. At zero it is \(1/(j+1)\); elsewhere use \(1-j/x+j/(xU)\), with \(U\) the upper sum through index twelve plus first omitted term divided by \(1-x/(j+14)\). For a positive lower bound \(a\) so obtained the exact rational inequality \(A^2-10>2(x+1/40)q/a+(q/a)^2\) suffices. The checker uses this expression, also for the last cell. For (1) it transforms ordinary coefficients to Bernstein form on \([1/2,1]\), with midpoint subdivision as needed.

## Sine monotonicity in the enlarged strips

As in the [cutoff-six reduction](cutoff-six-strip-reduction.md), at a fixed sum \(s\in(0,2)\) let \(b=\min(s,2-s)\), \(v=b/(2-s)\), and \(Y=yb\). The derivative of the slice cosine with respect to \(Y\) is the negative sine integral against \(g(u)=u(1-v^2u^2)^m\). Through \(Y\le22/5\) it is strictly negative by the centered-interval proof there. For \(22/5<Y\le Ab\) put \(a=\pi/Y\) and reflect across \(u=a\). The same logarithmic ratio proves \(g(a-z)>g(a+z)\) for \(0<z\le1-a\) once
\[
       \frac{2m v^2a^2}{1-v^2a^2}
          >1+\frac{h^2}{3(1-h^2)},\qquad h=(1-a)/a .
 \tag{3}
\]
At \(j=3\), \(a>13/20\), \(b>9/10\), \(v>9/11\). The left side exceeds \(3/2\) and the right is below \(3/2\). At \(j=4,5\), when \(Y\le5\), one has \(a>5/8,\ v>2/3\); the left side exceeds \(19/16\) while \(h<3/5\) gives an upper bound \(19/16\) on the right. When \(Y>5\), \(b>10/11,\ v>5/6,\ a>17/30\). The left side exceeds \(3/2\) and the right is less than \(3/2\). Thus the slice cosine strictly decreases up to the applicable frequency bound.

For \(s<1\) we have \(s=b,\ v=b/(2-b)\), and the degree-fourteen lower Taylor polynomial for cosine at \(Y=Ab\) gives (1), after multiplication by \((2-b)^{2m}\). For \(b<1/2\) every relevant frequency lies below \(\pi\), already covered by the centered-interval mixture. For \(s\ge1\) one has \(v=1\); the endpoint \(b=1\) of (1) gives positive cosine at \(Y=A\), and the sine comparison at \(b=v=1\) covers every smaller frequency. Thus (1) gives \(\partial_x|F_j|^2>0,\ \partial_y|F_j|^2<0\) for \(0<y\le A\). The right-circle modulus strictly decreases there. The argument strictly increases up to the first negative point in \(y<\pi\); all left-half points have smaller modulus at each of these cutoffs by the [first-strip theorem](first-angular-strip.md). This handles \(r\le A\) completely.

## From the strip to every radius

For \(A\le r\le R\), \(X=\sqrt{r^2-A^2}\) bounds the real part of every remaining competitor. At the principal point \(x_*>\sqrt{X^2+A^2-10}\), \(0<y_*<\pi\), so \(F_j(x_*)/F_j(X)>\exp(d\alpha(X))\). At \(j=3\) the variance bound \(1/12\) gives \(|F_j(x_*+iy_*)|/F_j(x_*)\ge1-\pi^2/24>e^{-8/15}\), using \(\pi^2<79/8\) and the cubic exponential lower bound. At \(j=4,5\) the [all-tilts variance bound](beta-tilt-six.md) gives \(|F_j(x_*+iy_*)|/F_j(x_*)>1-\pi^2/28>e^{-9/20}\), using \(\pi^2<10\) and the cubic exponential lower bound. Equation (2) now excludes every remaining competitor by \(|F_j(x+iy)|\le F_j(X)\).

At \(j=4,5\), the [increasing relative variance](truncated-poisson-variance.md) exceeds \(2/3\) at \(r=8\). For \(j=4\), \(F_4(8)>80/11\) gives \(a=4/F_4(8)<11/20\); for \(j=5\), \(F_5(8)>50/7\) gives \(a=5/F_5(8)<7/10\). Both follow already by retaining the terms through index twelve. Then \(v(8)=1-a(8-j+a)/8>2/3\). The cutoff-six radius estimate now applies for all \(r\ge33/4\).

At \(j=3\), \(F_3(7)>50/3\) by the first thirteen terms. Hence \(a<9/50\) and \(v(7)=1-a(4+a)/7>8/9\). For \(r\ge29/4\), \(t_*<\arcsin(\pi/r)\), and
\[
        rt_*^2<\frac{29}{4}\left(\frac9{20}\right)^2
                   <\frac32<\frac2{1+\sqrt{1-v(r)}} .
\]
Here \(\arcsin(4\pi/29)<9/20\) by the cubic lower bound for sine, and \(r\arcsin(\pi/r)^2\) decreases. This proves the outer comparison by the same differential modulus bound as at cutoff six. The usual [radial and finite-row transfer](high-cutoff-global-real-law.md) gives both conclusions.
