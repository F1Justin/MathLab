# Exponentially accurate cut cancellation by small real exterior corrections

Fix \(1<u_0<u_1<2\), and let \(b_a\) be the mass-normalized canonical cutoff. There are \(r,\lambda_0,\sigma,C>0\), depending only on this interval and the canonical root, with the following property. For every fixed \(0<\lambda\le\lambda_0\) and all sufficiently large \(a\), there exists a real even \(E_a\) supported at \(u_0a\le |t|\le u_1a\) such that
\[
\begin{split}
 \|E_a\|_1+\|E_a\|_2&\le e^{-(\rho+\sigma)a},\\
 \int e^{\rho t}|E_a(t)|\,dt&\le e^{C\lambda a},\\
 \sup_{|\xi-2|\le r}e^{\rho \xi a}|W*(b_a+E_a)(\xi a)|
                  &\le e^{-\lambda a}.                                \tag{1}
\end{split}
\]
In the last line \(\xi\) is real. The \(O(\lambda a)\) real pulses in the construction have prescribed carrier phases. Their shapes are smooth and their locations can be rounded to a fixed spatial lattice with two offsets. This lemma imposes no autocorrelation sign by itself.

## Unsmoothing the fixed cut

The canonical tail for \(p\ge1\) has the representation
\[
 W(p)=2e^{-\rho p}\operatorname{Re}\left(e^{iyp}
       \int_0^{b}s^{1/2}D(s)e^{-sp}\,ds\right)+O(e^{-(\rho+b)p}).
                                                                    \tag{2}
\]
Here \(D\) is analytic on \(|s|\le R_D\) for fixed \(R_D>2b>0\). This is the two-cut contour formula of the [fixed-filter proof](../../phase-nine/wt/strict-loss.md), now for the unfiltered root at positive arguments. Indeed the branch of \(g=\sqrt{\widehat A}\) has
\[
 g(z)^2=\frac{4(z^2-2z\sin z+2-2\cos z)}{z^4}.
 \]
On any fixed horizontal strip, away from the two small cut neighborhoods, \(g=O(1/|\operatorname{Re}z|)\), \(g'=O(|\operatorname{Re}z|^{-2})\) at large real part, using the explicit derivative of the numerator. The vertical edges tend to zero. An integration by parts on the two tails of the upper horizontal line bounds its integral for \(p\ge1\); the finite pieces, including the boundary values at the slits, are bounded directly. Thus the line contributes \(O(e^{-(\rho+b)p})\) without a smoothing multiplier. Local square-root factorization supplies the cut density as before.

Let \(\nu_f\) denote the pushforward of \(e^{(\rho-iy)t}f(t)\,dt\) by \(t\mapsto u=t/a\), also defined for finite atomic \(f\). We have \(\|\nu_{b_a}\|\le C\) uniformly, by the canonical \(t^{-3/2}e^{-\rho t}\) tail and the cutoff normalization. We first construct \(E_a\) so that
\[
     Q(z)=\int(z-u)^{-3/2}\,d\nu_{b_a+E_a}(u)
 \quad\hbox{satisfies}\quad
              \sup_{|z-2|\le 2r}|Q(z)|\le e^{-4N},\quad
                       N=\lceil\lambda a\rceil .                       \tag{3}
\]
Use the branch positive on the positive ray.

## Interpolation outside the core

Fix a closed interval strictly inside \((u_0,u_1)\) and choose \(N+1\) equally spaced provisional centers in it. For each of two phases \(\theta=0,\pi/2\), round the physical centers to the nearest \(t_j^\theta\) with \(y t_j^\theta=\theta\bmod 2\pi\). They remain inside \((u_0a,u_1a)\). Let \(v_j^\theta=t_j^\theta/a\) and \(h(u)=(2-u)^{-1}\). For sufficiently small fixed \(\lambda_0\), the \(h(v_j^\theta)\) within each phase list have separation at least \(c_0|i-j|/N\), since the physical rounding costs only a fixed distance and \(h'\) is bounded above and below.

The Lagrange fundamental polynomials of degree \(N\) on each list satisfy \(\sum_j|\ell_j(h(u))|\le C_0^N\) for \(-1\le u\le1\). Their numerator factors are uniformly bounded, and the denominator at node \(j\) is at least \((c_0/N)^N j!(N-j)!\). Integrate this polynomial interpolation formula against the real and imaginary parts of \(-(2-u)^{-3/2}d\nu_{b_a}\), using the corresponding list for each. It gives real weights on the first list and purely imaginary weights on the second, of total magnitude at most \(C_1^N\), reproducing the target moments \(h(u)^k\) for \(0\le k\le N\). On the second list the physical factor is \(e^{-iy t_j}=-i\), so either sign of the imaginary weight is realized by a **real** atomic mass. On each list divide the desired weight by \((2-v_j)^{-3/2}e^{(\rho-iy)t_j}\) to get that mass. The atomic positive-side correction has unweighted total variation at most \(C_2^N e^{-\rho u_0a}\).

For the moment ignore reflection and pulse smoothing. The two lists make the first \(N+1\) Taylor coefficients of \(Q\) at 2 vanish, by the binomial series of \((2-u+z-2)^{-3/2}\). The total tilted variation is at most \(C_3^N\); hence \(Q\) is bounded by \(C_4^N\) on the fixed disk of radius \((2-u_1)/2\) about 2. Cauchy's coefficient estimates therefore bound it by \(e^{-6N}\) on a sufficiently small fixed disk \(|z-2|\le2r\). This choice of \(r\) is independent of \(\lambda\).

Replace each atom by the same scaled real smooth probability bump of radius \(\omega=e^{-DN}\) about that location, with \(D\) a sufficiently large fixed constant. On the indicated disk the physical derivative of \(e^{(\rho-iy)t}(z-t/a)^{-3/2}\), in units of \(e^{\rho t}\), is bounded uniformly. Thus the change in \(Q\) is at most \(C C_3^N\omega\le e^{-5N}\). Add the reflected pulses on the negative side; these change \(Q\) by at most \(C_5^N e^{-2\rho u_0a}\). The \(L^1\) cost of the even correction is at most \(2C_2^N e^{-\rho u_0a}\) and its \(L^2\) cost is at most \(C_6^N e^{DN/2-\rho u_0a}\), by the triangle inequality for the scaled bumps. Shrink \(\lambda_0\) to absorb these exponential constants into half of \(\rho(u_0-1)a\). This proves (3) and the first two assertions of (1), after adjusting fixed constants to cover the rounding of \(N\).

## Restoring the actual cut density

In (2), after convolution and extraction of \(a^{-3/2}e^{-\rho \xi a}\), the complex amplitude is
\[
 \int_0^{ba}w^{1/2}D(w/a)\int e^{-w(\xi-u)}\,d\nu_{b_a+E_a}(u)\,dw .
\]
The unit-density version with upper limit infinity equals \(\Gamma(3/2)Q(\xi)\). For \(|z-2|\le r\), write \(d_*=\inf\operatorname{Re}(z-u)>0\) over all the supports. Let \(D_m\) be the Taylor polynomial of \(D\) of degree \(m=\lfloor\alpha a\rfloor\), where \(\alpha>0\) is fixed with \(\alpha<R_Dr/2,\ \alpha<R_D d_*/2\). On \([0,b]\) the remainder is \(O((b/R_D)^m)\). The resulting error after integration is at most \(e^{C\lambda a}O((b/R_D)^m)\). To extend the polynomial integral beyond \(ba\), bound \(|D_m(w/a)|\le C(m+1)e^{\alpha w/R_D}\) for \(w\ge0\), using \(\log^+t\le t\). The tail is at most \(e^{C\lambda a}O(\operatorname{poly}(a)e^{-b d_*a/2})\). Reduce \(\lambda_0\) so both errors are at most \(e^{-3N}\) for large \(a\).

The extended polynomial integral is exactly \(\Gamma(3/2)D_m(-\partial_z/a)Q(z)\). Cauchy on the disk in (3) bounds it on \(|z-2|\le r\) by \(C e^{-4N}\sum_{k=0}^m k!(aR_Dr)^{-k}=O(e^{-4N})\). Finally the upper-line error in (2), after multiplication by \(e^{\rho\xi a}\), is \(O(e^{-b d_*a+C\lambda a})\). Shrinking \(\lambda_0\) once more proves the last inequality of (1). All error estimates use fixed finite contour widths and no numerical integration.

## An explicit set of interpolation parameters

For \(u_0=11/10,\ u_1=6/5\) the following constants work for all sufficiently large \(a\):
\[
 r=10^{-6},\quad d=10^{-11},\quad\lambda=16d,\quad
 C=10,\quad\sigma=1/20,\quad D_{\rm pulse}=20,\quad
 R_D=1/10,\quad b=1/100,\quad \alpha=10^{-8}.
 \tag{4}
\]
Here \(D_{\rm pulse}\) is the exponent in the bump width. The unspecified multiplicative constants in the following inequalities are independent of \(a\) and hence do not change the strict exponential comparisons.

Use the nodes in \([111/100,119/100]\), including both endpoints before rounding. Each is moved by at most \(\pi/y<1/2\) in physical coordinates. Since \(N/a<1/1000\) for large \(a\), each neighboring scaled gap after rounding is at least \((8/100-N/a)/N>1/(20N)\). The same lower bound applies after \(h\), since \(h'\ge1\) on the node interval. For \(u\) in the core and \(v\) a rounded node, \(|h(u)-h(v)|<1\). Thus the Lagrange sum is at most
\[
                 (20N)^N\,2^N/N!\le(40e)^N<120^N .
\]
The core norm is uniformly bounded. The positive-side atomic correction has tilted variation at most \(C_0 120^N\) and unweighted variation at most \(C_0 120^Ne^{-\rho u_0 a}\). The disk of radius \(2/5\) around 2 stays at least \(2/5\) away from all transform singularities in \(Q\). Its supremum is at most \(C_1 120^N\). Cauchy and the vanishing Taylor coefficients give on the disk of radius \(2r\) a bound \(C_1 120^N(5r)^{N+1}/(1-5r)\), which is at most \(e^{-6N}\) for large \(N\) since \(600r<3^{-6}<e^{-6}\). Smoothing the pulses adds \(O(120^N e^{-20N})\) there and reflection adds \(O(120^N e^{-2\rho u_0 a})\), giving (3). The two physical norms total at most \(O(120^Ne^{10N}e^{-\rho u_0a})\le e^{-(\rho+1/20)a}\), because \(N/a\to16\cdot10^{-11}\) and \(\rho>2\). The tilted variation including the bumps and reflection is \(O(120^N)\le e^{10\lambda a}\).

The next positive real part of a branch point exceeds \(4\pi\); its height exceeds \(\log(4\pi)>2.2\) by the zero equation. The first pair have real parts of opposite sign and absolute value in \((2\pi,5\pi/2)\), height \(2<\rho<2.1\), and simple zeros. Their reflections lie at height \(-\rho\). These facts, also derived in the [Gaussian root analysis](gaussian-first-sign.md), give analyticity of \(D\) on a neighborhood of the closed radius-\(1/10\) disk and admit the upper line of height \(\rho+1/100\). In the fixed disk of radius \(r\) about 2 one has \(d_*>3/4\). The degree \(m=\lfloor10^{-8}a\rfloor\) obeys \(m/(aR_D r)\le1/10\). The three error exponents, before allowing the harmless polynomial factors, are bounded above by
\[
 10\lambda-\alpha\log10,\qquad
 10\lambda-b(3/4)/2,\qquad 10\lambda-b(3/4).
\]
All are strictly below \(-3\lambda\); for the first it is enough that \(13\lambda<\alpha\). This verifies the actual cut-density and top-line estimates in (1) for (4).

For completeness the coarse height enclosure here needs only elementary rational bounds. At a candidate height \(x\in[2,21/10]\), the phase equation places the imaginary part of the corresponding \(e^w=1+w\) root at \(y(x)=2\pi+\arccos((1+x)e^{-x})\). Compare it with \(s(x)=\sqrt{e^{2x}-(1+x)^2}\). At \(x=2\), \(6<e^2<15/2\) and \(\cos 1>1/2\) give \(s(2)<7<y(2)\). At \(x=21/10\), \(8.12<e^{21/10}<8.2\) and \(\cos(6/5)\le1-(6/5)^2/2+(6/5)^4/24<31/82\) give \(y(21/10)<44/7+6/5<7.49\), whereas \(s(21/10)>\sqrt{8.12^2-3.1^2}>7.49\). The elementary exponential bounds follow by summing through degree 12 and bounding the remainder by twice the degree-13 term. Between these endpoints \(s=y\) supplies a root on the first positive interval, where the zero equation has exactly one solution. This gives \(2<\rho<21/10\).
