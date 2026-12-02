# A translated Airy boundary and the \(22/27\) range

Fix \(j\ge4,\ r=j-1,\ \alpha=(r+1)/(3r)\). For every fixed \(K>0\) there are \(c_{j,K}>0,\ N_{j,K}\) such that
\[
 n\ge N_{j,K},\quad r\le e\le c_{j,K}n,\quad 0<\eta\le1,\quad
 \eta(e+1)^r\le K n^{r-1+\alpha}
 \quad\Longrightarrow\quad U_{n-r,e-r,\eta}\prec U_{n,e,\eta}.
 \tag{1}
\]
The roots of both rows are simple and negative and every upper root has positive velocity. At threshold four and full activity this permits \(e\le M n^{22/27}\) for every fixed \(M\) and all sufficiently large \(n\) depending on \(M\). The exponent for general \(r\) is \(1-1/r+(r+1)/(3r^2)\).

The scale \(\alpha\) places the eligible activity in the leading Airy argument itself. Write \(a,\delta,u_*,\Delta\) for the real ordinary fold radius, Airy length, physical fold parameter and marking length of the [ordinary proof](../../../papers/editions/large-blocks/large-blocks.tex). With \(a_1=\binom er\) put
\[
     \bar\beta=\eta a_1 a^r/n^r,\qquad \gamma=\bar\beta\delta/a .
 \tag{2}
\]
On the Airy range the leading scalar in the old coordinate \(\xi=(u-u_*)/\Delta\) is now \(\operatorname{Ai}(-\xi-r\gamma)\) after normalization. A real right cut at \(\xi=-r\gamma\) is therefore uniformly nonzero along the activity path.

## Amplitude and local Gaussian error

A contradiction to (1) gives \(n\to\infty,\ e=o(n)\), a first loss, and \(k_n=\eta(e+1)^r/n^{r-1}\le K n^\alpha\). The bounded case was proved previously. Along the remaining subsequences \(e\ge c_j n^{(r-1)/r}\), \(k_n=o(e)\) and \(k_n=o(\sqrt n)\), since \(r\ge3\) and \(\alpha<1/2\). The [Gamma comparison](polynomial-ordinary-activity.md) therefore gives \((\log M)'=1+o(1)\) and \(H'=1+o(1)\) on the required disk, uniformly for all lower activities. The exterior proof still excludes \(u/n\to\infty\), so allow \(u/n\le C\) on a subsequence. At each ordinary radius \(R\) write \(\beta=\eta a_1(1+u)R^r/n^r=O_{j,C}(k_n)\), \(B(z/R)=M(-\beta(z/R)^r)\). Square-root and phase estimates below use the actual amplitude at the saddle \(z_+=Re^{iq}\), with \(y=\Im z_+\).

Use the scalar and centered insertions (5) of the Gamma comparison. On a bounded arclength displacement \(l\) from either peak, their differences from the saddle values are bounded by
\[
         C l(\beta/R+1/y)\exp(C\beta l/R).
 \tag{3}
\]
At compact radii these have Gaussian mean \(o(1)\) since \(\beta=o(\sqrt n)\). On the growing circular branch the Gaussian curvature is \(\asymp\Lambda\), \(y\asymp1\), \(R\sqrt\Lambda\gg\sqrt n\), and \(\Lambda\gg n^{(r-2)/r}\) as proved in the Gamma comparison. Thus the local error is still \(o(1)\). In both cases one may separate the bounded actual peak value times the ordinary local phase error from the variation (3) integrated against the actual Gaussian majorant.

On the moving folded contours \(R\asymp a\asymp n^{1/r}\) and \(L\asymp n^{(r-2)/r}\). Here \(\beta/(RL^{1/3})=O_{j,C,K}(1)\). On the near-fold tilted arc the [ordinary inequality](../../../papers/editions/large-blocks/large-blocks.tex) gives a real exponent loss \(cL l^2(y+l)\) measured from the peak, for the portion assigned to that peak. After setting \(p=l\sqrt{Ly}\), the two coefficients in (3) have sizes
\[
 \frac{\beta}{R\sqrt{Ly}}=O_{j,C,K}((Ly^3)^{-1/6}),\qquad
 \frac1{y\sqrt{Ly}}=(Ly^3)^{-1/2}.
\]
Thus the Gaussian mean of (3) is \(O_{j,C,K}((Ly^3)^{-1/6}+(Ly^3)^{-1/2})\) for \(Ly^3\ge1\), by integrating \(|p|e^{C_{j,C,K}|p|-cp^2}\). The scalar cubic phase error is \(O((Ly^3)^{-1/2})\). On the vertical pieces with \(y\) bounded below, the same variation tends to zero by the \(L^{-1/2}\) width, since \(\beta/R=O(L^{1/3})\). The two leading real quantities are the orthogonal components of one complex number of modulus one. A sufficiently high fixed Airy cutoff, chosen after \(j,C,K\), ensures errors below \(1/4\), once the separated arcs have been controlled.

## Separated arcs and the harmonic at the marked block size

For all bounded normalized contour coordinates the log-derivative bound gives the relative modulus estimate
\[
 |B(z/R)/B(z_+/R)|\le \exp(C_j\beta |z-z_+|/R),
 \tag{4}
\]
by joining the two coordinates in their containing disk. Conjugation permits the nearer of the two peaks. The centered factor globally costs \(O(1/\sin(rq))\), a polynomial at and above the Gaussian cutoff. On the Airy side the global cost after centering is \(O(a/\delta)\).

It suffices to supply the details of (4) on the growing coefficient circles and the outer parts of the fold contours. Write \(s>0\) for \(sS'(s)=n\), \(b=\Re z_+,\ R\asymp b,\ \Lambda=u e^b\). On the circular branch \(P\le b\le s-M_0\) the saddle height satisfies \(|y-\pi|\le1/2\), with large fixed \(P,M_0\). On the radius-\(R\) circle, ignoring constants, the real ordinary exponent is
\[
 (1+u)\Re S(Re^{i\phi})-u e^{R\cos\phi}\cos(R\sin\phi).
\]
Because \(R=O(s)\), the exact formula for \(\beta\) gives
\[
        \frac{\beta}{(1+u)R^{r-1}}
        =\frac{\eta a_1 R}{n^r}=O_j(k_n s/n)=o(1).                  \tag{5}
\]
This uses \(\alpha+1/r<1\). On the small right arc up to height \(2\pi\), outside fixed arclength peak neighborhoods, the ordinary loss is \(c\Lambda\) and (4) costs \(\exp(O(\beta/R))\). Uniformly \(\beta/R=o(\Lambda)\). Indeed for \(b\le s/2\) one has \(b\Lambda\gg n\); for \(b\ge s/2\), \(\Lambda\gg b^{r-2}\) and \(\beta=o(b^{r-1})\) because \(\alpha<(r-1)/r\). These losses dominate polynomial lengths and normalizing factors.

Let \(\phi_0=\arcsin(2\pi/R)\). Up to a fixed small angle \(\theta_0<\pi/(2r)\), the upper envelope
\[
        (1+u)\Re S(Re^{i\phi})+u e^{R\cos\phi}
\]
is decreasing. At \(\phi_0\) the [growing-circle geometry](../../../papers/editions/large-blocks/large-blocks.tex) bounds even this envelope below the peak by \(c(\Lambda/b+(1+u)b^{r-2})\). Explicitly the envelope drop from the saddle angle to \(\phi_0\) is at least this order, and its excess over the true saddle there before the drop is \(O(\Lambda [1/b+(1+u)b^{r-2}/\Lambda]^2)\); choosing the fixed \(P,M_0\) sufficiently large absorbs that excess. From \(\phi_0\) to \(\phi\) retaining only the highest power in the decreasing envelope gives additional loss \(c(1+u)R^r(\phi^2-\phi_0^2)\) by \(\sin(r\phi)\gg_j\phi\). The total loss is at least \(c'_j[\Lambda/b+(1+u)R^r\phi^2]\). The ratio (4) costs \(\exp(C_j\beta\phi)\); by (5) this consumes a vanishing fraction of the loss, since \(R\phi\ge2\pi\). The remaining gap is at least \(c n^{(r-2)/r}\).

For \(\theta_0\le\phi\le\pi\) the adjacent harmonics \(r,r-1\) cannot both have cosine one, by coprimality and compactness. Thus \(S(R)-\Re S(Re^{i\phi})\gg_j R^{r-1}\), whereas \(S(R)-\Re S(z_+)=O_j(R^{r-2})\). The exponential contribution at the saddle is at least \(c\Lambda\); on this remote arc its absolute value is \(O(\Lambda e^{-c'b})\). Consequently the loss dominates \((1+u)R^{r-1}+\Lambda\), which absorbs the global \(\exp(C_j\beta)\) by (5). The negative angles have identical bounds.

On the fold contours take a large fixed height \(Y\) for the vertical segment and connectors, as in the ordinary proof. On separated bounded-height pieces the drop \(cL\) dominates \(\exp(C_Y\beta/R)\) since \(\beta/R=O(L^{1/3})\). On the closing circle at angles from its join up to a small fixed \(\theta_0\), the ordinary bound is \(c n\phi^2-O(L)\). Since \(n/a^2\asymp L\), the choice of large \(Y\) gives a remaining loss \(c'n\phi^2\) there. The closing radius differs from the saddle radius by \(O_Y(1)\); hence (4) costs at most \(\exp(C_Y\beta(\phi+1/a))\). Here \(\phi\ge cY/a\), and \(\beta a/n=o(1)\) by the exponent in (1). On larger angles the two highest powers give a loss \(c a^{r-1}-O(L)\), absorbing the global \(\exp(C_j\beta)\). These bounds apply uniformly also on the bounded Airy window, whose physical parameter satisfies \(u e^a=O(L)\), using \(a\) as the comparison point. They complete the Gaussian estimates.

## The translated fold

For every fixed bounded interval of real \(\xi\), set \(u=u_*+\xi\Delta\), \(R=a\), and use the positive divisor \(M(-\bar\beta)\). Here \(u=o(1)\) exponentially fast in \(a\), uniformly on this interval, so that \(\beta=(1+u)\bar\beta\) differs from \(\bar\beta\) by \(o(1)\). Moreover \(\gamma\) in (2) stays bounded. On compact \(w\)-disks with \(z=a+\delta w\), equation (4) of the Gamma comparison and the binomial expansion give
\[
 \frac{B(z/a)}{M(-\bar\beta)}=\exp(-r\gamma w)+o(1),\qquad
 \frac{H(-\beta(z/a)^r)-H(-\beta)}{\beta\delta/a}=-r w+o(1).
\]
The second identity uses \(H'=1+o(1)\) uniformly before dividing out the activity. On the central vertical arc the scalar ratio costs at most \(\exp(C_{j,C,K}(1+|\Im z|/\delta))\) by (4); the divided centered fraction costs \(C(1+|\Im z|/\delta)\). The quadratic Gaussian decay in this variable on the vertical Airy contour dominates both. Separated pieces have just been bounded. Multiplication of the ordinary exponent \(-w^3/3-\xi w\) by the new scalar amplitude therefore translates the two limiting integrals to
\[
 \operatorname{Ai}(-\xi-r\gamma)+o(1),\qquad
 r\,\frac{d}{d\xi}\operatorname{Ai}(-\xi-r\gamma)+o(1),
\]
where \(\gamma\) is independent of \(\xi\). The errors are uniform on fixed compact intervals and bounded \(\gamma\), by the same majorants. The two values have no simultaneous zero, since the Airy equation has uniqueness. In particular at \(\xi=-r\gamma\) the upper coefficient remains nonzero along the entire activity path. This cut is positive in the physical \(u\) coordinate for all large ranks because \(\Delta/u_*=O(L^{-2/3})\). At zero activity it is the ordinary cut, with all upper roots to its exterior. Continuity up to first loss, positivity of the row constant, and the exterior emergence of the additional roots keep the interval between this moving cut and \(u=0\) free of upper roots. The fixed Gaussian cutoff and this Airy window now exclude the putative first loss. The deletion identity yields strict upper-root velocity as in the [bounded theorem](bounded-ordinary-activity.md).
