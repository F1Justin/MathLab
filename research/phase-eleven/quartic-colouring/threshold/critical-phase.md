# The nonreal region detected by angular competition at the critical threshold

Let \(P_{n,j}(t)\) count set partitions by the number of blocks of size at least \(j\). Put \(r=W(n)\), so \(r e^r=n\). Suppose \(j/r^{3/2}\to b>0\) and \(j/r\bmod1\to\alpha\) on the unit circle. Write \(\beta=\|\alpha\|\in[0,1/2]\).

**Theorem.** If \(b^2<\beta(1-\beta)\), then every sufficiently late row \(P_{n,j}\) has nonreal zeros. If \(0<\beta<1/2\), it has at least \(c n/r^2\) simple nonreal zeros, with the same local analytic-arc and spacing conclusions as the [two-saddle theorem for one chosen phase at each \(b\)](../../../../papers/editions/growing-blocks/growing-blocks.tex). This assertion includes coincidences between different first-crossing locations in the infinite-amplitude limit. At \(\beta=1/2\) a derivative separates the two secondary periods and gives at least \(c n/r^3\) nonreal zeros counted with multiplicity.

Conversely, when \(b^2\ge\beta(1-\beta)\), no secondary period can match the central period in the limiting angular problem at any fixed finite mark amplitude. This converse concerns the angular saddle problem. A full real-rootedness assertion below \(b=1/2\) requires additional outer-rank analysis.

## Which secondary can win

For \(a>0\) and \(|\psi|<\pi\), write \(\Phi_a(\psi)=\Re(Z+Z^2/2)\), where \(Z=W_0(ae^{i\psi})\) is the principal Lambert branch. Use even continuation across the two banks and period \(2\pi\). At angular coordinate \(\omega=2\pi x\) the limiting heights are
\[
                    H_h=-2\pi^2 h^2+b^{-2}\Phi_a(2\pi(x+\alpha h)),
                    \qquad h\in\mathbb Z .
\]
These are the heights of the central and secondary periods of the coefficient integral. The central action is normalized by subtracting the common value \(\Phi_a(0)/b^2\). For \(0<\psi<\pi\), \(-\Phi_a'(\psi)=\Im Z\in(0,\psi)\). Hence the advantage of any secondary over the central period in the Lambert terms is strictly smaller than the advantage given by the quadratic loss \(\psi^2/2\), whenever its absolute principal phase is smaller. On the full circle the largest possible quadratic advantage of period \(h\), in units of \(2\pi^2\), is \(\beta_h(1-\beta_h)\), where \(\beta_h=\|\alpha h\|\). The maximum of \(x^2-\|x+\alpha h\|^2\) on \([-1/2,1/2]\) occurs at a bank \(x=\pm1/2\) by evaluating its affine pieces.

As \(\beta_h\le\min(|h|\beta,1/2)\), one has
\[
                       \beta_h(1-\beta_h)\le |h|\beta(1-\beta).
 \tag{1}
\]
If \(|h|\beta\le1/2\), apply monotonicity and \( |h|\beta(1-|h|\beta)\le |h|\beta(1-\beta)\). If \(|h|\beta\ge1/2\), the right side is at least \(1/4\). Thus the penalties \(b^2h^2\) give a strict central advantage at every finite \(a\) when \(b^2\ge\beta(1-\beta)\). This proves the angular converse, including equality. At \(a=0\) the penalty alone is strict.

## Breaking ties at the first crossing

Take \(0<\beta<1/2\) and \(b^2<\beta(1-\beta)\), and work on \(0<x<1/2\). For \(h>0\) with \(\beta_h>0\), the better of the two periods \(\pm h\) in the quadratic limit uses the shift \(-\beta_h\). Indeed \(|x-\beta_h|\) is strictly smaller than the principal distance from \(x+\beta_h\) for \(0<\beta_h<1/2\). When \(\beta_h=1/2\) the two phases coincide. The cost of the better period in units of \(2\pi^2/b^2\) is \(b^2h^2+(x-\beta_h)^2\). Its first crossing with \(x^2\) occurs at
\[
                         x_h=\tfrac12(\beta_h+b^2h^2/\beta_h).
 \tag{2}
\]
The central period starts strictly above all secondary periods at \(x=0\), and \(x_1<1/2\). Only finitely many periods can reach the central height in this range. For a period with \(\beta_h=1/2\), we have \(h\ge2\) and \(\beta\ge1/(2h)\), so \(x_h-x_1=1/4-\beta/2+b^2(h^2-1/(2\beta))>0\).

For large \(a\), put \(w=W_0(a)\). Uniformly for \(|\psi|\le\pi\), on the two banks where needed,
\[
                \Phi_a(\psi)-\Phi_a(0)
                      =-\tfrac12(1-w^{-1})\psi^2+O(w^{-2}).
 \tag{3}
\]
To verify this, write \(Z=X+iY\). As \(a\to\infty\), \(X\to\infty\) uniformly because \(|Y|\le\pi\) and \(a=e^X|Z|\). From \(X+\log|Z|=w+\log w\) one first obtains \(X=w+O(w^{-2})\), using the mean value theorem and \(\tfrac12\log(1+Y^2/X^2)=O(X^{-2})\). Now \(Y+\arctan(Y/X)=\psi\) gives \(Y=(1-w^{-1})\psi+O(w^{-2})\). Integrating \(\Phi_a'=-Y\) proves (3) and the corresponding first-derivative estimate on the open banks.

For each period achieving the minimum of (2), its actual height difference with the central period has positive \(x\)-derivative near the crossing. By (3) the displaced crossing is
\[
                       x_h+\frac{b^2h^2}{2\beta_h w}+O(w^{-2}).
 \tag{4}
\]
Among equal \(x_h\)'s, equality of the coefficients \(b^2h^2/(2\beta_h)\) would force equality of \(\beta_h\) by (2) and hence equality of \(h\). At a single sufficiently large fixed \(a\) one period consequently crosses first, strictly above all the other secondary periods at its crossing with the central one. Periods that already trailed at the quadratic crossing still trail by continuity and the quadratic \(h^2\) penalties. The leading phases are away from their cuts, because the winning phase is \(2\pi(x-\beta_h)\) with \(x,\beta_h\in(0,1/2)\). The crossing is therefore transverse, nonreal in the mark plane, and is an exact instance of the two-saddle Gaussian and Rouché argument in the published critical-scale proof. Its argument applies with this winning period in place of period 1 and gives the stated \(c n/r^2\) count of simple zeros.

## The half-integer phase

Now let \(\beta=1/2\), so \(b<1/2\). For a nonnegative integer \(k\), the \(k\)-th derivative with respect to \(t\) has the coefficient representation, up to a positive constant,
\[
   [z^m]\,H_j(z)^k\exp(e^z-1+x B_j(z)),\qquad
   x=t-1,\quad m=n-jk,\quad
   B_j(z)=z^jH_j(z)/j!,\quad H_j(z)=\sum_{\ell\ge0}\frac{j!z^\ell}{(j+\ell)!}.
 \tag{5}
\]
The unmarked saddle \(s\) is characterized by \(s e^s+k\nu(s)=m\), with \(\nu(s)=sH_j'(s)/H_j(s)\). Besides \(k=0\), for which \(s=r\), choose \(k\) closest to
\[
                    \frac{n-s_*e^{s_*}}{j+\nu(s_*)},
                    \qquad s_*=r-\log r .
\]
For large \(r\) this is strictly inside the allowed derivative range, at distance tending to infinity from both ends. At the rounded \(k\), changing \(s\) from \(s_*\) by \(O(jr/n)\) solves the saddle equation, because the residual error is \(O(j)\) and the saddle derivative is \(\asymp n/r\) near \(s_*\). The two values of \(j/s\) differ by \((b+o(1))\log r/\sqrt r\). Choose the derivative from these two for which \(\alpha_s=j/s\bmod1\) has larger distance from \(1/2\). Then
\[
 \alpha_s\to1/2,\qquad |\alpha_s-1/2|\gg\log r/\sqrt r,\qquad
 b_s=j/s^{3/2}\to b,\qquad Q_s=e^s/s\gg n/r^3 .                         \tag{6}
\]

Use \(x=aQ_s\zeta/(b_s^2 B_j(s))\) and coefficient contour \(z=s e^{i\theta}\). At period \(\theta_h=2\pi h/s\), put \(v=ij(\theta-\theta_h)\). Subtract the common unmarked real action at \(\theta=0\) and the unmarked imaginary action at \(\theta_h\). For bounded \(h,v,\zeta\), the action divided by \(Q_s\) becomes
\[
              -2\pi^2h^2+b_s^{-2}
                \left(v^2/2+a\zeta e^{2\pi i\alpha_s h+v}\right)
                  +O(s^{-1/2}).                                       \tag{7}
\]
For the Bell factor, Taylor expansion gives a residual linear term \(O(Q_s/\sqrt s)\) after the saddle term is removed, the indicated quadratic term with relative error \(O(1/s)\), and cubic error \(O(Q_s/\sqrt s)\). For \(H_j\), on \(|z|\le 2s\) each fixed positive-order logarithmic radial derivative is \(O(s/j)\). This follows from the Taylor coefficients of \(H_j-1\) and \(|H_j-1|=O(s/j)\) there. The extra linear term from \(k\log H_j\) cancels against its contribution to \(m\). The remaining local error, including the real loss from \(\theta_h\), is \(O(k(s/j)s^{-2})=O(Q_s/r)\) for the two saddles allowed by (6). The marked factor differs relatively from \(e^{2\pi i\alpha_s h+v}\) by \(O(s^{-3/2})\) since \(H_j(s e^{i\theta})/H_j(s)=1+O((s/j)|\theta|)\). These estimates hold in fixed complex neighborhoods and give (7) with derivatives on smaller neighborhoods.

The remote contour estimates follow by the same Bell loss as in the original proof. On the real contour the new factor has \(|H_j(s e^{i\theta})|^k\le H_j(s)^k\), so it incurs no adverse debit there. On bounded deformed windows (7) supplies the requisite uniform approximation and quadratic curvature. Fix a sufficiently large finite \(a\) for the transverse crossing between the central period and the tied periods \(h=\pm1\) at \(\alpha=1/2\). They are the only leaders in a small disk around the crossing mark. Both secondary phases are away from the cut there. For \(\delta=\alpha_s-1/2\), the difference of their principal complex actions, divided by \(Q_s\) and with the unmarked imaginary constants removed, is
\[
                 4\pi i b_s^{-2}\delta\,W_0(-a\zeta)
                         +O(\delta^2+s^{-1/2}).
 \tag{8}
\]
This uses \(d(W+W^2/2)/d\psi=iW\). The imaginary part of \(W_0(-a\zeta)\) is nonzero at the nonreal crossing in the upper half-plane and stays separated from zero on a smaller disk. By (6) the \(s^{-1/2}\) error is \(o(|\delta|)\). Thus on that disk one secondary is below the other by a real action gap \(\gg Q_s|\delta|\to\infty\), with the sign allowed to vary between rows. The other periods keep a fixed gap in units of \(Q_s\). The two remaining actions converge to the same transverse pair as before. The same Gaussian comparison and Rouché count now apply, yielding \(cQ_s\) simple nonreal zeros of the chosen derivative. A real polynomial has at least as many nonreal zeros counted with multiplicity as any of its derivatives, by Rolle's theorem applied to the real zeros with multiplicities. This proves the half-integer claim.
