# A second-order upper bound on the largest failing block threshold

Let \(R=W(n)\). For each fixed \(\gamma<3/8\) and all sufficiently large \(n\), every integer threshold
\[
                 j\ge \tfrac12 R^{3/2}-\gamma\sqrt R\log R
\]
gives a set-partition polynomial \(P_{n,j}\) with only simple negative roots. In particular the largest failing threshold \(J_n\), whenever it exists, satisfies
\[
        \liminf_{n\to\infty}
        \frac{\tfrac12R^{3/2}-J_n}{\sqrt R\log R}\ \ge\ 3/8 .
\]
This is a one-sided second-order estimate; the [critical counterexample theorem](critical_variational_counterexample.md) locates failures on the leading \(R^{3/2}\) scale.

The [endpoint proof](critical_endpoint_outer.md) already treats \(j\ge R^{3/2}/2\), so it suffices to take \(0<\gamma<3/8\). All sequences newly admitted have \(j/R^{3/2}\to1/2\). The [critical inner theorem](critical_lambert_inner.md) was proved for every sequence with this limiting ratio, including convergence from below. In the outer-circle argument, the only remaining regime has \(s/R\to1,\ d\to0,\ kd\to\infty\), with \(s\) the real coefficient saddle and \(d=(j+\nu(s))^2/\sigma^2\). All interpolation, period-loss and phase estimates of the endpoint proof in this regime use only \(j/R^{3/2}\to1/2\). The one use of the exact lower bound \(j^2\ge R^3/4\) is the margin in its (3). We establish that margin below.

Put \(t=R-s\ge0,\ \rho=(kd)^{-1},\ L=\log R,\ K=d+\psi'(k+1)\). We claim that for a constant \(c_\gamma>0\)
\[
       4K\sigma^2/s^3\ge 1+c_\gamma(\rho+t/R+L/R).                \tag{1}
\]
The assumptions give \(t=o(R)\), \(\rho=o(1)\), \(k\to\infty\), \(\nu(s)>0\) and \(\psi'(k+1)/d=(1+o(1))\rho\). Using \((R/s)^3\ge1+3t/R\) and \(4j^2/R^3\ge1-4\gamma L/R\) yields
\[
  4K\sigma^2/s^3
  \ \ge\ 1+(1-o(1))\rho+(3-o(1))t/R-4\gamma L/R.                 \tag{2}
\]
In addition
\[
       \rho=\frac{\sigma^2}{k(j+\nu(s))^2}
            \ \ge\ c\,e^{-t}/\sqrt R.
\]
Indeed \(\sigma^2\ge s(1+s)e^s\gg R n e^{-t}\), \(k\le n/j\), and \(j\asymp R^{3/2}\). If \(t\le L/2-2\log L\), this gives \(\rho\gg L^2/R\), absorbing the negative term in (2) with a relative margin. Otherwise \(t\ge(1/2-o(1))L\); then \(3t-4\gamma L\gg_\gamma t+L\) since \(4\gamma<3/2\), and the \(\rho\) term is available in full. This proves (1).

Replace \(\Delta\) in the endpoint proof by \(\rho+t/R+L/R\). Its error \(O(R^{-1}+\rho^2)=o(\Delta)\) and \(\Delta/K\to\infty\). Equation (1) now gives the strict exponential separation required in (3)–(5) there and supplies every required outer circle. Joining the inner and outer counts as in the endpoint proof proves the assertion.
