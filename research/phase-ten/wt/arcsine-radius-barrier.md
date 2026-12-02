# The one-slit Green and Gaussian criterion requires radius greater than 1.95

Every choice of positive source distribution and parameters satisfying (1) and (7) of the [half-plane Green criterion](half-plane-cut-radii.md) has
\[
                                  B>39/20 .                              \tag{1}
\]
This obstruction uses the physical pulse budget, the allowed height of the *actual first cut*, and the Gaussian comparison at its coarse endpoint. It allows arbitrary bounded source densities with disconnected supports, independently of the numerical ceiling on their density. It is a lower bound for this specific universal interpolation construction. The minimum radius of a general sharp-size WT repair remains open.

## An arcsine test for every source

Write \([A,C]\) for the convex hull of the nonzero measure \(\mu\); \(1<A<C<s<X<B\). The cutoff parameter in the Green kernel is denoted by \(e\). Set \(v_0=(A+C)/2\), \(d=(C-A)/2\), and let \(\nu\) be the probability law of \(v_0+d\cos\theta\) for \(\theta\) uniform on \([0,\pi]\). For \(v\in[A,C]\), direct logarithmic integration gives
\[
 \int_A^C\log\frac{2s-x-v}{|x-v|}\,d\nu(x)
       =\operatorname{arcosh}\frac{2s-v-v_0}{d}=:J(v).                 \tag{2}
\]
Indeed the denominator logarithm has integral \(\log(d/2)\) on the entire interval. This follows by putting \(v=v_0+d\cos\phi\), factoring the cosine difference into two sine factors, and integrating the logarithms over a period. For the numerator with \(p=2s-v-v_0>d\), differentiation in \(p\) gives the integral \((p^2-d^2)^{-1/2}\) by the tangent half-angle substitution. Integration back from positive infinity gives \(\log((p+\sqrt{p^2-d^2})/2)\). The logarithmic singularities are integrable, and the full kernel is positive, so Tonelli applies directly to the original potential.

The maximum of \(G\) on \([A,C]\) occurs on the support. On a gap its second derivative is positive since \(|x-v|<2s-x-v\); continuity at the gap ends follows from bounded density. Consequently \(\max_{\operatorname{supp}\mu}G\ge\int J(v)\,d\mu(v)\). With \(t=s-v\), the scalar gain kernel is \(c(v)=2\operatorname{atanh}(t/(s+e))\), increasing and convex in \(t\) with zero intercept. The function \(J(v)=\operatorname{arcosh}((s-v_0+t)/d)\) is positive, increasing and concave in \(t\), including its positive intercept. Thus \(c(v)/J(v)\) is largest at \(v=A\): divide both functions by \(t\) and use the opposite monotonicities. Put
\[
 z=\frac{C-A}{s-A},\quad W(z)=\operatorname{arcosh}(4/z-1),\quad
 c_A=\log\left(1+\frac{2(s-A)}{A+e}\right),\qquad 0<z<1 .
\]
Then \(J(A)=W(z)\) and, writing \(g=G(-e)\),
\[
             \max G\ge gW(z)/c_A,\qquad L\ge g(W(z)/c_A-1).            \tag{3}
\]
At the left endpoint itself, \(G(A)>g(s+e)/(s-A)\), since its kernel in variable \(t\) equals \(2\operatorname{atanh}(t/(s-A))\) and \(\operatorname{atanh}(x)/x\) strictly increases. The physical budget therefore implies
\[
                       \rho(A-1)>g\frac{A+e}{s-A}.                      \tag{4}
\]

## Geometry imposed by the actual branch and the Gaussian

Suppose \(B\le1.95\). We use \(2.088<\rho<2.09,\ y<7.47\) and an upper bound \(b<0.578\) on the first-slit length. Here is an elementary enclosure for the latter. On successive positive sine lobes the actual zeros satisfy \(v\cot v=1+\log(v/\sin v)\), and the difference of the right side minus the left side increases strictly. The first solution lies between 7.46 and 7.465: at the former \(0.9233<\sin v<0.9236,\ \cos v>0.3837\), and at the latter \(0.924<\sin v<0.927,\ \cos v<0.38\), giving the required opposite signs. From the root equation \(e^{2\rho}-(1+\rho)^2=y^2\). The left side is strictly increasing above 2, is less than \(7.46^2\) at 2.088 and greater than \(7.465^2\) at 2.09. On the next lobe \(v=4\pi+1.32<13.89\) has \(v\cot v<13.89(0.25)/0.96<3.62<1+\log(v/\sin v)\). Its root therefore lies below 13.89. As \(e^{5.332}-3.666^2>13.89^2\), the second branch height is below 2.666. By admissibility \(b<2.666-2.088=0.578\). These elementary trigonometric comparisons use \(3.14159<\pi<3.14160\); alternating Taylor sums through degree 11 suffice for the reduced angles. [Branch parametrization](gaussian-first-sign.md)

The conditions \(\rho e>\tau>\rho(2-B)\) and \(g>\tau\) imply \(e>0.05,\ g>0.05\rho\). From (4), \((A-1)(1.95-A)>0.05(A+0.05)\); its difference increases on \([1,1.062]\) and is still negative at 1.062. Hence \(A>1.062\). In particular \(c_A<0.96\), while \(W(z)>\operatorname{arcosh}3>1.76\). Formula (3) gives \(L/\rho>0.05(1.76/0.96-1)=1/24\).

Let \(D=B-X\). The variance and global Gaussian sign condition imply \(B-H>2(\rho+\zeta)/(\rho+y)>0.435\). Its coarse comparison at \(X\) gives
\[
 \frac L\rho<X-1-\left(\frac{X-H}{B-H}\right)^2
 \le -0.05+D\left(\frac2{0.435}-1\right).
\]
It follows that \(D>0.025\) and \(X<1.925\). Set \(U=X-A<0.863\), \(P=A+e>1.112\), and \(a=2U/P<1.56\). Combining (3) with the horizontal budget \(\tau+L<b(X-u_1)\), \(C<u_1\), yields the necessary inequality
\[
                     \tau < b(X-C)c_A/W(z).                            \tag{5}
\]

## A scalar bound independent of interval endpoints

For \(0<z<1\),
\[
                         (1-z)/W(z)<2/9 .                               \tag{6}
\]
In fact \(W'(z)=-1/(z\sqrt{1-z/2})\) and \(W\) is convex. At \(z=0.24\), \(W=\log((47+\sqrt{2200})/3)>3.44\), and \(0<W'+4.5<0.07\). The tangent of \(W(z)-4.5(1-z)\) there is positive even at zero, since \(3.44-4.5(0.76)-0.24(0.07)>0\). Convexity proves (6) over the entire interval.

If \(z\le0.8\), hold \(A,C,X,e\) fixed and increase \(s\) to \(X\) in the upper bound (5). The ratio \(c_A/W(z)\) increases: in the variable \(\log(s-A)\) the logarithmic derivative of the numerator is \(x/((1+x)\log(1+x))>0.64\) for \(0<x=2(s-A)/P\le1.56\). This elementary function decreases, by \(\log(1+x)<x\). The logarithmic derivative of the denominator is \(1/[W(z)\sqrt{1-z/2}]<0.63\) because \(W(z)\ge\operatorname{arcosh}4>2.06\). Increasing \(s\) decreases \(z\) and preserves the comparison. At \(s=X\) write \(z'=(C-A)/U\). Then (5),(6) imply
\[
  \tau <0.578\,(0.863)\,\log(2.56)\,(2/9)
       <0.578\,(0.863)\,(0.941)\,(2/9)<0.10431 .
\]

If \(z>0.8\), let \(y_0=(s-A)/U\in(0,1)\). Concavity of the logarithm and its tangent at \(y_0=1/2\) give \(\log(1+1.56 y_0)\le0.14+0.88y_0\). Therefore
\[
 \frac{(X-C)c_A}{U W(z)}
 \le \frac{(1-0.8y_0)(0.14+0.88y_0)}{1.76}
 \le \frac{0.14+0.768^2/(4\cdot0.704)}{1.76}<0.2 .
\]
This gives \(\tau<0.578(0.863)(0.2)<0.1\). Both cases contradict \(\tau>\rho(2-B)\ge0.1044\), proving (1). The argument uses only the two Gaussian comparisons explicitly cited above; optimizing the mixed shoulder or the density cap inside this same criterion cannot undo the obstruction.
