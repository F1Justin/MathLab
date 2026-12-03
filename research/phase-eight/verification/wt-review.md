# Independent review of the even ramp-root note

Date: 2026-12-01. Reviewed file: `../wt/ramp-root.md`. This review examines the mathematical implications of the stated Fourier normalization and the existing nearest-zero/lower-bound result. It does not assert an optimal width constant for full WT witnesses.

## Conclusion

The three new analytic claims reviewed here are supported by the arguments in the note:

- fixed-energy `L2` convergence to the canonical even square root, with modulus `O(eta^(1/4))`;
- a matching `exp(-rho R) R^(-3/2)` upper rate for the signed autocorrelation relaxation, including exact energy after dilation;
- a negative convolution dip of that same order for every sufficiently large hard cutoff radius, and a corresponding lower bound on the size of an `L2` repair.

No substantive correction to these three arguments was identified. The scope distinctions in the note are necessary parts of the result: the relaxed upper construction has no autocorrelation-positivity or table guarantee, and the hard-cutoff obstruction still permits a correction of leading order.

## 1. Unsmoothed Fourier tail

The subtraction

\[
h_a(t)=2(t^2+a^2)^{-1/2},\qquad a>b>\rho,
\]

correctly removes the real-frequency `2/|t|` tail. On the two ends of a fixed horizontal strip, the continuations from the positive real branch have asymptotics `+2/t` and `-2/t`, respectively. The same signs hold for `h_a`; hence `g-h_a=O(|Re t|^-2)` at both ends. This makes the shifted horizontal inversion integral absolutely convergent. Branch cuts are confined to a bounded real part, so their presence does not change these tail estimates.

The inverse-transform normalization in the note is correct:

\[
\mathcal F^{-1}h_a(x)=\frac1\pi\int_0^\infty
\nu^{-1}e^{-a^2\nu-x^2/(4\nu)}\,d\nu.
\]

It follows by multiplying the Gamma-integral factor `2/sqrt(pi)` by the inverse-Gaussian factor `1/(2 sqrt(pi nu))`. This inverse has only a logarithmic singularity at zero and is exponentially smaller than the branch contribution for every shifted height `b<a`.

At the two nearest simple zeros, the square-root jumps have nonzero leading terms proportional to `u^(1/2)`. Their Laplace integrals give `Gamma(3/2)x^(-3/2)`, with the conjugate pair of oscillatory factors in equation (1). The next cut terms are `O(x^(-5/2))`. The `L1` and `L2` membership statements follow from the logarithmic behavior near zero and exponential tails. Fourier uniqueness then gives `W*W=A`; as both sides are continuous, the equality can be taken pointwise.

## 2. Quantitative canonical-profile convergence

With `f=Vhat` real and continuous and `f(0)=1`, the bound `|f^2-g^2|<=eta` fixes the positive sign of `f` on `[-T,T]`, where `T=c eta^(-1/2)` and `g>=2 sqrt(eta)`. The low-frequency squared error is

\[
O(\eta^2T^3)=O(\sqrt\eta).
\]

The energy hypothesis supplies the missing high-frequency estimate:

\[
\int_{|t|>T}f^2
=\int_{|t|>T}g^2+\int_{-T}^T(g^2-f^2)
\le C/T+2T\eta=O(\sqrt\eta).
\]

Therefore `||V-W||2=O(eta^(1/4))` is valid, with no support bound required. Substitution of the cited WT stability estimate `eta=O(sqrt(Delta))` gives the stated `Delta^(1/8)` modulus. The proof uses equality of actual energies essentially, and that hypothesis is stated in the theorem.

The negative-mass lower limit follows correctly from local `L2` convergence: on each bounded set the negative-part map is 1-Lipschitz, and taking an increasing sequence of bounded intervals after the lower limit gives `liminf integral V_- >= integral W_-`.

## 3. Relaxed upper rate and exact energy

The tail estimate gives both `L1` and `L2` truncation errors `O(delta_R)`, where `delta_R=exp(-rho R)R^(-3/2)`. Mass normalization preserves the rate. The convolution error in `L1` follows from Young's inequality; the uniform error follows from the `L2` convolution estimate. Clipping the logarithmic core at a sufficiently large level adds arbitrarily small `L1` and `L2` error while retaining compact support.

For energy correction, `V(x)=c^(-1)Z(x/c)` with `c=||Z||2^2/(4/3)` has mass one and energy exactly `4/3`. Starting at radius `R-1` leaves room because `(c-1)(R-1)=O(R delta_R)=o(1)`. Dilation of the compact Lipschitz target changes both target norms by `O(|c-1|)`. This verifies the energy-constrained upper rate as stated.

## 4. Uniform negative dip for every large cutoff

For fixed `s>1` and `R>s`, the support intersection is exactly `[s,R]`, so

\[
(U_R*U_R)(R+s)=2\int_s^{(R+s)/2}W(t)W(R+s-t)\,dt.
\]

Substitution of the two conjugate tail terms gives the factor **four** in equation (9). With `zeta=-rho+iy`, the weighted integral

\[
H(s)=\int_s^\infty e^{-\zeta t}W(t)\,dt
\]

is absolutely convergent, since its integrand is `O(t^(-3/2))`. The replacement of the cutoff integral by `H(s)` has error `O(R^(-1/2))`, uniformly for `s` in a fixed compact interval: the omitted tail has that order, and the denominator correction is bounded by `C/R` times `integral^R t^(-1/2)dt`. The next term in the asymptotic expansion of the second factor is smaller by `O(R^(-1))` after normalization.

The expansion

\[
H(s)=2c s^{-1/2}+O(s^{-3/2})
\]

is correct. The leading term arises from the nonoscillatory product; integration by parts bounds the other frequency. Thus `cH(s)` has phase uniformly close to `c^2` for large fixed `s`. Varying `s` through one full period chooses a negative leading phase for every real radius `R`, not merely for a subsequence. The uniform cutoff error then proves the negative dip. Keeping the phase inside a fixed negative arc yields an interval of fixed length, so the negative-part integral has the same lower order.

At such a lag, the perturbation estimate

\[
|(U_R+E_R)*(U_R+E_R)-U_R*U_R|
\le2\|U_R\|_2\|E_R\|_2+\|E_R\|_2^2
\]

proves `||E_R||2>=c delta_R` for square-nonnegative repairs. A minor wording improvement is to state `E_R in L2` explicitly; this is automatic for the admissible bounded compact windows motivating the consequence.

## 5. Arithmetic negative-mass test

The trigonometric identity for `sin^36(5x/3)` has the correct alternating coefficients and frequencies `10j/3`. The exact verifier uses Taylor polynomials through degree 256 with a common valid degree-257 remainder, then outward rational square-root bounds from integer square roots. The inequalities have the correct sign when multiplying negative Fourier coefficients. Since the test lies between zero and one, the resulting negative Fourier average gives a lower bound on `integral W_-`.

The verifier should be run without optimization so its assertions are active; an explicit rejection of `python -O` was requested. No additional floating-point experiments are needed for the proof steps assessed here.

## 6. Additional finite gap theorem (reviewed after the initial draft)

The added Theorem 4 and its exact rational replay are valid. The low-frequency sign argument uses an elementary bound stronger than the first proposed estimate. For `0<=t<=2`, setting `u=t/2` gives

\[
g(t)\ge(\sin u/u)^2\ge(1-u^2/6)^2\ge25/36.
\]

For `2<=t<=70/3`, the imaginary part of the ramp transform gives

\[
g(t)\ge2(t-\sin t)/t^2\ge2(t-1)/t^2\ge201/2450.
\]

The last expression is decreasing for `t>=2`, and `(201/2450)^2>3/500`. Thus every real continuous `f` with `f(0)=1` and `|f^2-g^2|<=3/500` has positive sign throughout this entire interval. This justifies the positive lower square-root bounds at the first seven test frequencies. The last eleven frequencies are enclosed by the full symmetric interval `[-sqrt(g_j^2+eta0),sqrt(g_j^2+eta0)]`; their signs are not assumed.

The Fourier test's upper bound correctly chooses the upper endpoint for positive coefficients and the lower endpoint for negative coefficients. The exact verifier was rerun successfully and gives

\[
\int\sin^{36}(5x/3)V(x)\,dx<-2834/10^6,
\]

hence `integral V_->0.002834`. This finite claim needs only real even integrable `V` of mass one; it does not rely on the energy equality used in Theorem 1.

For `delta0=1/20000000`, the program checks the strict rational inequality

\[
24^2\delta_0<(3/500-31\delta_0)^2,
\qquad3/500-31\delta_0>0.
\]

It follows that the cited WT stability estimate puts every witness with `Delta<=delta0` inside the excluded autocorrelation neighborhood. Therefore the strict product gap

\[
\alpha\beta>8/9+1/20000000
\]

holds for the same single nonnegative symmetric window class, even if its table is signed or random.

### Check of the comparison with v05

The original source was read directly from the downloaded v05 archive:

- `source/Akwei_Williams_WT_Verification_Supplement_v05.tex`, Section 1, equation `window-gap`, states `alpha beta > 8/9 + 10^-13` for a fixed nonnegative symmetric window appearing in every outcome and explicitly permits signed or random tables.
- `source/stability-width.tex`, equation `normalization-stability`, sets the actual mixed energy to `4/3`, defines `Delta=alpha beta-8/9`, and explicitly states product invariance under the dilation.

Thus the normalization and class agree exactly. The ratio of the new certified additive floor `5*10^-8` to the previous certified additive floor `10^-13` is **500,000**. It is appropriate to report this as an improvement of the explicit lower floor; neither argument determines the actual restricted-class optimum.

## 7. Final shorter test and improved floor (Theorem 5)

The final eight-frequency variant was independently checked and its exact verifier rerun successfully. For `phi_short(x)=sin^16(19x/12)`, the frequencies are `t_j=19j/6`. The earlier lower-bound argument gives `g>=36/361` on `[0,19]`, and `(36/361)^2>93/10000`. This fixes the positive Fourier-root branch through `j=6`. The final two frequencies correctly use the full signed interval. The `sin^16` binomial coefficients and endpoint selections in the code match the stated test.

Exact arithmetic proves that every real even mass-one `V` with autocorrelation error at most `93/10000` satisfies

\[
\int\phi_{\rm short}V<-116/10^6,
\]

hence has strictly positive negative mass. For `delta_short=3/20000000`, the stability gate has the particularly simple exact margin

\[
(93/10000-31\delta_{\rm short})^2-24^2\delta_{\rm short}
=\frac{1412649}{400000000000000}>0.
\]

Thus the final certified product gap is

\[
\boxed{\alpha\beta>8/9+3/20000000}.
\]

The scope and normalization comparison checked in Section 6 are unchanged. This final additive floor is `1.5*10^-7`, or **1,500,000 times** the v05 supplement's earlier explicit floor `10^-13`. Theorem 5 is supported by the same rigorous proof structure with a shorter test and a larger autocorrelation-exclusion neighborhood.
