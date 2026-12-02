# A doubled explicit WT Fourier gap from the zero-mean ramp operator

Every nonnegative symmetric single WT window and complete admissible table satisfies
\[
                           \alpha\beta>8/9+1/6250 .                      \tag{1}
\]
More generally, for any normalized real even single window, if its positive autocorrelation and full table have \(\Delta=\alpha\beta-8/9\le1/6250\), then its negative mass satisfies
\[
            \int_{\mathbb R} V_-(t)dt\ 
                \ge 523336697/(5\cdot10^{11})>1/1000.                  \tag{2}
\]
The window has mass one and energy \(4/3\) after normalization. The table may be signed or random. The same seven-coefficient certificate that gave \(1/12500\) applies after an analytic improvement in its cost norm. All the frequency enclosures below are taken from the [existing exact rational run](../verification/reflected-fourier.log).

## The renewal functional tests the actual window convolution

Write \(E=V*V-A\), \(Q=\|q\|_\infty\) for a bounded real even test \(q\), and \(g=\mathcal S^*q\) on \([0,1]\), where \(\mathcal S=(I-\mathcal M)(I-V_0)\) is the [renewal reflection operator](renewal-reflection-stability.md). Extend \(g\) by zero off \([0,1]\); \(\psi\) is the translate of \(V\) used on the original support. Let \(d\) be the shoulder residual norm, \(f\) the integrated nonnegative cover surplus and \(D\) the exterior slack. The [exact cost identity and adjoint calculation](reflected-fourier.md) give
\[
  2d^2+2f+D\le3\Delta/4,\qquad
  \left|\int qE\right|\le4d\,\|\psi*g\|_2+12Q f+3Q D.                 \tag{3}
\]
Indeed the residual functional on the unit interval integrates \(g(s)\int\psi(y)(P-\Omega)(s+y)dy\); Fubini and Cauchy–Schwarz give the displayed convolution norm. Averaging and reflecting a random table can only decrease its cost. Throughout suppose \(\Delta\le1/6250\) and \(\int V_-\le1/500\); a larger negative mass already implies (2). Then \(\|\psi\|_1\le251/250\).

For real \(v\in L^2[0,1]\) put \(K_v(t)=\int v(x)v(x+t)dx\), with zero extension. Then \(\|K_v\|_\infty\le\|v\|_2^2\) and \(\|K_v\|_{L^2[0,1]}\le\|v\|_2^2/\sqrt2\), by evenness and Young's inequality, since \(\|v\|_1\le\|v\|_2\). The positive kernel \(\mathcal M\) has column integrals \(1/2\) and row integrals \(1-s\). Schur's test gives \(\|\mathcal M^*\|_{2\to2}\le1/\sqrt2\). The renewal proof gives \(\|I-V_0^*\|_{2\to2}\le C_0=\sqrt{1+16/(9\pi^2)}<109/100\). Hence
\[
    \|\mathcal S^*K_v\|_2\le C_0(1+1/\sqrt2)\|v\|_2^2/\sqrt2
                           <(4/3)\|v\|_2^2 .
\]
Apply (3) to \(K_v\), using \(\|\psi*g\|_2\le(251/250)\|g\|_2\). With \(L=(251/250)(4/3)\|v\|_2^2\) and \(Q\le\|v\|_2^2\), the upper bound \(4Ld+6Q(3\Delta/4-2d^2)\) is increasing to \(d=\sqrt{3\Delta/8}\), since \(L\ge6Q\sqrt{3\Delta/8}\). It follows that
\[
    \left|\int E K_v\right|\le(251/250)(4/3)\sqrt{6\Delta}\,
                              \|v\|_2^2<\tfrac1{24}\|v\|_2^2           \tag{4}
\]
for nonzero \(v\), using \((251/250)^2\,6144<6250\).

## Ramp covariance on the zero-mean subspace

For each real zero-mean \(v\in L^2[0,1]\),
\[
                       \int A K_v\le\tfrac13\|v\|_2^2.                  \tag{5}
\]
Set \(P(x)=\int_0^x v\), so \(P\in H_0^1[0,1]\). On \([-1,1]\), \(A(t)=4/3-2|t|+2|t|^3/3\), with \(A''=4|t|-4\delta_0\) in the interior. Two integrations by parts give \(\int A K_v=4(\|P\|_2^2-\langle P,HP\rangle)\), where \(H(x,y)=|x-y|\). Both forms split orthogonally under reflection around \(1/2\). On the antisymmetric part of \(P\), the Dirichlet sine expansion starts with frequency \(2\pi\), and \(\|H\|\le1/2\) by its row integrals. The quadratic form here costs at most \(6\|P\|^2\le[6/(4\pi^2)]\|P'\|^2\).

On the symmetric part write \(P=\sum_{n\,{\rm odd}}a_n\sqrt2\sin(n\pi x)\). Integrating \(|x-y|\sin(n\pi y)\) gives \(1/(n\pi)-2\sin(n\pi x)/(n\pi)^2\) for odd \(n\). Consequently one quarter of the quadratic form is
\[
    \sum_{n\,{\rm odd}}(1+2/(n\pi)^2)a_n^2
                    -\frac4{\pi^2}\left(\sum_{n\,{\rm odd}}a_n/n\right)^2.
\]
Put \(z=\sum_{n\ge3,\,{\rm odd}}a_n/n\). Since \((2k+1)^{-2}\le1/(4k(k+1))\), one has \(z^2\le\frac14\sum_{n\ge3}a_n^2\). Using \((a_1+z)^2\ge(19/20)a_1^2-19z^2\) bounds the full form by
\[
  4(1-9/(5\pi^2))a_1^2
         +4(1+173/(9\pi^2))\sum_{n\ge3,\,{\rm odd}}a_n^2.
\]
The first coefficient is at most \(\pi^2/3\): for \(t=\pi^2>49/5\), \(5t^2-60t+108>0\) by its value \(1/5\) at \(49/5\) and monotonicity. The second coefficient is less than \(3\pi^2\) by \(\pi^2>9\). Parseval for \(P'\) proves (5). The formulas first apply to finite sine sums and extend by the Dirichlet norm.

## Centering the dual test

Since \(\int E=0\), we may subtract any constant from \(q\). The column integrals of \(\mathcal M\) and the definition of \(V_0^*\) show \(\mathcal S^*1=y/2\). Write \(m=\int_0^1g\) and take \(q'=q-4m\). Its new adjoint value \(v=g-2my\) has mean zero, with
\[
       \|v\|_2\le\sqrt{4/3}\,\|g\|_2 .
\]
Indeed \(v=(g-m)-2m(y-1/2)\) and \(4\|y-1/2\|_2^2=1/3\); apply Cauchy–Schwarz to \(\|g-m\|_2+|m|/\sqrt3\). By the actual autocorrelation identity and (4)–(5),
\[
        \|\psi*v\|_2^2=\int (A+E) K_v
                  \le(1/3+1/24)\|v\|_2^2\le\tfrac12\|g\|_2^2 .
\]
Thus if \(L\ge\|\mathcal S^*q\|_2\) and \(Q\le3L\), the centered test has sup norm at most \(7L\), and (3) for this test yields
\[
                         \left|\int qE\right|\le L\sqrt{3\Delta}.        \tag{6}
\]
In detail the last maximization is over \(d\le\sqrt{3\Delta/8}\) with linear coefficient \(4L/\sqrt2\) and slack coefficient \(6\|q'\|_\infty\); monotonicity follows from \(42\sqrt{3/(8\cdot6250)}<1/\sqrt2\).

## The rational certificate at the new cost

At \(\Delta\le1/6250\), (6) supplies the previous budget \(L\sqrt{6/12500}\). For \(q_t(y)=\cos(ty)\), the column integral gives \(\|q_t-\mathcal M^*q_t\|_\infty\le3/2\), hence \(\|\mathcal S^*q_t\|_2\le3C_0/2<5/3\). On \([0,9]\) the known lower bound on \(g_*(t)=\sqrt{\widehat A(t)}\) is at least \(16/81\). Since \((5/3)\sqrt{6/12500}<(16/81)^2\), (6) with \(L=5/3\) proves \(\widehat V^2>0\) there. On \([9,16]\) use \(L=\max(1/2,\|\mathcal S^*q_t\|_2)\); the earlier certified squared margin is \(9064327/10^{12}>0\). Thus \(\widehat V\) stays positive throughout \([0,16]\), including for signed windows under the stated negative-mass bound.

The three individual odd-frequency tests in the [seven-integer certificate](reflected-fourier.md) use this same \(L\), which satisfies \(Q\le2L\). They give the same bounds \(21/1000,83/5000,161/10000\) used for the square-root chords. The joint kernel uses \(L=47/100\), \(Q<1.216<3L\), so (6) gives the same joint bound as well. The recorded rational intercept and Gram estimates then force \(\int\phi V\le-523336697/(5\cdot10^{11})\) with \(0\le\phi\le1\). Hence \(\int V_-\ge523336697/(5\cdot10^{11})\). Together with the already sufficient case \(\int V_->1/500\), this proves (2) and (1).
