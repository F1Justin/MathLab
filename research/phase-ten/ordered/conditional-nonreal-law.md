# The conditional distribution of the genuine nonreal Gamma roots

Fix \(j\ge6\), \(m=j-1\), \(b=1-\cos(2\pi/m)\), and \(v_b\in(0,\pi/2)\) defined by \(v_b\cot v_b=b\). Set \(\eta=X^{-1}(\kappa)\), \(s_\kappa=X'(\eta)e^{-\eta}\). Give each nonreal root \(x\) of the physical \((n,j,\kappa)\)-row its multiplicity and choose uniformly among them. In the order \(n\to\infty\), then \(\kappa\to\infty\), the scaled root \(x/s_\kappa\) converges weakly to
\[
              (-b+iV)e^{-b+iV},\qquad V\sim{\rm Uniform}(-v_b,v_b).
 \tag{1}
\]
Precisely, for each bounded continuous \(f\) of the scaled root, the upper limit over \(n\) of the absolute discrepancy between the empirical nonreal average and the expectation in (1) tends to zero with shape. For all sufficiently large fixed shapes, all sufficiently large rows have nonreal roots by the fixed-shape lower bound. The same conditional law follows for the nonreal restriction of the fixed-shape zero measures.

Put \(d_n=\lfloor n/j\rfloor\), and assign unnormalized mass \(\eta/d_n\) at each such scaled root. For any continuous compactly supported test \(g\) on \(\mathbb C\setminus\mathbb R\), the restriction to nonreal roots is redundant on its support. The [physical fixed-shape row limit](fixed-cutoff-zero-measure.md), followed by the [scaled rare-layer convergence](large-shape-complex-edge.md), therefore gives
\[
  \lim_{\kappa\to\infty}\lim_{n\to\infty}
      \frac{\eta}{d_n}\sum_{\Im x\ne0}g(x/s_\kappa)
        =\frac{j}{2\pi}\int_{-v_b}^{v_b}
                    g((-b+iv)e^{-b+iv})\,dv .
\]
The [sharp physical nonreal fraction](sharp-nonreal-fraction.md) states that the iterated lower and upper total masses on the left converge to \(jv_b/\pi\). This is exactly the total mass on the right, since only \(v=-v_b,0,v_b\) give real arc points. To pass to a bounded continuous test, choose a continuous \(0\le g\le1\) compactly supported away from the real axis and containing all but an arbitrary prescribed mass of that arc. The test \(gf\) passes to the iterated limit by the preceding equality. The remaining error is bounded by \(\lVert f\rVert_\infty\) times the difference between the total mass and the \(g\)-mass, whose iterated upper bound can be made arbitrarily small. This proves convergence as finite measures, including tightness away from infinity and the real axis. Division by their positive total mass gives (1). The argument for the limiting fixed-shape measures uses the same local convergence and the same sharp mass.

In particular, the limiting conditional absolute value is \(e^{-b}\sqrt{b^2+V^2}\). Its distribution function between \(b e^{-b}\) and \(e^{-b}\sqrt{b^2+v_b^2}\) is
\[
             \frac{\sqrt{e^{2b}r^2-b^2}}{v_b}.
\]
No mass stays on a second scale after conditioning on an actual nonreal root.
