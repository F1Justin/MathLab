# The physical and Gaussian budgets forbid radii at or below 1.92 in the single-cut Green construction

In the [half-plane Green-potential criterion](half-plane-cut-radii.md), any strictly feasible radius satisfies
\[
                                 B>48/25=1.92 .
\]
This restriction holds for every admissible source distribution, even if the carrier phase density cap is removed and physical pulses are granted arbitrary signed coefficients subject to the stated exponential budgets. The same criterion [attains 1.97](green-radius-197.md). The lower bound is for the criterion using the first pair of cuts and the Gaussian switch; it does not bound every positive-square WT repair.

Let \(1<B<2\), \(\delta=2-B\), let \(A\) be the smallest point of the support of the positive node distribution, and write \(b\) for the retained length of the first cut, \(\rho\) for its height and \(y\) for the carrier frequency. For every source point \(v\ge A\) the left-of-source Green kernel at \(u\le A\) is
\[
            k_u(v)=2\operatorname{atanh}\frac{s-v}{s-u}.
\]
The series of \(\operatorname{atanh} t\) has positive coefficients. Comparing \(u=A\) and \(u=-e\) therefore yields \(G(A)\ge(s+e)g/(s-A)\), with \(g=G(-e)\). A possible infinite diagonal value only strengthens the inequality; the required budgets imply finiteness. Hence \(L\ge G(A)-g\ge(A+e)g/(s-A)\). We use \(e>\delta\) and \(g>\tau>\rho\delta\) from the omitted-tail and Gaussian-switch requirements.

Put \(x=B-X>0\), \(z=X-A>0\), \(c=b/\rho\), \(l=y/\rho\). The three necessary inequalities reduce to
\[
       \delta(2-x)<z\min\{1-x-z,\ c z,\ l x\}.                       \tag{1}
\]
For the first, use \(\rho(A-1)>G(A)-g>\rho\delta(A+\delta)/z\), then substitute \(A=2-\delta-x-z\). For the second, \(b(X-u_1)>\tau+L>\rho\delta(X+\delta)/z\), since \(s<X\); here \(u_1>A\) and \(X+\delta=2-x\). For the third, the coarse-tilt condition gives \(L/\rho<X-1-I(X)/\rho\). Since \(X>H\), \(I(X)/\rho\ge(1-x/(B-H))^2\). Combining this with \(L/\rho>\delta(A+\delta)/z\) implies
\[
     \frac{\delta(2-x)}{z}
       < x\left(\frac2{B-H}-1\right)-\frac{x^2}{(B-H)^2}
       < l x .
\]
For the last inequality the Gaussian rate criterion gives \((B-H)(\rho+y)>2(\rho+\zeta)>2\rho\).

The physical inequality alone, upon replacing \(s\) by \(B\), gives \(2\delta<(B-A)(1-(B-A))\), hence already \(B>15/8\) without a cut-height or Gaussian-variance restriction.

## Exact maximization

For bounds \(0<c<1\) and \(c(1+l)\le l\), the supremum of the right side of (1) divided by \(2-x\), over \(x,z>0,\ x+z<1\), equals
\[
                  \frac{c l^2}{(l(1+c)+c)(2l(1+c)+c)}.               \tag{2}
\]
For fixed \(x\), let \(z_0=(1-x)/(1+c)\). Without the \(lx\) constraint, the maximum of \(z\min(1-x-z,cz)\) occurs at \(z_0\), since \(z_0\ge(1-x)/2\). If \(lx<cz_0\), the maximum instead occurs at \(z_1=1-x-lx>z_0\), where the constant and decreasing bounds meet. The transition is \(x_0=c/[l(1+c)+c]\). On the upper interval the objective is \(c(1-x)^2/[(1+c)^2(2-x)]\), which decreases. Below \(x_0\) it is \(lx[1-(1+l)x]/(2-x)\), with derivative of the sign of \(2-4(1+l)x+(1+l)x^2\). This is positive through \(x_0\), since the hypothesis gives \(x_0\le1/[2(1+l)]\). The common value at \(x_0\) is (2).

To bound the two parameters, let \(v_1,v_2\) be the first and second positive solutions beyond \(2\pi\) of \(\log(v/\sin v)+1-v\cot v=0\). They belong to \((7.46,7.47)\) and \((13.87,13.89)\), respectively. These brackets follow from the negative and positive endpoint signs and the monotonicity of the exponential equation on each positive lobe. On the first bracket \(0.923<\sin v<0.928\), and on the second \(\sin v>0.96\). All these scalar bounds follow from Taylor's formula for sine and cosine through degree 96 with error \(14^{97}/97!\) and the logarithm series with 64 terms recorded in the radius upper proof. The endpoints have logarithmic-equation sign margins greater than \(0.01\). Thus \(\rho=\log(v_1/\sin v_1)>2.08\), \(y=v_1<7.5\), and the second height \(\rho_2=\log(v_2/\sin v_2)<2.68\). For a single-cut contour \(b<\rho_2-\rho\), giving \(c<29/100\) and \(l<15/4\). The objective in (1) increases pointwise with either parameter, so insert these two rational upper bounds into (2). Its value is strictly below \(2/25\). Consequently \(\delta<2/25\), proving the theorem.

## Antipodal phases

Independently of this obstruction, the sufficient density bound for the two real pulse lists in the Green construction can be doubled to **any density strictly below \(y/\pi\)**. Round quantiles for the real list to \(yt\in\pi\mathbb Z\) and for the imaginary list to \(yt\in\pi/2+\pi\mathbb Z\). Each rounding error in physical location is at most \(\pi/(2y)\), so the original gap argument works with a minimum separation \((D^{-1}-\pi/y)|i-j|\) for a density cap \(D<y/\pi\). At real nodes the carrier takes the values \(\pm1\) and at imaginary nodes it takes the values \(\pm i\). Dividing the required real or imaginary coefficient by that actual carrier again gives a real physical mass. All norm estimates use absolute masses, hence are unchanged. This extension applies to the scalar density optimization as well. The proof of (1) uses neither the old nor the doubled density bound.
