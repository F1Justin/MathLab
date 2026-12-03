# Independent check and local count of the transverse Gamma folds

The [distinct-shape theorem](../ordered/linearly-many-distinct-folds.md) holds for every fixed \(j\ge6\). Its parameter bands are fixed before sending the row index to infinity. The calculation below also counts **all** real-mark multiple roots in a fixed narrow tube about the real triple crossing on each such band.

## The two angular derivatives and the sign of a collision

Set \(m=j-1\), \(\zeta=e^{2\pi i/m}\), \(q=\Im\zeta>0\), \(b=1-\Re\zeta\). The upper short-polynomial root satisfies \(w_\zeta=(\eta+1)\zeta-1+O(1/\eta)\), whence
\[
 \log(w_\zeta/(\eta\zeta))=(1-\bar\zeta)/\eta+O(\eta^{-2}).
\]
The algebraic remainder has a convergent series at \(1/\eta=0\), so its derivative is \(O(\eta^{-3})\). At the actual crossing the exponentially small change and its derivative preserve the result \(\Theta_*'=-q/\eta^2+O(\eta^{-3})\). For the independent mark derivative, \(w_\zeta X'(w_\zeta)=\eta X'(\eta)(1+O(1/\eta))\) because \(\zeta^m=1\). Also \(Y(w_+)=e^{w_+}(1+O(\eta^m e^{-(\Re\zeta)\eta}))\), using \(m\ge5\). The simple-root formula therefore yields
\[
 h=\Im\partial_\lambda\log w_+
 =-\eta^{-1}e^{-b(\eta+1)}\{\sin(q(\eta+1))+O(1/\eta)\}.
\]
The error is additive inside the braces. On the selected fixed bands the sine stays a fixed distance from zero. At \(\lambda_0=-be^{-b}\) the principal inverse of \(z+\lambda e^z=0\) has \(z=b\), \(z'=-e^b/(1-b)\). The remaining branch contributes an exponentially small derivative, giving \(\ell>0\). The simple real Lambert root and just the two indicated polynomial roots exhaust the contenders by the modulus separation in the [edge review](large-shape-complex-edge-review.md).

At the model fold \(F=Ae^{\ell u}+D_1\cos(\phi+hu)=F_u=0\), one has
\[
 F_{uu}=(\ell^2+h^2)Ae^{\ell u_*}>0,\qquad
 F_\phi=-\operatorname{sgn}(h)D_1\ell/\sqrt{\ell^2+h^2}.
\]
Thus its real two-equation Jacobian is invertible on the fixed band. The nonvanishing analytic multiplier of the physical row is positive on the real crossing. At an exact multiple root the term from the drift of \(u\) under variation of physical shape at fixed mark vanishes because the exact \(u\)-derivative is zero. Since \(v'/n\to\Theta_*'<0\), the shape derivative has sign \(\operatorname{sgn}(h)\), while the second mark derivative is positive. The local Taylor expansion consequently loses two real roots as the shape increases for \(h>0\) and recovers them for \(h<0\).

## Exact number of folds in the crossing tube

Let \(J\) be a compact band as in the theorem. Shrink a fixed \(\delta>0\) so that on the real tube \(|\lambda-\lambda_*(\eta)|\le\delta\), \(\eta\in J\), the three branches stay simple and jointly separated from the rest, \(\Delta=M-\log w_0\) has \(\partial_\lambda\Delta\ge c>0\), and \(|\partial_\lambda\Theta|\ge c_J>0\). Extend the amplitudes and \(\psi=\arg C_+\) off the central curve onto this tube by local logarithms. Normalize the row by \(e^{nM}/d_n(\kappa)\). Writing \(H_n\) for the result and \(p_n=n\Theta-\psi\), the three-root transfer gives on the real tube
\[
 H_n=Ae^{n\Delta}+D_1\cos p_n+O((1+e^{n\Delta})/n),
\]
\[
 n^{-1}\partial_\lambda H_n
   =A(\partial_\lambda\Delta)e^{n\Delta}
       -D_1(\partial_\lambda\Theta)\sin p_n
          +O((1+e^{n\Delta})/n).
\]
The second bound follows by Cauchy's formula on mark disks of radius \(c/n\). On these complex disks the three exponential moduli change by bounded factors, uniformly along the compact real tube. The analytic square root of \(4C_+C_-\) and the logarithmic phase there extend \(D_1\) and \(\psi\) used on the real line.

For \(n\Delta>C\), positivity and a sufficiently large fixed \(C\) make \(H_n\) nonzero. For \(n\Delta<-C\), a zero of \(H_n\) has \(|\cos p_n|=O(e^{-C}+1/n)\), so \(|\sin p_n|\ge1/2\). The other equation then gives \(|\partial_\lambda H_n|/n\ge c'>0\), on increasing \(C\) depending on the band. Thus every real-mark multiple root in the tube lies in \(|u|=|n(\lambda-\lambda_*)|\le C/c\).

On this fixed compact \(u\)-interval and the phase circle, the frozen system \((F,F_u)=0\) has exactly the single solution \((u_*,\phi_*)\) modulo \(2\pi\) given in the theorem. Compactness in \(\eta\) supplies a uniform positive lower bound on the norm of the system away from a small neighborhood of this graph. Near each solution take \(v=n\Theta_*-\psi-\phi_*-2\pi k\) using amplitudes on the central curve. The map \((H_n,\partial_uH_n)\) differs from its frozen system in \(C^1\) by \(O_J(1/n)\) on a fixed small rectangle. The fixed bands may have very small nonzero \(|h|\), but their frozen inverse Jacobian norms have a finite bound. On a small convex neighborhood the derivative, composed with the inverse of the central Jacobian, differs from the identity by less than \(1/2\). The line-segment estimate gives injectivity, and the boundary estimate or contraction gives one zero there, within \(O_J(1/n)\) of \((u_*,0)\). All other points of the fixed \(u\)-interval are covered by the compact exclusion, using the phase variable modulo \(2\pi\). This excludes higher-order collisions and secondary folds in the real tube.

Let \(\widehat\eta_{n,k}\) solve \(n\Theta_*-\psi-\phi_*=2\pi k\). The true fold satisfies
\[
 \eta_{n,k}=\widehat\eta_{n,k}+O_J(n^{-2}),\qquad
 \lambda_{n,k}=\lambda_*(\eta_{n,k})+
                u_*(\widehat\eta_{n,k})/n+O_J(n^{-2}).
\]
Indeed \(dv/d\eta=n\Theta_*'+O_J(1)\) has fixed sign and magnitude bounded below by \(c_J n\). Consecutive predicted centers are separated by \(2\pi/(n|\Theta_*'|)+O_J(n^{-2})\) at either center. Therefore all selected shapes are distinct, and each closed subinterval \([a,d]\) inside \(J\) contains
\[
             \frac n{2\pi}\,|\Theta_*(d)-\Theta_*(a)|+O_J(1)
\]
real-mark multiple roots of its tube, each a transverse double root at a different shape. Dividing their counting measure by \(n\) gives the pushforward of \(|\Theta_*'(\eta)|\,d\eta/(2\pi)\) under \(\kappa=X(\eta)\) on interior subintervals. There may be further collisions away from this real-mark tube at the same or at other shapes. The estimate uses only local analytic transfer and no numerical root search.
