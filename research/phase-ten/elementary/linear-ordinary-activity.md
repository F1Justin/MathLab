# A positive density of eligible labels at every physical activity

Fix \(j\ge4\) and \(r=j-1\). There are \(c_j>0,\ N_j\) such that
\[
        n\ge N_j,\qquad r\le e\le c_j n,\qquad 0<\eta\le1
        \quad\Longrightarrow\quad U_{n-r,e-r,\eta}\prec U_{n,e,\eta}.
 \tag{1}
\]
Both actual rows have simple negative roots and every upper root moves strictly right with activity. In particular every sequence \(r\le e=o(n)\) is covered at full activity, including threshold four. The proof supplies an existential positive density. The cutoff and the physical upper bound one for the insertion activity are fixed.

Suppose the assertion fails for every density and starting rank. Then along a first-loss sequence \(n\to\infty,\ e=o(n)\) there is a common negative root \(t=-u\). The fixed-tag theorem covers bounded \(e\). The [exterior analysis](../verification/recentered-tags-review.md) applies without another size bound when \(e=o(n)\), so pass to \(u/n\le C\). Write \(k=\eta(e+1)^r/n^{r-1}\). Bounded \(k\) was handled earlier; in the remaining case \(k=o(e)\) and \(k=o(n)\). The exact amplitude from the eligible-block expansion gives the total local phase, up to a real constant,
\[
 {\cal E}(z,u)=S(z)-uT_j(z)-n\log z+
             \log M\!\left(-\eta\binom er(1+u)z^r/n^r\right).        \tag{2}
\]
The logarithm exists on all the normalized contour disks below by the [two-deletion theorem](ordinary-amplitude-deletions.md). Indeed the ordinary radius bound gives \(\beta=\eta\binom er(1+u)R^r/n^r=O_{j,C}(k)=o(e)\). The same holds on any slightly enlarged fixed multiple of those disks. In this proof include the amplitude in the phase when locating its saddles.

## Bounds that preserve the ordinary angular gaps

Let \(H(w)=w M'(w)/M(w)\). On the needed disks \((\log M)'=1+o(1),\ H'=1+o(1)\), and \((\log M)^{(h)}=O_{j,h}(e^{1-h})\) for each \(h\ge2\); here \(e\) is the number of eligible labels. The last bound follows from Cauchy on the linear disk. More precisely, if \(\log M(w)=\sum_{l\ge1} c_lw^l\), with real coefficients, Cauchy gives \(|c_l|\le C_j e/(c'_j e)^l,\ c_1=n^r/(n)_{\underline r}=1+O_j(1/n)\). Therefore on the circle \(|z|=R\),
\[
      \log|M(-\beta e^{ir\phi})|=f_\beta(\cos r\phi),\qquad
      f_\beta'(x)=-c_1\beta+O_j(\beta^2/e)\quad(-1\le x\le1).            \tag{3}
\]
Use the Chebyshev expansion and \(\sup|T_l'|\le l^2\), obtained from \(|\sin(lv)|\le l|\sin v|\). The greatest ordinary power has coefficient \((1+u)R^r/r!\). Its real part and (3) together are a function of \(\cos(r\phi)\) whose derivative is \((1+o(1))(1+u)R^r/r!\), since \(\beta/((1+u)R^r)=\eta\binom er/n^r=o(1)\). This controls even the remote directions in which the leading harmonic recovers its maximum.

Use the continuous reference and then its nearest integer \(N=n+m\) from (5)–(6) of the [recentered-rank proof](recentered-ordinary-rank.md). These constructions continue with \(m=O_j(k)=o(n)\): the fixed-point derivative is now \(O_j(k/n)=o(1)\), and the larger analytic disk supplies the same \(H'\) estimate. Write \(sS'(s)=N,\ a_0=a(N)=s+1+O(1/s),\ L=h'(s)/s\asymp s^{r-2}\), \(h=zS'(z)\). If \(A=\eta\binom er a_0^r/n^r\), then \(m+rH(-A)=O(1)\). In particular \(s\asymp n^{1/r}\), \(s^2L\asymp n\). Relative to the ordinary phase of rank \(N\), (2) adds
\[
      \ell(z,u)=m\log(z/R)+\log M(-\eta\binom er(1+u)z^r/n^r).
\]
Restoring \(R^m\) in the coefficient integral is a positive scalar. At a root the activity insertion in the exact original coefficient is \(H(-\eta\binom er(1+u)z^r/n^r)\), and any real multiple of the scalar integral can be subtracted. This identity uses the current \(N\) only as a contour representation.

## Compact and growing coefficient circles

On compact ordinary radii bounded away from zero, the added nonconstant phase, divided by \(n\), tends uniformly to zero with three derivatives on the local annulus. Its angular real variation over the full circle is \(O(k/n)\) in those units. The ordinary compact family has separated full-circle maxima and complex nondegenerate stationary points with real angular curvature at most \(-cn\). Rouché for its stationary equation gives a unique perturbed saddle \(z_+\) at \(o(1)\) from the upper ordinary saddle and the conjugate \(z_-\). Use the circle through this new pair. Changing its radius by \(o(1)\) preserves the compact remote gap and the local curvature after division by \(n\). Thus the new two-peak Gaussian formula has scalar error \(o(1)\). The true angles stay in a compact subinterval of \(0<q<\pi/j\) whenever the compact radius interval is fixed and \(u/n\le C\). These assertions use the [ordinary compact-circle estimates](../../../papers/editions/large-blocks/large-blocks.tex).

On the ordinary growing branch write \(z_0=b+iy,\ |y-\pi|\le1/2,\ P\le b\le s-M_0,\ \Lambda=u e^b\asymp(N-h(b))/b\), with large fixed \(P,M_0\). Uniformly on a small ordinary arclength disk at \(z_0\),
\[
 \frac{|\ell'|+|\ell''|+|\ell'''|}{\Lambda}=o(1).
 \tag{4}
\]
For \(b\le s/2\), \(b\Lambda\gg n\) and \(|\ell'|\ll(k+1)/b,\ |\ell^{(a)}|\ll_a(k+1)/b^a\) for \(a=2,3\). For \(b\ge s/2\), the physical \(u\) is exponentially small, \(\Lambda\gg(s-b)b^{r-2}\) by convexity of \(h\), and \(\beta=O(k)\). Centering at \(a_0\) and \(H'=O(1)\) give \(|m+rH(-\eta\binom er(1+u)z^r/n^r)|\ll1+k(s-b+1)/s\), proving the first derivative estimate. Higher derivatives have the same crude \(O((k+1)/b^a)\) as before, and \(b^2\Lambda\gg n\) suffices for them.

The unperturbed stationary equation has derivative of magnitude \(\asymp\Lambda\) and second derivative \(O(\Lambda)\) in this disk. By (4) and Rouché the true saddle is \(z_+=B+iY=z_0+o(1)\). Take now the **entire** coefficient circle of radius \(R=|z_+|\) through the true peaks. Put \(\Lambda'=ue^B\asymp\Lambda\) and \(\varepsilon=B^{-1}+(1+u)B^{r-2}/\Lambda'\). The original choices of \(P,M_0\) make \(\varepsilon\) uniformly small, also at \(B=b+o(1)\). To control the height at the true radius with the required accuracy, use the exact stationary equation
\[
      u z_+ e^{z_+}=(1+u)h(z_+)-N+m
              +rH(-\eta\binom er(1+u)z_+^r/n^r).
\]
The right side is real on the real axis. Its imaginary part at \(z_+\) is \(O_j((1+u)B^{r-1}+\beta/B)\), by a vertical derivative estimate and bounded \(Y\). The left side has magnitude \(\asymp B\Lambda'\) and argument \(Y+\arg z_+\). Since \(Y\) stays near \(\pi\), this proves \(|Y-\pi|\ll_j\varepsilon\), using \(\beta\ll(1+u)B^r\). In particular the envelope obtained by replacing \(-\cos Y\) by 1 exceeds the true peak height only by \(O_j(\Lambda'\varepsilon^2)\).

For clarity, the ordinary remote-circle comparison now works directly on this true circle. Up to height \(2\pi\) away from the fixed small arclength neighborhoods of \(\pm Y\), the cosine costs \(c\Lambda'\). On bounded heights the polynomial real variation from the peak is \(O_j((1+u)B^{r-2})\), also for the changed highest harmonic by (3), and the radial exponential envelope changes by \(O(\Lambda'/B)\). These errors are small fractions of \(\Lambda'\) for the fixed \(P,M_0\), increasing them if the chosen neighborhood requires it. At the first height \(2\pi\), the envelope drops from its value at the peak by at least \(c_j((1+u)B^{r-2}+\Lambda'/B)\): the highest harmonic drops by \(c_j/B^2\) in its cosine coordinate and the real coordinate of the radius decreases by \(c/B\). The \(O(\Lambda'\varepsilon^2)\) excess is absorbed at the true peak. Up to a small fixed angle \(\theta_0<\pi/(2r)\), the other polynomial terms and the exponential envelope decrease; the highest harmonic still decreases by (3). For \(\theta_0\le|\phi|\le\pi\), the consecutive harmonics \(r,r-1\) have no common maximum. Their drop from the real-axis maximum is at least \(c_j(1+u)R^{r-1}\), using (3), whereas the peak's polynomial height deficit costs \(O_j((1+u)R^{r-2})\). The exponential at the peak is at least \(c\Lambda'\) and on the remote arc has absolute value \(O(\Lambda'e^{-c'B})\). Thus the separated losses throughout dominate at least \(c_j\max(\Lambda'/B,B^{r-2})\gg n^{(r-2)/r}\) (or \(c\Lambda'\) on the bounded-height arcs). All polynomial prefactors are absorbed. At the true peaks the angular curvature in arclength has real part at most \(-c\Lambda'\), and the third derivative costs \(O(\Lambda')\), by (4), the ordinary estimates and \(z_+-z_0=o(1)\). Taylor expansion and Gaussian domination give the usual two conjugate peaks for the full phase.

On these true circles \(q=\arg z_+,\ R\sin(rq)\asymp_j Y\) in the growing range. The centered activity fraction, obtained by subtracting \(\Re H(-\beta e^{irq})\) and dividing by \(\beta\sin(rq)\), has saddle values \(-i(1+o(1))\) and its conjugate by (1) of the deletion theorem. Its local arclength derivative is \(O(1/Y)\), including arbitrarily small \(\eta>0\); its global size is \(O(1/\sin(rq))\). Its Gaussian mean change tends to zero. The scalar and centered real integrals are therefore, after positive Gaussian normalization, the orthogonal components of one complex number of modulus one, up to \(o(1)\). This excludes any common zero on the circular ranges.

## The true ordinary fold of the full phase

On bounded \(w,\zeta\) disks use \(z=s+w,\ u=\zeta L e^{-s}\), and subtract the full phase at \(s\). Then
\[
 \frac{{\cal E}(s+w,\zeta Le^{-s})-{\cal E}(s,\zeta Le^{-s})}{L}
       \ \longrightarrow\ \frac{w^2}{2}-\zeta(e^w-1)                 \tag{5}
\]
locally uniformly with all fixed derivatives. The ordinary part has this limit by its saddle equation \(h(s)=N\). For the correction, \(m+rH(-A)=O(1)\) and the change of the marked argument from its value at \(a_0\) is \(O_Y(k/s)\). Integration of \(\ell'\) between \(s\) and \(s+w\) gives \(O_Y(1/s+k/s^2)=o(L)\). This estimate is uniform on complex \(w,\zeta\) disks, so Cauchy supplies the derivative assertion.

We give the fold details to specify the stability required of (5). The scaled stationary equation solves locally for \(\zeta={\cal X}(w)\to w e^{-w}\) with derivatives, because the mixed derivative of the limit is \(-e^w\). These local graphs agree on fixed compact neighborhoods of the ordinary bounded-offset branch, by the implicit theorem. The unique nearby real fold is \(a=s+1+o(1)\), with \(u_*=Le^{-s}(e^{-1}+o(1))\). At this fold \({\cal E}_z={\cal E}_{zz}=0\),
\[
 L_3=-{\cal E}_{zzz}(a,u_*)\asymp L,\quad
 {\cal E}_{zzzz}(a,u_*)\sim-L,\quad {\cal E}_{zu}(a,u_*)\sim-e^a.
\]
The turning point and marking depend continuously on activity. One may locate them in the common neighborhoods just obtained around the continuous reference \(v\) of the preceding construction: its nearest integer changes \(s\) by \(O(s/n)\), and the physical equation (2) is independent of the integer reference. The implicit equations for the real double saddle have nonsingular Jacobian \(-{\cal E}_{zu}{\cal E}_{zzz}\), giving the same local continuation through every integer switch.

In the upper half-plane put \(z=s+b_1(y)+iy,\ y>0\). The equation \(\Im{\cal X}(b_1+iy)/y=0\) tends to \(e^{-b_1}(\cos y-b_1\sin y/y)=0\), with nonzero derivative in \(b_1\) at \(b_1=y\cot y\). On every fixed \(0\le y\le y_1<\pi\) this gives a unique real analytic graph, even at zero. Its real scaled marking tends to \((y/\sin y)e^{-y\cot y}\); the derivative divided by \(y\) stays positive, by its limiting derivative and evenness at zero. Taking \(y_1\) close enough to \(\pi\) gives overlap past the start of the true growing-circle range: the marking at \(y_1\) is a fixed factor beyond that of the unperturbed \(b=s-M_0\) join, whose stationary branch also persists by (4). On compact ranges of \(y>0\) the vertical coefficient line has the limiting pair of strict real maxima at heights \(\pm y\), since its real loss is determined by \(v_1^2/2+(y/\sin y)\cos v_1\). Reflection into \([-\pi,\pi]\) and strict decrease of \(\sin v_1/v_1\) there give these maxima and strict curvature \(-1+y\cot y<0\). Convergence (5) preserves the gap and curvature of the true phase. The centered insertion varies locally by \(O(l/y)\).

At small \(y\), Taylor expansion of the stationary marking graph and reality give \(z=a+iy+O(y^2)\), \({\cal E}_{zz}(z,u)=-iL_3y+O(Ly^2)\), \({\cal E}_{zzz}(z,u)=-L_3+O(Ly)\). On the tilted upper segment \(z'=z+(-1/2+i)w,\ w=v_1-y,\ 0\le v_1\) up to a fixed small height, the resulting real exponent difference is
\[
 L_3 w^2\left[-y/2-(3/2-1/8)w/6+
                         O(y^2+y|w|+w^2)\right]
                     \le-cLw^2(y+|w|).
\]
For negative \(w\) one has \(|w|\le y\). The upper connector has a strict scaled loss by (5), exactly as for the ordinary limit: at its small fixed height \(v_1\) the limiting real derivative on the horizontal connector is \((v_1^2-(\Re z'-s-1)^2)/2+O(v_1^3)>0\), and at the vertical end \(1-\cos v_1<v_1^2/2\). Thus the tilted Gaussian neighborhood has normalized cubic error \(O((Ly^3)^{-1/2})+o(1)\) by rescaling \(w\sqrt{Ly}\); this bound also controls the Gaussian mean of \(O(|w|/y)\) in the centered insertion and its omitted inner tail. The upper saddle has negative imaginary insertion with relative error \(o(1)\) by conjugation and the derivative estimate for \(H\). A sufficiently high fixed Airy cutoff makes the two peak errors smaller than \(1/4\).

On the common outer pieces of all bounded-offset contours, choose a large fixed connecting height \(Y\). On bounded-height separated pieces the correction to the ordinary exponent difference is \(o_Y(L)\) by the argument of (5). At the positive real point of the closing circle its offset from \(s\) is bounded independently of \(Y\), so the starting exponent difference costs \(O(L)\). On that same circle the changed highest harmonic in (3) gives the ordinary \(c n\phi^2\) angular drop from the join \(|\phi|\asymp Y/s\) up to a fixed small angle. The exponential varies by at most \(O(L)\); choosing \(Y\) large absorbs these costs. At larger angles the two highest harmonics give a loss \(c s^{r-1}-O(L)\). The horizontal connectors at height \(Y\) have scaled loss \(Y^2/2-O(1)-o_Y(1)\) by (5), since their real coordinates differ by \(O_Y(1/s)\) and the bounded exponential depends on the real coordinate. These estimates are for the combined full phase; they require no global separate bound on its monomial or on \(M\).

## Airy completion on a continuous boundary

Define \(\delta=(2/L_3)^{1/3},\ \Delta=-1/(\delta{\cal E}_{zu}(a,u_*))>0\), and \(u=u_*+\xi\Delta,\ z=a+\delta w\). The exponent difference from \({\cal E}(a,u)\) tends to \(-w^3/3-\xi w\) on bounded disks, including all mixed Taylor terms by (5) and \(\Delta e^s/L=O(L^{-2/3})\). Use the vertical line at real part \(a-\delta\) and its ordinary connectors. For real bounded \(\xi\) and small real vertical height \(v_1\), reality and Taylor expansion give \(\Re{\cal E}_{zz}(a-\delta,u)\asymp L\delta,\ \Re{\cal E}_{zzzz}(a-\delta,u)\sim-L\), with all fifth derivatives \(O(L)\). The odd terms have zero real part in a purely vertical displacement, so the vertical majorant is \(C\exp(-c(v_1/\delta)^2-cL v_1^4)\). On the rest of the bounded vertical line the limiting strictly negative difference is governed by \(1-\cos v_1-v_1^2/2\). The preceding remote and connector bounds apply. For the centered activity insertion subtract its real value at \(a\) and divide by \(\beta_a\delta/a\), \(\beta_a=\eta\binom er(1+u)a^r/n^r\). Equation (1) of the deletion theorem then gives \(-rw+o(1)\) on compact disks and \(O(1+|v_1|/\delta)\) on the central line. Its global norm is \(O(a/\delta)\). The two actual coefficients consequently have normalized limits \(\operatorname{Ai}(-\xi)\) and \(r(d/d\xi)\operatorname{Ai}(-\xi)\), uniformly through the fixed Gaussian join. They have no common zero.

At the continuous real cut \(u=u_*(\eta)\) the scalar converges to \(\operatorname{Ai}(0)>0\), uniformly along the path including activity zero. The unmarked start has no upper roots on its inner side; the additional small-activity roots emerge from infinity. Thus no upper root enters the interval between that cut and zero before first loss. All potential common zeros have now been excluded. The finite starting interlacing and the deletion derivative identity from the [bounded theorem](bounded-ordinary-activity.md) conclude (1).
