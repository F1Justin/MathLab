# A second two-dimensional zero law inside the constant part of the Lambert layer

Use the physical coordinates \(x=-s_\kappa a\) at a fixed cutoff \(j\ge6\). With the [polynomial-pair notation](oscillating-polynomial-pair.md), put
\[
 \mathcal U=\{a\in\mathbb C:\Re W_0(-a)<-b\},\qquad
 E_\eta=e^{-b(\eta+1)},\qquad D=s_\kappa Y(p)/(pX'(p)).
\]
The first Lambert-scale limiting measure vanishes inside \(\mathcal U\). The underlying finite-shape zero law there has two additional explicit scales. Denote by \(\widehat\mu_\kappa\) the pushforward of the fixed-shape limiting zero probability under \(x\mapsto-x/s_\kappa\). The following convergences are vague on \(\mathcal U\).

* Along shapes with \(\sin(\arg D)\to s\), the measures \((\eta/E_\eta)\widehat\mu_\kappa\) converge to the real-axis measure \(j|s|\,da/\pi\), restricted to \(\mathcal U\).
* Along shapes with \(\eta\,\Im D/E_\eta^2\to q\in\mathbb R\), one has
\[
       \frac{\eta}{E_\eta^2}\widehat\mu_\kappa
           \longrightarrow
        \frac{j}{2\pi}\Delta_a
                   \left|\Im\big(q a+\sin\varphi\,a^2\big)\right| .
 \tag{1}
\]
Every real parameter \(q\) occurs. The support in (1) consists of the portions in \(\mathcal U\) of the real axis and the vertical line \(\Re a=-q/(2\sin\varphi)\). The real density is \((j/\pi)|q+2a\sin\varphi|\); on the vertical line, parametrized by its imaginary coordinate \(y\), the density is \((2j/\pi)\sin\varphi\,|y|\). Thus the nonreal part of the interior secondary limit can occupy any vertical line meeting this open complex region.

On each compact subset of \(\mathcal U\), the strict radial Lambert gap and the [full root classification](large-shape-complex-edge.md) leave precisely the upper and lower polynomial branches as the two candidates for smallest root. These are \(\psi(a)\) and \(\widetilde\psi(a)=\overline{\psi(\bar a)}\). Define \(g(a)=\log(\psi(a)/p)\) from \(g(0)=0\) on a fixed disk and the real-coefficient holomorphic function
\[
      H_\eta(a)=\frac{g(a)-\overline{g(\bar a)}}{2i}
         =(\Im D)a+\Im(D^2 T)a^2+O_j(E_\eta^3/\eta).
\]
The [second-order inverse expansion](oscillating-polynomial-pair.md) is uniform on every such disk. The root-modulus potential is the harmonic half-sum of the two log potentials plus \(j|\Im H_\eta|\). Thus on each compact interior subdomain its Riesz measure is exactly \((j/(2\pi))\Delta |\Im H_\eta|\). The constants from \(p,\bar p\) have equal moduli and drop out.

Now \(\eta |D|/E_\eta\to1,\ |T|=O_j(\eta)\), which gives the first limit by local uniform convergence of the rescaled holomorphic functions to \(sa\). In the second regime \(\sin(\arg D)=O_j(E_\eta)\), so \(\eta\,\Im(D^2T)/E_\eta^2\to\sin\varphi\). The same local uniform convergence and distributional differentiation give (1). Attainment of every \(q\) follows from the phase crossings of the [optimal mass calculation](oscillating-polynomial-pair.md). Writing \(a=x+iy\) gives \(\Im(q a+\sin\varphi\,a^2)=y(q+2x\sin\varphi)\). The jump of the absolute harmonic function is twice the gradient magnitude on its regular level lines. Their intersection has no atom and the stated linear density vanishes there.

The limits also apply to genuine physical rows in the order \(n\to\infty\) first: every fixed-shape test with compact support here passes by [the row measure theorem](fixed-cutoff-zero-measure.md). For tests supported away from the real axis only genuinely nonreal row roots contribute. These are local statements inside \(\mathcal U\); the outer Lambert boundary has its separate first-order mass.
