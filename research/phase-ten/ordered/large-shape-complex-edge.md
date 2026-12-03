# A complex Gamma boundary layer and a nonreal phase at every cutoff at least six

Let \(j\ge2,\ m=j-1,\ X(w)=\sum_{a=1}^{m}w^a/a!\), \(X(\eta)=\kappa\), and let \(\mu_\kappa\) be the [large-row zero law](fixed-cutoff-zero-measure.md) at physical partition marking. Define
\[
     s_\kappa=X'(\eta)e^{-\eta},\qquad
     b=\begin{cases}+\infty,&m=1,\\1-\cos(2\pi/m),&m\ge2.\end{cases}
\]
Then on the complex plane, in the sense of vague convergence,
\[
 \eta\,\mu_\kappa(s_\kappa\,d\lambda)\ \longrightarrow\
 \nu_j=\frac{j}{2\pi}\Delta_\lambda
                   \max\{\Re W_0(\lambda),-b\}.                        \tag{1}
\]
Here \(W_0\) is the principal Lambert solution \(W e^W=\lambda\), with its continuous real part on the cut. The limit has total mass \(j\).

For \(2\le j\le5\) the limit is supported on the negative real ray \( -x,\ x\ge e^{-1}\). Its mass through radius \(x=(v/\sin v)e^{-v\cot v}\) is \(jv/\pi,\ 0\le v<\pi\).

For every \(j\ge6\), \(0<b<1\). Let \(v_b\in(0,\pi/2)\) solve \(v_b\cot v_b=b\). The measure has a pair of conjugate arcs
\[
        \lambda(v)=(-b+iv)e^{-b+iv},\quad -v_b<v<v_b,
        \qquad d\nu_j=\frac{j}{2\pi}|dv|.                             \tag{2}
\]
The negative-ray component starts at \(x_b=(v_b/\sin v_b)e^{-b}\), and has mass \(j\,dv/\pi\) in the same Lambert parameter \(v_b<v<\pi\). Every sufficiently large finite \(\kappa\) therefore has **positive limiting proportion of nonreal roots** for each cutoff \(j\ge6\), including \(j=9\). More quantitatively,
\[
   \liminf_{\kappa\to\infty}\eta\,\mu_\kappa(\mathbb C\setminus\mathbb R)
     \ \ge\ \frac{jv_b}{\pi}>0.                                      \tag{3}
\]
Each fixed shape in this range has nonreal roots in every sufficiently high finite row by weak convergence. The large-row limit is taken first. The proportional result applies also at any independent fixed positive exponent of the same denominator.

Together with the simple small-shape and ordinary endpoints, (3) gives disconnected positive-shape real-root regions for every sufficiently large row at each \(j\ge6\), and a linear lower bound for its positive real collision multiplicity. The [finite-row theorem](linear-collision-growth.md) gives both arguments and the quantitative shape-dependent bound. Its eventual statement leaves the specific starting index open.

## All possible minimal roots

Let \(r_\kappa(x)\) be the least modulus of a root of \(\kappa-X(w)-xY(w)\), \(Y=e^w-1-X(w)\). Locally uniformly in \(\lambda\in\mathbb C\) one has
\[
 r_\kappa(s_\kappa\lambda)-\eta
         \longrightarrow \min\{-\Re W_0(\lambda),\,b\}.               \tag{4}
\]
To prove this, allow \(\lambda\to\lambda_0\) in a compact set. At \(w=\eta-h\) for bounded \(h\), divide the equation by \(X'(\eta)\). Its left side tends locally uniformly to \(h-\lambda_0e^{-h}\). Every Lambert solution gives actual roots converging to that \(h\) by Rouché, also at the double solution, and at \(\lambda_0=0\) one obtains \(h=0\). Thus the minimum modulus is always at most \(\eta+C\) along the sequence.

Every other \(m\)th root of unity \(\zeta\ne1\) supplies competing polynomial roots
\[
              w_\zeta=(\eta+1)\zeta-1+O_m(\eta^{-1}).
\]
For \(m\ge2\) the two highest powers give \(m!X(w)=(w+1)^m+O_m(\eta^{m-2})\) on \(|w|=O(\eta)\), and the derivative at these separated simple roots has magnitude \(\asymp_m\eta^{m-1}\). The exponential perturbation is uniformly exponentially small relative to that derivative in a fixed neighborhood of each such \(w_\zeta\), since \(\Re\zeta<1\). Their actual perturbed moduli are \(\eta+1-\Re\zeta+o(1)\). For \(m=1\), \(X(w)=w\) and there is no other polynomial root.

Conversely, for any actual root of modulus \(\le\eta+C\), pass to a limit of \(w/\eta\) in the closed unit disk. If its real part is below one, then \(xY(w)/\kappa\to0\), and \(X(w)/\kappa\to1\) forces a nontrivial \(m\)th root of unity. In this neighborhood the perturbation is exponentially small and the remaining \(m-1\) polynomial root distances are \(\asymp\eta\), so this root is within \(o(1)\) of the indicated polynomial root. If the scaled limit has real part one it is \(1\). Put \(u=w-\eta=o(\eta)\), with \(\Re u\le C\). Taylor expansion divided by \(X'(\eta)\) gives
\[
             u(1+O_m(|u|/\eta))+\lambda e^u+o(1)=0 .
\]
The subtracted polynomial in \(Y\) is \(O(e^{-\eta}(1+\eta^m))\) in these units. Since \(\lambda e^u\) stays bounded, \(u\) stays bounded and every limiting \(-u\) is a Lambert solution. This enumerates every possible least modulus, including limits where two or more branches tie.

## The rightmost Lambert solution

For \(0<\theta=\arg\lambda<\pi\) the principal solution is obtained with \(h=s+iv,\ 0<v<\theta,\ s=v\cot(\theta-v)\). Its radius equation is
\[
 |\lambda|=\frac{v}{\sin(\theta-v)}e^{v\cot(\theta-v)} .
\]
The right side goes from zero to infinity and its logarithmic derivative is \(((1+v\cot(\theta-v))^2+v^2)/v>0\). This gives the analytic branch from the positive axis. For \(\lambda>0\) the positive real solution is the unique one of maximal real part, because a solution with at least that real part has \(|h|e^{\Re h}\ge h_0e^{h_0}\), with equality only at \(h=h_0\). At nonreal \(\lambda\), two solutions with equal real part must have equal modulus and hence be conjugate, which would give real \(\lambda\). The maximizing solution varies continuously while \(\lambda\ne0\) in each half-plane: solutions with real part at least that of the principal solution have bounded modulus on compact parameter neighborhoods by \(|h|=|\lambda|e^{-\Re h}\), and are simple there by \(h\ne-1\). A competing maximizer cannot first appear without a tie. Thus the principal solution has maximal real part everywhere by conjugation and continuity up to the cut. At a negative boundary marking, any putative larger solution would persist on approach from the upper half-plane by Rouché. This proves (4), also uniformly on compact sets by the preceding sequential argument.

In the upper half-plane \(s=v\cot(\theta-v)>-v\cot v\ge-1\). On \(-x+i0,\ x>e^{-1}\) the principal boundary values are \(-v\cot v+iv\) with \(x=(v/\sin v)e^{-v\cot v}\), \(0<v<\pi\); they follow either from the radius equation or continuation through \(h=-1\). The latter \(x\) is strictly increasing because its logarithmic derivative is \(((1-v\cot v)^2+v^2)/v\). On \((-e^{-1},0)\) the principal solution is real between \(-1\) and zero.

## Scaled measure, support and masses

By (4), \(\eta j\log(\eta/r_\kappa(s_\kappa\lambda))\) converges locally uniformly to \(j\max(\Re W_0,-b)\). Distributional Laplacians therefore give (1), since the Laplacian of the scaled potential is \(2\pi\eta\,\mu_\kappa(s_\kappa\,d\lambda)\). For \(b\ge1\) the constant has no effect. Across the negative cut the two conjugate boundary values give the line measure \(j\,dv/\pi\): integration by parts on the upper and lower sides, followed by the Cauchy–Riemann equations, yields twice the change of the upper imaginary part. There is no endpoint atom, since the potential is continuous.

For \(b<1\) the level boundary away from the real cut is exactly (2). Indeed the principal inverse has \(\Re h=-b\) at \(h=-b+iv\) precisely for \(|v|<v_b\) on this level: for \(v>0\) its image has positive imaginary part exactly when \(v\cot v>b\), and \(v\cot v\) decreases strictly from one on \((0,\pi/2]\). On either smooth boundary arc, integration by parts for the maximum of a harmonic function and a constant gives line measure \(j|\nabla\Re W_0|\,|d\lambda|/(2\pi)\). Conformality converts this to \(j|dv|/(2\pi)\). Across the negative cut within the open constant region there is zero Laplacian; beyond \(x_b\) the ordinary jump gives \(j\,dv/\pi\). At the junctions there is no atom. The arcs and the ray therefore have total masses \(jv_b/\pi\) and \(j(1-v_b/\pi)\). Vague lower bounds on open relatively compact neighborhoods of nonreal subarcs imply (3) by exhaustion. For each sufficiently large fixed \(\kappa\) this yields positive mass off the real axis, and then the [row limit](fixed-cutoff-zero-measure.md) gives the finite-row assertion.

Define \(x_0=e^{-1}\) for \(b\ge1\) and \(x_0=b e^{-b}\) for \(b<1\). The least support radius in the physical variable is asymptotic to \(s_\kappa x_0\). Indeed on every closed disk \(|\lambda|\le x_0-\varepsilon\) the principal Lambert solution is simple and the unique strict modulus minimizer in the preceding root classification. For \(b<1\), a level \(\Re h=-b\) has \(|h e^h|\ge b e^{-b}\); hence this entire disk is strictly on the principal side. A compactness contradiction and local Rouché uniqueness yield a single strictly dominant simple analytic root throughout those disks for all large shapes. Their limiting zero potential is harmonic. Conversely (1) gives positive mass arbitrarily close to the radius \(x_0\). In particular, for every \(j\ge3\) the physical disk of radius \(e^{-\eta}\) is eventually empty in the limiting zero law, resolving the omitted \(\beta=1\) of the [outer layer](all-cutoff-large-shape-scales.md) in these cutoffs. For \(j=2\), \(X'(\eta)=1\), and the previously known Lambert value at unit rescaled radius applies.
