# Late failing rows for each large block threshold

Let \(n_{\rm last}(j)\) be the largest \(n\) such that the ordinary set-partition polynomial counting blocks of size at least \(j\) has a nonreal root. For every sufficiently large \(j\) such rows exist and their set is finite by the [fixed-threshold eventual theorem](fixed_threshold_rows.md). Then
\[
 \liminf_{j\to\infty}
 \left(\frac{\log n_{\rm last}(j)}j-\log j-\log\log j\right)
                      \ \ge\ 1-\log(4\pi^2).                        \tag{1}
\]
We construct a failing row for each \(j\) by using the small-block saddle from the [sublogarithmic counterexample](sublogarithmic_alias.md). Its marked term now loses a power of \(j\) on the first two off-center periods. Increasing the marking radius recovers those periods while the stationary-point displacement stays controlled.

## Choosing the row and radius

Fix \(0<\beta<1/(4\pi^2)\), put \(p=j-1,\ \ell=\lfloor\beta j\log j\rfloor,\ \rho_0=p(\ell+51/100)\). Let \(A(z)=\sum_{h=1}^p z^h/h!\), \(B(z)=e^z-1-A(z)\), choose \(n\) to be a nearest integer to \(\rho_0 A'(\rho_0)\), and let \(\rho A'(\rho)=n\) exactly. The logarithmic derivative of \(zA'(z)\) in \(\log z\) is at least one by positivity of its coefficients, so \(\log(\rho/\rho_0)=O(1/n)\).

Let \(\mu=A(\rho)\) and give \(X\in[1,p]\cap\mathbb Z\) weights \(\rho^h/h!\). Normalize to a probability distribution and let \(m=\mathbb EX=n/\mu,\ V=\operatorname{Var}X\). Write \(\kappa=\rho/m,\ t=\rho/m^2,\ Q=\mu V/m^2,\ \epsilon=\sqrt{Q/\mu}\). The deficit \(p-X\) has outward successive probability ratios \((p-h)/\rho\le q=p/\rho\to0\), with first ratio exactly \(q\). Thus \(p-m=q+O(q^2)\), \(V=q+O(q^2)\), and \(\mathbb E[|X-m|^3 e^{|X-m|}]=O(q)\), by a geometric sum. In particular
\[
 m=p+O(1/\kappa),\quad \kappa=\ell+51/100+O(1/j),\quad
 t=\beta\log j+o(1),\quad
 \epsilon\asymp 1/(j\sqrt\kappa).
\]
For \(t\), use \((\ell+51/100)/(j-1)=\beta\log j+O((1+\log j)/j)\). The tilted series \(zA'(z)\) at \(\rho\) equals its top term times \(1+O(q)\), hence Stirling gives
\[
 \frac{\log n}{j}
   =1+\log(\rho/p)+O(\log j/j)
   =\log j+\log\log j+1+\log\beta+o(1).                            \tag{2}
\]
In particular \(\log(\mu m)=o(Q)\) and \(Q\to\infty\).

Choose \(K=40e^{2\pi^2t}\). Then
\[
        K\kappa\epsilon=O(K\sqrt\kappa/j)=o(1),                  \tag{3}
\]
since its square is \(O_\beta(j^{4\pi^2\beta-1}\log j)\). Take \(x=KQ/B(\rho)>0\). At \(x e^{i\omega}\) the exponential formula, in the coordinate \(z=\rho e^{w/m}\), gives a common positive multiple of the integral of \(\exp S(w)\,dw/i\) on \(w=i[-\pi m,\pi m]\), with
\[
 S(w)=A(\rho e^{w/m})-\mu-\mu w+
                KQ e^{i\omega} B(\rho e^{w/m})/B(\rho).
\]

## The unmarked and marked periods

Uniformly on bounded complex \(w\)-disks, the centered third moment gives
\[
 A(\rho e^{w/m})=\mu e^w+Q\,w^2e^w/2+O(Q/m),                    \tag{4}
\]
also with derivatives on smaller disks. The tail \(B\) has a different period. For any real \(|y|\le\pi m\),
\[
 \frac{B(\rho e^{iy/m})}{B(\rho)}
     =\exp\{\rho(e^{iy/m}-1)\}+O(e^{-\rho/2}),                     \tag{5}
\]
since \(A(\rho)+1\le e^{\rho/2}/4\) eventually by (2), and \(|A(\rho e^{iy/m})|\le\mu\). Its \(y\)-derivative has modulus at most \(2\kappa\): use positivity of the coefficients to bound the modulus of the derivative by \(\rho e^\rho/(m B(\rho))\).

Set \(w_h=2\pi i h\). For each bounded integer \(h\),
\[
 \rho(e^{w_h/m}-1)=2\pi i h\kappa-2\pi^2 h^2 t+
                         O_h(t/m) .
\]
At \(h=\pm1\), the normalized mark \(K B(\rho e^{w_h/m})/B(\rho)\) therefore tends to \(40 e^{2\pi i h(51/100)}\); at \(|h|\ge2\) fixed it tends to zero, while at \(h=0\) it equals \(K\). With \(\omega_1=\pi/2,\ \omega_2=3\pi/4\), the corresponding nominal real heights \(\Re S(w_h)/Q\) have the following limits. The zero mode has height 0 at the first angle and tends to \(-\infty\) at the second. The \(|h|=1\) modes give
\[
             -2\pi^2+40\cos(\omega+2\pi h(51/100)).
\]
Both are negative at \(\omega_1\). At \(\omega_2\) the \(h=1\) height exceeds 8 and is strictly higher than the \(h=-1\) height, as in the [two-angle comparison](logarithmic_alias_counterexample.md). For each fixed \(|h|\ge2\) the height tends to \(-2\pi^2h^2\).

These heights control the full integral from above. On \(|y|\ge20\), \(|y|\le\pi m\), (5) bounds the marked contribution divided by \(Q\) by
\[
  K\{\exp[-\rho(1-\cos(20/m))]+O(e^{-\rho/2})\}=o(1),
\]
since \(\rho(1-\cos(20/m))=(200+o(1))t\). The two top masses of \(X\) have product \((1+o(1))V\), so the characteristic-function loss argument of the sublogarithmic proof costs at least \((200+o(1))Q\) on this region. On \(|y|\le20\), let \(y_h=2\pi h\) be the nearest such point and \(s=y-y_h\). The leading real term from (4) costs at least \(c_1\mu s^2\) for \(|s|\le\pi\). The subleading term differs from its center value by \(O(Q|s|+Q/m)\), and the marked variation costs at most \(2KQ\kappa |s|\) by (5) and its stated derivative bound. Hence uniformly in each cell,
\[
 \frac{\Re S(iy)-\Re S(w_h)}{Q}
     \le -c_1(s/\epsilon)^2+O((1+K\kappa)\epsilon |s|/\epsilon)+O(1/m).
                                                                    \tag{6}
\]
By (3) its right side has supremum \(o(1)\), and is at most \(-c_2 T^2\) when \(|s|\ge T\epsilon\) for any sufficiently large fixed \(T\). This proves the upper bound at the first angle and isolates the \(h=1\) window at the second.

## The surviving local integral

On \(w=w_1+\epsilon z,\ |z|\le 2T\) complex, the unmarked action difference from its center divided by \(Q\) tends uniformly to \(z^2/2\). Indeed the leading term in (4) contributes \((e^{\epsilon z}-1-\epsilon z)/\epsilon^2\), and its bounded subleading derivative contributes \(O(\epsilon)\). For the mark the difference costs \(O_T(K\kappa\epsilon)=o(1)\) in these units. To check this bound on complex disks, differentiate the positive large-block series and bound the derivative modulus at \(w_1+\epsilon z\) by
\[
 \frac{\rho e^{2T\epsilon/m}\exp(\rho e^{2T\epsilon/m})}{m B(\rho)}
           =O_T(\kappa),
\]
since \(\kappa\epsilon\to0\). The normalized action difference thus converges to \(z^2/2\), with derivatives on smaller disks. It has an exact stationary point \(z_*=o(1)\) by analytic inversion. Move the local vertical segment from \(\Re z=0\) to \(\Re z_*\), joining it horizontally at heights \(\pm T\). Both connectors have a strict loss of order \(T^2Q\). On the new line the real curvature is uniformly negative and the third derivative of the normalized action is bounded. Gaussian integration yields the local modulus
\[
   \epsilon Q^{-1/2}\exp\{\Re S(w_1)+o(Q)\}
\]
up to bounded positive factors. Its logarithmic prefactor is \(o(Q)\) by (2). The other cells and the rest of the winning cell lose a fixed multiple of \(Q\) by (6). The second-angle log modulus therefore exceeds the first by at least \(7Q\) for all sufficiently large \(j\). A polynomial having all its zeros real and negative has decreasing angular modulus on every centered circle in the upper half-plane; the positive coefficients of \(P_{n,j}\) force any real root to be negative. Thus \(n\) is a failing row. Equation (2), followed by \(\beta\uparrow1/(4\pi^2)\), proves (1).
