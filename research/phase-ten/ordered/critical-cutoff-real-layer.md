# The borderline cutoff five has a real boundary layer at large finite shape

Fix \(2\le j\le5\), \(m=j-1\), and use the physical fixed-shape limiting zero law \(\mu_{j,\kappa}\), \(X(\eta)=\kappa\), \(s_\kappa=X'(\eta)e^{-\eta}\) of the [complex layer theorem](large-shape-complex-edge.md). For every fixed \(R>0\), and every sufficiently large **finite** \(\kappa\) depending on \(j,R\), the support of \(\mu_{j,\kappa}\) in the disk \(|x|\le R s_\kappa\) is precisely the part of the negative real segment
\[
  x=s_\kappa\lambda,\qquad -R\le\lambda\le\lambda_c(\eta),
 \qquad \lambda_c(\eta)=-e^{-1}\left(1+\frac{m-1}{2\eta}+O_j(\eta^{-2})\right) \tag{1}
\]
in the disk, with the empty-interval convention. In particular the first support radius equals \(s_\kappa |\lambda_c(\eta)|\) at these shapes. The statement concerns the large-row zero law at each given shape. At cutoff five, the limiting Lambert competition puts two additional polynomial branches at the same leading radius as the real fold. Their finite-shape displacement resolves the tie in favor of the real fold.

## Splitting the borderline tie

For \(z=w-\eta\) bounded, the physical mark divided by \(s_\kappa\) is
\[
 f_\eta(z)=\frac{X(\eta)-X(\eta+z)}{s_\kappa Y(\eta+z)}
   =-e^{-z}\left[z+\frac{m-1}{2\eta}z^2+O_j(\eta^{-2})\right].         \tag{2}
\]
The error on every fixed complex disk and its fixed derivatives are uniform there by expansion on a larger disk; the factor \(e^{-\eta-z}(1+X(\eta+z))\) in the denominator is exponentially small. The simple critical point of \(-z e^{-z}\) at 1 consequently gives a unique real critical point \(z_c\) nearby, with \(z_c=1+(m-1)/(2\eta)+O_j(\eta^{-2})\) by differentiating (2). Write \(w_c=\eta+z_c\); evaluation of (2) at \(z_c\) gives (1). The derivative of the limiting principal map vanishes at 1, so the movement of the argument gives no first-order term in the critical value.

For \(m=4\) set \(E=\eta+1\), \(q=w+1\). The polynomial is exactly \(24X(w)=q^4+6q^2+8q-15\). The root of \(X(w)=X(\eta)\) near \(q=iE\) has
\[
               q=iE+3i/E+O(E^{-2}),\qquad
               |w|=E+7/(2E)+O(E^{-2}).                                \tag{3}
\]
Indeed substitution \(q=iE+c/E\) matches the \(E^2\) terms on the two sides when \(-4ic-6=6\), hence \(c=3i\). The residual is \(O(E)\), while the derivative is of order \(E^3\) at this separated root. The other root near \(-iE\) is its conjugate at zero mark. At every bounded complex \(\lambda\) the exponential perturbation moves each by \(O(e^{-c_0\eta})\), uniformly, by factorization around the separated polynomial roots or Rouché on exponentially small circles. Their moduli therefore exceed \(w_c\) by \(2/\eta+O(\eta^{-2})>0\). The root in the negative direction has a larger gap of order one. For \(m=2,3\) the least nontrivial radial displacement in the complex layer theorem is \(1-\cos(2\pi/m)>1\), giving a fixed gap already; for \(m=1\) there are no competing polynomial directions.

## The actual local fold and equal modulus

Take a fixed small disk around \(\lambda=-1/e\). Near the true critical value the two local inverse branches can be written
\[
 w_\pm=w_c\pm A_\eta t+B_\eta t^2+O_j(|t|^3),\qquad t^2=\lambda-\lambda_c .
 \tag{4}
\]
They are one analytic function of \(t\) evaluated at \(t\) and \(-t\), with real Taylor coefficients. The local disk and derivative bounds can be chosen uniformly in \(\eta\) by (2): factor \(f_\eta(z)-\lambda_c=(z-z_c)^2 g_\eta(z)\), choose its square root positive at the real center, and invert \((z-z_c)\sqrt{g_\eta(z)}\). In particular \(A_\eta\to\sqrt{2e}\), \(B_\eta\to2e/3\), using \(f''(1)=1/e,\ f'''(1)=-2/e\) for the limiting map.

Choose \(\Re t=x\ge0\) and write \(y=\Im t\). From (4), \(|w_-|-w_c\le-A_\eta x+B_\eta(x^2-y^2)+O(|t|^3+|t|^2/\eta)\). On a sufficiently small fixed disk, and at large \(\eta\), the right side is bounded by \(-c(x+y^2)\). Thus at least one actual local modulus is at most \(w_c\), strictly smaller off the branch point. This controls complex marks as well as real ones, despite the small borderline gap in (3). No other Lambert solutions can compete on a sufficiently small neighborhood. At \(-1/e\) all solutions with real part at least \(-1\) must have modulus at most one, and the global Lambert comparison has the unique such value \(-1\) (a double solution). Compactness of the candidate solutions yields a fixed gap to the other solutions nearby. The classification in the complex layer theorem excludes any other candidate on this disk.

In (4) set \(Q_\eta(t)=\log[w_+(t)/w_-(t)]\) with value zero at zero. It is odd, has real Taylor coefficients, and its linear coefficient is \(2A_\eta/w_c\asymp1/\eta\). All its coefficients of degree \(k\ge3\) are bounded by \(C r_0^{-k}/\eta\) for a uniform fixed \(r_0>0\) by Cauchy on a slightly larger inverse disk. For odd \(k\), \(|\Re(t^k)|\le k |\Re t| |t|^{k-1}\): factor \(t^k-(-\bar t)^k\). Consequently \(\Re Q_\eta(t)=(\Re t)(2A_\eta/w_c+O(|t|^2/\eta))\). In a fixed smaller disk the two local moduli tie exactly when \(t\) is pure imaginary, equivalently when \(\lambda\) is real at or below \(\lambda_c\). Elsewhere the unique simple smallest-modulus root has harmonic log-modulus. Along \(\lambda<\lambda_c\) locally the transverse difference derivative is nonzero, giving positive limiting density by the two-branch formula. The critical endpoint belongs to the closed support.

## The rest of each compact disk

On the compact part away from a neighborhood of the negative cut the principal Lambert solution is strictly larger in real part than the alternatives. For \(m=4\) the polynomial competitors can tie the critical leading modulus only at \(-1/e\), which has been handled above. Hence the root classification and Rouché keep a unique simple smallest root on this compact part at sufficiently large shape. On any compact interior portion of the negative cut away from its endpoint the two conjugate simple Lambert roots are strictly ahead of all others. Continue each on a fixed complex neighborhood of each point of that portion. The two analytic inverse offsets, with all fixed derivatives, converge locally uniformly by the implicit theorem. In particular \(\eta\log(w_+/w_-)\) tends locally uniformly, with its derivative, to the difference of the two signed Lambert offsets. On the real cut its real part is exactly zero by conjugation in the actual row. Its transverse derivative is nonzero in the limit, by Cauchy–Riemann and strict increase of \(v\) in \(|\lambda|=(v/\sin v)e^{-v\cot v}\). A smaller neighborhood therefore has equal smallest moduli precisely on its real cut segment; there the derivative formula gives positive density. Finite compact subcovers, with the local fold analysis, establish (1) for the whole disk. [Zero-law and two-branch density](fixed-cutoff-zero-measure.md)
