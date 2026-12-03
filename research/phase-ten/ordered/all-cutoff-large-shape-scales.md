# A logarithmic boundary layer of Gamma zeros at every fixed threshold

Fix \(j\ge2\), write \(m=j-1\), \(X(w)=\sum_{h=1}^m w^h/h!\), \(Y(w)=e^w-1-X(w)\), and let \(\eta>0\) be the solution of \(X(\eta)=\kappa\). Let \(Z_\kappa\) have the [limiting zero measure](fixed-cutoff-zero-measure.md) in the **physical** partition marking. The row limit is taken at each fixed shape first. As \(\kappa\to\infty\),
\[
 \eta\Pr(|Z_\kappa|\le e^{-\beta\eta})
   \longrightarrow
    \begin{cases}
       j/\beta,&0<\beta<1,\\
       0,&\beta>1 .
    \end{cases}                                                        \tag{1}
\]
In particular the rescaled measures \(\eta\,\Pr(-\log|Z_\kappa|/\eta\in d\beta)\) converge vaguely on \((0,\infty)\) to
\[
          \frac{j}{\beta^2}\mathbf1_{0<\beta<1}\,d\beta+j\delta_1 .
\]
The point mass is on the rescaled logarithmic axis. Its depth is \(\eta\sim(m!\kappa)^{1/m}\); the corresponding fraction of the original zeros in a shrinking relative neighborhood in this logarithmic coordinate is described by taking a fixed neighborhood first, then shrinking it. No restriction on the arguments of the complex zeros is needed.

There is also an intermediate law. For **every** \(L\to\infty\) with \(L=o(\eta)\) and every fixed \(t>0\),
\[
                  L\Pr(|Z_\kappa|\le\kappa e^{-tL})\longrightarrow j/t .
                                                                         \tag{2}
\]
For example \((\log\kappa)\Pr(|Z_\kappa|\le r)\to j\) for each fixed physical radius \(r>0\), using \(L=\log(\kappa/r)\), \(t=1\). The results recover the exponential tail fraction at threshold two and extend it to every fixed cutoff.

## Radial averaging

Let \(r_\kappa(x)\) denote the smallest modulus of a root of \(\kappa-X(w)-xY(w)=0\). Its value at \(x=0\) is \(\eta\) by the positive coefficients and the positive root. The exact radial mean identity for its Laplacian is
\[
 J_\kappa(R):=\mathbb E[\log^+(R/|Z_\kappa|)]
 = j\left[\log\eta-\frac{1}{2\pi}\int_{-\pi}^{\pi}
                     \log r_\kappa(Re^{i\phi})\,d\phi\right].           \tag{3}
\]
This is Jensen's formula for the continuous subharmonic potential \(-j\log r_\kappa\) with Riesz measure equal to the limiting zero probability. It also follows by integrating the Riesz measure over disks and then integrating the radius with weight \(dR/R\). It does not assume a real limiting support. As a function of \(\log R\), \(J\) is convex with its one-sided derivatives giving the probabilities of \(|Z|<R\) and \(|Z|\le R\).

At \(R=e^{-\beta\eta}\) the minimum root satisfies, uniformly in \(\phi\),
\[
    r_\kappa(Re^{i\phi})/\eta\longrightarrow\min(1,\beta)
                 \quad(\beta>0,\ \beta\ne1).                          \tag{4}
\]
Indeed for any fixed sufficiently small \(h>0\), on \(|w|\le(\min(1,\beta)-h)\eta\), \(|X(w)|/\kappa\le (\min(1,\beta)-h)^m+o(1)<1\), while \(|xY(w)|/\kappa=o(1)\). For \(\beta>1\) the simple root near \(\eta\) persists on circles \(|w-\eta|=h\eta\) for arbitrarily small \(h<\beta-1\): in the variable \(w/\eta\) the polynomial \(1-X(w)/\kappa\) tends to \(1-(w/\eta)^m\) and the exponential perturbation tends to zero there. For \(0<\beta<1\), write
\[
   w=\beta\eta+\log[\kappa(1-\beta^m)]-i\phi+v .
\]
On any fixed circle \(|v|=h<1\), the denominator divided by \(\kappa\) is \((1-\beta^m)(1-e^v)+o(1)\), uniformly in \(\phi\), since \(X(w)/\kappa\to\beta^m\) and \(x e^w/\kappa=(1-\beta^m)e^v\). Rouché supplies the desired upper bound in (4).

It follows that the convex functions \(\beta\mapsto J_\kappa(e^{-\beta\eta})\) converge to \(j\max(0,-\log\beta)\); at 1 use monotonicity and the limits on both sides. At each differentiability point of the limit, the two one-sided derivatives of the convex functions converge to its derivative, by bounding them between the two neighboring secant slopes. This proves (1) for open or closed disks. Differences of the tail counts give vague convergence and the jump \(j\) at depth one. Formula (1) need not specify the count at the jump itself.

For (2), set \(x=\kappa e^{-tL+i\phi}\). On \(|w|\le(t-h)L\) with \(0<h<t\), one has \(|X(w)|/\kappa=o(1)\), \(|xY(w)|/\kappa=o(1)\). For the upper bound put \(w=tL-i\phi+v\), \(|v|=h<1\). Uniformly in \(\phi\) the denominator divided by \(\kappa\) tends there to \(1-e^v\). In detail \(X(w)/\kappa=O((1+L)^m/\kappa)=o(1)\), and \(e^{-tL}(1+|X(w)|)=o(1)\). Thus the minimum modulus is asymptotic to \(tL\), uniformly in phase. Subtract the constant \(j\log(\eta/L)\) in (3) and apply the same convex secant argument to the limit \(-j\log t\). This proves (2).
