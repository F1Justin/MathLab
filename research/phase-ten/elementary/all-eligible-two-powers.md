# All labels eligible: the two adjacent powers on the exterior contour

Fix \(j\ge4\), \(r=j-1\). For every \(K<\infty\) and all sufficiently large \(n\) depending on \(j,K\),
\[
 0<\eta\le\min(1,K/n)\quad\Longrightarrow\quad
 U_{n-r,n-r,\eta}\prec U_{n,n,\eta} .                                  \tag{1}
\]
Both rows have simple negative roots; every root of the upper row increases strictly with \(\eta\). The statement includes the full linear number of eligible labels. In addition, for arbitrary \(0<\eta\le1\) no sequence of common roots of these two rows with \(n\to\infty\) can have physical modulus \(|t|/n\to\infty\).

When all labels are eligible the exact upper row at \(t=-u<0\) is
\[
 U/n!=[z^n]\exp\{S(z)-uT_j(z)-\eta(1+u)z^r/r!\},\quad
 S=\sum_{i=1}^{r}z^i/i!,\quad T_j=e^z-1-S.                           \tag{2}
\]
Its activity derivative is \(\binom nr(t-1)U_{n-r,n-r,\eta}\). We first exclude a common root for \(u/n\to\infty\), without any upper bound on \(n\eta\). For a candidate contour radius \(R\), set
\[
                  a(R)=\eta(1+u)R^r/r!,\qquad b(R)=uR^j/j! .
\]
Let \(R_0>0\) solve \(r a(R_0)+j b(R_0)=n\). It tends to zero since \(u/n\to\infty\). On subsequences either the two terms are comparable or one is little-oh of the other.

### Comparable powers

For \(a,b>0\) the maximum of \(-a\cos(r\phi)-b\cos(j\phi)\) has exactly two angles modulo \(2\pi\), namely \(\pm q\) for one \(\pi/j<q<\pi/r\). To see this, let \(d_r,d_j\in[0,\pi]\) be the distances of \(r\phi,j\phi\) to odd multiples of \(\pi\). Since \(j,r\) are consecutive, \(j(2l+1)-r(2m+1)\) is a nonzero odd integer. It follows that \(j d_r+r d_j\ge\pi\). Every pair of distances satisfying this constraint dominates coordinatewise a pair on the segment \(j d_r+r d_j=\pi\) of the nonnegative quadrant. This entire segment is attained by \(\pi/j\le\phi\le\pi/r\), and the objective is \(a\cos d_r+b\cos d_j\), strictly decreasing in either distance. At an interior point of the segment equality in the triangle inequality forces opposite signs of the two deviations and \(j(2l+1)-r(2m+1)=\pm1\). The integral solutions differ from \((1,1)\) or \((-1,-1)\) by \((rh,jh)\) with \(h\) even, so the corresponding angles are exactly this interval and its reflection modulo \(2\pi\). On the positive interval the angular second derivative \(r^2a\cos(r\phi)+j^2b\cos(j\phi)\) is strictly negative, and the first derivative has opposite signs at its endpoints. This proves the maximum claim.

Use this maximization at each radius and write \(F(s)=\max_{\pi/j\le\phi\le\pi/r}[-a(e^s)\cos(r\phi)-b(e^s)\cos(j\phi)]\). Its unique maximizer is smooth. There is a unique radius \(R\) satisfying \(F'(\log R)=n\). Indeed \(F'=-r a\cos(rq)-j b\cos(jq)\asymp_j a+b\), and \(F''=f_{ss}-f_{s\phi}^2/f_{\phi\phi}>0\) for the maximized function \(f\). This also shows \(R\asymp_jR_0\). Write \(a=a(R),\ b=b(R)\). In the comparable regime \(a,b\asymp n\), and \(q\) stays in a compact subinterval of \((\pi/j,\pi/r)\). The base complex phase
\[
             -a e^{ir\phi}-b e^{ij\phi}-in\phi
\]
is stationary at \(\pm q\) by the radial and angular equations; its curvature has negative real part of order \(n\). Off fixed small neighborhoods of those two points its real part has a gap \(cn\), by the maximum claim and compactness of \(a/b\). The additional analytic phase in (2) is \(S(z)-u(T_j(z)-z^j/j!)\), \(z=Re^{i\phi}\). It and its first three angular derivatives are \(O_j(R+bR)=o(n)\) on every fixed small complex strip.

Each full phase therefore has a stationary point at distance \(O_j(R+1/n)\) of the corresponding base point. For example apply the contraction obtained by subtracting the phase derivative divided by the base second derivative on a disk of this radius with a sufficiently large fixed constant. The translated local contour retains a negative real quadratic form of order \(n\); its connectors lose \(cn-o(n)\). Dilation by \(\sqrt n\) gives one nonzero complex Gaussian contribution \(C_+\) and its conjugate, each with relative error \(o(1)\). Here the prefactor uses the complex curvature at the translated saddle. The original tails are exponentially smaller: the change of the critical value from the base maximum is \(o(n)\). The same calculation applies with a bounded analytic insertion of bounded first derivative, giving its value at the base point times the contribution plus \(o(|C_+|)\). At an upper root \(\Re(C_+/|C_+|)=o(1)\). The activity insertion, divided by \(a\), is \(-(z/R)^r\), with upper imaginary part \(-\sin(rq)\) bounded away from zero. Subtract its real part times the scalar integral. The resulting derivative is nonzero.

### The degree-\(j\) power dominates

Choose \(R\) from \(b(R)=n/j\), put \(a=a(R)=o(n)\) and \(X=bR/(j+1)\). This choice is asymptotically equivalent to \(R_0\) in this regime. Split the contour into \(j\) arcs \(z=R\omega e^{i\phi}\), \(\omega^j=-1\), \(|\phi|\le\pi/j\). The common base phase after removal of its real maximum is \(b(e^{ij\phi}-1-ij\phi)\), with sector factors \(\omega^{-n}\). The additional phase at zero equals
\[
          X\omega+a/\omega+O_j(R+XR).
\]
The first term comes from \(-uz^{j+1}/(j+1)!\), and \(-\omega^r=1/\omega\). On a fixed strip the additional phase and its first three derivatives are \(O_j(Q)\), \(Q=1+X+a=o(n)\). If \(X+a\to\infty\), the two leading directions \(e^{\pm i\pi/j}\) exceed all others by \(c_j(X+a)\). Stationary points move by \(O_j(Q/n)\); critical values differ from their values at the respective centers by \(O_j(Q^2/n)\). The errors \(O_j(R+XR+Q^2/n+1)\) are \(o(X+a)\). The translated Gaussian calculation just given shows that the retained conjugate contributions have relative errors tending to zero and that the others total \(o(|C_+|)\). In detail near each arc center use the negative quadratic bound and outside a fixed center neighborhood use \(-c_jn+O_j(Q)\); all sectors share prefactor order \(n^{-1/2}\). The centered activity insertion divided by \(a\) is the centered \(-(z/R)^r\), whose upper imaginary part tends to \(-\sin(\pi/j)\). This excludes a common root even if \(a\) tends to zero.

For bounded \(X,a\), treat them as independent complex variables in the same exact integral, with \(R=(j+1)X/b\). After multiplication by \(R^n\sqrt{2\pi b}e^{-b}/n!\) and a fixed residue sign the upper row tends locally uniformly on bidisks to
\[
             j^{-1}\sum_{\omega^j=-1}\omega^{-s}\exp(X\omega+a/\omega),
             \qquad s=n\bmod j .                                        \tag{3}
\]
Indeed all other terms in the analytic phase are uniformly \(O_j(R+XR)\) and angular Gaussian concentration replaces the bounded phase by its center value. Termwise rotation gives precisely the powers \(X^h a^l\) with \(h-l\equiv s\pmod j\); the integral extends holomorphically to the axes. For a positive limiting \(X\) and positive limiting \(a\), (3) and its \(a\)-derivative are adjacent strictly interlacing bilateral sections. At \(a=0,X>0\) they are adjacent pure exponential sections, whose nonzero roots are disjoint. At \(X=0,a>0\) the mark is a nonzero root of a single ordinary exponential section, hence simple in \(a\). For \(X,a\to0\), the \(s=0\) constant tends to one. For \(s>0\) the leading terms are \(X^s/s!-a^{j-s}/(j-s)!\) with coefficients tending to the displayed constants. Dividing monomials according to the two possible residues, Cauchy on a fixed bidisk gives an error \(o(X^s+a^{j-s})\), also after \(a\partial_a\). At a root the leaders must balance, giving a nonzero activity derivative. At fixed physical \(u\) this derivative is exactly \(a\partial_a\) on the normalized row. [Section simplicity and strict bilateral ordering](critical-density-edge.md) · [The two-axis estimate](matching-variance-tags.md)

### The degree-\(r\) power dominates

Here choose \(R\) from \(a(R)=n/r\), so \(b=b(R)=o(n)\), \(R\sim R_0\). On the \(r\) arcs \(z=R\nu e^{i\phi}\), \(\nu^r=-1\), the common base phase is now \(a(e^{ir\phi}-1-ir\phi)\); the additional phase at the arc center is \(b\nu+O_j(R+bR)\) since \(\nu^j=-\nu\). If \(b\to\infty\) the other directions lose \(c_rb\), and the same translated Gaussian proof works with \(Q=1+b\), \(Q^2/n=o(b)\). At this end the leading activity insertion has almost the same value at every arc. Integrating the logarithmic \(z\)-derivative of (2) exactly gives, at a zero of the scalar row, the activity insertion replaced by
\[
                       \frac1r\big[u zT_j'(z)-zS'(z)\big].             \tag{4}
\]
In fact the full equation before using the zero is \(r\eta\partial_\eta U=nU+I[u zT_j'-zS']\), with \(I\) the coefficient integral including the factor \(n!\). After division of the bracket in (4) by \(jb\), its value on \(|z|/R\) bounded is \((z/R)^j+O_j(R+R/b)\), with the same estimate for its first angular derivative. Here \(b/R=[u/(1+u)]n/(jr\eta)\to\infty\). Its upper imaginary part tends to \(-\sin(\pi/r)\) since \(\nu^j=-\nu\). Again the scalar and centered derivative cannot vanish together.

For bounded \(b\), put \(Y=(1+u)R^j/j!=nR/(jr\eta)\), so \(b=Y-R^j/j!\). Use \(R=jr\eta Y/n\) analytically on compact \(Y\)-disks, keeping \(a=n/r\). Now \(R=O_{j,Y}(1/n)\) uniformly since \(0<\eta\le1\). With \(s'=n\bmod r\), the row times \(R^n\sqrt{2\pi a}e^{-a}/n!\) converges, up to a residue sign, to
\[
       r^{-1}\sum_{\nu^r=-1}\nu^{-s'}e^{Y\nu}
             =Y^{s'}\sum_{k\ge0}\frac{(-Y^r)^k}{(rk+s')!}.             \tag{5}
\]
This follows by Gaussian concentration with a uniformly bounded analytic phase, locally uniformly even at zero by the integral extension. The exact upper degree is \(\lfloor n/r\rfloor\), and the physical parameter has a pole of order \(r\) in \(Y\). Thus the displayed normalization has a zero of exactly order \(s'\) at zero, and division by this monomial preserves the convergence. It excludes a nonzero actual root tending to zero. At a positive finite limit the filtered section has simple roots. The insertion (4), with the bracket divided by \(jb\), converges on compact positive intervals to the negative \(Y\)-derivative of (5), by the same integral and \(\nu^j=-\nu\). It is nonzero at any such limiting root. This completes the proof on the entire exterior ray.

### Joining the ordinary portion

For \(u/n\) bounded and \(n\eta\le K\), the literal amplitude in (2) is \(\exp[-\beta(z/R)^r]\), where \(\beta=\eta(1+u)R^r/r!=O_{j,K,C}(1)\) by the ordinary radius estimates. Thus the ordinary proof for bounded insertion applies directly with \(M(w)=e^w, H(w)=w\). Its two conjugate Gaussian tests, its centered first Airy moment and its zero-free cut at \(\operatorname{Ai}(0)\) used only these amplitude bounds. The amplitudes here satisfy them exactly. The far-right count uses a small-activity start, now available also at \(e=n\) by the finite label-deletion theorem. [Ordinary amplitudes and inner boundary](bounded-ordinary-activity.md) · [All-density small-activity start](finite-high-label-deletion.md)

If (1) failed along any sequence \(n\to\infty\), a first loss would force a common negative root, by continuity, positivity of the leading and constant coefficients, and interlacing before the loss. The exterior and ordinary arguments exclude it. Directed interlacing and the activity derivative formula give the root velocity. The proof establishes (1) on the whole interval up to \(K/n\). The localization on the exterior ray had no restriction on \(n\eta\).
