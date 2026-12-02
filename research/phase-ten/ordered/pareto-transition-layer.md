# The two sides of the Pareto threshold for Gamma zeros

For \(S_j\) in the [typical large-shape law](high-cutoff-global-real-law.md) write \(T_j=-j^{-1}\log|S_j|\), and denote its distribution function by \(F_j\). The Pareto limit has lower endpoint 1. Its finite-cutoff boundary has two scales:
\[
 \begin{aligned}
    \lim_{j\to\infty}j F_j(a)
       &=\frac{e^{a-1}}{1-e^{a-1}} &&(a<1),\\
    \lim_{j\to\infty}\sqrt j\,F_j(1+z/\sqrt j)
       &=z+\frac{\phi(z)}{\Phi(z)} &&(z\in\mathbb R),
 \end{aligned}                                                         \tag{1}
\]
where \(\phi,\Phi\) are the standard Gaussian density and distribution function. At the limiting endpoint itself the true mass to the left is asymptotic to \(\sqrt{2/(\pi j)}\).

Use the radial parameter \(r\), tilted expectation \(\mu\), variance \(\sigma^2\) and first negative angle \(\theta\) of the global theorem. At \(a_j(r)=j^{-1}\log|Y_j(r e^{i\theta})|\) its exact formula reads \(F_j(a_j(r))=1-j\theta/\pi\). The angular estimates there give, uniformly for large \(j\),
\[
   \theta=\pi/\mu+O(\sigma^2/\mu^3),\qquad
   j a_j(r)=\log Y_j(r)+O(\sigma^2/\mu^2).                            \tag{2}
\]
The first bound integrates \(|\gamma'(t)-\mu|\le2\sigma^2|t|\) to the angle \(\theta\le2\pi/\mu\). The second follows from \(1-|\varphi(\theta)|^2\le\sigma^2\theta^2\). The map \(a_j(r)\) is strictly increasing.

First choose \(r=bj\) with fixed \(0<b<1\). The masses of \(K-j=l\) relative to \(l=0\) are \(\prod_{u=1}^l bj/(j+u)\), bounded by \(b^l\) and converging to \(b^l\). Dominated convergence through the second moment gives \(\mu=j+b/(1-b)+o(1)\), \(\sigma^2=O_b(1)\), and \(Y_j(bj)=(bj)^j(j!)^{-1}((1-b)^{-1}+o(1))\). Stirling's formula and (2) yield \(a_j(bj)\to1+\log b\), \(j F_j(a_j(bj))\to b/(1-b)\). Squeezing between fixed values of \(b\) on either side of \(e^{a-1}\) gives the first line of (1).

Next let \(r=j+z\sqrt j\), \(z\) fixed, and take \(P\) Poisson with mean \(r\). Its normal limit gives \(\Pr(P\ge j)\to\Phi(z)>0\), and Stirling at \(j\) gives \(\sqrt j\,\Pr(P=j)\to\phi(z)\). For example the former follows by expanding its standardized characteristic function \(\exp(r(e^{it/\sqrt r}-1-it/\sqrt r))\to e^{-t^2/2}\). Thus
\[
   \mu=r+j\frac{\Pr(P=j)}{\Pr(P\ge j)}
        =j+\sqrt j\,\big(z+\phi(z)/\Phi(z)+o(1)\big),\qquad
   \log Y_j(r)=r+\log\Pr(P\ge j)=j+z\sqrt j+O_z(1).
\]
Using \(\sigma^2\le\mu\) in (2) gives \(\sqrt j\big(a_j(r)-1\big)\to z\) and \(\sqrt j\,F_j(a_j(r))\to z+\phi(z)/\Phi(z)\). Monotonicity and continuity of this last expression allow the same squeeze at \(z\pm\epsilon\), giving the second line for the stated marks.
