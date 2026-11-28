# The outer circles at the exact upper critical threshold

Write \(R=W(n)\), let \(j\ge R^{3/2}/2\), and consider the shifted set-partition polynomial \(P_{n,j}(1+x)\). Every sequence of interior indices \(k\) with \(k j^2/(n\log n)\to\infty\) has an eventual zero-free circle enclosing exactly \(k\) roots. Together with the [inner theorem at \(b=1/2\)](critical_lambert_inner.md) and the [strictly supercritical outer bounds](sharp_outer_circles.md), this implies that for all sufficiently large \(n\), **every** integer \(j\ge W(n)^{3/2}/2\) gives a polynomial with only simple negative zeros.

Use the notation \(s,\nu,\sigma^2,d,m\) and constructions of the [strict outer proof](sharp_outer_circles.md). Its arguments already cover \(m\le j^2/(20\log j)\), and all cases in which \(d\) tends to a positive finite limit or to infinity. For \(d\to0\) they also apply whenever along a subsequence \(\liminf j^2/s^3>1/4\) or \(s\) is bounded: the crucial sufficient condition there is precisely \(2\pi^2 j^2/s^3>\pi^2/2\) with a fixed positive margin. Since \(s\le R\), it remains by subsequences to consider
\[
  s/R\to1,\quad j/R^{3/2}\to1/2,\quad d\to0,\quad
  k d\to\infty,\qquad
  \rho=(k d)^{-1},\quad \Delta=\rho+(R-s)/R .
\]
In this regime \(d\le O(R^3)/(s^2 e^s)\) is exponentially small in \(R\). We have \(\Delta\to0\), \(R\Delta\to\infty\). For the latter claim, any subsequence with bounded \(R\Delta\) would have \(R-s\) bounded, so \(\sigma^2\ge s(1+s)e^s\gg nR\), while \(k\le n/j\) gives \(kd\ll j/R=O(\sqrt R)\). Then \(R\rho\gg\sqrt R\), a contradiction.

## Second-order error in the real saddle height

Use a fixed narrow central angular arc \(|\theta|\le c/(1+s)\), as in the strict outer proof. On its real complement, for supported integral offsets \(|h|\le100/d\), put \(S=s(h)\) for the shifted positive saddle radius and \(\sigma_h^2\) for the shifted variance. The following refinement of the first-period inequality holds uniformly:
\[
          L_h\ \ge\ 2\pi^2(1-O(1/R))\,\sigma_h^2/S^3,             \tag{1}
\]
where \(L_h\) is the smallest real log-modulus loss from the positive saddle on the complement. Indeed \(S/R\to1,\ S-s=o(1)\) there. Beyond \(|\theta|=(2\pi+1)/S\) the Bell radial loss by itself is at least \(((2\pi+1)^2/2-O(1/S))e^S/S\). In the remaining portion set \(t=S|\theta|\). It ranges from at least \(c/2\) to \(2\pi+1\). The Bell loss divided by \(e^S\) is
\[
 1-e^{-S(1-\cos\theta)}
       +e^{-S(1-\cos\theta)}(1-\cos(S\sin\theta))
 \ \ge\ t^2/(2S)-O(S^{-2})+c_1\,\mathrm{dist}(t,2\pi\mathbb Z)^2 .
\]
This follows from \(S\sin|\theta|=t+O(S^{-2})\), by reducing \(c_1>0\) and absorbing the additive \(O(S^{-2})\). For \(c/2\le t\le\pi\) the last term has a fixed positive lower bound. For \(\pi\le t\le2\pi+1\), completing the square in \(t-2\pi\) bounds the right side below by \(2\pi^2/S-O(S^{-2})\). The \(H\)-factor contribution \(\gg(k+h)V(S)/S^2\) from its first two probabilities is as in the strict outer proof. Using \(S(1+S)e^S/S^3=(1+1/S)e^S/S\) yields (1).

Set \(K=d+\psi'(k+1)\), where \(\psi'\) is the trigamma function. Then \(K/d=1+(1+O(1/k))\rho\). On real \(|u|=|Kh|\le100\), the real inverse saddle and its derivative give
\[
  \left|\log\frac{\sigma_h^2/S^3}{\sigma^2/s^3}\right|
                         \ll |u|/\sqrt R .                         \tag{2}
\]
Indeed \(\partial_h\log S=-(j+\nu(S))/\sigma_h^2=O(d/j)\), and \(\partial_h\log\sigma_h^2=O(Rd/j+V(S)/\sigma_h^2)=O(d/\sqrt R)\), using the third angular cumulant \(O(R\sigma_h^2)\) and the uniform comparability of the displaced variances. As \(K\sigma^2/s^3=(j+\nu)^2s^{-3}(1+\psi'(k+1)/d)\), this quantity is bounded above and is at least \(\tfrac14(1+c_2\Delta)\): use \(j^2\ge R^3/4\) and \((R/s)^3\ge1+3(R-s)/R\). The Gaussian normalizing factor needed to convert (1) to a relative coefficient error costs \(O(\log\sigma_h)=O(R)\) in the exponent, with \(KR\) exponentially small. Consequently for the central-arc coefficient interpolation \(\widetilde a_{k+h}\) and the true coefficients \(a_{k+h}\),
\[
 K\log |a_{k+h}/\widetilde a_{k+h}-1|
  \ \le\ -\pi^2/2-c_3\Delta+
                    O(R^{-1}+|u|/\sqrt R),\qquad |u|\le 40.        \tag{3}
\]
The same estimate holds for normalized coefficient ratios at \(k\), by combining (3) at \(h\) and 0 and absorbing \(K\log 3\).

## Cancellation of the real part of the cubic error

Let \(f\) be the real-on-real central logarithmic interpolation of these coefficients, including \(-\log\Gamma(k+h+1)\) as in the strict outer proof, and put \(F(h)=f(h)-f(0)-f'(0)h\). On a fixed scaled complex disk (for instance \(|z|\le120\)),
\[
  K F(z/K)=-z^2/2+c_4 z^3+
                  O((R^{-1}+\rho^2)|z|^2),\qquad
           c_4\in\mathbb R,\quad |c_4|\ll R^{-1/2}+\rho^2.         \tag{4}
\]
The same expansion without the factor \(|z|^2\) holds for its derivative error on a slightly smaller fixed disk, by Cauchy's bound. To verify the accuracy in (4), distinguish the leading coefficient saddle exponent \(\Lambda\) and its central Gaussian log factor \(U\). Their complex constructions extend, independently of the factorial, to \(|h|\le c_5\sqrt R/d\) for fixed sufficiently small \(c_5>0\). Here the inverse saddle contraction has \(|\log(s(h)/s)|\ll j|h|/\sigma^2=O(c_5/R)\); consequently the complex relative variation of the variance is \(O(c_5)+o(1)\) and Gaussian domination on the central angular arc persists. More explicitly the inverse on \(|\log(S/s)|\le c_6/R\) has normalized derivative variation \(O(c_6)+o(1)\) from the bound \(O(R\sigma^2)\) on the next cumulant; take \(c_6\) small, then \(c_5\) sufficiently smaller. The term \(h\) in the variance from differentiating \(h\log H\) is \(O(|h|s/j)=o(\sigma^2)\) on that disk. There is no support restriction on this complex interpolation of \(C\) without its factorial. Uniformly the angular Gaussian evaluation on the central arc is \((2\pi\sigma^2(h))^{-1/2}(1+o(1))\), by the same cubic and real-part bounds as in the strict outer proof; choosing the continuous logarithm gives \(|U|=O(R)\).

On that large disk \(|\Lambda''|=|(j+\nu(s(h)))^2/\sigma^2(h)|=O(d)\). Hence \(\Lambda''(0)=-d\), \(\Lambda'''(0)=O(d^2/\sqrt R)\) and the fourth derivative on the small disk is \(O(d^3/R)\). Also \(U''=O(d^2)\) there by Cauchy. The factorial logarithm is analytic on \(|h|\le 130/K=o(k)\); its negative quadratic derivative at 0 is \(-\psi'(k+1)\), its cubic derivative is \(O(k^{-2})\), and its fourth derivative on this disk is \(O(k^{-3})\), by the convergent polygamma sums. These estimates give (4); in particular the scaled quartic error from the factorial is \(O(\rho^3)\). All cubic coefficients are real.

Apply the two-frequency construction of the [discrete circle proof](discrete_saddle_circles.md) to the interpolation with effective curvature \(K\). Its complex logarithmic curvature divided by \(K\) tends uniformly to \(-1\) on the required disk, by the same estimates. Let \(\beta\) be the real tilt chosen by \(\Im E_\pi=0\), \(|\beta|\le1/4\), with \(E_\omega\) the stationary action in that proof. From (4), solving the critical equation and substituting back gives uniformly for \(|\omega|\le2\pi,\ |\beta|\le1/4\),
\[
 K E_\omega=(\beta+i\omega)^2/2+c_4(\beta+i\omega)^3
                                     +O(R^{-1}+\rho^2).
\]
Indeed the scaled saddle differs from \(\beta+i\omega\) by \(O(|c_4|+R^{-1}+\rho^2)\); its displacement only affects the quadratic stationary value to second order. Thus \(\beta=O(|c_4|+R^{-1}+\rho^2)\), and the real part of the displayed cubic is \(O(R^{-1}+\rho^2)\) at this tilt. In particular
\[
                 K\Re E_\omega\ge-\pi^2/2-O(R^{-1}+\rho^2),
                              \qquad 0\le\omega\le\pi .            \tag{5}
\]

Finally compare the actual central terms to their interpolated values on the real cutoff \(|h|\le30/K+1\). By (4) their interpolated positive real weights have scaled log \(K(F(h)+\beta h)\le-u^2/4+|\beta|\,|u|\), with \(u=Kh\), eventually throughout this bounded scaled interval. Multiply by (3). Completing the square in \(-u^2/4+(|\beta|+O(R^{-1/2}))|u|\) leaves at most \(O(R^{-1}+\rho^2)\). The number of offsets costs \(O(K\log(1/K))=o(R^{-1})\) in scaled logarithm. Since \(R^{-1}+\rho^2=o(\Delta)\), the whole error has scaled log at most \(-\pi^2/2-c_7\Delta\). This is smaller than (5) by a factor tending to zero, since \(\Delta/K\to\infty\). The actual cutoff ratios preserve the two geometric tail bounds, by (3) at the neighboring integers and true log-concavity. Thus the strictly positive-real-part comparison in the two-frequency proof holds for the actual polynomial, giving exactly \(k\) enclosed roots. This proves the outer assertion.

To deduce the claimed full real-rootedness, a potentially failing sequence with \(j/R^{3/2}\) tending to infinity is covered by the [logarithmic full-row theorem](logarithmic_full_rows.md). For a bounded ratio pass to a subsequence on which it tends to \(b\ge1/2\). Every root of modulus rank bounded relative to \(n(1+R)/j^2\) is simple negative by the critical inner theorem. For unbounded relative rank apply the outer assertion to its two successive counts, using the total degree at the last rank. The isolated annulus contains one zero counted with multiplicity, which must be real by conjugation and strictly negative in the original variable by positivity. This exhausts the possibilities.
