# The typical large-shape law and its two real ends at every fixed cutoff

Fix \(j\ge2\) and put \(m=j-1\), \(Y(w)=e^w-\sum_{k=0}^m w^k/k!\). If \(Z_\kappa\) has the fixed-shape limiting Gamma zero law in the physical marking, then \(Z_\kappa/\kappa\) converges weakly as \(\kappa\to\infty\) to the probability measure
\[
     \nu_j=-\frac{j}{2\pi}\Delta_s\log h_j(s),\qquad
     h_j(s)=\min\{|w|:Y(w)=1/s\},\quad s\ne0 .
\]
The potential has its locally integrable continuation at zero. For this law, all sufficiently small nonzero zeros in the support and all sufficiently distant ones lie on the **negative real** axis. With \(L=\log(1/r)\) and \(u=(j!/R)^{1/j}\), its two radial tails are
\[
 \begin{aligned}
  \nu_j\{0<|s|\le r\}
    &=\frac{j}{\pi}\arctan(\pi/L)+O_j(rL^{j-2}) &&(r\downarrow0),\\
  \nu_j\{|s|>R\}
    &=\frac{\sin(\pi/j)}{\pi(j+1)}\,u+O_j(u^2) &&(R\to\infty).
 \end{aligned}
\]
The whole asymptotic series in inverse powers of \(L\) at the inner end is therefore the same for all cutoffs after division by \(j\). These are iterated limits of the Gamma rows. The [rare-shape scale](all-cutoff-large-shape-scales.md) describes the additional mass that accumulates at exponentially smaller physical radii before taking the shape limit.

## A limiting Riesz measure

At \(x=\kappa s\) the normalized denominator tends locally uniformly in \((w,s)\) to \(1-sY(w)\). For \(s\ne0\) its minimum-zero radius is finite: the exponential minus a nonconstant polynomial cannot omit \(1/s\), by the entire-logarithm and negative-ray growth argument in the [fixed-cutoff proof](fixed-cutoff-zero-measure.md). It is positive. Local disk exclusion and Rouché root persistence show that the finite-shape minimum radii converge to \(h_j\) uniformly on each compact subset of the punctured plane (apply the argument to any sequence of marks converging in that compact set). Distributional convergence of their logarithmic Laplacians follows there.

At infinity, the local form \(Y(w)=w^j(1+w/(j+1)+O(w^2))/j!\) gives \(h_j(s)\sim(j!/|s|)^{1/j}\) uniformly in phase. At zero, uniformly in \(\phi=\arg s\), there is a root \(w=L-i\phi+O_j(r L^m)\). Indeed \(e^w=s^{-1}(1+s\sum_{k=0}^m w^k/k!)\), and the map \(w\mapsto L-i\phi+\log(1+s\sum_{k=0}^m w^k/k!)\) sends a disk of radius \(C_j rL^m\) to itself with derivative \(O_j(rL^{m-1})\). Every minimum root consequently has \(|w|\le L+O(1/L)\), and satisfies \(\Re w=L+O_j(rL^m)\) by the same modulus identity. In particular \(h_j\sim L\). The subharmonic potential \(-j\log h_j\), locally bounded above near zero, extends with value \(-\infty\) there. The circular mean is \(-j\log\log(1/r)+o(1)\) at zero and \(\log r-\log(j!)+o(1)\) at infinity. By convexity in \(\log r\) its limiting slopes are zero and one. Thus its Riesz measure has no atom at zero and has total mass one. Vague convergence off zero to a measure of total mass one implies weak convergence of the probability measures on the plane.

## The two competing branches

For small \(r\), each minimizing branch has \(|\Im w|\le\pi+o(1)\): square the bound \(|w|\le|L-i\phi|+O_j(rL^m)\) and use its real-part estimate. Hence the only possible additional competitor to the principal branch occurs near \(\phi=\pm\pi\). In a fixed neighborhood there, use the same contraction at both centers \(L+i(2\pi k-\phi)\), with the appropriate adjacent \(k\). Their corrections and their first angular derivatives are \(O_j(rL^m)\), by differentiating the fixed-point equation. The difference of their squared moduli has derivative of absolute value \(4\pi+O_j(rL^{m+1})\), and vanishes exactly at the negative real marking by conjugation. This proves that their tie occurs only on that ray and is transverse. The root with positive imaginary part there is \(w_+(r)=L+i\pi+O_j(rL^m)\). Differentiation with respect to \(L\) also gives correction \(O_j(rL^m)\), so \(\arg w_+(r)\) increases from zero with \(r\) on this end.

At large \(R\) write \(s=R e^{i\phi}\). The \(j\) small roots are
\[
    w_l=u\zeta_l\left(1-\frac{u\zeta_l}{j(j+1)}+O_j(u^2)\right),
        \qquad \zeta_l=e^{i(2\pi l-\phi)/j}.
\]
The remainder and its angular derivative are uniform by the analytic inverse at zero of \(w(j!Y(w)/w^j)^{1/j}\). All other roots stay outside a fixed disk. Away from the negative ray the largest real part of \(\zeta_l\) is unique, selecting the least modulus to first order. Near the ray the two maximal real parts cross with nonzero derivative (their difference has derivative magnitude \(2\sin(\pi/j)/j\) there), and the other candidates are separated if present. The error in the scaled modulus comparison is \(O_j(u)\) in value and angular derivative. Thus conjugation again makes the negative real axis the unique tie. Its upper root has angle \(\theta=\pi/j-u\sin(\pi/j)/[j(j+1)]+O_j(u^2)\), increasing to \(\pi/j\) with \(R\).

On both rays the two-branch Laplacian density is \((j/\pi)|d\arg w_+|\), by the jump of the normal derivative of the smaller log modulus, or the Cauchy–Riemann equations as in the fixed-cutoff proof. Integrating at zero and infinity gives the two asserted tails.
