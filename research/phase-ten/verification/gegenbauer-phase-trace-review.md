# Independent check of the Gegenbauer spectral trace

I obtain the following centered trace for each fixed real \(\lambda>1\) and \(0<h\le \pi/2\). Write \(a=\lambda(\lambda-1)\), \(\nu=\lambda-1/2\), \(B=1-h\cot h\) and \(c_i=j_{\nu,i}\). With the right Dirichlet boundary at one,
\[
 T_\lambda(h)=\sum_{i\ge1}(\xi_i(h)^2-c_i^2-aB)
 =a\left[\frac{(\lambda+1)(3B-h^2)}6-\frac{B^2}4\right].
\]
The sum is absolutely convergent. I also recover the strict threshold in the sign of \(T_\lambda\) and the threshold \(3/2\) for the all-angle finite-prefix inequality. Two independent determinant calculations below check the trace for all angles at \(\lambda=2\) and for all parameters at \(h=\pi/2\). The review concerns the [spectral theorem](../schubert/gegenbauer-phase-trace.md). Positivity of each Schubert anchor functional is a further condition.

## Normalization, endpoints and summability

Let \(V\) have density \(c_\lambda(1-V^2)^{\lambda-1}\) on \([-1,1]\). At \(t<\pi/2\), deform the chord \(Z=\cos t+iV\sin t\) to the right unit arc using the analytic branch of \(Z^\beta\). The two elementary substitutions \(1-V^2=2Z(\cos s-\cos t)/\sin^2t\) on \(Z=e^{is}\) and \(s=tv\) give
\[
 \mathbb E[(\cos t+iV\sin t)^\beta]
 =\big(t/\sin t\big)^\lambda F_{\lambda,t}((\beta+\lambda)t).
\]
Integration by parts under the density gives the angular equation \(Y''+2\lambda\cot t\,Y'+\beta(\beta+2\lambda)Y=0\). With \(t=hv\) and \(\beta=z/h-\lambda\), multiplication by \((\sin(hv)/h)^\lambda\) gives the regular solution \(v^\lambda F_{\lambda,hv}(zv)\) with unit Frobenius coefficient. Its potential is \(a h^2\csc^2(hv)\). This proves the characteristic normalization including its angle dependence. At \(h=\pi/2\) the Fourier integral and the bounded perturbation both extend continuously, so the chord need only be used in the open right half-plane. The regular branch \(v^\lambda\) is the Friedrichs branch also for \(1<\lambda<3/2\). The primitive \(a(1/v-h\cot(hv))\) of the perturbation has limit zero at \(v=0\) and value \(aB\) at \(v=1\).

Write \(f(y)=H_h(y)^{2(\lambda-1)}\) and \(A=f'(0)\). Min–max gives \(\xi_i=c_i+O(c_i^{-1})\) since the perturbation is bounded. For the normalized Bessel transform \(g=2^\nu\Gamma(\nu+1)J_\nu/z^\nu\), inserting \(y^j=(1-v^2)^j\) gives \(2^\nu\Gamma(\nu+1)2^j(\lambda)_j J_{\nu+j}/z^{\nu+j}\). In the shrinking interval about \(c_i\), \(|g'|\gtrsim c_i^{-\lambda}\) and \(g/g'=O(c_i^{-1})\). This follows from the Bessel equation for \(U=\sqrt z J_\nu\). Above \(\sqrt a\) its energy \(E=U'^2+(1-a/z^2)U^2\) satisfies \(0\le E'=2aU^2/z^3\le C E/z^3\) sufficiently far out. The energy is bounded above and away from zero there. At the zeros this bounds the slope on both sides, and the differential equation propagates the bounds across an interval of size \(O(c_i^{-1})\).

For \(j=2\), \(J_{\nu+2}/J_{\nu+1}=2(\nu+1)/z-J_\nu/J_{\nu+1}=O(c_i^{-1})\) on that interval. For every fixed \(j\ge3\) the corresponding ratio is bounded by the recurrence. Thus, through the desired order, division of the characteristic equation by \(g'\) gives \(g/g'=2\lambda A/z+O(c_i^{-3})\). To justify the tail, expand \(f(y)\) through an integer order \(N>\lambda+6\). Its remainder times the probability density is \((1-v^2)^{N+\lambda}\) times a smooth function. Integrating by parts \(\lceil\lambda\rceil+4\) times suffices even after division by \(g'\). Since \((g/g')'=1+(g/g')^2+2\lambda(g/g')/z\), one obtains
\[
 \xi_i^2-c_i^2=4\lambda A+O(c_i^{-2})=aB+O(c_i^{-2}).
\]
Here \(c_i\asymp i\) by Sturm comparison at infinity. The error estimate is for each fixed parameter and angle, which suffices for summability.

## Extracting the constant and the signs

Both even entire functions have exponential type at most one. Self-adjointness, the regular normalization and strict positivity of the operator identify their full zero sets as the pairs of simple real Dirichlet frequencies. Their paired products at \(it\) give, up to a constant, the ratio \(\prod_i[1+(\xi_i^2-c_i^2)/(t^2+c_i^2)]\). The product tends to one because the shifts are bounded. Its constant is one because the endpoint Fourier density ratio tends to \(f(0)=1\). In the logarithm the sum of the quadratic errors is \(O(t^{-3})\). For the summable centered shifts, dominated convergence after multiplication by \(t^2\) then extracts precisely \(T_\lambda\).

Set \(D=f''(0)\). Under the tilt at \(it\), \(s=1+v\) has weight proportional to \(e^{-ts}s^{\lambda-1}(2-s)^{\lambda-1}\). Expanding \((2-s)^{\lambda-1}\) at zero gives \(\mathbb E_t s=\lambda/t-\lambda(\lambda-1)/(2t^2)+O(t^{-3})\) and \(\mathbb E_t s^2=\lambda(\lambda+1)/t^2+O(t^{-3})\). The expansion of \(f(2s-s^2)\) and \(d\log g(it)/dt=1-\mathbb E_t s\) yield
\[
 T_\lambda=2\lambda(\lambda+1)D-2\lambda^2 A^2.
\]
Direct expansion of the cosine multiplier gives \(A=pB/8\) and \(D=p(B/8-h^2/24)+p(p-2)B^2/64\), \(p=2(\lambda-1)\). Substitution gives the displayed trace.

The cotangent partial fractions give \(B=\sum_{m\ge1}b_mh^{2m}\) with \(b_1=1/3\), \(b_m>0\). In \(B^2\) the coefficient at degree \(2m\ge4\) is \((2m+1)b_m\), by \(hB'=h^2-B+B^2\). Thus \(3B-h^2>0\) and the sign threshold is the weighted mean of \(m-\tfrac12\) over \(m\ge2\) with weights \(b_mh^{2m}\). Its derivative in \(\log(h^2)\) is the positive variance of \(m\), and its endpoints are \(3/2\) and \(6/(12-\pi^2)-1\).

For a normalized Bessel eigenfunction write \(M_k=\int_0^1v^k u^2\,dv\). The virial identity with multiplier \(v^{2m+1}\) gives \(u'(1)^2=2c_i^2\) at \(m=0\) and
\[
 (2m+1)M_{2m}=1-2m(m^2-\nu^2)M_{2m-2}/c_i^2.
\]
Indeed the contribution from \(\tfrac12 f'''-2f'a/v^2-f(a/v^2)'\) is \(4m(m^2-\nu^2)v^{2m-2}\). Terms at zero vanish for the regular solution. For \(\nu\le1\), each \(M_{2m}\le1/(2m+1)\), strictly for \(m\ge2\). The power series of \(W_h\) has positive coefficients in every \(v^{2m}\) and converges uniformly through \(h=\pi/2\). The Ky Fan variational inequality on the first \(N\) Bessel modes proves the strict upper bound \(NaB\) for every finite sum of shifts. For \(\nu>1\), \(M_2-1/3=2(\nu^2-1)/(3c_i^2)>0\). Removing the constant term \(a h^2/3\) of \(W_h\) leaves \(a h^4v^2/15+O(h^6)\) in operator norm. First-order perturbation at a fixed simple eigenvalue gives the opposite sign for every fixed finite prefix at sufficiently small \(h\).

## An elementary determinant for every angle at \(\lambda=2\)

The operator \(\partial_v-h\cot(hv)\) takes the free solution \(\sin(zv)\) into the regular solution for potential \(2h^2\csc^2(hv)\). Its leading coefficient at zero is \(z(h^2-z^2)v^2/3\). The unit-normalized characteristic and its zero-angle limit are therefore
\[
 F_{2,h}(z)=\frac{3[z\cos z-h\cot h\,\sin z]}{z(h^2-z^2)},
 \qquad g_2(z)=\frac{3(\sin z-z\cos z)}{z^3}.
\]
The apparent poles are removable. Put \(\gamma=h\cot h\). Their ratio at \(it\) is exactly
\[
 \frac{t^2(t-\gamma\tanh t)}{(t^2+h^2)(t-\tanh t)}.
\]
Its logarithm has first coefficient \(B\) and second coefficient \((1-\gamma^2)/2-h^2\) in powers of \(1/t\). Removing the constant-shift term \(2B\sum_i(t^2+c_i^2)^{-1}=B/t-2B/t^2+O(t^{-3})\) leaves \(3B-B^2/2-h^2\), the full-angle value of \(T_2\).

## An exact endpoint spectrum for every \(\lambda>1\)

At \(h=\pi/2\), \(C_{2i-1}^\lambda(\cos(\pi v/2))\), multiplied by the regular sine factor, has its \(i\)-th Dirichlet zero at \(v=1\). This follows from odd parity and the \(i-1\) positive interior zeros of the Gegenbauer polynomial. Hence \(\xi_i=(i+(\lambda-1)/2)\pi\) for every \(i\).

Set \(\alpha=(\lambda+1)/2\). The paired endpoint product at \(it\), normalized to one at zero, is \(\Gamma(\alpha)^2/|\Gamma(\alpha+it/\pi)|^2\). In its logarithm the leading terms are \(t-\lambda\log t+C\), the \(t^{-1}\) coefficient vanishes, and the \(t^{-2}\) coefficient is \(-\pi^2 B_3(\alpha)/3\) by Stirling's expansion. Here \(B_3(\alpha)=\alpha(\alpha-\tfrac12)(\alpha-1)=a(\lambda+1)/8\). The unperturbed \(I_\nu(t)/t^\nu\) product has the same leading terms up to a constant, followed by \(-a/(2t)-a/(4t^2)+O(t^{-3})\). These two Bessel coefficients also follow by inserting its logarithmic derivative into \(g(it)''+(2\lambda/t)g(it)'-g(it)=0\), where the derivatives are taken with respect to \(t\). Removing \(a\sum_i(t^2+c_i^2)^{-1}\) from the log ratio gives
\[
 T_\lambda(\pi/2)=a\left[\frac{2\lambda+1}{4}-\frac{\pi^2(\lambda+1)}{24}\right],
\]
which agrees with the regularized trace at its closed right endpoint.
