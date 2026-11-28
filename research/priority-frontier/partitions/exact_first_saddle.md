# A monotone first saddle at every finite row for thresholds five through eight

Fix \(j\in\{5,6,7,8\}\), put \(A(z)=\sum_{h=1}^{j-1}z^h/h!\), \(B(z)=e^z-1-A(z)\), and let \(D=z\partial_z\). For every real \(n>0\) there is a unique \(x_f>0\) where the real stationary equation \(D(A-xB)=n\) has a positive double saddle. For every \(x>x_f\) there is exactly one upper saddle \(z=R e^{i\theta}\) in the first angular region
\[
  0<\theta<\pi/j,\qquad \theta+R\sin\theta<\pi,\qquad \Im DB(z)>0.
\]
At this saddle \(\Re D^2(A-xB)>0\). The exact phase \(\Theta=\Im(A(z)-xB(z)-n\log z)\) decreases strictly from zero to \(-n\pi/j\) as \(x\) runs from \(x_f\) to infinity. Hence all interior integer-phase test points exist at every integer degree. This rules out a reversal or a degenerate stationary point of this branch as a mechanism for losing roots. Signs of the full coefficient integral at these tests remain to be established.

## Angular monotonicity

Write \(U=\Im DA(z)>0\), \(V=\Im DB(z)\), and let dots denote differentiation in \(\theta\) at fixed \(R\). On the specified angular sector we claim
\[
                         \dot U V-U\dot V>0 .                       \tag{1}
\]
First suppose \(R\ge j\), so \(a=R\cos\theta\ge j-2\). Write \(b=R\sin\theta\), \(v=\theta+b\). Since \(U+V=\Im(ze^z)=Re^a\sin v\),
\[
  \partial_\theta\log(U+V)=-b+(1+a)\cot v.
\]
For \(1\le h<j\), \(v\ge h\theta\), since \(b/\theta\ge a\ge h-1\). If \(v\le\pi/2\), then \(1+a\le v/\theta\) and the decrease of \(t\cot t\) gives \((1+a)\cot v\le h\cot(h\theta)\). If \(v>\pi/2\) the same conclusion follows from \(1+a\ge h\) and \(\cot v\le\cot(h\theta)\). Because \(\dot U/U\) is a positive weighted average of these \(h\cot(h\theta)\), division by \(U+V>0\) proves (1).

For \(0\le R\le j\) a [small interval calculation](check_first_saddle_wronskian.py) proves (1) on the entire angular interval, without any condition on \(v\). Normalize the two coefficient lists for \(DA,DB\) by \(R\) and \(R^j/j!\), respectively. Their weights are \(a_h=hR^{h-1}/h!\) for \(1\le h<j\) and \(b_h=h j!R^{h-j}/h!\) for \(h\ge j\). For either list \(c_h\) define
\[
 S_c=\sum c_h h\,\operatorname{sinc}(h\theta),\qquad
 K_c=\sum c_h h^3\,\frac{\sin(h\theta)-h\theta\cos(h\theta)}{(h\theta)^3}.
\]
The normalized sine sum is \(\theta S_c\) and its derivative is \(S_c-\theta^2 K_c\), making (1) equivalent in the open region to \(S_a K_b-K_a S_b>0\). The two scalar kernels have modulus at most \(1\) and \(1/3\) on the real line; for the latter use \(\int_0^1 t^2\operatorname{sinc}(yt)\,dt\). On \(|y|<1.25\) their first ten alternating Taylor terms have error at most \(1.25^{20}/21!<10^{-17}\). The omitted \(h\ge60\) tails are bounded by summing \(h^4j!j^{h-j}/h!\) with its decreasing successive ratio. The verifier proves the strict normalized inequality on 325, 381, 433 and 518 closed boxes for \(j=5,6,7,8\) respectively.

Fix \(R>0\) and let \(\theta\) run up to the first boundary of \(\theta<\pi/j\) or \(\theta+R\sin\theta<\pi\). By (1), \(V/U\) decreases strictly. Its initial limit is \(D^2B(R)/D^2A(R)>0\). At the latter angular boundary one has \(U+V=0\). At the former boundary \(z^j\) is negative real and
\[
 DB(z)=\frac{z^j}{(j-2)!}\int_0^1(1-t)^{j-2}e^{tz}\,dt
\]
has negative imaginary part since \(0<b<\pi\). Thus \(V\) has one zero \(\theta_B\) in the interior, and \(U/V\) increases from \(D^2A(R)/D^2B(R)\) to infinity on \(0<\theta<\theta_B\). At the solution of \(x=U/V\) the real curvature is exactly \(\dot U-x\dot V>0\).

## The real fold and the global phase

The ratio \(D^2A(R)/D^2B(R)\) decreases strictly from infinity to zero: its logarithmic derivative is the difference of two tilted index means with strictly ordered supports. Hence for each fixed \(x>0\) a unique \(R_f\) satisfies \(D^2A(R_f)=xD^2B(R_f)\). For \(R>R_f\) use the angular solution above. Along that branch, with \(K=D^2(A-xB)(z)\), differentiating the condition \(\Im D(A-xB)=0\) gives
\[
 \frac{d}{d\log R}\Re D(A-xB)(z)=|K|^2/\Re K>0 .
\]
At the starting point the value \(n_f(x)=D(A-xB)(R_f)\) is strictly positive by ordered supports. As \(R\to\infty\), \(b<\pi\), so \(a\sim R\) and \(\theta\to0\). From \(x\Im(ze^z)=(1+x)\Im DA\), \(\sin(\theta+b)=O_x(R^{j-2}e^{-a}(\theta+b))\): here \(\Im DA=O_j(R^{j-1}\theta)\). Thus \(\theta+b\to\pi\); consequently \(\Re D(A-xB)\sim x R e^a\to\infty\). This proves the stated uniqueness of the complex saddle when \(n>n_f(x)\).

The function \(n_f\) has derivative \(-DB(R_f)<0\) by the fold equation and tends to zero as \(x\to\infty\). It tends to infinity as \(x\downarrow0\): \(DA(R_f)\to\infty\), while
\(xDB(R_f)/DA(R_f)=(D^2A/DA)/(D^2B/DB)\to0\), since the first tilted mean is at most \(j-1\) and the second tends to infinity. This gives the unique \(x_f\) for each \(n\); the real stationary equation has a quadratic maximum there since the log derivative of the fold ratio is strictly negative.

On the complex branch one also has \(\Im B(z)>0\). In the integral above define \(I_m=\int_0^1(1-t)^m e^{tz}dt\). For \(0<b<\pi\) all these integrals have arguments in \((0,b)\), and \(\arg I_m<\arg I_{m-1}\) for \(m\ge1\). Indeed in \(\Im(I_{m-1}\overline{I_m})\) pairing \(t>s\) with its reverse gives a strictly positive integrand proportional to \((t-s)\sin((t-s)b)\). Since \(j\theta<\pi\) and \(V>0\), the continuous argument \(j\theta+\arg I_{j-2}\) is less than \(\pi\). The argument of \(B=z^j I_{j-1}/(j-1)!\) is smaller and positive. Stationarity now gives \(\Theta'(x)=-\Im B(z)<0\).

At \(x_f\) the saddle tends to the real fold, so \(\Theta\to0\). At fixed \(R\), as \(x\to\infty\) the angular solution tends to \(\theta_B\), where \(DB\) is negative real by its integral representation. Thus the corresponding \(n(R,x)\) tends to infinity. Strict increase of \(n(R,x)\) in \(R\) forces the saddle radius at any fixed \(n>0\) to tend to zero. The equation \(xDB(z)=DA(z)-n\), together with \(DB(z)\sim z^j/(j-1)!\), then gives \(j\theta\to\pi\), \(xB(z)\to-n/j\). This proves the second phase endpoint.

For integer \(n\), write \(m=\lfloor n/j\rfloor\). The polynomial \(P_{n,j}(-x)\) has sign \((-1)^m\) at sufficiently large \(x\) and is positive at zero. If its signs are \((-1)^k\) at the unique tests \(\Theta=-k\pi\) for \(1\le k<m\), these signs force \(m\) distinct negative roots and exhaust the degree. This is a sufficient criterion, not a verified sign bound for those integrals.

## The genuine pair dominates its entire circle

For each of the four thresholds, every \(R>0\) and \(x>0\), the maximum of \(\Re(A-xB)\) on \(|z|=R\) occurs only at the first saddle and its conjugate when \(x>D^2A(R)/D^2B(R)\). It occurs only at \(z=R\) when \(x\le D^2A(R)/D^2B(R)\). In particular no competing higher period has equal or larger modulus at any point of any true saddle row in this theorem.

Write \(p=j-1\), \(A_\psi=\Re A(R e^{i\psi})\), \(B_\psi=\Re B(R e^{i\psi})\). The [exponential-tail theorem for the four thresholds](small_threshold_saddles.md) proves that \(B\) has a unique nondegenerate minimum on the upper semicircle, at an interior angle below \(\pi/j\). This is exactly \(\theta_B(R)\). For \(R\le j\), (1) already makes the zero of \(V\) unique throughout \((0,\pi/j)\). As \(R\) increases the global minimizer is continuous by uniqueness and compactness, while the first zero remains simple and continuous by (1). The radii where these continuous angles agree form a nonempty closed set, open by the local uniqueness of a simple critical point. They therefore agree at every radius.

On \([0,\theta_B]\) the derivative of \(A_\psi-x B_\psi\) is \(-U+xV\). The preceding monotonicity identifies its unique maximizer as asserted, including when it is the endpoint zero. On \([\theta_B,\pi/p]\) use \(B_\psi\ge B_{\theta_B}\) and the strict decrease of \(A_\psi\) on \([0,\pi/p]\). To treat \(\psi\ge\pi/p\), it suffices at each such angle to show one of the following two strict comparisons:

* \(A_{\theta_B}>A_\psi\), which puts the value below that at \(\theta_B\).
* There is a trial angle \(0\le t\le\pi/p\) with \(A_t>A_\psi\) and \(B_t<B_\psi\).

For \(R\ge256\) the first alternative always holds. Write \(a_p=R^p/p!\). Since \(A(R)/a_p\le(1-p/R)^{-1}\) and \(\theta_B\le\pi/(1+R\cos(\pi/j))\),
\[
 (A_0-A_{\theta_B})/a_p
 \le \frac{p^2\pi^2}{2(1-p/R)R^2\cos^2(\pi/j)}<310/R^2.
\]
For the last number use \(p\le6,\cos(\pi/j)>0.8\), or \(p=7,\cos(\pi/8)>0.9\). On \(\pi/p\le\psi\le3\pi/(2p)\) the leading term alone yields \(A_0-A_\psi\ge a_p\). Otherwise the two highest terms, with \(v=p/R\), give
\[
 (A_0-A_\psi)/a_p\ge1+v-|1+v e^{-i\psi}|
 \ge\frac{v(1-\cos\psi)}{1+v}
 \ge\frac{p(1-\cos(3\pi/(2p)))}{R(1+7/256)}>1.45/R .
\]
The last numerical bound holds for each of \(p=4,5,6,7\). Both losses exceed \(310/R^2\).

On the remaining compact rectangle \(0\le R\le256,\ \pi/p\le\psi\le\pi\) the [two-variable certificate](check_first_saddle_dominance.py) verifies one of the stated inequalities. On a box with left radius \(r_0\) let \(c=\min(\pi/j,\pi/(1+r_0\cos(\pi/j)))\); this bounds \(\theta_B\) from above since \(\theta_B+R\sin\theta_B<\pi\). It first tests \(A_c>A_\psi\). Otherwise it chooses a fixed trial angle in \([0,\pi/p]\) and encloses both differences. Floating-point proposals do not enter any sign comparison. It divides \(A\) by \(R\); for \(R\le j\) it divides \(B\) by \(R^j/j!\) and bounds the tail after 46 excess terms by a geometric sum. Else it uses the exact exponential complement for \(e^{-R}B\). The positive normalized values at \(R=0\) are interpreted by continuation. This completes the full-circle comparison.

The same statement already fails at threshold nine. On the radius \(R=10.76\), choose \(0.1455<\theta<0.146\) so that \(n=\Re(DA-xDB)=60000\), \(x=\Im DA/\Im DB\). The program certifies that the endpoints bracket this integer and that \(\Im DA,\Im DB>0\) over the interval. Since \(R>j\), the large-radius angular proof above also certifies that this is the first angular saddle at the chosen \(x\). The point at angle \(0.87\) has \(A_{0.87}-xB_{0.87}>A_\theta-xB_\theta+298\). Thus the mechanism of a remote tilted peak is separated sharply between thresholds eight and nine. Strict global dominance alone does not determine the sign of a finite oscillatory integral at its integer-phase tests.

## Exact finite rows

For every \(j=5,6,7,8\) and \(j\le n\le2000\), \(P_{n,j}\) has exactly \(\lfloor n/j\rfloor\) simple negative roots. For each \(1\le l\le j\) the roots strictly interlace those of \(P_{n-l,j}\) whenever the latter has positive degree. To reproduce the [finite certificate](check_small_threshold_rows.py), run `python check_small_threshold_rows.py 8 2000` and replace `8` by `5`, `6`, and `7` for the other thresholds. All four runs use python-flint 0.9.0.

With \(P_0=1\) and negative-index rows zero, insertion of the final label gives
\[
 P_{n+1}=P_n+tP'_n+\sum_{h=1}^{j-2}{n\choose h}P_{n-h}
                  +t{n\choose j-1}P_{n-j+1}.
\]
The script builds each integer polynomial and checks its degree. It encloses every root by disjoint negative intervals, either by opposite rigorous Arb signs or by direct FLINT isolation of the exact polynomial. Floating-point predictions only seed these intervals. Strict interval separation across each pair of rows then gives the interlacings. The rows of degree zero are positive constants. The finite verification and the all-radius saddle theorem use separate proofs.
