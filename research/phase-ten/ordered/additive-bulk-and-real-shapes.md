# An additive bulk radius closes the full finite-shape support at cutoffs two through five

Fix \(j\ge2,\ m=j-1\), \(X(w)=\sum_{l=1}^{m}w^l/l!\), \(Y=e^w-1-X\), \(X(\eta)=\kappa\), and \(s_\kappa=X'(\eta)e^{-\eta}\). There exist \(M_j,C_j,K_j<\infty\) such that, for \(\kappa\ge K_j\), the regular negative-axis two-branch region for the physical denominator extends to every \(|x|\ge C_j s_\kappa\). In that exterior region the only limiting zero support is the negative line. At \(j\ge6\) **all** nonreal support of the fixed-shape limiting measure lies in the disk \(|x|<C_j s_\kappa\).

For every fixed \(2\le j\le5\) and every sufficiently large **finite** \(\kappa\), the entire support of the actual fixed-shape limiting zero probability is exactly
\[
                (-\infty,\ s_\kappa\lambda_c(\eta)] ,
\]
with the real physical fold \(\lambda_c(\eta)\) of the [finite-shape boundary theorem](critical-cutoff-real-layer.md). For each such fixed shape, the proportion of genuine nonreal roots in its \(n\)-th row tends to zero as \(n\to\infty\). The assertion about roots concerns their proportion. At \(j=2\) the [existing fixed-shape theorem](quadratic-bounded-shapes.md) makes the whole count eventually zero.

## A uniform sector through \(r=\eta-M_j\)

For \(r<\eta\), let \(G=Y/(1-X/\kappa)\). There are no poles in the closed disk \(|w|\le r\), since \(|X(w)|\le X(r)<\kappa\). Set \(q=X(r)/\kappa,\ L=(1-q)^{-1}\). The law with characteristic function \(G(re^{it})/G(r)\) is the sum \(K+U\), independently, of a Poisson variable of parameter \(r\) conditioned on \(K\ge j\) and \(U=\sum_{h=1}^N J_h\). Here \(\Pr(N=n)=(1-q)q^n,\ n\ge0\), and the jumps \(J\) have probabilities proportional to \(r^l/l!\), \(1\le l\le m\). On \(r\le\eta-M\),
\[
             q\le r/\eta,\qquad L\le \frac{\eta}{\eta-r}\le1+r/M .
\]
For \(r\ge R_j\), the truncated Poisson has mean and variance \(r+O_j(e^{-r}r^{j+2})\) and fourth centered moment \(O_j(r^2)\), by removing its finitely many lower atoms. For the geometric sum,
\[
 \mathbb EU\le m qL,\quad
 qL^2\le\operatorname{Var}(U)
     =qL\,\operatorname{Var}(J)+qL^2(\mathbb EJ)^2\le 2m^2 qL^2 .
\]
Its fourth centered moment is \(O_m(qL^4)\), using \(0\le U\le mN\) and the fourth moment of a geometric variable. For \(q<1/2\) this is bounded; for \(q\ge1/2\) it is \(O_m((qL^2)^2)\). Thus the total mean \(\mu\), variance \(\sigma^2\) and an independent difference \(D\) satisfy
\[
 \mu\asymp_j r,\qquad \sigma^2\asymp_j r+qL^2,\qquad
 \mathbb E D^4\le C_j\sigma^4,\qquad
 \frac{\sigma^2}{\mu^2}\le C_j(1/r+1/M^2)
\]
for \(M,r\ge1\) and \(r\) sufficiently large.

Let \(\varphi\) be the characteristic function of the sum. For \(\delta=\pi/(2m)\), \(|t|\le\delta\), the jump characteristic function \(\chi(t)\) satisfies \(|\Im\chi(t)|\ge(2/\pi)|t|\mathbb EJ\). Therefore
\[
 |\varphi_U(t)|^2=
    \frac{(1-q)^2}{|1-q\chi(t)|^2}
       \le [1+(2qL t\,\mathbb EJ/\pi)^2]^{-1}.
\]
For the cutoff Poisson, the modulus squared differs by \(O_j(e^{-r}r^{j-1})\) from \(\exp[-2r(1-\cos t)]\), uniformly in \(|t|\le\pi\), by total variation. In particular, whenever \(|t|\ge1/\mu\) and \(r\) is sufficiently large, its deficit is at least \(c_j\min(rt^2,1)\); the unperturbed lower bound is then at least a constant times \(1/r\). For \(q\ge1/2\) the geometric estimate also gives a deficit \(c_j\min(qL^2t^2,1)\) through \(\delta\). For \(q<1/2\) the Poisson estimate alone covers the bounded geometric variance. Since independent moduli multiply, and the Poisson deficit is bounded away from zero for \(\delta\le|t|\le\pi\), this proves
\[
        1-|\varphi(t)|^2\ge c_j\min(\sigma^2t^2,1)
                      \qquad (1/\mu\le |t|\le\pi).
 \tag{1}
\]

Choose a fixed sufficiently large \(B\) so that \(c_j B^2>4\pi^2\), then choose \(M,R\) sufficiently large in terms of \(j,B\). On \(|t|\le B/\mu\), the usual centered-characteristic and fourth-moment estimates give
\[
  |\gamma'(t)-\mu|\le2\sigma^2 |t|,\qquad
  -(|\varphi|^2)'(t)\ge 2\sigma^2 t-\mathbb E D^4\,t^3/6>0
                                  \quad(0<t\le B/\mu).
\]
Here \(\gamma\) is the continuous argument and \(B^2\sigma^2/\mu^2\) can be made arbitrarily small by these choices. The principal negative crossing is before \(2\pi/\mu\); the deficit there and for all prior principal angles is at most \(4\pi^2\sigma^2/\mu^2\). Equation (1) excludes every \(|t|\ge B/\mu\), while the strictly ordered inner sector compares all points remaining there. Thus at every radius \(R\le r\le\eta-M\) the principal signed angle is the unique modulus maximizer at its prescribed image direction, except for the conjugate negative tie.

At \(0<r\le R\) the same comparison holds for all sufficiently large \(\kappa\). On compact subintervals it follows by \(C^2\) convergence to the [all-cutoff angular theorem for \(Y\)](negative-mark-comparison.md), and compact exclusion of competitors outside the principal arcs. Inside, the argument and modulus derivative signs persist, including the strict modulus second derivative at angle zero. At small \(r\), the normalized squared modulus derivative is \(-2(1/(j+1)+1/\kappa)r\sin t+O_j(r^2\sin t)\) after removing the squared leading monomial. This follows by the convergent Taylor series and \(|\sin(lt)|\le l\sin t\). The argument derivative is \(j+O_j(r)\), uniformly in sufficiently large shapes. These signs also exclude all further angles on the small circles. [Compactness and factorization details](../verification/sharp-nonreal-fraction-independent-review.md)

## Overlap with the finite-shape Lambert disk

At \(r_0=\eta-M\), let \(w_0=r_0e^{i\theta}\) denote the principal negative point. The upper angle bound gives \(\theta=O_j(1/\eta)\), hence \(w_0-\eta=-M+iO_j(1)+O_j(1/\eta)\). Taylor's formula gives \(|\kappa-X(w_0)|\le C_j X'(\eta)\). Also \(|Y(w_0)|\ge c_j e^{\eta-M}\), since its polynomial subtraction is negligible there. Thus the physical endpoint
\[
              x_0=\frac{\kappa}{|G(w_0)|}
                 =\frac{|\kappa-X(w_0)|}{|Y(w_0)|}
                            \le C_j s_\kappa .
\]
On the principal arcs at \(r_0\), the smallest principal modulus over image directions is the one at \(\theta\), by inner-sector monotonicity. Along each direction its modulus increases strictly with radius by Cauchy–Riemann and the positive angular argument derivative. Therefore for every complex physical \(|x|>x_0\), the target \(\kappa/x\) has its principal preimage under \(G\) inside \(r_0\). It is the unique simple smallest root for the true denominator \(\kappa-X-xY\), except for its two conjugate simple roots on the negative axis. They cross transversely there, since the angular modulus derivative is strictly negative and the argument derivative positive at the principal negative point. The fixed-shape zero potential is harmonic off that line and has strict positive jump density along it. Increasing \(C_j\) gives the asserted closed exterior.

At \(j\le5\) apply the finite-shape real-layer theorem on a fixed disk \(|x|\le R' s_\kappa\) with \(R'>C_j\). Its real fold and negative segment now overlap the exterior just proved, yielding the exact full support. Away from the fold each compact subsegment has precisely two simple nearest roots, whose angle varies strictly locally and gives the mass jump \(j|d\theta|/\pi\). The rare-layer proof gives this also arbitrarily near the fold on its interior side; the finite endpoint has no atom. At each fixed sufficiently large shape, compact disjoint subsegments of the negative line carry arbitrarily close to total mass one. The two-singularity sign-change expansion on these subsegments gives at least their total mass times \(\lfloor n/j\rfloor-o(n)\) **actual** negative roots. Exhaustion proves the stated fixed-shape nonreal fraction.
