# A strict exponential loss for the even ramp root under nonnegative autocorrelation

Let \(w_*(x)=2(1-x)\mathbf1_{[0,1]}(x)\), \(A=w_* *\widetilde w_*\), \(g=\sqrt{\widehat A}>0\) on the real line, and \(W=\mathcal F^{-1}g\), in the Fourier convention \(e^{-itx}\). The first upper half-plane Fourier zeros are \(\pm y+i\rho\), with \(\rho=2.088843\ldots\), \(y=7.461489\ldots\). Phase eight proves the relaxed \(L^1+L^\infty\) approximation rate \(e^{-\rho R}R^{-3/2}\).

**Theorem.** There are \(d\in(0,\rho)\) and \(R_0<\infty\) such that for every \(R\ge R_0\), every real even integrable window \(V\) supported on \([-R,R]\) with mass one and \(V*V\ge0\) satisfies
\[
                    \|V*V-A\|_1 \ \ge\ e^{-(\rho-d)R}.                 \tag{1}
\]
Nonnegativity may be interpreted almost everywhere. The exponent improvement \(d\) is existential. With the [localized feasible construction](localized-repair.md), this gives
\[
 \frac{\rho}{2}\ \le\
 \liminf_{R\to\infty}\frac{-\log E_+(R)}R
 \ \le\ \limsup_{R\to\infty}\frac{-\log E_+(R)}R\ \le\ \rho-d,
\]
where \(E_+\) minimizes the sum of the two norms, with bounded windows and optional exact energy \(4/3\). The existence of a limit and its value are open.

For actual energy \(4/3\), Akwei–Williams give \(\|V*V-A\|_1\le24\sqrt\Delta+31\Delta\), where \(\Delta=\alpha\beta-8/9\). Thus every such single-even WT witness, including a random table, has for large normalized declared radius \(R=v/2\)
\[
 \Delta\ \ge\ 55^{-2}e^{-2(\rho-d)R},\qquad
 \liminf_{\Delta\downarrow0}\frac{v}{\log(1/\Delta)}
 \ \ge\ \frac1{\rho-d}.
\]
The display for \(\Delta>1\) is automatic. The factor two in the cost exponent comes from the stability estimate. Inequality (1) rules out a window correction of order \(e^{-\rho R}R^{-3/2}\) in \(L^1\), or in \(L^2\) on the same support, relative to the phase-eight hard cutoff. Such a correction would give the forbidden \(L^1\) autocorrelation rate by Young's inequality (with at most a factor \(\sqrt{2R}\) from \(L^2\) to \(L^1\)).

## The macroscopic lags

The failure of a leading-order patch also has a direct proof. Write
\[
 W(t)=e^{-\rho t}t^{-3/2}\big(c e^{iyt}+\bar c e^{-iyt}+O(1/t)\big),\qquad c\ne0.
\]
Put \(U=W\mathbf1_{[-R,R]}\), \(x=(1+a)R\), with \(a\) in a fixed compact subinterval of \((0,1)\). The overlap is \(aR\le t\le R\). Multiplying the tail expansions gives uniformly
\[
 (U*U)(x)=2e^{-\rho x}R^{-2}\Re(c^2e^{iyx})\,
      \frac{4(1-a)}{\sqrt a(1+a)^2}+O(e^{-\rho x}R^{-3}).            \tag{2}
\]
The coefficient is \(\int_a^1[u(1+a-u)]^{-3/2}du\), with primitive
\(2(2u-1-a)/((1+a)^2\sqrt{u(1+a-u)})\). The opposite-frequency terms save a power of \(R\) by integration by parts. Changing \(x\) within one period about \(3R/2\) gives a negative coefficient of fixed magnitude. If \(E\) is supported on \([-R,R]\), at this lag
\[
 |U*E(x)|\le C\|E\|_2 e^{-\rho aR}R^{-3/2},\qquad |E*E(x)|\le\|E\|_2^2 .
\]
Thus every nonnegative-square repair on the original support has \(\|E\|_2\ge c_1 e^{-\rho R}R^{-1/2}\). The second term is negligible under the contrary bound since \(a\) stays near \(1/2\).

## Proof of (1)

Suppose the conclusion fails. Along an unbounded sequence of radii there are windows with
\(\eta=\|V*V-A\|_1\le e^{-\rho R+o(R)}\). Bounds \(o(R)\) below refer to this sequence and are uniform in any indicated auxiliary range.

**Smoothing and the cuts.** Take a real even nonnegative smooth probability density \(\phi\) of fixed compact support radius \(b_0\) small enough that \(\widehat\phi(\pm y+i\rho)\ne0\). Put \(F=V*\phi,\ S=W*\phi,\ E=F-S\). Then
\[
             \|E\|_\infty+\|E\|_2\le C\eta .                           \tag{3}
\]
Indeed \(|\widehat V^2-g^2|\le\eta,\ g(t)\asymp(1+|t|)^{-1}\). On \(|t|\le c_0\eta^{-1/2}\), choose \(c_0>0\) small so that \(g\ge2\sqrt\eta\). Continuity from zero forces \(\widehat V>0\) there and \(|\widehat V-g|\le C(1+|t|)\eta\). On the complement both transforms are bounded. Multiply by the rapidly decreasing \(\widehat\phi\), then use inversion and Plancherel. For \(\eta=0\) the simple complex zero already contradicts the square of a compact even root.

For a sufficiently small \(b>0\) and positive \(p\ge1\), the cut representation is
\[
 S(p)=e^{-\rho p}\left[
 e^{iyp}\int_0^b e^{-sp}s^{1/2}D(s)\,ds+
 \overline{e^{iyp}\int_0^b e^{-sp}s^{1/2}D(s)\,ds}\right]
 +O(e^{-(\rho+b)p}).                                                   \tag{4}
\]
Here \(D\) is holomorphic on a neighborhood of \([0,b]\) and has no zero there, decreasing \(b\) as necessary. Move the inverse Fourier integral to height \(\rho+b\) with vertical cuts from the two simple zeros. On the cut from \(y+i\rho\), the jump of \(g\widehat\phi\), including its inversion constant and orientation, is \(s^{1/2}D(s)\), \(D(0)\ne0\). The other cut gives its conjugate by real symmetry. Rapid horizontal decay of the smooth compact multiplier bounds the shifted line by \(O(e^{-(\rho+b)p})\). In particular
\[
 S(p)=e^{-\rho p}p^{-3/2}\big(c_\phi e^{iyp}+\bar c_\phi e^{-iyp}+O(p^{-1})\big),
 \qquad c_\phi=\Gamma(3/2)D(0)\ne0.                                   \tag{5}
\]

**Endpoint Laplace transform.** Set \(h=\pi/y\), \(N=\lceil(R+b_0)/h\rceil\), \(X=Nh\). Thus \(F\) is supported on \([-X,X]\), \(X=R+O(1)\). Define
\[
 P_N(w)=\int_{-X}^X e^{(\rho-iy)u} F(u)e^{-w(X-u)}\,du,\qquad
 \sup_{\Re w\ge0}|P_N(w)|\le e^{o(N)}.                                \tag{6}
\]
For the bound, \(\int e^{\rho u}|S(u)|du<\infty\) by (5) and evenness. The contribution of \(F-S\) over \([-X,X]\) is at most \(C\eta e^{\rho X}=e^{o(N)}\). This bounds the total variation of the transformed measure as well.

Take \(x=X+(m+\theta)h,\ N/4\le m\le3N/4,\ \theta\in\{0,1/2\}\) with integer \(m\). Each \(x-u\ge X/4\). Insert (4) into \(S*F(x)\). After multiplication by \(e^{\rho x}\), the cut terms equal
\[
      2(-1)^{N+m}\Re\left[
        e^{i\pi\theta}\int_0^b s^{1/2}D(s)P_N(s)e^{-(m+\theta)hs}\,ds\right].
\]
The shifted-line error is at most \(e^{-bX/4+o(N)}\) by (6). Also \(S*S=A*\phi*\phi\) vanishes there and \(F*F=(V*V)*\phi*\phi\ge0\). In \(F*F=2S*F-S*S+E*E\), (3) gives \(e^{\rho x}|E*E(x)|\le e^{-\rho X/4+o(N)}\). Set \(a=e^{-hb}\), \(s(t)=-\log(t)/h\), \(\omega(t)=s(t)^{1/2}/(ht)\). For a fixed \(c_0'>0\) we have
\[
 \begin{split}
 T_m^{(\theta)}&=(-1)^{N+m}\mu_m^{(\theta)}\ge-e^{-c_0'N},\\
 \mu_m^{(\theta)}&=\int_a^1\omega(t)t^m H_N^{(\theta)}(t)\,dt,\\
 H_N^{(\theta)}(t)&=t^\theta\Re\!\left(e^{i\pi\theta}D(s(t))P_N(s(t))\right).
 \end{split}                                                           \tag{7}
\]
Each \(H_N\) is real and bounded by \(e^{o(N)}\) on \([a,1]\). On a small fixed complex neighborhood of any fixed interior point it extends holomorphically with the same bound: extend \(\Re L(s)\) as \((L(s)+\overline{L(\bar s)})/2\) and keep the neighborhood inside \(\Re s>0\).

**Extraction of small moments.** For \(N/3\le m\le2N/3\), average \(T_j^{(\theta)}\) with binomial weights of order \(l=\lfloor N/8\rfloor\), starting at \(j=m-\lfloor l/2\rfloor\). All indices lie in (7) for large \(N\). Alternating signs insert the factor \(((1-t)/2)^l\) into the integral, so the absolute average is at most \(2^{-l}e^{o(N)}\). Every summand has lower bound \(-e^{-c_0'N}\) and the central weight is at least \(1/(l+1)\). For some fixed \(\gamma>0\),
\[
       |\mu_m^{(\theta)}|\le e^{-\gamma N}\quad (N/3\le m\le 2N/3).     \tag{8}
\]

**Recovering the transform on a real interval.** For small fixed \(0<\ell<1/32\), put
\[
 f(t)=\tfrac12\log t+\ell\log(1-t),\quad t_*=(1+2\ell)^{-1},\quad H=-f(t_*).
\]
Take \(\ell\) small enough that \(a<t_*<1\) and \(H+\ell\log2<\gamma/2\). The weight \(K_N=e^{NH}t^{\lceil N/2\rceil}(1-t)^{\lceil\ell N\rceil}\) is at most one and is \(O(e^{-cN})\) outside any fixed neighborhood of \(t_*\) by strict concavity.

Fix a disk of radius \(D_0>0\) about \(t_*\) on which each \(H_N^{(\theta)}\) extends with the preceding bound and with real diameter inside \((a,1)\). Take its Taylor polynomial \(Q_N\) of degree \(k=\lfloor\epsilon N\rfloor\). On \(|t-t_*|\le D_0/2\) the error is \(2^{-k}e^{o(N)}\) by Cauchy's bound, choosing the disk with closure inside the analytic neighborhood. The monomial coefficient sum of \(Q_N\) is at most \(C^k e^{o(N)}\) for fixed \(C>1\), by expanding \((t-t_*)^j\). This also bounds its sup norm on \([a,1]\).

Choose \(\epsilon>0\) small enough that the indices in \(t^{\lceil N/2\rceil}(1-t)^{\lceil\ell N\rceil}Q_N\) all lie in (8), and \(H+\ell\log2+\epsilon\log C<\gamma\). Also require \(\epsilon\log C<c/2\) for the decay exponent of \(K_N\) on \(|t-t_*|\ge D_0/2\). The coefficient sum and (8) make \(|\int\omega K_N H_N Q_N|\) exponentially small. Replacing \(Q_N\) by \(H_N\) costs exponentially little on the inner interval by Taylor's estimate and on its complement by the weight bound. For some \(\kappa>0\),
\[
                       \int_a^1 \omega K_N |H_N^{(\theta)}|^2
                         \le e^{-\kappa N}.                            \tag{9}
\]

On a short fixed interval about \(t_*\), \(\omega\) is bounded below and \(K_N\ge c e^{-\kappa N/4}\). Cauchy's estimate gives \(|(H_N^{(\theta)})'|\le e^{o(N)}\) there. Averaging on subintervals of length \(e^{-\kappa N/8}\) gives an exponentially small sup norm on a smaller fixed closed interval with interior. Use a common interval for \(\theta=0,1/2\). Both real and imaginary parts of \(D(s)P_N(s)\) are exponentially small, since \(t^{1/2}\) stays bounded below. Thus for a fixed nondegenerate interval \(J\subset(0,b)\),
\[
                    \sup_J |P_N|\le e^{-c_1N}\quad(c_1>0).             \tag{10}
\]

**Propagation and the interior Gaussian test.** For \(z\) in the right half-plane use
\[
       B(z)=\int_J\log\left|\frac{z+t}{z-t}\right|\,dt .
\]
This is positive and continuous, harmonic off \(J\), zero at the imaginary axis and tends to zero at infinity, by local integrability of the logarithm and \(|z+t|^2-|z-t|^2=4t\Re z\). The subharmonic maximum principle on the slit half-plane applied to (6) and (10) gives \(\log|P_N(z)|\le o(N)-c_1 N B(z)/\max_J B\) (choose a nonnegative \(o(N)\) majorant in (6)). In particular, now measuring the exponent in units \(X=Nh\),
\[
                   \sup_{|t|\le3}|P_N(1+it)|\le e^{-c_2 X},\quad c_2>0. \tag{11}
\]

Write \(q_X(v)=e^{(\rho-iy)(X-v)}F(X-v)\) on \([0,2X]\), zero elsewhere. Its Laplace transform is \(P_N\) and \(\|q_X\|_1\le e^{o(X)}\). For \(0<\lambda<1/4\) pair \(q_X\) with the Gaussian probability density of mean \(\lambda X\) and variance \(\lambda X\), denoting the result by \(I_X\). Gaussian inversion on \(\Re z=1\) gives
\[
 I_X=\frac1{2\pi}\int_{\mathbb R}P_N(1+it)\,
     \exp\!\left((1+it)\lambda X+\frac{\lambda X}{2}(1+it)^2\right)dt .
\]
One may evaluate the Gaussian integral first for each \(v\), with absolute convergence. For \(|t|\le3\) the exponential is bounded by \(e^{3\lambda X/2}\); for \(|t|>3\) the integral of its modulus is \(O(e^{-3\lambda X})\). Choose \(3\lambda/2<c_2\). Equations (6) and (11) make \(I_X\) exponentially small.

Restrict the pairing to \(|v-\lambda X|\le\lambda X/2\), where \(p=X-v\) is a positive fraction of \(X\). The omitted part is exponentially small by \(\|q_X\|_1\le e^{o(X)}\). Equation (3) bounds \(e^{\rho p}|F-S|(p)\le e^{-\rho\lambda X/2+o(X)}\). Formula (5) now gives
\[
  q_X(v)=p^{-3/2}\left(c_\phi+\bar c_\phi e^{-2iyp}\right)
                +O(X^{-5/2})+O(e^{-\rho\lambda X/2+o(X)}).
\]
Replacing \(p^{-3/2}\) by \(((1-\lambda)X)^{-3/2}\) costs \(O(X^{-2})\) in the pairing, by the derivative bound \(O(X^{-5/2})\) and the first absolute centered Gaussian moment \(O(\sqrt X)\). The oscillatory Gaussian average has modulus \(e^{-2y^2\lambda X}\) over the line; restriction costs exponentially little. We obtain
\[
                    I_X=c_\phi((1-\lambda)X)^{-3/2}+O(X^{-2}),
\]
contradicting exponential smallness. If no \(d,R_0\) worked in (1), choosing \(d\downarrow0\) and radii tending to infinity would produce just such a sequence. This proves (1).

Binomial averaging and interval propagation are adapted from the two-cell theorem in [MathLab's fixed-profile paper](../../../papers/editions/wt-width/wt-width.tex). The two phase samples, local Taylor localization for a continuous cut density and interior Gaussian recovery replace the lattice coefficient argument. The ramp tail and real-branch recovery are the phase-eight inputs. Definitions and normalized cost stability are from [Akwei and Williams, v05](https://doi.org/10.5281/zenodo.24326518).
