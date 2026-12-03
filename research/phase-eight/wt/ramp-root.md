# The universal near-optimal even WT window and its cutoff obstruction

Research note, 1 December 2026. Base: MathLab `529dca03680f98aca20f9e06b7ee059aa4e2dc5b`.

This note adds a quantitative universal-profile theorem, a matching upper bound for the signed autocorrelation relaxation, a leading-order negative dip for every sufficiently large hard cutoff, and exact Fourier certificates for unavoidable negative mass and a finite nonnegative-window product gap. The complete WT sharp-width constant is still open. The analytic arguments are given below; the Fourier inequalities and finite gap constants are checked by exact rational arithmetic.

## 1. Definitions and the canonical root

Use Fourier transform `fhat(t)=integral f(x) exp(-itx) dx` and inverse factor `1/(2 pi)`. Put

\[
w_*(x)=2(1-x)\mathbf1_{[0,1]}(x),\qquad
A=w_*\ast\widetilde w_*,\qquad B=A(0)=4/3,
\]
\[
g(t)=\sqrt{\widehat A(t)}
=\frac{2\sqrt{t^2-2t\sin t+2-2\cos t}}{t^2},\quad g(0)=1.
\]

The positive real branch satisfies `c/(1+|t|) <= g(t) <= C/(1+|t|)`. Indeed the ramp transform has no real Fourier zeros, and the displayed formula has asymptotic `2/|t|+O(t^-2)`.

Let `W=F^{-1}g`. Then `W` is real and even, belongs to `L1 intersection L2`, has mass one and squared `L2` norm `4/3`, and `W*W=A`. It is generally unbounded at zero; the admissible compact approximants below are bounded.

Write `-rho+iy` for the nearest nonzero Laplace zero of the ramp:

\[
e^{-z}=1-z,\quad
\rho=2.0888430156130438559\ldots,\quad
y=7.4614892856542545569\ldots.
\]

There is a nonzero complex number `c` such that

\[
W(x)=e^{-\rho x}x^{-3/2}
 \left(c e^{iyx}+\overline c e^{-iyx}+O(x^{-1})\right)
\qquad (x\to+\infty). \tag{1}
\]

Here is a justification of the unsmoothed version needed below. Choose `b>rho` below the next zero height, and choose `a>b`. Subtract `h_a(t)=2/sqrt(t^2+a^2)`. The branch of `h_a` positive on the real line is analytic on `|Im t|<a`, and `g-h_a=O((1+|Re t|)^-2)` on the bounded horizontal strips, away from the two cuts starting at `+/-y+i rho`. Its inverse is bounded and the Fourier contour may be moved to height `b`. At each nearest simple zero the jump of the root is a nonzero multiple of `s^(1/2)+O(s^(3/2))`. Watson's elementary Laplace estimate along these two cuts gives (1); all other pieces are exponentially smaller. The inverse of `h_a` is the positive function

\[
H_a(x)=\frac1\pi\int_0^\infty
 u^{-1}\exp\left(-a^2u-\frac{x^2}{4u}\right)\,du.
\]

This follows by the Gamma integral for `(t^2+a^2)^(-1/2)` and Fourier inversion of a Gaussian. `H_a` is integrable, is logarithmic at zero, belongs to `L2`, and decays faster than `exp(-b|x|)` for every `b<a` (split the integral at `u=|x|/(2a)` or shift the contour). Thus it contributes neither leading branch term in (1). These facts establish `W in L1 intersection L2`; its mass and convolution identities follow by Fourier uniqueness and Plancherel. The identification and separation of the nearest zeros are proved in the base note `research/phase-six/wt-ramp-tail.md`.

## 2. A quantitative universal-profile theorem

**Theorem 1.** There are constants `eta0,C>0` depending only on `A` such that every real even `V in L1 intersection L2` with

\[
\int V=1,\qquad \|V\|_2^2=4/3,\qquad
\eta=\|V*V-A\|_1\le\eta_0
\]

satisfies

\[
\boxed{\ \|V-W\|_2\le C\eta^{1/4}.\ } \tag{2}
\]

No support assumption and no pointwise sign assumption on either `V` or `V*V` is needed for this theorem.

**Proof.** Set `f=Vhat`; it is real and continuous, and `f(0)=1`. The square error gives

\[
|f(t)^2-g(t)^2|\le\eta\quad(t\in\mathbb R). \tag{3}
\]

Take `T=c0 eta^(-1/2)` with fixed `c0>0` sufficiently small. The lower bound for `g` implies `g>=2 sqrt(eta)` on `[-T,T]`. Equation (3) prevents `f` from vanishing there; continuity from zero fixes its sign positive. Consequently

\[
|f-g|\le\eta/g\le C\eta(1+|t|),
\qquad \int_{-T}^T|f-g|^2\le C\eta^2(1+T)^3\le C\sqrt\eta.
\]

Energy equality and Plancherel give `integral f^2=integral g^2`. Hence

\[
\int_{|t|>T}f(t)^2\,dt
=\int_{|t|>T}g(t)^2\,dt+
  \int_{-T}^T(g(t)^2-f(t)^2)\,dt
\le C/T+2T\eta\le C\sqrt\eta.
\]

The same tail bound holds for `g`, so the squared `L2` error on the complement is at most `C sqrt(eta)`. Plancherel finishes (2). If `eta=0`, continuity and positivity of `g` give `f=g` directly. QED.

**WT corollary.** Normalize a single even WT window to actual energy `4/3`, and let `Delta=alpha beta-8/9`. The Akwei--Williams stability estimate in v05 is

\[
\eta\le24\sqrt\Delta+31\Delta\le55\sqrt\Delta
\qquad(0<\Delta\le1).
\]

Therefore every such family satisfies

\[
\boxed{\ \|V-W\|_2\le C\Delta^{1/8}.\ } \tag{4}
\]

In particular the core profile of every near-optimal normalized single-even family is forced. The exponent `1/8` is an explicit upper modulus, with no optimality claim for that exponent.

Let `f_- = max(-f,0)` and `m_* = integral W_-`. Equation (1) gives `m_*>0`. On every bounded measurable set `E`, the map `f -> f_-` is 1-Lipschitz, and Cauchy--Schwarz gives

\[
\int_E V_-\ge\int_E W_- - |E|^{1/2}\|V-W\|_2.
\]

First take the lower limit as `Delta -> 0` and then let bounded intervals exhaust the line. This proves

\[
\boxed{\ \liminf_{\Delta\to0}\int V_-\ge m_*>0.\ } \tag{5}
\]

Thus the unavoidable negative mass is a property of the limiting profile, with a useful quantitative Fourier test in Section 5.

## 3. Sharp rate for the signed autocorrelation relaxation

Let `E_rel(R)` be the infimum of `||V*V-A||1+||V*V-A||infinity` over bounded real even mass-one windows supported on `[-R,R]`, with no convolution-sign or table constraint.

**Theorem 2.** For all sufficiently large `R`,

\[
\boxed{\ E_{\rm rel}(R)\asymp e^{-\rho R}R^{-3/2}.\ } \tag{6}
\]

The same comparison holds if actual window energy is prescribed exactly as `4/3`.

**Proof of the upper bound.** Put `delta_R=e^(-rho R) R^(-3/2)` and `U_R=W 1_[-R,R]`. Equation (1) gives

\[
\|U_R-W\|_1+\|U_R-W\|_2=O(\delta_R),\qquad
\mu_R:=\int U_R=1+O(\delta_R).
\]

For large `R`, set `Z_R=U_R/mu_R`. Then `Z_R-W` has the same `L1` and `L2` estimates. Young's inequality in `L1`, and Cauchy--Schwarz for the uniform norm of a convolution, imply

\[
\|Z_R*Z_R-A\|_1+\|Z_R*Z_R-A\|_\infty=O(\delta_R).
\]

Clip `Z_R` symmetrically at any sufficiently large height and renormalize its mass; convergence in both `L1` and `L2` permits an extra error at most `delta_R^2` on the same support. This produces bounded windows. To prescribe energy exactly, first perform the construction at radius `R-1`. If the resulting bounded normalized window is `Z` and `c=||Z||2^2/(4/3)=1+O(delta_(R-1))`, replace it with `V(x)=c^(-1) Z(x/c)`. Its mass is one, energy is exactly `4/3`, and support radius is `c(R-1)<=R` for large `R`. The dilation changes the target `A` by `O(|c-1|)` in both norms: `A` is compactly supported and Lipschitz. Thus its rate remains (6).

The lower bound is the already proved ramp-tail result in the base note. It uses a fixed compact smoothing kernel to recover the positive real Fourier root with uniform error `O(||V*V-A||1)` and tests the root's nonzero tail just past the support. It applies to all mass-one even compact windows, including the energy-constrained subclass. QED.

The corresponding relaxed radius has the two-term law

\[
\rho R_{\rm rel}(\varepsilon)
=\log(1/\varepsilon)-\tfrac32\log\log(1/\varepsilon)+O(1).
\tag{7}
\]

This is an autocorrelation approximation statement. Converting the existing lower bound to the WT objective uses stability in one direction; (7) by itself supplies no WT upper bound.

## 4. Hard cutoffs create a leading-order negative dip

The relaxed construction has a specific obstruction stronger than just the observation that it might fail the sign constraint.

**Theorem 3.** There are fixed `S>1`, `T=2 pi/y`, and `c0>0` such that, for every sufficiently large real `R`, some `s_R in [S,S+T]` satisfies

\[
\boxed{\ (U_R*U_R)(R+s_R)
\le -c_0 e^{-\rho R}R^{-3/2}.\ } \tag{8}
\]

It is possible to choose a subinterval of fixed positive length around such a lag on which the same estimate holds with a smaller `c0`. Consequently the negative-part integral of `U_R*U_R` is also at least a fixed positive multiple of `delta_R`. Positive mass normalization preserves this conclusion.

**Proof.** Keep the coefficient `c!=0` from (1), put `zeta=-rho+iy`, and for `s>1` define

\[
H(s)=\int_s^\infty e^{-\zeta t}W(t)\,dt.
\]

This integral is absolutely convergent because its integrand is `O(t^-3/2)`. For `x=R+s` the two cutoff supports intersect at `s<=t<=R`. By symmetry around `x/2`,

\[
(U_R*U_R)(R+s)=2\int_s^{(R+s)/2}W(t)W(R+s-t)\,dt.
\]

Insert (1) into the second factor. Uniformly for `s` in any fixed compact interval of `(1,infinity)`, dominated convergence yields

\[
(U_R*U_R)(R+s)
=4 e^{-\rho(R+s)}R^{-3/2}
\left(\operatorname{Re}\{c e^{iy(R+s)}H(s)\}+o(1)\right). \tag{9}
\]

For detail, after taking out the exponential and `R^-3/2`, the main integral is

\[
\int_s^{(R+s)/2} e^{-\zeta t}W(t)
\left(1+\frac{s-t}{R}\right)^{-3/2}dt.
\]

The parenthetic factor is uniformly bounded. The integrable majorant is `C t^-3/2`. Truncating the upper tail at `R/2` and replacing the factor by one each cost `O(R^-1/2)`, since the latter error is bounded by `C/R` times the integral of `t^-1/2` up to `R/2`. The remainder term from (1) is `O(R^-1)` after this normalization. This proves the uniform `o(1)` in (9).

Using (1) a second time gives

\[
H(s)=2c\,s^{-1/2}+O(s^{-3/2})\qquad(s\to\infty). \tag{10}
\]

Indeed the nonoscillatory term integrates to `2c s^-1/2`; the term with `exp(-2iyt)` is `O(s^-3/2)` by integration by parts, and the remainder is integrable with the same bound.

Choose `S` large enough that the error in `c H(s)=2c^2 s^-1/2+O(s^-3/2)` is at most `|c|^2 s^-1/2/2` for every `s>=S`. For each `R`, choose `s_R` in one full period `[S,S+T]` so that `exp(iy(R+s_R)) c^2=-|c|^2`. Then

\[
\operatorname{Re}\{c e^{iy(R+s_R)}H(s_R)\}
\le-\tfrac32|c|^2 s_R^{-1/2}.
\]

Equation (9), uniform in this compact interval, proves (8). The phase remains uniformly negative on a sufficiently short fixed interval; enlarge `[S,S+T]` by that fixed amount if the chosen phase lies at an endpoint. The bounds (9)--(10) hold uniformly there too, proving the negative-part integral statement. QED.

**Repair consequence.** Suppose a real even perturbation `E_R in L2` gives `V_R=U_R+E_R` with `V_R*V_R>=0`. At the negative lag from (8), Cauchy--Schwarz gives

\[
c_0\delta_R
\le 2\|U_R\|_2\|E_R\|_2+\|E_R\|_2^2.
\]

Since `||U_R||2` stays bounded, every such repair has

\[
\boxed{\ \|E_R\|_2\ge c_1\delta_R.\ } \tag{11}
\]

The same conclusion applies relative to the mass-normalized cutoff `Z_R`, because its negative dip differs by the positive factor `mu_R^-2`. Thus an `o(delta_R)` patch cannot restore nonnegativity. A correction of leading order `delta_R` remains possible in principle; Theorem 3 does not prove a strict exponential gap for the optimized constrained problem.

## 5. An explicit Fourier certificate for unavoidable negative mass

Take the bounded nonnegative test

\[
\phi(x)=\sin^{36}(5x/3),\qquad 0\le\phi\le1.
\]

The binomial expansion gives

\[
\int\phi(x)W(x)dx
=2^{-36}\left\{\binom{36}{18}
 +2\sum_{j=1}^{18}(-1)^j\binom{36}{18+j}g(10j/3)\right\}. \tag{12}
\]

`verify_negative_mass.py` encloses every sine, cosine and square root in (12) using rational Taylor bounds and integer square roots. It verifies

\[
-0.014974531<\int\phi W<-0.014974529.
\]

Because `0<=phi<=1`, this yields the explicit bound

\[
\boxed{\ m_* =\int W_->0.014974529.\ } \tag{13}
\]

Combining (5) and (13), every asymptotically optimal normalized single-even WT family carries asymptotic negative mass at least `1.4974529%` of its unit net mass. This is a one-sided certified lower bound, not an estimate of the exact negative mass. The accompanying grid diagnostic suggests about `0.02002` for the exact value; that figure has only numerical status.

## 6. A finite product gap for nonnegative single-even windows

The same trigonometric test gives a much larger explicit finite gap than the earlier conservative moment bound. Its statement allows the table to be signed and random, provided that the window is the same nonnegative symmetric function in every outcome.

**Theorem 4.** Every real even integrable mass-one `V` satisfying

\[
\|V*V-A\|_1\le3/500
\]

has `integral V_->2834/1000000`. Consequently every admissible WT witness with a single nonnegative symmetric window satisfies

\[
\boxed{\ \alpha\beta>\frac89+\frac1{20\,000\,000}.\ } \tag{14}
\]

**Proof.** Set `eta0=3/500` and `T=70/3`. For `0<=t<=2`, the real part of the ramp Fourier transform gives

\[
g(t)\ge\left(\frac{\sin(t/2)}{t/2}\right)^2\ge25/36.
\]

For `2<=t<=T`, its imaginary part gives

\[
g(t)\ge\frac{2(t-\sin t)}{t^2}
\ge\frac{2(t-1)}{t^2}\ge\frac{201}{2450}.
\]

The last rational square is strictly greater than `3/500`. If `f=Vhat`, then `|f^2-g^2|<=eta0`. Thus `f` has no zero on `[0,T]` and is positive there by `f(0)=1`. At `t_j=10j/3`, `1<=j<=7`, we therefore have

\[
\sqrt{g(t_j)^2-\eta_0}\le f(t_j)\le\sqrt{g(t_j)^2+\eta_0}.
\]

For `8<=j<=18`, the unconditional bounds are

\[
-\sqrt{g(t_j)^2+\eta_0}\le f(t_j)\le\sqrt{g(t_j)^2+\eta_0}.
\]

In the binomial formula (12) with `f` in place of `g`, use the upper endpoint for each positive coefficient and the lower endpoint for each negative coefficient. The exact rational program proves that the resulting sum is strictly smaller than `-2834/1000000`. Therefore `integral phi V < -2834/1000000`, and `0<=phi<=1` implies the asserted negative-mass bound.

For the WT consequence first translate the single symmetric window to have center zero, and dilate by its actual energy so that the squared `L2` norm is `4/3`. Translation and positive dilation preserve its nonnegativity and its mass; the WT product `alpha beta` is invariant. If `Delta<=delta0:=1/20000000`, the Akwei--Williams estimate gives

\[
\eta\le24\sqrt{\delta_0}+31\delta_0<3/500.
\]

The last strict inequality follows solely by squaring positive rational quantities:

\[
24^2\delta_0<(3/500-31\delta_0)^2.
\]

The first part of the theorem then forces positive negative mass, a contradiction. This proves (14). QED.

**Comparison in the same normalization.** Section 1 of Akwei--Williams's *WT Stability and Width: Verification Supplement*, v05, states `alpha beta > 8/9+10^-13` for the same single nonnegative symmetric window class, allowing a signed or random table. Its equation `window-gap` uses exactly `Delta=alpha beta-8/9`, and the source calls the cutoff conservative. The new certified product-excess floor `5*10^-8` is `500,000` times that earlier explicit floor. This factor describes the improvement of the certified additive floor, not an approximation to the true optimum of the restricted class.

**Theorem 5 (a shorter, stronger test).** The product floor in (14) improves to

\[
\boxed{\ \alpha\beta>\frac89+\frac3{20\,000\,000}
       =\frac89+1.5\times10^{-7}.\ } \tag{15}
\]

**Proof.** Use `phi_short(x)=sin^16(19x/12)` and `eta_short=93/10000`. Its eight nonconstant frequencies are `t_j=19j/6`. On `[0,19]`, the same real- and imaginary-part estimates give `g>=36/361`, whose square exceeds `eta_short`. Thus the positive branch is fixed at `j<=6`. Use `sqrt(g_j^2-eta_short)` as the lower bound there, and `-sqrt(g_j^2+eta_short)` as the lower bound for `j=7,8`. The upper bound is `sqrt(g_j^2+eta_short)` at every frequency. The exact checker applies the signed binomial coefficients for `sin^16` and obtains

\[
\int\phi_{\rm short}V<-116/10^6
\quad\hbox{whenever}\quad\|V*V-A\|_1\le93/10000.
\]

For `delta_short=3/20000000`, the strict stability comparison is again checked entirely rationally:

\[
24^2\delta_{\rm short}
<(93/10000-31\delta_{\rm short})^2,
\qquad93/10000-31\delta_{\rm short}>0.
\]

Hence `Delta<=delta_short` forces a positive amount of negative mass in `V`, proving (15). The final explicit additive floor is `1,500,000` times the v05 supplement's `10^-13` floor, with the same restrictions and cost-product normalization. QED.

## 7. Focused follow-up problems

1. **Optimal constrained ramp exponent.** For `E_+(R)` defined as in Section 3 with the additional condition `V*V>=0`, determine whether the limit `lim -log(E_+(R))/R` exists, and whether it equals `rho` or is strictly smaller. Theorem 3 rules out lower-order repair of the canonical cutoff, while leaving a leading-order boundary correction open.
2. **WT boundary-layer variational problem.** Under actual energy `4/3`, find a compact correction of the universal profile for which the exterior positive autocorrelation mass is `O(Delta)` and both cover slacks and renewal residual energies are `O(Delta)`. The Akwei--Williams slack identity requires these separate quantities; global autocorrelation error `O(sqrt(Delta))` alone is insufficient to construct the table.
3. **Exact negative-mass constant.** Determine `m_*`, or certify a narrow enclosure, and decide whether full WT near-optimal windows attain `lim integral V_-=m_*`. The existing convergence theorem proves the lower bound but does not control excess mass escaping to large distances.
4. **Sharp universality modulus.** Improve the exponent `1/4` in (2) under compact support, positivity of the square, or the full WT slack bounds. State whether the constant is uniform in the declared radius.
5. **Optimize the nonnegative single-window gap.** Replace the single `sin^36` test by a nonnegative trigonometric polynomial whose integral is forced negative by the square-error intervals. Jointly optimize its frequencies, coefficients and permitted `eta`, then certify the finite comparison with rational arithmetic. This turns a symbolic obstruction into a compact finite-dimensional certificate search.

## Sources and attribution

- Base lower bound and nearest-zero analysis: [MathLab ramp-tail note at the base commit](https://github.com/F1Justin/MathLab/blob/529dca03680f98aca20f9e06b7ee059aa4e2dc5b/research/phase-six/wt-ramp-tail.md).
- WT normalization, stability and exact slack decomposition: J. Akwei and A. Williams, *The sharp WT-triple bound: stability and witness width*, v05, [DOI 10.5281/zenodo.24326518](https://doi.org/10.5281/zenodo.24326518), particularly `source/stability-width.tex`, equations `stability-slacks` and `stability` in its source archive. This source was downloaded and read during this investigation.
- Classical compact even-root obstruction: Ehm, Gneiting and Richards, *Convolution roots of radial positive definite functions with compact support*, Trans. AMS 356 (2004), Theorem 2.1 and Section 3.5, as cited in the base note.

The quantitative `L2` universality theorem, matching relaxed upper bound, uniform leading-order cutoff dip, explicit Fourier negative-mass certificate and larger finite nonnegative-window gap in this note were derived in this research session. They have not been represented as a solution of the full WT sharp-width problem.
