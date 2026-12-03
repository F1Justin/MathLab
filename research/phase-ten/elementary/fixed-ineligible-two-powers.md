# A fixed number of ineligible labels at the dense end

Fix integers \(j\ge4,\ r=j-1,\ h\ge0\). For every \(K<\infty\) and all sufficiently large \(n\) depending on \(j,h,K\),
\[
 0<\eta\le\min(1,K/n)\quad\Longrightarrow\quad
 U_{n-r,n-r-h,\eta}\prec U_{n,n-h,\eta}.                               \tag{1}
\]
The zeros are simple and negative and the upper zeros increase strictly with activity. For arbitrary \(0<\eta\le1\), these two rows have no sequence of common negative roots with \(n\to\infty\), \(|t|/n\to\infty\). The proof identifies the reverse endpoint for each ineligible count by an exact sequence of Euler derivatives of a single exponential section.

Write \(t=-u\), \(F(z)=S(z)-uT_j(z)\), \(E(z)=F(z)-\eta(1+u)z^r/r!\). The bivariate EGF distinguishing eligible labels (variable \(z\)) from the \(h\) ineligible labels (variable \(w\)) is
\[
              \exp\{F(z+w)-\eta(1+u)z^r/r!\}.
\]
Taking its \(h\)-th derivative in \(w\) at zero gives exactly
\[
 \frac{U_{n,n-h,\eta}}{(n-h)!}=[z^n]e^{E(z)}D_h(z),\qquad
 D_h(z)=z^h e^{-F(z)}\frac{d^h}{dz^h}e^{F(z)}.                       \tag{2}
\]
This amplitude is independent of activity at a fixed physical mark. In particular \(\eta\partial_\eta\) inserts \(-\eta(1+u)z^r/r!\) times the same \(D_h\). Formula (2) uses the actual labels, assigning weight one to an \(r\)-block containing any ineligible label.

## Transfer on the three exterior contours

Use \(a=\eta(1+u)R^r/r!\), \(b=uR^j/j!\), \(v=z/R\) and the three radius choices in the [two-power proof](all-eligible-two-powers.md) on \(u/n\to\infty\). There \(R\to0\). For \(1\le k\le h\), expansion in powers of \(Rv\) gives, on every fixed \(v\)-disk and also after any fixed number of \(v\)-derivatives,
\[
      z^k F^{(k)}(z)=-(j)_{\underline k}\,b v^j+O_{j,h}(R+bR).         \tag{3}
\]
For \(k>j\) the displayed falling factorial is zero. The polynomial \(D_h\) in these jets has highest product \((zF')^h\); all other products have at most \(h-1\) factors. This follows by differentiating \(e^{F}\) or grouping the \(h\) derivatives by the factor on which they land. Consequently whenever \(b\to\infty\),
\[
                   D_h(Rv)/(-jb)^h=v^{jh}+o(1)                          \tag{4}
\]
uniformly with first derivatives. For \(h=0\) this is an identity. These amplitudes are bounded on all the local deformations and their limits have unit modulus at every base unit-circle saddle.

If \(a,b\asymp n\), the two saddle contributions in the all-eligible proof are now multiplied by their values of \(v^{jh}+o(1)\). The normalized scalar and its centered activity derivative still test the real and imaginary components of one nonvanishing leading term: the derivative insertion divided by \(a\) is exactly \(-v^r\), with \(\sin(rq)\) bounded below. The same argument works if \(b=n/j\), \(a=o(n)\) and \(X+a\to\infty\), where \(X=bR/(j+1)\). With \(b=n/j\) and bounded \(X,a\), the limiting multiplier at every \(j\)-sector is the same, \(\omega^{jh}=(-1)^h\). The scalar and its \(a\)-derivative therefore have the same bilateral limits, up to this common sign, as in the all-eligible proof. In the two-axis regime the exact powers \(X^p a^q\) still have \(p-q\equiv n\pmod j\): in each jet every term involving \(u\) comes from a monomial of degree at least \(j\); after \(uR^j/j!=n/j\) is extracted its power of \(R\) has unchanged residue modulo \(j\). Products preserve the residues, and each factor \(a\) contributes \(-1\) to the angular residue. The two leading monomials and their derivative balance consequently persist by the same bidisk argument, even for activities tending arbitrarily quickly to zero.

If \(a=n/r\) and \(b=o(n)\) with \(b\to\infty\), integrate the logarithmic \(z\)-derivative of (2). At a scalar zero the activity derivative times \(r\) has insertion
\[
                  (u zT_j'(z)-zS'(z))D_h(z)-zD'_h(z).                 \tag{5}
\]
The additional term divided by \(jb(-jb)^h\) tends to zero uniformly by (4). The first term with this normalization tends to \(v^j v^{jh}\), since \(R/b\to0\). Relative to the leading scalar multiplier the derivative test therefore has upper imaginary part tending to \(-\sin(\pi/r)\). The absolute errors are controlled by the same translated Gaussian estimates because the amplitudes are uniformly bounded with bounded first derivatives. This excludes common zeros in the unbounded-\(b\) portion of the \(r\)-dominant case.

## The compact reverse edge

Take \(a=n/r\) and \(Y=(1+u)R^j/j!=nR/(jr\eta)\) bounded. On each fixed complex \(Y\)-disk take \(R=jr\eta Y/n\). At an \(r\)-sector \(\nu^r=-1\), (3) gives limiting jets \((j)_{\underline k}Y\nu\) since \(\nu^j=-\nu\). The limiting multiplier with the exponential included is
\[
 f_h(w)=h![z^h]\exp(w(1+z)^j)
       =\sum_{l\ge0}(jl)_{\underline h}\frac{w^l}{l!},\qquad w=Y\nu .
\]
Indeed exponentiating the Taylor jets means taking the coefficient of the increment variable in \(\exp(w\sum_{k=1}^j\binom jk z^k)\), and the original scalar contributes \(e^w\). With \(s'=n\bmod r\), the normalized actual row from (2), namely \(U R^n\sqrt{2\pi a}e^{-a}/(n-h)!\), tends up to a fixed residue sign locally uniformly to
\[
 L_h(Y)=\frac1r\sum_{\nu^r=-1}\nu^{-s'}f_h(Y\nu)
     =\sum_{l\equiv s'\ (r)}(-1)^{(l-s')/r}(jl)_{\underline h}\frac{Y^l}{l!}.
 \tag{6}
\]
The sum on the right uses \(l\ge0\). Bounded jets from (3) and bounded analytic phases give the same Gaussian domination on compact disks as for \(h=0\). Holomorphic extension at zero also follows from the integral on the fixed unit-circle parameter.

The order at zero in (6) is \(d_h=\min\{l\ge0:l\equiv n\bmod r,\ jl\ge h\}\). The actual degree in \(t\) is \(d=\lfloor(n+\lfloor(n-h)/r\rfloor)/j\rfloor\). Equivalently \(d\) is the largest nonnegative integer such that \(j(n-rd)\ge h\), so \(n-rd=d_h\). As \(t=1-n(r-1)!/(\eta R^r)\) has a pole of order \(r\), the exact normalized row has the same order at zero. Dividing by \(Y^{d_h}\) preserves the convergence by Cauchy on a larger circle, hence there is no nonzero actual root tending to \(Y=0\).

Every positive nonzero root in (6) is simple. For \(h=0\), divide \(L_0\) by \(Y^{s'}\) and set \(x=-Y^r\): the resulting exponential section \(g_0(x)=\sum_k x^k/(rk+s')!\) has simple negative roots. In general \(L_{h+1}=(jY\partial_Y-h)L_h\). Write \(L_h\) as a nonzero real multiple of \(Y^{d_h}g_h(-Y^r)\) with positive coefficients for \(g_h\), and let \(c=jd_h-h\ge0\). If \(c>0\), the next section is a positive multiple of \(c g_h+jr xg'_h\); if \(c=0\), \(d_{h+1}=d_h+r\) and it is a positive multiple of \(g'_h\). All these functions have order at most \(1/r<1\) by the factorial series. The genus-zero product at each step gives \(xg'_h/g_h=\sum_{\zeta}x/(x-\zeta)\) over its simple negative zeros. It has positive imaginary part in the upper half-plane and positive derivative \(\sum_{\zeta}(-\zeta)/(x-\zeta)^2\) between its poles. Thus every new nonzero zero is real and simple; the values at the old roots are nonzero, the new constant is positive, and positive real roots are excluded by the coefficients. Induction proves the claim. [Pure exponential sections](../ordered/fixed-cutoff-exterior.md)

At a zero with positive limiting \(Y=Y_0\), change activity to \(w\eta\) at the same physical mark for complex \(w\) near 1. Choosing the local branch of \(w^{-1/r}\) changes the radius to \(R w^{-1/r}\) and \(Y\) to \(Y w^{-j/r}\). The same coefficient and contour estimates hold on this disk; their powers of \(R\) have their analytic meanings, while the principal angular phase coefficient stays exactly \(a=n/r\). By Cauchy, at a normalized actual zero the \(w\)-derivative tends, up to the same sign, to \(-(j/r)Y_0 L'_h(Y_0)\ne0\). A common root would make the derivative vanish by the eligible-block identity, including the derivative of the normalization since the value vanishes. This finishes the exterior statement for all physical activities up to one.

For the remaining bounded-\(u/n\) region under \(n\eta\le K\), use the exact scalar amplitude and ordinary Gaussian/Airy proof of [bounded ordinary activity](bounded-ordinary-activity.md). That portion only requires \(e,n\to\infty\) and \(\eta(e+1)^r/n^{r-1}\) bounded, both true for \(e=n-h\); the small-activity start holds at every eligible density. The first-loss argument and the derivative orientation now give (1). The dependence of the starting row on \(h\) matters: this argument takes finitely many Taylor jets and supplies no uniform estimate for growing \(h\).
