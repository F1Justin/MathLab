# Bounded exponents at small negative marks

**Theorem.** Use the notation of [the two-pole bound](poles.md).
Fix \(B\ge1,\ A_0>0\) and \(S\ge10+\log(2B)\).
There exists a finite \(N_0=N_0(B,S,A_0)\) such that, whenever
\[
 j\ge10^6 S^3,\qquad n\ge N_0 j,\qquad 1\le k\le j,
\]
the two coefficients
\[
 C_m^{(a)}=[z^m](1-X(z)+bz^jU(z))^{-a},\qquad m=n,n+k,
\]
cannot vanish together for any \(0\le\lambda\le1,\ 0<a\le A_0\)
and \(0\le b\le B/j\). For \(B=10^{14}\), \(S=44\) and
\(j\ge10^{14}\) suffice. The row cutoff \(N_0\) here is existential.

The fixed-cutoff arguments for
[quadratic rows](../../../phase-ten/ordered/quadratic-unit-shape-interlacing.md)
and [small shapes](../../../phase-ten/ordered/small-shape-all-fixed-cutoffs.md)
use a beta transform at a double singularity and phase rotation at
separated singularities. Here \(j\) can grow without a bound in terms
of \(N=n/j\), and \(h=k/j\) can approach zero independently. We take
a derivative on the entire coefficient contour before localizing it.
This keeps the estimates uniform both as \(a\downarrow0\) and as
\(h\downarrow0\).

## The contour identity

Suppose there is a sequence of common zeros with \(N=n/j\to\infty\).
Use \(D(w), A=X'(1),\beta,c',c\) from the two-pole proof. In the
principal strip \(|\Im w|\le\pi j,\ \Re w\le c\) there are either
one or two zeros of \(D\), counted with multiplicities, all of them
in \(|w|<2S,\ \Re w<c',\ |\Im w|<\pi-1/(10S)\). Furthermore
\(c-c'\ge 1/(4S^2)\).

Take subsequences so that \(a\to a_*\in[0,A_0]\), the number of
zeros is fixed, the zeros and \(c,c',\beta\) converge, and \(j\)
is fixed or tends to infinity. The functions \(D\) converge locally
uniformly on bounded sets to a nonzero analytic function, since \(K,L=1+O_{\rm compact}(1/j)\)
by their defining formulas if \(j\to\infty\), and otherwise by also taking
\(\lambda\) convergent. The limiting function has just the indicated
zeros in the region swept out by the contours below. Indeed the
uniform lower bounds on \(\Re w=c\) persist, and any further zero
strictly to the left would force additional zeros by Rouché. Thus
after division by the one or two linear factors, the analytic
cofactor and its reciprocal and first derivative stay bounded on
the bounded neighborhoods of the zeros and their horizontal paths
to \(c\). This also follows at a merged zero by Cauchy's formula
after division on a common surrounding circle.

Put
\[
 Q_N=\frac{N A^a j^{1-a}}a C_n^{(a)},\qquad
 G(w)=-D'(w)D(w)^{-1-a}.
\]
Start the branch at real \(w\) far to the left, with \(D(w)>0\).
The coefficient circle in the coordinate \(w=j\log z\) gives
\[
 Q_N=\frac1{2\pi i}\int e^{-Nw}G(w)\,dw .                         \tag{1}
\]
Indeed integrate by parts on the initial upward vertical line.
The endpoints cancel by periodicity since \(N j=n\) is integral.
For any bounded real center \(u\), the combination
\[
 T_N=\frac{e^{hu}Q_{N+h}-Q_N}{h}
\]
has exactly the same integral with an extra factor
\(P_h(w)=(e^{h(u-w)}-1)/h\). Both \(Q_N\) and \(T_N\) must vanish.

Deform the initial line to \(\Re w=c\), using rectangular detours
around the horizontal cuts from the zeros to the right. Each detour
runs left along its bottom, up at its left edge, and right along
its top. The heights and left edges will be specified below.
Coincident real cuts use a single detour. The top and bottom of
the principal strip cancel by the same periodicity, since the
branches there are continued horizontally from matching values.

## Uniform bound on the outer vertical pieces

For both integrals these pieces contribute \(O(e^{-Nc})\).
Bounded imaginary parts follow directly from the lower bound on
\(|D|\) there. For the tails \(w=c+it,\ 200S\le |t|\le\pi j\) put
\[
 F=-wK(w),\quad \xi=\beta e^c L(w)/F,\quad
 J=\beta e^c(L(w)+L'(w)).
\]
Here \(|\xi|\le80S/|t|\le 2/5\), and
\[
 G=-(F'+e^{it}J)F^{-1-a}
       \bigl(1-(1+a)e^{it}\xi+O(|t|^{-2})\bigr).                   \tag{2}
\]
Take the logarithm of \(F\) consistent with that of
\(D=F(1+e^{it}\xi)\) on each tail. In the integral for \(T_N\)
write \(P_h=(u-w)\int_0^1 e^{sh(u-w)}ds\).
The error in (2) is absolutely integrable even after multiplication
by \(u-w\), uniformly in the parameters.

The other terms have frequencies \(N+sh-\ell\), \(0\le\ell\le2\)
(take \(s=0\) for \(Q_N\)). Their amplitudes have bounded supremum
and total variation independently of \(j,a,h\). Indeed \(F'\) and
\(J\) are bounded with \(t\)-derivatives \(O(1/j)\), from (1) of the
two-pole proof and \(K'',L''=O(j^{-2})\) on the line, obtained by
twice differentiating their definitions. The factors \(1/F,\xi\)
have derivatives \(O(t^{-2}+(j|t|)^{-1})\), and \((u-w)/F\) has
derivative \(O(t^{-2}+1/j)\) by its quotient form
\((1-u/w)/K\). Finally the variation of \(F^{-a}\) costs at most
\(C\int_{200S}^\infty a\,t^{-1-a}dt\), uniformly bounded down to
zero shape. Integration by parts proves the assertion.

## The scaled Hankel integral

Write \(\mathcal H\) for a contour going left below the positive ray,
then up to its left and back to the right above it, with horizontal
sides continued to infinity. For \(p>0,\ \nu>0\),
\[
 \frac1{2\pi i}\int_{\mathcal H} e^{-ps}(-s)^{-\nu}\,ds
                 =\frac{p^{\nu-1}}{\Gamma(\nu)}.                   \tag{3}
\]
This is the reciprocal-gamma Hankel formula, with the real positive
branch on the negative real axis. It follows for \(0<\nu<1\) by
shrinking to the banks and applying the gamma reflection formula,
then by analytic continuation on the fixed contour.

For \(a>0\) let \(Z=2V-1\), \(V\sim{\rm Beta}(a,a)\), and put
\(\Phi_a(x)=\mathbb E e^{xZ}\). At \(a=0\) give \(Z\) equal masses
at \(\pm1\). This is the weak limit by symmetry and
\(\mathbb E[V(1-V)]\to0\).
For \(\eta\) real or purely imaginary, enclose the two rightward
rays from \(\pm\eta\) in a common \(\mathcal H\). With branches
positive for real \(s\) sufficiently negative,
\[
 \begin{split}
 -2s(s^2-\eta^2)^{-1-a}
    &=2\mathbb E(-s-\eta Z)^{-1-2a},\\
 \frac1{2\pi i}\int_{\mathcal H}e^{-ps}(-2s)(s^2-\eta^2)^{-1-a}ds
    &=\frac{2p^{2a}}{\Gamma(1+2a)}\Phi_a(p\eta).                    \tag{4}
 \end{split}
\]
For the first identity differentiate the beta integral
\((s^2-\eta^2)^{-a}=\mathbb E(-s-\eta Z)^{-2a}\) in \(s\)
and divide by \(a\). The beta integral follows by expanding far
to the left and using beta moments, then continuing along the contour.
The second identity follows from (3) by translation and symmetry.
Both extend to \(a=0\) by dominated convergence.

## Two singularities at bounded scaled distance

Suppose the two zeros are \(u\pm\tau\), with \(u\) real and
\(\tau\) real or purely imaginary, and \(N\tau\to\eta\) finite.
Factor
\[
 D(w)=((w-u)^2-\tau^2)H(w).
\]
Here \(H(u)\to H_*>0\) since the denominator is positive on the
real line to the left of the cluster and its limiting double zero
is exactly double. Put \(s=N(w-u)\), and use one detour with left
edge \(\Re s=-R\), horizontal sides \(\Im s=\pm R\), where \(R\)
exceeds all \(|N\tau|+1\). On this contour the scaled integrand
\(N^{-1-2a}G(u+s/N)\) tends on compact sets to
\[
             H_*^{-a_*}(-2s)(s^2-\eta^2)^{-1-a_*}.
\]
Indeed differentiation of the quadratic contributes the displayed
term and differentiation of \(H\) has an extra factor \(1/N\).
Along the two horizontal sides the scaled integrands are bounded
by a fixed polynomial in \(1+|s|\) using the cofactor bounds and
the unit clearance from both scaled zeros. Also
\(NP_h(u+s/N)\to-s\) and \(|NP_h|\le e^R |s|\).
Thus \(e^{-\Re s}\) gives integrable domination there. The outer
pieces remain negligible even after multiplication by \(N\).

By (4) and its \(p\)-derivative at 1, with
\(K_*=2H_*^{-a_*}/\Gamma(1+2a_*)>0\), we obtain
\[
 \begin{split}
 e^{Nu}N^{-2a}Q_N &\longrightarrow K_*\Phi_{a_*}(\eta),\\
 e^{Nu}N^{-2a}N T_N
   &\longrightarrow K_*\bigl(2a_*\Phi_{a_*}(\eta)
                              +\eta\Phi_{a_*}'(\eta)\bigr).
 \end{split}
\]
For real \(\eta\), the first limit is positive. In all cases
\(\Phi_a(0)=1\) and \(x\Phi_a''+2a\Phi_a'-x\Phi_a=0\), by
integration by parts in the beta density or directly at \(a=0\).
Uniqueness of the regular differential equation at \(x\ne0\)
therefore excludes simultaneous vanishing.

## Isolated and separated singularities

It remains to consider one zero, or two with
\(N|w_1-w_2|\to\infty\). For a real pair take \(w_1<w_2\).
For a nonreal pair take \(w_1=u+i\theta,\ w_2=u-i\theta\),
\(\theta>0\). Use a detour around the ray from each nonreal zero
and one detour from the leftmost real zero if the zeros are real.
In \(s=N(w-w_i)\) each detour has left edge \(-1\) and horizontal
sides at \(\pm i\).

For a detour beginning at \(w_i\) write
\(D=(w_i-w)H_i(w)\), \(H_i(w_i)=-D'(w_i)\). Continue its logarithm
from the left with the factor \(w_i-w\) positive on the horizontal
approach. The contribution to \(Q_N\) is
\[
 e^{-Nw_i} N^a H_i(w_i)^{-a}
                     \left(\frac1{\Gamma(1+a)}+o(1)\right).         \tag{5}
\]
To verify this, after removing \(N^{1+a}H_i(w_i)^{-a}\) from \(G\),
the scaled integrand converges on compact parts of the detour to
\((-s)^{-1-a_*}\). The factor \(H_i(w)/H_i(w_i)\) tends to one,
and \(H_i'(w)/(NH_i(w))\to0\), since the second linear factor,
if present, has scaled distance tending to infinity. The logarithm
of this ratio tends to zero by the same local derivative estimate.
On the horizontal parts the scaled integrand is bounded by
\(C(1+|s|)^{A_0+1}\). In fact if
\(\Delta=N(w_{\rm other}-w_i)\), the second factor costs at most
\[
 \left|\frac{\Delta}{s-\Delta}\right|^a\le(1+|s|)^{A_0},
 \quad |s-\Delta|\ge1 ,
\]
and its scaled logarithmic derivative is at most one. This also
handles the entire passage past a second real zero on the same ray.
The remaining cofactor and its inverse are uniformly bounded.
Equation (3) now proves (5). For one or two real zeros this single
detour dominates the outer contour and rules out \(Q_N=0\).

For a conjugate pair let \(Z_N\) denote the actual upper detour
contribution divided by \(e^{-Nu}N^a\). By (5),
\(|Z_N|\asymp\theta^{-a}\). The lower contribution is its conjugate.
In the integral for \(T_N\) the factor \(P_h\) on the upper detour
can be replaced by \(P_h(w_1)\) with normalized error
\(O(\theta^{-a}/N)\), since
\(|P_h(w_1+s/N)-P_h(w_1)|\le e |s|/N\) and the same integrable
majorant works with an extra factor \(|s|\).
Consequently \(Q_N=T_N=0\) would force, for a fixed \(d>0\),
\[
 \Re Z_N=O(e^{-dN}),\qquad
 \Re\left(\frac{e^{-ih\theta}-1}{h}Z_N\right)=O(\theta^{-a}/N).
\]
Since \(|(e^{-ih\theta}-1)/h|\le\pi\), these imply
\(\sin(h\theta)/h=O(1/N)\). But
\(\sin(h\theta)/h\ge\theta/(50S)\) by (6) of the two-pole proof.
This contradicts \(N\theta\to\infty\) and completes the proof.
