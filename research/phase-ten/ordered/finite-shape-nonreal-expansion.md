# The fixed-shape nonreal fraction exists and has an all-orders expansion

Fix \(j\ge6,\ m=j-1,\ X(w)=\sum_{l=1}^m w^l/l!,\ Y=e^w-1-X,\ X(\eta)=\kappa\), and \(s_\kappa=X'(\eta)e^{-\eta}\). Let \(N_{n,j,\kappa}\) count nonreal roots of the genuine physical row, including multiplicities. For every sufficiently large finite shape the ordinary limit exists:
\[
 p_j(\kappa)=\lim_{n\to\infty}\frac{N_{n,j,\kappa}}{\lfloor n/j\rfloor}
             =\mu_{j,\kappa}(\mathbb C\setminus\mathbb R).
 \tag{1}
\]
Put \(\varphi=2\pi/m,\ b=1-\cos\varphi\), and \(v_b\cot v_b=b,\ 0<v_b<\pi/2\). Define
\[
       a_0=b e^{-b},\qquad a_b=(v_b/\sin v_b)e^{-b},\qquad
       H=(m-1)/2,\qquad D=(m-1/2)\sin^2\varphi .
\]
Then
\[
 p_j(\kappa)=\frac j\pi\left(\frac{v_b}{\eta}
    +\frac{(H-b)v_b+
         v_b(D-v_b^2/2-Hb)/(b(1-b)-v_b^2)}{\eta^2}\right)
                      +O_j(\eta^{-3}).
 \tag{2}
\]
More generally \(p_j(\kappa)\) differs from a real-analytic function of \(1/\eta\) at zero by \(O_j(e^{-c_j\eta})\) for some \(c_j>0\). The full real intersection of the fixed-shape limiting support is one half-line \((-\infty,-s_\kappa a_{0,\kappa}]\), where the physical onset obeys
\[
  a_{0,\kappa}=a_0+\frac{e^{-b}((1-b)D+Hb^2)}{\eta}+O_j(\eta^{-2}).
 \tag{3}
\]

## Two switches of the true smallest roots on the real line

Use the [additive bulk radius](additive-bulk-and-real-shapes.md). Outside a fixed disk \(|x|\le C_js_\kappa\), only the negative real line supports the measure, with one strictly dominant conjugate pair. Choose a fixed \(R>C_j+a_b+1\) and work with \(x=-s_\kappa a,\ 0\le a\le R\). The [rare layer classification](large-shape-complex-edge.md) leaves the scalar roots \(w=\eta+z\), where \(z e^{-z}\to a\) in the inverse equations, and the \(m-1\) short-polynomial competitors. Among the latter only the conjugate pair near \((\eta+1)e^{\pm i\varphi}-1\) can be minimal: the remaining directions have a fixed strictly larger radial offset. Write \(\psi_\kappa(a)\) for the upper polynomial branch and \(\theta_p(a)=\arg\psi_\kappa(a)\).

The polynomial pair varies exponentially slowly on this disk. Let \(p_\kappa\) solve \(X(p)=X(\eta)\) in the upper indicated direction. On each fixed complex \(a\)-disk the corresponding root \(\psi_\kappa(a)\) differs from \(p_\kappa\) by \(O_j(e^{-c_j\eta})\), with its fixed derivatives, by Rouché or the implicit equation: \(s_\kappa Y\) near \(p_\kappa\) has size \(O_j(\eta^{m-1}e^{-c_j\eta})\), while \(|X'(p_\kappa)|\asymp_j\eta^{m-1}\). Any fixed \(0<c_j<b\) can be used after enlarging constants. This moving branch cannot be fixed, since \(\Re p_\kappa\sim\eta\cos\varphi\gg\log(1+\kappa)\), whereas \(X(w)=\kappa,\ Y(w)=0\) imply \(\Re w=\log(1+\kappa)\).

For \(0\le a<e^{-1}\) the smallest scalar root has real offset \(u\in[0,1)\), \(ue^{-u}=a\), strictly increasing with \(a\). Its radial offset crosses \(b\) transversely at \(a_0\). For \(a>e^{-1}\) the smallest scalar roots are conjugate with upper offset
\[
       z(a)=u(a)+i v(a),\qquad u=v\cot v,\qquad
                    a=(v/\sin v)e^{-v\cot v},\quad 0<v<\pi .
\]
Here \(u\) strictly decreases and \(v\) strictly increases with \(a\). The radial offset crosses \(b\) transversely at \(a_b\). In a neighborhood of \(e^{-1}\) the scalar roots have radial offset close to one, strictly above \(b\), so the scalar fold is hidden by the polynomial pair. At either of the two switches all other Lambert solutions are strictly separated: equal real part forces equal modulus by \(|z|=ae^{\Re z}\), thus leaves only the designated real root or conjugate pair, and the full root classification controls bounded-parameter compact limits. On compact subsets away from the two switches, the corresponding strict inequalities persist for large shape. In fixed small neighborhoods of the switches the simple scalar branches continue analytically, including their first derivatives in \(a\), with \(O_j(1/\eta)\) error. Their radial derivative has a nonzero limit of the designated sign, whereas that of the polynomial radius is exponentially small. The intermediate value theorem and strict derivative sign therefore give exactly one actual radial switch \(a_{0,\kappa}\) near \(a_0\) and one \(a_{b,\kappa}\) near \(a_b\).

For \(a<a_{0,\kappa}\) the unique minimizer is real. For \(a_{0,\kappa}<a<a_{b,\kappa}\) the two nonreal polynomial roots are uniquely minimal. For \(a_{b,\kappa}<a\le R\) the scalar conjugates are uniquely minimal and continue as the unique bulk pair out to \(a=\infty\). On this last interval their angle \(\theta_L(a)\) increases strictly: on the compact rare part its derivative is \(v'(a)/\eta+O_j(\eta^{-2})>0\), and on the overlapping bulk part this is the strict radial-angle derivative from the additive theorem with reversed mark orientation. Its far endpoint is \(\pi/j\) by the leading monomial at \(w=0\).

The polynomial angle \(\theta_p\) cannot be constant on any open real subinterval. If it were, the two analytic conjugate branches would have constant ratio \(c\), \(|c|=1,\ c\ne1\), first on that real interval and then on a complex neighborhood. Since the branch moves, its image is open. This would give \(f(cw)=f(w)\) meromorphically for \(f=(\kappa-X)/Y\). Its Laurent expansion at zero starts with \(\kappa j!w^{-j}[1-(1/\kappa+1/(j+1))w+O(w^2)]\), forcing \(c^j=c^{j-1}=1\), a contradiction. Therefore zeros of \(\theta_p'\) are isolated. Apart from those points and the two switches the true real negative support is a simple transverse conjugate tie; its density is \(j|d\theta|/\pi\). There is no atom at any exceptional point by the [fixed-shape potential formula](fixed-cutoff-zero-measure.md). Every open interval between the two switches has positive mass, however small at large shape, giving the asserted full real support by closure. Positive real marks have a strictly dominant positive simple root by their positive consecutive coefficients.

The same density is attained by actual row sign changes on each compact transverse subinterval: the two-pole or two-branch coefficient estimate counts at least \(n|\Delta\theta|/\pi-O_\kappa(1)\) distinct real roots there. Exhaust the real mass with finitely many disjoint such pieces. This gives a lower limit for the real fraction at least \(\mu_{j,\kappa}(\mathbb R)\). Its upper limit is at most this value by weak convergence and the closed-set Portmanteau bound. This proves (1). Integrating the exact real density also shows
\[
    p_j(\kappa)=\frac j\pi\left(\theta_L(a_{b,\kappa})
                  -\int_{a_{0,\kappa}}^{a_{b,\kappa}}|\theta_p'(a)|\,da\right)
        =\frac j\pi\,\theta_L(a_{b,\kappa})+O_j(e^{-c_j\eta}).
 \tag{4}
\]

## The second coefficient

Set \(E=\eta+1,\ \zeta=e^{i\varphi}\). In the variable \(q=w+1\), \(m!X(w)=q^m+\binom m2 q^{m-2}+O_m(q^{m-3})\). Matching the coefficient of \(E^{m-2}\) at \(X(p_\kappa)=X(\eta)\) gives
\[
    p_\kappa=E\zeta-1+i(m-1)\sin\varphi/E+O_j(E^{-2}),
    \qquad |p_\kappa|=\eta+b+D/\eta+O_j(\eta^{-2}).
\]
For the scalar roots the actual positive marking map is \(a=e^{-z}[z+Hz^2/\eta+O_j(\eta^{-2})]\) on bounded disks, with derivatives. At the first switch the real \(z\) is \(b+D/\eta+O_j(\eta^{-2})\), immediately giving (3).

Near the second switch use the limiting upper branch \(z(a)\) above. Its actual offset equals \(z(a)+z_1(a)/\eta+O_j(\eta^{-2})\), where \(z_1=-H z^2/(1-z)\). At \(a=a_b\) abbreviate \(v=v_b,\ z=b+iv\), and set
\[
     A=\frac{D-\Re z_1-v^2/2}{u'(a_b)} .
\]
The radius of that scalar point is \(\eta+u(a)+[\Re z_1(a)+v(a)^2/2]/\eta+O_j(\eta^{-2})\). Matching the polynomial radius gives \(a_{b,\kappa}=a_b+A/\eta+O_j(\eta^{-2})\). Consequently its angle is
\[
     \theta_L(a_{b,\kappa})=
              \frac v\eta+\frac{v'(a_b)A+\Im z_1-bv}{\eta^2}
                     +O_j(\eta^{-3}).
\]
The derivative \(z'=z/[a(1-z)]\) gives \(v'/u'=v/[b(1-b)-v^2]\); its denominator is nonzero because \(u'<0\). The identity \(z_1=H(z-z/(1-z))\) then reduces this expression to (2) using (4).

## Analytic approximation to all algebraic orders

Let \(h=1/\eta\). The polynomial root \(h p_\kappa\) near \(\zeta\) is analytic in \(h\) at zero by multiplying \(X(p)=X(1/h)\) by \(h^m\) and applying the simple-root implicit theorem. Thus \(|p_\kappa|-\eta\) is real analytic in \(h\) at zero along real \(h\). In the scalar equation replace the positive marking map by
\[
    a=e^{-z}\frac{X(1/h+z)-X(1/h)}{X'(1/h)}.
\]
The quotient is analytic in \((h,z)\) there, after cancellation of \(h^{-(m-1)}\). Its error from the true map and its fixed derivatives on the bounded switch disk is \(O_j(e^{-c_j/h})\), since the omitted factor is the reciprocal of \(1-e^{-1/h-z}(1+X(1/h+z))\). Call the simple upper inverse \(z(h,a)\). Its radial offset \([|1+h z(h,a)|-1]/h\) is real analytic in \((h,a)\). Equating this offset to \(|p_\kappa|-\eta\) gives a real-analytic switch \(a(h)\) by \(u'(a_b)\ne0\). Both sides differ from their physical radii by \(O_j(e^{-c_j/h})\), including first \(a\)-derivatives. The true second switch differs from \(a(h)\) by the same bound. Equation (4) now gives the real-analytic approximation \((j/\pi)\arg(1+h z(h,a(h)))\) to the physical limit with the claimed exponentially small error.
