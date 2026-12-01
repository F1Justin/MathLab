# The half-height exponent under one real Laplace bound

For a real even integrable window \(V\) of mass one and support in \([-R,R]\), suppose \(B=V*V\ge0\). Write \(m_V(s)=\int e^{st}V(t)\,dt\). The three optimal exponents in the [subexponential-tilt theorem](subexponential-tilt-exponent.md) remain exactly \(\rho/2\) under the single scalar condition
\[
                         \log(1+m_V(\rho))=o(R).                        \tag{1}
\]
Thus the same conclusion for autocorrelation \(L^1\) error, positive exterior first moment with vanishing interior error, and normalized complete WT cost holds even when the tilted total variation of the original signed window is large. The attaining double-radius family has bounded tilted total variation and hence satisfies (1).

The square has nonnegative density, positive mass, and support in \([-2R,2R]\). The entire Fourier transform in the convention \(e^{-izt}\) gives
\[
  |\widehat V(x+is)|^2=|\widehat B(x+is)|
        \le \int e^{st} B(t)\,dt=m_V(s)^2,\qquad s,x\in\mathbb R.      \tag{2}
\]
The rightmost integral is strictly positive, hence \(m_V(s)\) stays positive on the real axis by continuity from mass one. If \(v_R\to\rho\), nonnegativity and the compact support give \(m_V(v_R)\le e^{R|v_R-\rho|}m_V(\rho)\).

For any even real smoothing kernel \(\phi\) with support radius \(h\) and \(e^{st}\phi\in L^2\), set \(F=V*\phi\). Cauchy–Schwarz on its support, Plancherel on the shifted Fourier line and (2) yield
\[
 \int e^{st}|F(t)|\,dt
       \le \sqrt{2(R+h)}\,m_V(s)\,\|e^{st}\phi\|_2 .                   \tag{3}
\]
Indeed multiplication by \(e^{st}\) turns convolution into convolution of the weighted factors, so no contour displacement is needed for this Plancherel step. With the fixed smooth filter and \(s=\rho\) the last factor is bounded. In the moving-reference proof \(s=v_R\), \(h=o(R)\), and the repeated nonnegative probability boxes convolved with a fixed \(\psi\) give \(\|\phi_R\|_2\le\|\psi\|_2\); weighting costs at most \(e^{|v_R|h}\). In both cases (1) and (3) supply exactly the subexponential tilted variation of the **smoothed** \(F\) required by the sign argument. All other hypotheses of that argument follow from the relevant error and the reference, as checked in the [independent review](../verification/subexponential-tilt-review.md).

In particular any fixed target rate \(\gamma>\rho/2\) forces \(m_V(\rho)\ge e^{c_\gamma R}\) for all large \(R\) whenever \(\|B-A\|_1\le e^{-\gamma R}\), or \(T\le e^{-\gamma R}\) with sufficiently small interior error, or the complete normalized excess \(\Delta\le e^{-\gamma R}\). Otherwise a sequence with exponent of \(m_V(\rho)\) tending to zero contradicts the preceding result; in the moment case choose the putative exceptional interior errors tending to zero at the same time. The mass-one condition can be replaced by a positive mass bounded away from zero in the cutoff application below.

## A signed exterior integral and its dependence on the radius ratio

Let \(b_a\) be the normalized canonical cutoff, \(\delta_a=a^{-3/2}e^{-\rho a}\). Fix \(1<B_0<2\) and \(K<\infty\). If the real even \(V_a\) satisfy \(R_a\le B_0a,\ \|V_a-b_a\|_2\le K\delta_a\), and \(V_a*V_a\ge0\), then for all sufficiently large \(a\),
\[
             \int_a^{R_a}e^{\rho t}V_a(t)\,dt
                   \ \ge\ \exp\{c(2-B_0)^{3/2}a\}.                    \tag{4}
\]
Here \(c>0\) can be chosen independent of the fixed \(B_0,K\); the required starting radius may depend on them. The integrand in (4) uses the actual sign of \(V_a\).

The masses of these windows tend to one since \(\|V_a-b_a\|_1\le\sqrt{2\max(R_a,a)}K\delta_a\). Thus \(m_{V_a}(\rho)>0\) eventually by (2). The tilted integral over \([-a,a]\) differs from that of the cutoff by \(O_K(a^{-3/2})\), by Cauchy–Schwarz on \(e^{\rho t}\); the latter integral is bounded by the canonical tail. The part with \(t<-a\) is \(O_K(e^{-\rho a}\delta_a)\) by the same estimate on the decaying exponential there. It suffices to prove the lower exponential rate for \(m_{V_a}(\rho)\). Positivity ensures a large scalar Laplace value is a net positive contribution.

Write \(d=2-B_0\in(0,1)\), \(b=2-3d/4,\ \xi_*=2-d/2\). We track the dependence on \(d\) in the [cut-removal proof](subexponential-tilt-exponent.md). Work on any sequence with \(m_{V_a}(\rho)\le e^{\tau a}\) and a fixed \(d\). Use the fixed nonnegative compact smoother with nonzero transform at the canonical branch point. Its smoothed window is supported in \([-ba,ba]\) for large \(a\); (3) gives its tilted variation at most \(\exp(\tau a+o_d(a))\). Fixed multiplicative constants depending on \(K,d\) can be included in \(o_d(a)\).

On \(|\xi-\xi_*|\le d/32\) both \(\xi-b\) and \(2-\xi\) are bounded below by fixed positive multiples of \(d\). The shifted-line error in the macroscopic convolution is thus \(\exp(-c_1da+\tau a+o_d(a))\), and the squared closeness error is at most \(\exp(-c_1da+o_d(a))\). The hard frequency error is absent for the fixed filter. The analytic amplitude \(P_a(z)\) has the a priori bound \(\exp(\tau a+o_d(a))\) on \(\Re z\ge b+d/16\). In coordinates \(Z=(z-\xi_*)/d\), the half-period sample mesh is \((\pi/y)/(ad)\). The binomial forward difference and interpolation argument now has a fixed spatial interval and large parameter \(ad\). In detail one can use orders \(\lfloor\alpha ad\rfloor,\lfloor\eta ad\rfloor\) with sufficiently small fixed \(\alpha,\eta>0\): their normalized derivative or interpolation remainders have the bounds \(\exp(\tau a+o_d(a))q^{\lfloor\alpha ad\rfloor}\) and \(\exp(\tau a+o_d(a))(q')^{\lfloor\eta ad\rfloor}\) with fixed \(q,q'<1\). The lower bound on the signed samples gives the required exponentially small middle samples exactly as in the original proof. Thus when \(\tau<c_2d\) the recovered amplitude is \(\le e^{-c_3da}\) on a disk of radius \(c_4d\) centered at \(\xi_*\), with fixed positive \(c_i\).

In these coordinates the cut-removal operator uses \(-\partial_Z/(ad)\). The canonical cut density and its inverse have fixed analytic radii independent of \(d\); Taylor degree \(\lfloor\eta' ad\rfloor\) therefore gives the geometric Cauchy bound and an error \(\exp(-c_5da+\tau a+o_d(a))\) after integration against the tilted measure. The extension of the cut integral beyond its endpoint costs \(\exp(-c_6 da+\tau a+o_d(a))\) by \(\Re z-b\gg d\). Reducing \(c_2\) gives the normalized fractional transform \(H_a(\zeta)=\int(1-\zeta u)^{-3/2}\,d\nu_a(u)\) of that proof with bound \(e^{-c_7 da}\) on a disk of radius \(c_8 d\) centered at \(x_0=1/\xi_*\). The transform's full analytic disk has radius \(D=1/b\). The initial distance to its outer boundary is \(D-x_0=d/(4b\xi_*)\asymp d\), uniformly for \(0<d<1\).

The motion of this disk toward the endpoint can be handled using the slit-domain continuation of the fractional transform. Set
\[
 \zeta(w)=\frac{2w}{b(1+w^2)},\qquad
 J_a(w)=\int\left(\frac{1+w^2}{1-2(u/b)w+w^2}\right)^{3/2}d\nu_a(u),\qquad |w|<1.
\]
The powers are the analytic branches normalized to one at zero. The denominator factors have both roots on the unit circle for every \(u\in[-b,b]\). Thus \(J_a\) is analytic throughout the disk, agrees with \(H_a(\zeta(w))\) near zero and along the real segment leading to \(x_0\), and has the bound \(C(1-|w|)^{-3}\|\nu_a\|\). The preimage \(w_0\in(0,1)\) of \(x_0\) obeys
\[
 1-b x_0=\frac{(1-w_0)^2}{1+w_0^2},\qquad e:=1-w_0\asymp\sqrt d .
\]
On \(|w-w_0|\le c e\) the derivative \(2(1-w^2)/[b(1+w^2)^2]\) is \(O(e)\), with a universal constant for small fixed \(c\). This disk maps into the proved small disk of radius \(c_8d\) about \(x_0\) after reducing \(c\). Hence \(|J_a|\le e^{-c_7 d a}\) there.

Put \(s=1-e/4,\ A=w_0/s\), and \(w=s(A+v)/(1+Av)\). Then \(1-A\asymp e\) and for \(|v|\le r\) with fixed sufficiently small \(r>0\), the bound \(|w-w_0|\le s(1-A^2)r/(1-r)\) places \(w\) in that smallness disk. On \(|v|<1\) the a priori bound is \(C(1-s)^{-3}\|\nu_a\|=\exp(\tau a+o_d(a))\). All \(|w|\le1/8\) satisfy
\[
  |v|\le\frac{A+|w|/s}{1+A|w|/s}\le1-c'e
\]
with fixed \(c'>0\). The three-circle theorem between radii \(r\) and \(1\) retains at least \(-\log(1-c'e)/\log(1/r)\gg\sqrt d\) of the logarithmic deficit. Thus on \(|w|\le1/8\) one has \(|J_a(w)|\le\exp((\tau-c_{10}d^{3/2})a+o_d(a))\). The inverse \(w=b\zeta/(1+\sqrt{1-b^2\zeta^2})\) maps, for example, \(|\zeta|\le1/40\) into \(|w|\le1/8\) uniformly in \(b\). The same bound follows there for \(H_a\).

If \(\tau<c_{10}d^{3/2}/2\), Cauchy's inequality gives exponential moment bounds there. In the final polynomial test one can use \(u_0=1/2,\ J=4\), a fixed neighborhood of \(u_0\) inside \((0,1)\), and degree \(k=\lfloor c_{11}d^{3/2}a\rfloor\). Its coefficient norm with moment weights grows as at most \(C^k\), while off the chosen neighborhood its modulus is at most \(e^{-c_{12}k}\) throughout \([-b,b]\), with fixed constants. First take \(c_{11}\) small enough for the moment bound and then \(\tau\le c_{13}d^{3/2}\) small enough for the off-neighborhood variation. Inside the neighborhood, \(F-S=O_K(\delta_a)\) uniformly after smoothing. The nonoscillatory cut term has size comparable to \(a^{-1/2}k^{-1/2}\) with nonzero fixed leading coefficient, while the other oscillation costs \(O(a^{-3/2})\) by bounded variation. This fixed-\(d\) algebraic size contradicts both exponential bounds. Hence no such sequence with \(\tau=c_{13}d^{3/2}\) exists. Removing the bounded interior and the negligible negative exterior, and reducing the final constant \(c\), proves (4).
