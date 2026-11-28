# Nonreal partition roots below the typical Bell block-size threshold

Let \(j/W(n)\to c\in(0,1)\), where \(W(n)e^{W(n)}=n\), and put \(\kappa=\exp(1/c-1)>1\). If \(2\kappa\notin\mathbb Z\), the ordinary large-block partition polynomial \(P_{n,j}(t)\) has at least \(b_c n/j^3\) distinct simple nonreal roots for all sufficiently large \(n\), for some \(b_c>0\). In this range the unmarked small blocks supply the dominant saddle, while the marked large blocks have a different local mean. In particular, for every \(L>0\) and every sufficiently large integer \(j\), there is a failing row \(n>\exp(Lj)\) for that threshold.

## The positive saddle for the unmarked blocks

Let \(A(z)=\sum_{s=1}^{j-1}z^s/s!\), \(B(z)=e^z-1-A(z)\). Then \(P_{n,j}(t)/n!=[z^n]\exp(A+tB)\). Take \(\rho>0\) to be the unique solution of \(\rho A'(\rho)=n\). For any fixed \(v>1\), at \(z=jv\) successive terms of \(z A'(z)\), read backwards from the highest term, have ratios bounded by \(1/v\). Stirling's formula therefore gives
\[
       \frac{\log[(jv)A'(jv)]}{j}\longrightarrow 1+\log v .
\]
Since \(\log n/j\to1/c\), monotonicity and bracketing by fixed \(v\)'s give \(\rho/j\to\kappa\).

Put \(\mu=A(\rho)\), and give \(X\in\{1,\ldots,j-1\}\) probability proportional to \(\rho^s/s!\) at \(s\). Its mean is \(m=n/\mu\). The successive probability ratios of \(j-1-X\) at \(h+1,h\) are \((j-1-h)/\rho\), hence at most a fixed number below one for all large \(n\), and tend to \(1/\kappa\) for each fixed \(h\). Consequently \(j-1-X\) converges with all fixed moments to the geometric law of ratio \(1/\kappa\). In particular \(m=j+O_c(1)\), \(V=\operatorname{Var}X\to\kappa/(\kappa-1)^2>0\), and the centered absolute third moments with a fixed sufficiently small exponential weight are bounded. Define
\[
                   Q=\mu V/m^2\asymp_c n/j^3 .
\]

In \(z=\rho e^{w/m}\), one has uniformly on compact complex \(w\)-disks
\[
 A(z)=\mu e^w\mathbb E e^{w(X-m)/m}
     =\mu e^w+Q w^2 e^w/2+o(Q),\qquad
                    B(z)/B(\rho)\longrightarrow e^{\kappa w}.       \tag{1}
\]
The first assertion is Taylor's expansion with the moment bound just proved. For the second, \(\rho(e^{w/m}-1)\to\kappa w\). Also \(\log\mu/j\to1+\log\kappa<\kappa=\lim\rho/j\), so \(A(\rho)/e^\rho\) tends to zero exponentially in \(j\); on the compact disk \(|A(z)|\le A(\rho)e^{(j/m)|w|}\). Thus subtracting the unmarked block series and one from \(e^z\) does not affect the ratio limit. The holomorphic claims in (1) also hold after any fixed number of derivatives on smaller disks.

Take \(t=Q u/B(\rho)\), and remove from the contour integral the positive factor \(e^\mu\rho^{-n}/(2\pi m)\). The normalized exponent is \(S=A(z)-\mu-\mu w+Q u B(z)/B(\rho)\), since \(n/m=\mu\). By (1)
\[
 S=\mu(e^w-w-1)+Q\{w^2e^w/2+u e^{\kappa w}\}+o(Q)                \tag{2}
\]
locally uniformly in complex \(u,w\). On \(w=iy\), \(|y|\le\pi m\), the two highest masses \(p_{j-1}\) and \(p_{j-2}\) of \(X\) are bounded below by a positive constant depending on \(c\). The identity for the squared modulus of its characteristic function gives
\[
  1-\Re(A(\rho e^{i\theta})/\mu)\ \ge\
  1-|\mathbb E e^{iX\theta}|
       \ \ge\ p_{j-1}p_{j-2}(1-\cos\theta).
\]
Therefore for \(|y|\ge H\) the real loss from the unmarked exponent is at least \(c_1 \mu (H/m)^2\ge c_2 H^2 Q\) on taking \(H\) fixed and \(n\) large; the marked exponent has modulus at most \(Q|u|\) there. Taking \(H\) sufficiently large uniformly controls this region for \(u\) in any given compact set. The length \(O(m)\) has logarithm \(o(Q)\).

## Counting distinct simple nonreal roots

The two-saddle argument can now be read in the [logarithmic-spacing proof](nonreal_zero_spacing.md) with parameters \((\mu,Q,\kappa)\) from (2). For completeness, write \(\lambda=e^{2\pi i\kappa}\). In the remaining bounded vertical segment the leading real heights at \(w_h=2\pi i h\), in units of \(Q\), are
\[
                       -2\pi^2h^2+\Re(u\lambda^h).
\]
Away from small neighborhoods of all these points, the leading loss is of order \(\mu\). The upper bound in each neighborhood is its displayed height plus \(o(1)\): exclude \(|y-2\pi h|\ge m^{-1/2}\) by the unmarked leading loss \(\gg\mu/m\gg Q\), and on the remaining windows use (2). At \(u_*=2\pi^2/(\lambda-1)\), exactly \(h=0,1\) tie. The gap for \(h=-1\) is \(2\pi^2(1+\Re\lambda)>0\); for \(|h|\ge2\) use \(|\lambda^h-1|\le |h||\lambda-1|\). The gaps remain strict on a fixed complex disk about \(u_*\) disjoint from the real axis.

Each of the two contributing saddles moves by \(O(Q/\mu)\), since \(S'/\mu=e^w-1+O(Q/\mu)\). Its exponent differs from the value at \(w_h\) by \(O(Q^2/\mu)=o(Q)\); there \(S''/\mu\to1\). Move each local vertical to the exact stationary point with exponentially negligible connectors. Bounded third derivatives after division by \(\mu\) and Gaussian domination give analytic leading contributions \(a_0,a_1\), each with relative error \(o(1)\), and a combined absolute error \(o(|a_0|+|a_1|)\) after the other regions are included. In the coordinate
\[
          D_n(u)=(\log a_1-\log a_0+2\pi i\mu)/Q
                 \longrightarrow(\lambda-1)u-2\pi^2
\]
the convergence holds with derivatives on smaller disks. The constant imaginary correction comes from \(-\mu w_1\) in (2). The derivative limit is nonzero, so a smaller disk maps injectively and its image contains a fixed disk about zero. In that disk \(a_0+a_1\) vanishes on the imaginary grid of step \(2\pi i/Q\). On circles of radius \(\epsilon/Q\) about such points, \(0<\epsilon<1\) fixed, its modulus is bounded below by a positive constant times \(|a_0|+|a_1|\). Rouché gives one simple zero per circle. The corresponding \(u\)-values stay a fixed distance from the real axis, giving \(\gg_c Q\) distinct simple nonreal zeros. The distance between consecutive zeros in \(u\) on this family is \(2\pi/(Q|\lambda-1|)+o(Q^{-1})\). The real positive scaling \(t=Qu/B(\rho)\) preserves simplicity and nonreality.

Finally fix \(L>0\) and choose \(C>\max(L,1)\) with \(2e^{C-1}\notin\mathbb Z\). For every large integer \(j\), set \(n=\lfloor e^{Cj}\rfloor\). Then \(j/W(n)\to1/C\), the theorem applies, and \(n>e^{Lj}\). Thus if \(n_{\rm last}(j)\) denotes the largest failing row for threshold \(j\), or infinity if unbounded, \(\log n_{\rm last}(j)/j\to\infty\).
