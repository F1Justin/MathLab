# A complete ramp window with error of order \(r^{-1}e^{-\rho r/2}\)

Let \(A\) be the WT ramp autocorrelation, \(W\) its canonical even real convolution root and \(\rho\) its first Fourier-singularity height. For every sufficiently large \(r\) there is a bounded, even, mass-one window of actual energy \(4/3\), supported in \([-r,r]\), with \(B=V*V\ge0\) everywhere and
\[
 \varepsilon=\|B-A\|_1+\|B-A\|_\infty\asymp r^{-1}e^{-\rho r/2},
 \qquad
 T=\int_1^\infty xB(x)\,dx\asymp e^{-\rho r/2}.
\]
A deterministic symmetric table has both covers and product excess \(O(e^{-\rho r/2})\). Every admissible table for this window costs at least \(4T/3\). The exponential here uses the window support radius. The argument improves the polynomial factor at the attainable exponent; determining the fastest exponential over all feasible windows remains open.

## Two localized corrections

Write \(R=2a\). The [ramp-root estimates](https://github.com/F1Justin/MathLab/blob/48457ced4426d5b3e2db0fe31da29bab92d1e0c2/research/phase-eight/wt/ramp-root.md) give \(W\in L^1\cap L^2\) and, for large positive \(t\),
\[
 e^{\rho t}W(t)=t^{-3/2}\big(c e^{iyt}+\overline c e^{-iyt}\big)+O(t^{-5/2}),
 \qquad y>0 .
\]
The real Laplace transform of \(W\) has a positive minimum \(m\) on the closed interval \([-\rho,\rho]\). Its square is the Laplace transform of the nonnegative compactly supported \(A\) there, by absolute convergence, and its value at zero is one. Let \(b=W\mathbf1_{[-a,a]}/\int_{-a}^a W\). For fixed large \(D,L\ge1\) take an even smooth phase \(\Phi\), nonnegative, with \(\Phi(0)=0\), \(|\Phi'|\le\rho\), \(\|\Phi''\|_\infty\le C\rho/L\), and \(\Phi(s)=\rho|s|+c_L\) when \(|s|\ge2L\). For example integrate a smooth odd slope which increases from zero to \(\rho\) over \([0,2L]\). Define
\[
 f(s)=\frac{e^{-\Phi(s)}}{1+|s|/D},\quad
 U(x)=Z^{-1}[f(x-a)+f(x+a)]\mathbf1_{[-R,R]}(x),\quad
 p=K a^{-1}e^{-\rho a},\quad J=(1-p)b+pU .
\]
Here \(Z\asymp1\) and \(K\) is a sufficiently large fixed constant. All choices are independent of \(R\).

For some fixed \(H\), uniformly for \(|x|\le R-H\), one has
\[
 b*U(x)\ge c[f(x-a)+f(x+a)].
 \tag{1}
\]
The corresponding absolute upper bound holds on the entire line. To verify this without integrating \(|W|e^{(\rho+\delta)|t|}\), fix either peak, put \(v=x\pm a,s=|v|\), and compare its unnormalized integrand to \(f(v)\). The positive multiplier of \(|W(t)|\) is bounded by
\[
 e^{\rho\min(|t|,s)}\frac{D+s}{D+(s-|t|)_+}.
\]
For \(u=|t|>H\) use \(|W(t)|\le C e^{-\rho u}(1+u)^{-3/2}\). When \(u\le s/2\), the ratio of the two linear factors is at most two. On \(s/2\le u\le s\) its integral against \((1+u)^{-3/2}\) is at most
\[
 C(1+s)^{-3/2}(D+s)\log(1+s/D)
 \le C(1+s)^{-1/2}[1+\log(1+s)] .
\]
For \(u\ge\max(H,s)\) there is the extra \(e^{-\rho(u-s)}\); its integral is \(O((1+H)^{-1/2})\) since \(D\ge1\). The integrated tail consequently tends to zero uniformly in \(v,L,D,R\). These bounds also justify the absolute upper bound, with the remaining bounded \(t\) interval estimated directly. First choose \(H\) so this tail and the tail of the tilted transform are each less than \(m/8\). For \(|t|\le H\) the logarithm of \(f(v-t)/f(v)\) differs from \(\Phi'(v)t\) by at most \(C\rho H^2/L+H/D\). Taking \(L,D\) sufficiently large makes the resulting integrated error less than \(m/8\). Both cutoffs are inactive there if \(|x|\le R-H\) and \(a>H\). This proves (1) and its absolute analogue.

## Nonnegativity at every lag

By symmetry take \(x\ge0\). For \(0\le x\le a\) put \(s=a-x\). Each part removed in cutting the exact nonnegative square has one variable of absolute value at least \(a\) and the other of absolute value at least \(s\). The first is bounded by \(C e^{-\rho a}a^{-3/2}\); the integral of the other tail is at most \(C e^{-\rho s}(1+s)^{-3/2}\), also for \(0\le s\le1\) by integrability. The hard square is therefore bounded below by
\[
 -C e^{-\rho(a+s)}a^{-3/2}(1+s)^{-3/2}.
\]
The right peak in (1), multiplied by \(p\), dominates this throughout the interval.

For \(a\le x\le R-H\) put \(s=x-a\). The hard-square overlap is \([s,a]\). One of \(t,x-t\) is at least \(x/2\ge a/2\). Its exponentially weighted magnitude is at most \(Ca^{-3/2}\); the integral of the other weighted tail above \(s\) is at most \(C(1+s)^{-1/2}\). Hence
\[
 |b*b(x)|\le C e^{-\rho x}a^{-3/2}(1+s)^{-1/2},\qquad
 p\,b*U(x)\ge cK e^{-\rho x}a^{-1}(1+s)^{-1}.
\]
The second dominates with a fixed \(K\), since \(s\le a\).

For \(x=R+h\), \(-H\le h\le a\), restrict \(U*U(x)\) to \(a+1\le t\le a+2\). Both factors are present and give
\[
 U*U(R+h)\ge c\, e^{-\rho h_+}(1+h_+)^{-1}.
 \tag{2}
\]
For \(-H\le h\le 2L+2\) the absolute upper bound from (1) gives \(|b*U(R+h)|\le C a^{-1}e^{-\rho a}\). On the part \(h\le0\) the core square has an overlap of length at most \(H\), both factors at distance at least \(a-H\), so \(|b*b|\le C a^{-3}e^{-2\rho a}\). For \(h>0\) this square vanishes.

For \(2L+2\le h\le a\) the truncation in \(U\) requires \(h\le t\le a\) in \(b*U(R+h)\). Both shifted arguments of \(f\) are in its exactly linear exponential tail. After factoring out the exponent the right peak contributes a constant times \(e^{-\rho(a+h)}\) times
\[
 \int_h^a \frac{e^{\rho t}W(t)}{D+a+h-t}\,dt.
\]
For the left peak replace \(a+h\) by \(3a+h\) throughout. For either \(S=a+h,3a+h\) the positive function \(t^{-3/2}/(D+S-t)\) is first decreasing and then increasing, or monotone. Its logarithmic derivative has at most one zero. Integrating either oscillatory exponential once by parts thus bounds its integral by a constant times the sum of the endpoint values. This is \(O(a^{-1}h^{-3/2})\): the value at \(a\) is at most \(a^{-3/2}/(D+h)\), and \(h\le a\). The absolute remainder is bounded by splitting at \(S/2\). On \(t\le S/2\) its integral is \(O(a^{-1}h^{-3/2})\). On \(t\ge S/2\) use \(t\ge a/2\), denominator at least \(D+h\), and interval length at most \(a\), giving the same bound. Therefore
\[
 |b*U(R+h)|\le C e^{-\rho(a+h)}a^{-1}h^{-3/2}.
 \tag{3}
\]
Equations (2) and (3) imply \(p^2U*U\ge 2p|b*U|+(1-p)^2|b*b|\) on the entire outer band after increasing \(K\). Beyond \(R+a\) only the nonnegative last term of the square remains. This establishes \(J*J\ge0\) everywhere.

## Error, exterior mass and the full table

The two-peak density has uniformly bounded \(L^1,L^2\) norms. The cutoff changes \(W\) by \(O(a^{-3/2}e^{-\rho a})=o(p)\) in both norms. Young's inequality and Cauchy–Schwarz give the combined autocorrelation error \(O(p)\). On \([a,a+1]\) the lower bound (1) is positive of constant order and the hard-square error is \(O(a^{-3/2}e^{-\rho a})\). This band supplies a positive mass \(\gg p\) and a first moment \(\gg ap\). The support and preceding error bound give the matching upper moment.

Smooth \(J\) with a nonnegative even compact probability kernel of radius at most \(p\) and with \(L^2\)-change at most \(p\). Squaring convolves the already nonnegative autocorrelation with a probability kernel. On the interior of the fixed-width band the lower bound persists. The mass-preserving dilation \(c^{-1}J_{\rm sm}(x/c)\), \(c=\|J_{\rm sm}\|_2^2/(4/3)=1+O(p)\), gives exact energy. Compact support and Lipschitz regularity of \(A\) preserve the two error estimates; the band still lies at distance \(\asymp a\). Taking \(R=r-2\) absorbs smoothing and dilation. The [moment-cost theorem](../../phase-nine/wt/moment-cost.md) with \(q=\lceil\rho r/(2\log2)\rceil\) gives an actual full table costing \(O(\varepsilon+T+2^{-q})=O(e^{-\rho r/2})\), with declared radius \(3r+q+1\).
