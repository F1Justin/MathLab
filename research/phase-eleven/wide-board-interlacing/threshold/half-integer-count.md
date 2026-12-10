# Critical half-integer phases have \(n/W(n)^2\)-scale nonreal counts

Write \(r=W(n)\) for the positive solution of \(re^r=n\). Suppose \(j/r^{3/2}\to b\in(0,1/2)\) and \(j/r\bmod1\to1/2\). The set-partition polynomial that counts blocks of size at least \(j\) has at least \(c_b n/r^2\) nonreal zeros, counted with multiplicity, for all sufficiently late rows. This improves the [previous half-integer bound](../../quartic-colouring/threshold/critical-phase.md#the-half-integer-phase) by a factor of order \(r\). The count is now at the same scale throughout the strict angular competition region. The argument still uses a derivative of the row and gives the count with multiplicity in this half-integer case.

## A fixed change of saddle

Keep the coefficient formula for the derivative of order \(k\), using \(H_j\), \(\nu(s)\) and \(B_j\) as in the [earlier proof](../../quartic-colouring/threshold/critical-phase.md#the-half-integer-phase). Fix a positive constant \(C\), to be chosen below, and put \(s_*=r-C\). Use \(k=0\) or the integer nearest
\[
                        \frac{n-s_*e^{s_*}}{j+\nu(s_*)}.
\]
For a fixed \(C>0\) the latter is asymptotic to \((1-e^{-C})n/j\) and is an admissible derivative order. Rounding makes the solution of \(se^s+k\nu(s)=n-kj\) differ from \(s_*\) by \(O_C(j/n)\), since the residual is \(O(j)\) and the derivative in \(s\) is asymptotic to \(e^{-C}n\). The two values of \(j/s\) therefore differ by \((bC+o(1))/\sqrt r\). Their fractional phases both converge to \(1/2\). Choose the derivative with the larger separation from \(1/2\). With \(b_s=j/s^{3/2}\), \(\delta=j/s\bmod1-1/2\), and \(Q_s=e^s/s\), we obtain
\[
      |\delta|\ge \frac{b C}{3\sqrt r},\qquad
      b_s\to b,\qquad Q_s\ge (e^{-C}+o(1))\,n/r^2 .
\]

## Uniform control of the tie-breaking error

Use the limiting central and secondary saddle actions in the earlier proof, at a fixed large mark amplitude \(a\) and in a small complex disk about the transverse central–secondary crossing for phase \(1/2\). The competing periods are \(0,\pm1\). On a smaller disk the secondary expression \(W_0(-a\zeta)\) has imaginary part of fixed sign and magnitude at least \(d_b>0\). The main phase-dependent difference of the complex secondary actions, after the purely imaginary unmarked constants are removed and after division by \(Q_s\), is
\[
                       4\pi i b_s^{-2}\delta W_0(-a\zeta)+O_b(\delta^2).
                                                                    \tag{1}
\]

The Bell and marked-factor expansions have \(O_b(s^{-1/2})\) errors and uniform analytic derivative bounds on this disk, with a constant independent of the fixed saddle displacement \(C\). In the angular coordinates \(\theta=(2\pi h)/s+v/(ij)\), the bounds use fixed \(h\), a bounded complex \(v\), and \(b_s\) in a fixed compact interval about \(b\). In the Bell expansion, after the linear part \(i s e^s\theta\) has been removed, the residual linear term in \(v\) and cubic term cost \(O_b(Q_s s^{-1/2})\). Quadratic curvature and the value at the period center are expanded in \(s\) alone. The marked term and its error use only \(j,s\) and the fixed disk.

The separate \(k\log H_j\) term does not affect that constant. Its linear term \(i k\nu(s)\theta\) is removed by the saddle equation. The remaining term is bounded by
\[
          O_b\!\left(k\,\frac{s}{j}|\theta|^2\right)
           =O_b\!\left(k\,\frac{s}{j}s^{-2}\right)
           =Q_s\,O_{b,C}(r^{-2}) .
\]
The first inequality follows by differentiating the Taylor series of \(H_j-1\) on \(|z|\le2s\); fixed positive-order logarithmic radial derivatives are \(O(s/j)\). The same estimates hold on the fixed complex saddle neighborhoods, so the smaller disk also gives derivative estimates by Cauchy's inequality. Thus the normalized error for the actual secondary difference is at most \(D_b r^{-1/2}+o_{b,C}(r^{-1/2})+O_b(\delta^2)\), with finite \(D_b\) independent of \(C\).

Choose \(C\) large enough that the lower bound on \(4\pi b_s^{-2}|\delta\,\Im W_0(-a\zeta)|\) dominates \(2D_b r^{-1/2}\). The \(O_b(\delta^2)\) term is \(o(|\delta|)\) because \(\delta\to0\), even for phases approaching \(1/2\) slowly. The two secondary actions are now separated in real part uniformly on the disk by at least a constant times \(Q_s/\sqrt r\), which tends to infinity. The direction of the separation can depend on \(n\).

The contour bounds from the [critical-scale Gaussian and Rouché proof](../../../../papers/editions/growing-blocks/growing-blocks.tex) apply on these neighborhoods. On the undeformed contour the extra factor has \(|H_j(se^{i\theta})|^k\le H_j(s)^k\). On the bounded deformations its remainder is the one estimated above. All other periods have a fixed limiting gap. The remaining pair converges to the transverse central–secondary pair, so the two-saddle count gives at least \(c Q_s\) simple nonreal zeros of the chosen derivative. Rolle's inequality for a real polynomial and its derivative, with multiplicities, gives at least that many nonreal zeros of the original row. Since \(C\) is independent of \(n\), the desired scale follows.
