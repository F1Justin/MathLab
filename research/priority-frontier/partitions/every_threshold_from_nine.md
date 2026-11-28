# Every block threshold from nine onward has a failing row

For **every integer \(j\ge9\)** there is a set-partition polynomial \(P_{n,j}\) with a nonreal zero. For every \(j\ge23\) one explicit choice is
\[
 r=100j/151,\qquad n=\lfloor re^r+1/2\rfloor.                       \tag{1}
\]
Thus only \(j=5,6,7,8\) remain between the [all-row threshold-four theorem](all_rows_four.md) and the guaranteed failing thresholds. A fixed threshold still has [only finitely many failing rows](fixed_threshold_rows.md). The polynomial and the original question are due to [Per Alexandersson](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials).

Write \(B(z)=\sum_{h\ge j}z^h/h!\). The exponential formula gives \(T(w)=P_{n,j}(1+w)=n![z^n]\exp(e^z-1+wB(z))\). If all roots were real, their translates would be \(-a_i\), \(a_i>0\), so at \(\Im w>0\) we would have
\[
 \Im(wT'/T)=\sum_i a_i\Im w/|w+a_i|^2>0.                            \tag{2}
\]
Our certificates produce the opposite strict sign. At \(j=9\) the [degree-2222 disk certificate](finite_20000_root.md) directly isolates a simple conjugate pair.

## A continuum of integer rows

Let \(\kappa=151/100,\ s=1/r,\ \mu=e^r\). All \(j\ge23\) give \(0<s\le0.067\). In logarithmic coordinates \(z=r e^{sv}\), write
\[
 L(v)=\exp\{(e^{sv}-1)/s\},\qquad C(v)=B(r e^{sv})/B(r),\quad
 F(v)=L(v)+sW C(v)-\frac{n}{r\mu}v .                                \tag{3}
\]
Use the mark \(w=\mu sW/B(r)\). Up to a common nonzero factor, the denominator coefficient is the integral of \(e^{\mu F(v)}\,dv/i\) along one period of a vertical line of length \(2\pi r\). Differentiating in \(w\) inserts \(W C(v)\) into the integral for \(wT'/(\mu s T)\).

Set \(v_*=2\pi i+sd\). The four successive intervals with endpoints \(0,0.0154,0.025,0.04,0.067\) use respectively \(d=-22+27i,-8+10i,-3+2i,-2-2i\). Define
\[
 W=\frac{n/(r\mu)-L'(v_*)}{s C'(v_*)}.
\]
This fixes an exact stationary point at \(v_*\). Set \(a=\Re v_*\), use the vertical contour \(v=a+iy\), \(-\pi r\le y\le\pi r\). A [continuous-parameter interval certificate](check_failure_threshold_continuum.py) gives uniformly
\[
 \begin{split}
 &\Im W>0,\quad |W|<100,\quad \Im(WC(v_*))<-0.02,\\
 &\Re(F(a+iy)-F(v_*))<-0.002s\qquad(|y-\Im v_*|\ge0.35),\\
 &\Re F''>0.4,\quad |F''|<5,\quad |F'''|<15,\quad
 |W C'|<100,\quad |W C''|<240 \qquad (|y-\Im v_*|\le0.35).        \tag{4}
 \end{split}
\]

Here are the analytic enclosures used in that calculation. Factor \(B(r)\) by its first term, put \(p_0=1\) and \(p_h=\prod_{l=1}^h(\kappa+ls)^{-1}\). Then
\[
 C^{(q)}(v)=
 \frac{e^{\kappa v}\sum_{h\ge0}p_h(\kappa+hs)^q e^{hsv}}{\sum_{h\ge0}p_h}.
\]
For \(q\le3\), \(\Re v=a\le0\), the tail starting at 108 is smaller than \(10^{-14}\): dominate its terms by \(\kappa^{-h}(\kappa+0.067h)^3\) and sum using the successive ratio at 108. The denominator has the same tail bound. The formulas are analytic at \(s=0\) on all bounded \(v\)-sets used below.

For stable interval evaluation let \(E_l(z)=\sum_{h\ge0}z^h/(h+l)!\), \(l=1,2\). For \(|z|<1.9\) the first 31 terms have tail below \(10^{-18}\). Otherwise the checker uses the exponential identity away from zero, or the bound \(e^{|z|}/l!\). Put \(p_*=d+v_*^2E_2(sv_*)\), so \(L(v_*)=e^{sp_*}\). As \(L'=L e^{sv}\),
\[
 W=\frac{(n-r\mu)/\mu-(p_*+v_*)E_1(s(p_*+v_*))}{C'(v_*)}.
\]
The rounding summand belongs to \([-e^{-1/s}/2,e^{-1/s}/2]\), including its continuous value at zero. This avoids division by an interval meeting zero.

On every vertical comparison \(\Re ((n/(r\mu))(v-v_*))=0\). To bound the scaled gap near \(s=0\), write \(y=2\pi h+\theta\) with any integer \(h\), \(p=\Re d+v^2 E_2(sv)\). Now \(L(v)=e^{i\theta}e^{sp}\), giving
\[
 \frac{\Re(L(v)-L(v_*))}{s}
 =-\frac{2\sin^2(\theta/2)}s+
 \Re\{e^{i\theta}p E_1(sp)-p_* E_1(sp_*)\} .                       \tag{5}
\]
For an upper bound on a parameter box, the denominator in the negative term may be replaced by the upper endpoint of \(s\). This handles the entire interval down to zero. On \(|y|\ge25\), \(|L(a+iy)|=\exp((e^{sa}\cos(sy)-1)/s)\) is bounded by its value at 25, and \(|C(a+iy)|\le C(a)\). The scaled bound for the Bell modulus at 25 uses \((|L(a+25i)|-1)/s=(\Re p)E_1(s\Re p)\). The central derivative and remaining angular inequalities of (4) use direct subdivision in \(s,y\), with (5) on boxes near \(s=0\). The four ranges require a total of 362 parameter boxes. The checker includes an angular box in the local portion only when its complete range satisfies \(|y-\Im v_*|<0.35\), and checks the derivative bounds on a slightly larger closed interval.

## Gaussian bounds at finite degree

Divide the two contour integrals by \(e^{\mu F(v_*)}\). Write \(h=y-\Im v_*\), \(D=F''(v_*)\), \(g(h)=\exp(-\mu D h^2/2)\) and \(J(h)=\exp(\mu(F(v_*+ih)-F(v_*)))\). For \(|h|\le0.35\), both moduli are bounded by \(e^{-0.4\mu h^2/2}\). Taylor’s theorem along the segment and the exponential difference bound on its two arguments give
\[
 |J(h)-g(h)|\le(15/6)\mu |h|^3e^{-0.4\mu h^2/2} .                 \tag{6}
\]
The full Gaussian integral has modulus at least \(\sqrt{2\pi/(5\mu)}\). Its two tails beyond \(0.35\) cost at most \(2 e^{-0.4\mu (0.35)^2/2}/(0.4\mu\cdot0.35)\). The integrated cost in (6) is at most \(62.5/\mu\). The remainder of the true contour has modulus below \(2\pi r e^{-0.002\mu/r}<\mu^{-2}\), since \(r\ge1/0.067\), \(0.002e^r/r>3r\) and \(2\pi r<e^r\). As \(\mu>3\cdot10^6\), these bounds leave a denominator of modulus greater than \(\mu^{-1/2}\).

In the numerator subtract \(W C(v_*)\) times this denominator. On the central interval the linear approximation \(ih W C'(v_*)\) integrates to zero against \(g(h)\) by oddness. The amplitude Taylor remainder is at most \(120h^2\), and (6) controls multiplication of the linear term by \(J-g\). With the Gaussian second and fourth moments, the centered numerator is at most
\[
 \frac{120\sqrt{2\pi}}{(0.4\mu)^{3/2}}+
 \frac{250\mu\,3\sqrt{2\pi}}{(0.4\mu)^{5/2}}+200\mu^{-2}
 <20000\mu^{-3/2}+200\mu^{-2}.
\]
Here the outer amplitude difference is at most 200 because \(\Re v\le0\). The ratio of this error to the denominator is smaller than \(0.007\). Thus (4) yields \(\Im(wT'/(\mu s T))<-0.013\), contradicting (2) at every integer threshold in (1).

## Finite base

For \(10\le j\le22\), respectively, take the rows
\[
 26685,31578,42720,94133,206193,449351,974908,2106889,4537476,
 9741919,20857871,44545965,94920679.
\]
The [finite-base checker](check_failure_threshold_base.py) includes the exact terminating decimals for the chosen upper-half-plane \(w\); central and outer radii \(r_c>r_o>0\); central anchor \(z_0=r_c e^{i\theta_0}\); and angle \(c\in(0,\pi)\). Integrate on the circle of radius \(r_c\) for \(|\theta|\le c\), the circle of radius \(r_o\) elsewhere, and on radial connectors at \(\pm c\). This is a positively oriented simple closed contour around zero. Write
\[
 S=e^z+wB(z)-(e^{z_0}+wB(z_0))-n\log(z/z_0),\qquad
 V=w(B(z)-B(z_0))/10000.
\]
The multiplied logarithmic derivative is exactly \(wB(z_0)/10000+\int V e^S\,dz/(iz)\,/\,\int e^S\,dz/(iz)\), with identical contours. Arcs or connectors on which \(\Re S<-32\) contribute at most \(e^{-32}\int |dz/z|\) in the denominator and that bound times \(|w|(B(r_c)+|B(z_0)|)/10000\) in the centered numerator.

On each remaining angular cell \([m-h,m+h]\), enclose \(K\ge\sup |S''(\theta)|\), \(b\ge\sup|V'(\theta)|\), using \(D=z\partial_z\), \(K\ge|(z+z^2)e^z+wD^2B(z)|\), \(b\ge|wDB(z)|/10000\). Let \(q=Kh^2/2\), \(v=bh\), \(d=hS'(m)\), \(E=2h\exp(\Re S(m)+|\Re d|)\). The integral of the exponent linearized at the midpoint is \(I=2he^{S(m)}\sinh(d)/d\). Its absolute error is bounded by \(E(e^q-1)\). When \(|d|<10^{-5}\) the verifier uses \(1+d^2/6\) for \(\sinh(d)/d\) and adds \(10^{-21}E\) to the error. Calling the resulting error bound \(e\), the centered integral approximation \(V(m)I\) costs at most \(|V(m)|e+E e^q v\). The checker subdivides until \(q,v<10^{-4}\) or the exponential tail bound applies. It encloses the full denominator away from zero and verifies \(\Im(wT'/(10000T))<-9\) in every case. Together with the \(j=9\) zero enclosure this completes the theorem.

Both checkers run locally with Python and `python-flint` 0.9.0. The finite-base constants were found by balancing two complex saddles; only the enclosed original coefficients and (2) enter that part of the proof.
