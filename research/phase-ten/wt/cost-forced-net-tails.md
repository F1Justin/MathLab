# Exponential cost forces a positive signed window tail beyond its effective core

Let \(V=V_R\) be a real even complete WT window, supported on \([-R,R]\), with mass one, energy \(4/3\), nonnegative autocorrelation \(B=V*V\), and an admissible table of normalized excess \(\Delta\). Suppose along a sequence \(R\to\infty\) that
\[
          \Delta\le e^{-\gamma R+o(R)},\qquad \gamma>\rho/2,
\]
where \(\rho\) is the nearest ramp-root branch height. Write \(m(s)=\int e^{st}V(t)\,dt\), and fix \(0<\tau<\liminf R^{-1}\log m(\rho)\). Such a \(\tau\) exists by the [single-Laplace lower bound](single-laplace-exponent.md). No distance from a prescribed cutoff is assumed. Define the actual signed hard tail
\[
                    Q_R(a)=\int_a^R e^{\rho t}V(t)\,dt .                 \tag{1}
\]
For every fixed \(0\le c\le1\) with \(\rho c<\gamma+\tau\), there exists \(d>0\) such that **all** cutoffs \(0\le a\le cR\) satisfy
\[
                      Q_R(a)=m(\rho)(1+O(e^{-dR})).                     \tag{2}
\]
More strongly, the Fourier transform on the entire line of height \(\rho\) is approximated by its restriction to \([a,R]\), with error \(O(e^{-dR}m(\rho))\) uniformly in the real frequency. Thus the original signed window has exponentially large positive **net** tails beyond \(\gamma R/\rho\). All these conclusions use the actual sharp integration boundaries.

## Approximation on a growing real-frequency band

The [stability and moment inequalities](uniform-cost-stability.md) give \(\epsilon=\|B-A\|_1\le e^{-\gamma R/2+o(R)}\) and \(T=\int_1^{2R}tB(t)dt\le3\Delta/4\). Put \(C_R(z)=\int_{-1}^1e^{-izt}B(t)dt\). On every fixed horizontal strip \(C_R-\widehat A\) and its first two derivatives are \(O(\epsilon)\). Choose \(0<\mu<\gamma/4\), \(M=e^{\mu R}\), and a fixed height \(H>\rho\) below the next ramp zeros. On the rectangle \(|\Re z|\le M,\ 0\le\Im z\le H\), the analytic square root \(g_R=\sqrt{C_R}\) may be slit upwards from the two simple zeros \(\pm y_R+i\rho_R\), where \(|y_R-y|+|\rho_R-\rho|=O(\epsilon)\). Indeed away from two fixed disks the ramp transform has modulus at least \(c(1+|\Re z|)^{-2}\), which exceeds the error uniformly, and Rouché applies on the disks. On all of the rectangle \(|g_R(z)|\le C/(1+|\Re z|)\), from the corresponding upper bound on \(\widehat A\) and \(\epsilon M^2=o(1)\). The branch is positive on the real line segment. There \(|\widehat V^2-C_R|\le2T\) and \(T M^2=o(1)\) give \(\widehat V>0\) by its value at zero, hence
\[
           |\widehat V(x)-g_R(x)|\le C T(1+|x|)\quad (|x|\le M).        \tag{3}
\]
These are the moving-root estimates of the [exterior moment proof](strict-exterior-loss.md) on an exponential band afforded by the complete cost.

Choose a fixed real even smooth nonnegative probability density \(\phi\) supported in \([-1,1]\), and put \(F=V*\phi\). Let \(S\) have Fourier transform \(g_R(x)\widehat\phi(x)\mathbf1_{[-M,M]}(x)\). On real points outside the band \(|\widehat V|^2=|\widehat B|\le1\). Smoothness gives \(|\widehat\phi(x)|\le C_N(1+|x|)^{-N}\), also on the fixed strip up to a uniform constant. Since \(M=e^{\mu R}\), for any fixed \(D>0\) we may use a large fixed \(N\) to make both the omitted Fourier integrals and the two cut-deformation side integrals \(O_D(e^{-DR})\). Formula (3) and integrability of \((1+|x|)\widehat\phi(x)\) then give \(\|F-S\|_\infty\le e^{-\gamma R+o(R)}\).

At \(0\le t\le R+1\), deforming the finite integral for \(S\) to \(\Im z=H\) gives
\[
 |S(t)|\le C(1+t)^{-3/2}e^{-\rho_R t}
                +C(1+R)e^{-H t}+O_D(e^{-DR}).                          \tag{4}
\]
Each cut jump is bounded by \(C v^{1/2}\) at vertical distance \(v\) from its moving simple zero, uniformly up to the fixed top line. This follows from bounded first derivatives on the fixed cut disks and boundedness on their fixed extensions. The upper side has integral \(O(1+\log M)=O(1+R)\) from the global upper bound on \(g_R\). Formula (4) also holds for \(-R-1\le t\le0\) with \(|t|\), by evenness. On the entire real line the elementary Fourier bound gives \(|S|\le C(1+R)\). Thus \(\int_{-\infty}^a e^{\rho t}|S(t)|dt=O(1+R)\) uniformly for \(0\le a\le R\), using \(R|\rho_R-\rho|=o(1)\).

## A signed interval inequality and the real tail

For every real fixed \(s\), every interval \(I\), and every real frequency \(\xi\), the original window satisfies
\[
            \left|\int_I e^{(s-i\xi)t}V(t)dt\right|
                      \le C_s(1+R)m(s).                                 \tag{5}
\]
First \(m(s)\ge1\) since \(m(s)^2=\int\cosh(st)B(t)dt\ge1\), with the positive sign fixed by continuity. Moreover \(\sup_\omega|\widehat V(\omega+is)|\le m(s)\), by the same transform of the nonnegative square. Intersect \(I\) with \([-R,R]\). Smooth its indicator with a compact probability kernel \(\phi_h=h^{-1}\phi(\cdot/h)\) of width \(h=e^{-2(|s|+1)R}\). Its Fourier \(L^1\) norm is \(O(1+\log(2+|I|/h))=O_s(1+R)\), by integrating \(\min(|I|,2/|x|)(1+h|x|)^{-2}\). The integral against the smoothed indicator is bounded by this norm times \(m(s)/(2\pi)\), uniformly after frequency translation by \(\xi\). The indicator error has \(L^2\) norm \(O(\sqrt h)\), as it is bounded and lies within \(h\) of the endpoints. Its contribution is \(O(e^{|s|R}\|V\|_2\sqrt h)=O(e^{-R})\). This proves (5) at every physical boundary.

Take \(c<c_1<1\) with \(\rho c_1<\gamma+\tau\); inequality (7) below ensures \(\gamma+\tau<\rho\). Put \(\delta_0=\tau-\max(0,\rho c_1-\gamma)>0\). Choose a fixed \(0<q<\rho\) so small that \(q c_1<\delta_0/2\). Split the signed integral of the fixed smooth \(F\) at \(c_1R\), at slope \(s=\rho-q\). On the lower part, (4) and \(\|F-S\|_\infty\le e^{-\gamma R+o(R)}\) bound its absolute integral by \(O(1+R)+e^{(\rho c_1-\gamma)R+o(R)}\). On the upper part use
\[
   \int_{c_1R}^{R+1} e^{(\rho-q)t}|F(t)|dt
      \le e^{-q c_1 R} C\sqrt{R+1}\,m(\rho).
\]
The last bound follows by Cauchy–Schwarz on the support and Plancherel for \(e^{\rho t}F(t)\), using the entire horizontal-line bound from (5)'s proof and the fixed \(\|e^{\rho\cdot}\phi\|_2\). The complete integral of \(F\) at \(s\) equals \(m(s)m_\phi(s)\). Since \(m(\rho)\ge e^{\tau R}\) eventually, the two parts give \(m(\rho-q)\le e^{-q c_1R+o(R)}m(\rho)\).

For any frequency \(\xi\) apply (5) to the primitive \(P(v)=\int_{-R}^v e^{(\rho-q-i\xi)t}V(t)dt\). Integrating \(e^{qt}dP(t)\) by parts bounds the omitted original mass through \(a\) by \(2C(1+R)e^{qa}m(\rho-q)\). For \(a\le cR\) this is \(e^{-q(c_1-c)R+o(R)}m(\rho)\), uniformly also in \(\xi\). This proves the full Fourier assertion and (2) at \(\xi=0\).

## A finite-radius primitive estimate

Let \(W\) be the canonical even unit-mass root, \(g=\widehat W=\sqrt{\widehat A}>0\) on the real line and \(L(t)=e^{-\rho t}\mathbf1_{t\ge0}\), with Fourier multiplier \((\rho+ix)^{-1}\). For any normalized window of the present type with \(\epsilon=\|B-A\|_1\) small, including at finite radius, one has the radius-independent primitive bound
\[
                     \|L*(V-W)\|_\infty\le C\sqrt\epsilon .            \tag{6}
\]
In fact \(c/(1+|x|)\le g(x)\le C/(1+|x|)\). Take \(M_0=c_0\epsilon^{-1/2}\) with small fixed \(c_0\). On the band \(\widehat V\) stays positive and differs from \(g\) by \(O(\epsilon(1+|x|))\). Its contribution after multiplication by \(\widehat L\) is \(O(\epsilon M_0)\). Off the band the **exact energy equality** and Plancherel give
\[
   \int_{|x|>M_0}|\widehat V(x)|^2 dx
      \le\int_{|x|>M_0} g(x)^2 dx+2M_0\epsilon
                     =O(M_0^{-1}+\epsilon M_0).
\]
The same upper bound holds for \(g\) there. Since \(\|\widehat L\|_{L^2(|x|>M_0)}=O(M_0^{-1/2})\), Cauchy–Schwarz bounds the high-frequency inverse integral by \(O(\sqrt\epsilon)\) as well. This proves (6). The weighted canonical integral on the whole real line is absolutely convergent by its \(e^{-\rho |t|}(1+|t|)^{-3/2}\) tail. Consequently the part of \(m(\rho)\) lying below any \(a\ge0\) has absolute value at most \(C+C e^{\rho a}\sqrt\epsilon\).

## A rate envelope for the real Laplace transform

For every fixed real \(s\) one has
\[
        \limsup_{R\to\infty} R^{-1}\log m(s)\le (|s|-\gamma)_+.        \tag{7}
\]
The earlier unconditional [strict exterior loss](strict-exterior-loss.md) gives \(\gamma<\rho\) for every such family. The support of the fixed smooth \(F\) has radius at most \(R+1\). Integrating its uniform error \(e^{-\gamma R+o(R)}\) and (4) with weight \(e^{st}\) on that support gives rates at most \((|s|-\gamma)_+\), \((|s|-\rho)_+\), and \((|s|-H)_+\), respectively. Choose \(D>|s|+\gamma\) in the hard cut error and divide the resulting bound by the fixed positive \(m_\phi(s)\) to obtain (7). At \(s=\rho\) this converts the [quantitative Laplace price](single-laplace-exponent.md) into the unconditional inequality \(\gamma+c(2\gamma/\rho-1)^{3/2}\le\rho\) for \(\gamma\le3\rho/4\), with the quantitative lower bound clipped at \(d=1/2\) for larger \(\gamma\).

For any locally uniform subsequential limit \(k(s)=\lim R^{-1}\log m(s)\), (7) gives \(k=0\) on \([-\gamma,\gamma]\). The [strict-convexity theorem](tilted-spectral-gap.md) gives \(k(\rho)>0\) and a continuum of distinct derivatives near \(\rho\). At differentiability points \(s\) in a sufficiently small interval about \(\rho\), the preferred location \(u=k'(s)\) of the tilted smoothed window satisfies
\[
                     s u-k(s)\ge\gamma.                                \tag{8}
\]
To check this, the tilted absolute mass of the fixed smooth window grows at rate \(k(s)\) and concentrates at \(t/R=u\) by that theorem. Its part on \(t<0\) is polynomially bounded since \(s>0\) and (4) holds there. Near \(u\ge0\), its rates per unit length are bounded, using (4) and the uniform \(O(e^{-\gamma R+o(R)})\) approximation, by \(s u-\gamma\) and \((s-\rho)u\), letting the neighborhood shrink. The second rate is less than \(k(s)\) throughout a small fixed interval since \(|u|\le1\) and \(k(\rho)>0\). The top-line term has no greater rate than the latter. This proves (8); in particular these preferred physical locations exceed \(\gamma/\rho\) by a fixed amount near \(\rho\), uniformly for the chosen subsequential limit. Both the integral localization and this constraint follow from the actual cost and positivity.

## Local signed mass and spectrum of the original window

On the same subsequence take a differentiability point \(s\) of \(k\), write \(u=k'(s)\), and choose any fixed \(\delta>0\). With \(I_R=[(u-\delta)R,(u+\delta)R]\), there are \(d_{s,\delta}>0\) and a uniform bound
\[
 \sup_{\xi\in\mathbb R}\left|
       \int_{I_R} e^{(s-i\xi)t}V(t)dt-\widehat V(\xi+is)\right|
                \le m(s)e^{-d_{s,\delta}R} .                             \tag{9}
\]
For the earlier tail apply (5) at \(s-h\) and integrate by parts with \(e^{h t}\). The logarithmic rate of the bound after division by \(m(s)\) is no more than \(k(s-h)-k(s)+h(u-\delta)<0\) for small fixed \(h>0\). For the later tail reverse the primitive, use slope \(s+h\) and factor \(e^{-ht}\), giving \(k(s+h)-k(s)-h(u+\delta)<0\). The same proof works at a nondifferentiability when \(I_R/R\) contains the whole subgradient interval in its interior. It also applies at arbitrary fixed real slopes outside the special WT range when a limiting Laplace rate exists.

In particular the signed tilted mass on \(I_R\) is \((1+O(e^{-dR}))m(s)>0\). The [complex-frequency notch](tilted-spectral-gap.md) at \(y+i\rho\) persists on this same **sharp** local interval for all \(s\) sufficiently close to \(\rho\): the full transform there is exponentially small relative to \(m(s)\), using \(R\)-Lipschitz continuity of \(\log m\), and (9) removes the complement uniformly in frequency. At \(s>0\), write \([A,B]=I_R\cap[-R,R]\). The identity
\[
 \int_A^B e^{st}V(t)dt=e^{sA}\int_A^B V(t)dt+
                     \int_A^B s e^{sz}\left(\int_z^B V(t)dt\right)dz
\]
exhibits the left side as a positive weighted average of sharp unweighted suffix integrals times \(e^{sB}\). Thus some actual subinterval \([z,B]\) carries **positive unweighted net mass** at least \((1-O(e^{-dR}))e^{-sB}m(s)\). After division of logarithms by \(R\) this gives the lower bound \(k(s)-s(u+\delta)\). Any finite choice of different differentiability points in the strictly convex neighborhood of \(\rho\) gives distinct \(u\)'s; sufficiently small fixed \(\delta\)'s yield disjoint packets with these properties. They are statements about the original signed window and its measured Fourier integrals.
