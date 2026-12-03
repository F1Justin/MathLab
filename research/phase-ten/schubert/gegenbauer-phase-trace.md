# The all-angle trace transition for Gegenbauer spectra

Fix a real Gegenbauer parameter \(\lambda>1\), let \(\nu=\lambda-1/2\), \(a=\lambda(\lambda-1)\), and put \(c_i=j_{\nu,i}\). Let \(\xi_{i,\lambda}(h)\) be the same-index positive continuous-degree Gegenbauer frequency at \(0<h\le\pi/2\). Define \(B=1-h\cot h\). The absolutely convergent centered trace is
\[
 \sum_{i\ge1}[\xi_{i,\lambda}(h)^2-c_i^2-aB]
       =a\left[\frac{(\lambda+1)(3B-h^2)}6-\frac{B^2}{4}\right].       \tag{1}
\]
At \(\lambda=1\) the perturbation and the trace vanish. For \(\lambda>1\), the sign in (1) is the sign of \(\lambda-\lambda_{\rm tr}(h)\), where
\[
    \lambda_{\rm tr}(h)=\frac{3B^2}{2(3B-h^2)}-1.
\]
This function increases strictly from \(3/2\) at \(h\downarrow0\) to \(6/(12-\pi^2)-1\) at \(\pi/2\). Thus at \(1<\lambda\le3/2\) the trace is strictly negative throughout. At \(\lambda\ge6/(12-\pi^2)-1\) it is positive throughout the open angular interval, with equality at the right endpoint only for the boundary parameter. Every intermediate parameter has exactly one change of sign, from positive to negative as the angle increases. In particular the ordinary Schubert row \(\lambda=3/2\) and its raised short-mark row \(\lambda=5/2\) have opposite signs at every angle.

## The regular problem and an absolutely convergent trace

Use the [general Gegenbauer Mehler transform](positive-bessel-dilations.md) with the common multiplier \(H_h(y)^2=2[\cos(h\sqrt{1-y})-\cos h]/(h\sin h\,y)\). Set \(p=2(\lambda-1)\), \(f_h(y)=H_h(y)^p\), and take \(\mu_\lambda\) to be the probability density proportional to \((1-v^2)^{\lambda-1}\) on \([-1,1]\). The characteristic function is \(F_{\lambda,h}(z)=\int e^{izv} f_h(1-v^2)d\mu_\lambda(v)\). At angle zero it is \(g_\lambda(z)=2^\nu\Gamma(\nu+1)J_\nu(z)/z^\nu\), normalized at the origin. The regular solution on the unit interval is \(v^\lambda F_{\lambda,hv}(zv)\). It has the Dirichlet squared eigenvalues \(\xi_{i,\lambda}(h)^2\) of
\[
 -\partial_v^2+a/v^2+W_h(v),\qquad
 W_h(v)=a[h^2\csc^2(hv)-v^{-2}],\qquad \int_0^1 W_h=aB.
\]
For the continuous-degree equation the same chord deformation as in the Mehler proof gives the angular integral of \((\cos t+i V\sin t)^\beta\) at frequency \(\beta+\lambda=z/h\). Differentiating and using \(\mathbb E[(1-V^2)G'(V)]=2\lambda\mathbb E[V G(V)]\) gives the Gegenbauer angular equation, which becomes the displayed operator after multiplication by \((\sin t)^\lambda\). Its regular left boundary condition selects the \(v^\lambda\) branch. This is the Friedrichs condition also when both indicial branches are square-integrable. The bounded potential difference leaves this domain fixed. By continuity the endpoint angle is included. Bounded perturbation of the real operator gives \(\xi_i-c_i=O_{\lambda,h}(c_i^{-1})\).

To center its trace absolutely one needs the sharper \(\xi_i^2-c_i^2=aB+O_{\lambda,h}(c_i^{-2})\), proved here for every fixed parameter and angle. Expand \(f_h(1-v^2)\) in \(1-v^2\) to any integer order greater than \(\lambda+6\). The transform of \((1-v^2)^j\) is
\[
  2^\nu\Gamma(\nu+1)\,2^j(\lambda)_j, J_{\nu+j}(z)/z^{\nu+j}.
\]
This follows by applying the normalized Bessel integral at the raised parameter. The remainder including the original density has sufficiently many vanishing endpoint derivatives to integrate by parts \(\lceil\lambda\rceil+4\) times, its resulting derivative being integrable. Since \(H_h(y)>0\) is smooth on the whole real interval, the Taylor remainder and its differentiated smooth factor are uniformly bounded in \(v\) at fixed \(\lambda,h\).

At \(z=c_i+O(1/c_i)\), one has \(g_\lambda(z)/g_\lambda'(z)=O(c_i^{-1})\), and \(|g_\lambda'(z)|\gg_\lambda c_i^{-\lambda}\) for large \(i\). Indeed for \(U=\sqrt z J_\nu(z)\), the energy \(U'^2+(1-a/z^2)U^2\) is positive and increasing above any fixed \(z_0>\sqrt a\). At the zeros this bounds \(|U'|\) away from zero. The equation for \(g_\lambda\), with derivative coefficient \(2\lambda/z\), propagates the lower derivative bound and the divided-function estimate over the stated shrinking neighborhood. Sturm comparison in the same region gives \(c_i\asymp_\lambda i\) because \(1-a/z^2\) is bounded above and bounded away from zero there.

The constant and linear terms in the transformed Taylor expansion are \(g_\lambda(z)-2\lambda f_h'(0)g_\lambda'(z)/z\). The \(j=2\) term divided by \(g_\lambda'\) is \(O(c_i^{-3})\): the Bessel recurrence gives \(J_{\nu+2}/J_{\nu+1}=2(\nu+1)/z-J_\nu/J_{\nu+1}=O(c_i^{-1})\). For every fixed \(j\ge3\) the same ratio with numerator \(J_{\nu+j}\) is \(O_{\lambda,j}(1)\), and the prefactor contains \(z^{-j}\). The integral remainder has the required order by the preceding integrations by parts. Finally \(s=g_\lambda/g_\lambda'\) obeys \(s'=1+s^2+2\lambda s/z\). Thus \(s(c_i+v)=v+O(c_i^{-3})\) for \(v=O(c_i^{-1})\). Setting \(z=\xi_i\) in the expansion gives \(\xi_i=c_i+2\lambda f_h'(0)/c_i+O(c_i^{-3})\), and \(4\lambda f_h'(0)=aB\), as required.

## The determinant expansion

The paired Hadamard products of the two even characteristic transforms give
\[
    \frac{F_{\lambda,h}(it)}{g_\lambda(it)}
       =\prod_i\left[1+\frac{\xi_i^2-c_i^2}{t^2+c_i^2}\right].
\]
All their zeros are their real simple Dirichlet frequencies and their negatives by the positive regular operator. The constant factor in the product is one because the ratio tends to the endpoint multiplier \(f_h(0)=1\) as \(t\to\infty\); the product tends to one by bounded spectral shifts and \(\sum c_i^{-2}<\infty\). The [centered log expansion](all-order-jacobi-phase.md) then applies with the present shift \(aB\): the first term is \(aB\sum_i(t^2+c_i^2)^{-1}\), and the \(t^{-2}\) coefficient of the rest is exactly the absolutely convergent centered trace. The summed quadratic log remainders have size \(O(t^{-3})\).

In the variable \(s=1+v\) the base weight is proportional to \(e^{-ts}s^{\lambda-1}(2-s)^{\lambda-1}\). Expanding its smooth factor at zero and normalizing gives
\[
 \mathbb E_t s=\lambda/t-\lambda(\lambda-1)/(2t^2)+O_\lambda(t^{-3}),
   \qquad \mathbb E_t s^2=\lambda(\lambda+1)/t^2+O_\lambda(t^{-3}).
\]
Put \(A=f_h'(0), B_2=f_h''(0)\). The ratio is the expectation of \(f_h(2s-s^2)=1+2As+(2B_2-A)s^2+O(s^3)\). Its logarithm is therefore
\[
 \frac{2\lambda A}{t}
 +\frac{-2\lambda^2 A+2\lambda(\lambda+1)B_2-2\lambda^2 A^2}{t^2}
 +O_{\lambda,h}(t^{-3}).
\]
The identity \(2t\sum_i(t^2+c_i^2)^{-1}=1-\mathbb E_t s\) follows by logarithmically differentiating the unperturbed product. Using \(aB=4\lambda A\) leaves \(2\lambda(\lambda+1)B_2-2\lambda^2A^2\) for the centered trace. Since
\[
 A=pB/8,\qquad B_2=p(B/8-h^2/24)+p(p-2)B^2/64,
\]
direct substitution proves (1). Equivalently the trace is \(\lambda(aB)/2-(2\lambda-1)W_h(0)/4-W_h(1)/4\).

## The unique critical angle and the finite-prefix transition

Write \(B=\sum_{m\ge1} b_m h^{2m}\) with \(b_m=2\zeta(2m)/\pi^{2m}>0\). From \(hB'=h^2-B+B^2\), the coefficient of \(B^2\) is \((2m+1)b_m\) for \(m\ge2\). Thus \(3B-h^2>0\), and \(\lambda_{\rm tr}(h)\) is exactly the mean of \(m-1/2\) with positive weights \(b_m h^{2m}\), \(m\ge2\). This mean is strictly increasing; its derivative in \(\log(h^2)\) is the strictly positive variance of \(m\). Its endpoint values give the phase diagram.

The lower endpoint \(3/2\) is sharp also for full-angle dominance of **every finite prefix** by the constant mean potential. For the normalized unperturbed eigenfunction \(u_i\), put \(M_{2m}=\int_0^1 v^{2m}u_i^2\). The same hypervirial identity as for the ordinary row gives
\[
 (2m+1)M_{2m}=1-2m(m^2-\nu^2)M_{2m-2}/c_i^2.
\]
All boundary terms at zero vanish for \(u_i=O(v^\lambda)\), \(\lambda>1\). When \(1<\lambda\le3/2\) this gives \(M_{2m}\le1/(2m+1)\), strict for every \(m\ge2\). Testing the first \(N\) perturbed eigenvalues on the span of the first \(N\) unperturbed eigenvectors therefore proves \(\sum_{i\le N}(\xi_i^2-c_i^2-aB)<0\) at every angle. In contrast for any \(\lambda>3/2\) the same-index first angular correction is positive at each fixed index:
\[
 \xi_i^2-c_i^2-aB=\frac{a h^4}{15}\left(M_2-1/3\right)+O_{\lambda,i}(h^6),
 \qquad M_2-1/3=\frac{2(\nu^2-1)}{3c_i^2}>0 .
\]
Indeed the constant term in the potential is \(a h^2/3\); its first nonconstant term is \(a h^4v^2/15\), and the ordinary simple-eigenvalue complementary projection contributes only \(O_{\lambda,i}(h^8)\). Hence every fixed finite prefix initially has the opposite sign above this parameter threshold.
