# Integer phase tests throughout the square-root transition

Fix \(0<a<b<\infty\). At every test of the form \(a\sqrt n\le T\le b\sqrt n,\ \Phi(T)\in\pi\mathbb Z\), the genuine quotient
\[
          \frac{H_n(-e^T)}{G_n(-(1+e^T)/(T+i\pi))}
\]
is positive for all sufficiently large \(n\), bounded above and bounded away from zero by constants depending only on \(a,b\). Here \(\Phi\) is the continuous negative-axis phase of the [factorial-row pole formula](effective_real_phase_counts.md). The single nearest pole can be arbitrarily close to a scalar-factor zero. Keeping its first mixed correction leads to a strictly signed theta-function Wronskian. This establishes the [real-axis test criterion](effective_real_phase_counts.md) for every fixed compact range of positive square-root proportions; this comparison of signs is additional information beyond real-rootedness itself.

Consider a sequence of tests, put \(d_n=T^2/n\to d\in[a^2,b^2]\) after taking a subsequence, and use the [exterior expansion](exterior.md) with mode \((P,Q)\), \(s=n/T,\ P,Q\sim s,\ m=n-P+1\). As there put \(w=-e^{-T}\), \(W=W(P,Q)>0\) and at \(z=-1\) write \(U,V\) for the real centered scalar Laurent series, with primes denoting derivatives at \(y=0\) in \(z=-e^y\). Normalize both quantities by the same real factor:
\[
  F=\frac{w^n H_n(1/w)}{W(-1)^{P+Q-2}},\qquad
  J=\frac{w^n G_n(-(1+e^T)/(T+i\pi))}{W(-1)^{P+Q-2}} .
\]
At a test \(J\) is real and nonzero. Define
\[
  C=\frac{(-1)^Q e^{TQ}m!}{Q^m(T+i\pi)^{m+1}},\qquad
  C'=C\,[ -Q+(m+1)/(T+i\pi)] .
\]
Then
\[
  F=UV-Q^{-1}U'V'+O_{a,b}(Q^{-2}),\qquad
  J=UC-Q^{-1}U'C'+O_{a,b}(Q^{-2}).                              \tag{1}
\]
The first formula is the true two-index expansion in the cited proof. For the second, the exact degree-\((n+2-A)\) term of the scaled \(G_n\) is proportional to \(E(n,A-1)(n-A+1)!\,w^{A-2}(1-w)^{n+2-A}/(T+i\pi)^{n+2-A}\) before dividing by the common \(W(-1)^{P+Q-2}\). With \(h=A-P\) and \(u_h=(1+h/P)^n e^{-(T+\log Q)h}\), its normalized value is
\[
 (-1)^h u_h C\,
 \frac{E(n,A-1)}{A^n}(1-w)^{m-h+1}
           \frac{(m-h)!}{m!}[Q(T+i\pi)]^h .                     \tag{2}
\]
Within \(|h|\le Q^{1/4}\) the Eulerian ratio and power of \(1-w\) differ from one by \(O(n e^{-c_{a,b}\sqrt n})\). Set \(\xi=C'/C=O_{a,b}(1)\), since \(m/T-Q=O(1)\). The identity \(Q(T+i\pi)/m=(1+1/m)/(1+\xi/Q)\) and the finite factorial product show that the log of the last factor of (2) is \(-h\xi/Q+O_{a,b}((h^2+|h|)/Q^2)\). Its exponential equals \(1-h\xi/Q+O_{a,b}((h^2+|h|)/Q^2)\) there, and the scalar moments of every fixed order are bounded by the mode Gaussians. On the remaining finite support the modulus of the last factor is at most \(e^{2|h|}\) for large \(n\): for \(h\ge0\) use \(m!/(m-h)!\ge(m/e)^h\); for negative \(h\) use \(m+|h|\le m+P\sim m\). The Eulerian ratio is at most one and \((1-w)^{m-h+1}\le e^{2n e^{-T}}\). The Gaussian bound through the central rectangle and the geometric continuation outside it show that weighting the \(|h|>Q^{1/4}\) tail by \(e^{2|h|}\) costs \(O_{a,b}(e^{-c_{a,b}\sqrt Q})\), also for the extended scalar supports. This proves (1).

## The limiting ratio is strictly positive

Extract limits \(\mu=\lim(m/T-Q)\) and \(\nu=\lim(n/(T+\log Q)-P)\). Each belongs to \([-1/2,1/2]\), by applying the two neighboring mode comparisons to the scalar power weights and expanding \(\log(1\pm 1/Q)\), respectively \(\log(1\pm1/P)\). Taylor expansion of the scalar powers and Gaussian domination give
\[
 V\longrightarrow V_d(\mu)=\sum_{k\in\mathbb Z}(-1)^k e^{d\mu k-d k^2/2},
 \qquad V'\longrightarrow d^{-1}\partial_\mu V_d(\mu).
\]
The limits for \(U,U'\) use \(\nu\) in place of \(\mu\). Stirling's formula and the displayed definition of \(C'\) give
\[
 C\longrightarrow C_d(\mu)=\sqrt{2\pi/d}\,e^{d\mu^2/2-\pi^2/(2d)}e^{-i\pi\mu},
 \qquad C'\longrightarrow d^{-1}\partial_\mu C_d(\mu).
\]
Indeed \(TQ-m+m\log(m/(TQ))\to d\mu^2/2\) and \((m+1)\arctan(\pi/T)-Q\pi\to\pi\mu\). The remaining log-modulus term from \(T+i\pi\) tends to \(-\pi^2/(2d)\).

If \(|QU|\to\infty\), reality of \(J\) and (1) force \(\Im C_d(\mu)=0\), hence \(\mu=0\). Then \(F/J\to V_d(0)/C_d(0)>0\), by Poisson summation for the Gaussian. Otherwise take a subsequence with \(QU\) bounded. The limiting \(U_d(\nu)\) is zero, so \(U'\) tends to a nonzero real number by simplicity of Jacobi triple-product zeros. Now \(\mu=0\) is impossible, since \(Q\Im J=0\) would give \(0=-\lim U'\Im C'\), and \(\Im C'_d(0)\ne0\), with the prime denoting \(d^{-1}\partial_\mu\). Eliminating \(QU\) from the imaginary part of the second equation (1) gives
\[
 \frac{F}{J}\longrightarrow
 \frac{V_d\,\partial_\mu\Im C_d-(\partial_\mu V_d)\Im C_d}
      {\Re C_d\,\partial_\mu\Im C_d-(\partial_\mu\Re C_d)\Im C_d} .  \tag{3}
\]
The denominator is \(-\pi |C_d|^2\ne0\), so the division is legitimate even when the actual pole is of order \(1/Q\).

Write \(\phi=\pi\mu,\ q=e^{-2\pi^2/d}\). Poisson summation gives \(V_d=\sqrt{2\pi/d}e^{d\mu^2/2}\vartheta_2(\phi,q)\), in the convention \(\vartheta_2(\phi,q)=\sum_{k\in\mathbb Z}q^{(k+1/2)^2}e^{(2k+1)i\phi}\). The common exponential prefactors drop out of the Wronskians in (3). The ratio is therefore a positive constant times \(\vartheta_2\cos\phi-(\partial_\phi\vartheta_2)\sin\phi\). The triple product writes \(\vartheta_2=\cos\phi\, f(\cos 2\phi)\), where
\[
 f(X)=2q^{1/4}\prod_{k\ge1}(1-q^{2k})(1+2q^{2k}X+q^{4k}).
\]
This function is positive with \(f'\ge0\) on \([-1,1]\), by uniform convergence of the differentiated product. In particular
\[
        \vartheta_2\cos\phi-(\partial_\phi\vartheta_2)\sin\phi
       = f(\cos 2\phi)+4\sin^2\phi\cos^2\phi\,f'(\cos 2\phi)>0.
\]
Every sequence of tests has a subsequence of one of the two analyzed types. Their possible ratios range over a compact subset of \((0,\infty)\) for \(a^2\le d\le b^2,\ |\mu|\le1/2\), by continuity of the positive products and the nonvanishing polar amplitude. This proves the stated uniform two-sided bound.

## All positive log radii

For every sufficiently large \(n\), (3) of the [real-axis criterion](effective_real_phase_counts.md) holds at **every** test \(T\ge0\), without a restriction on \(T/\sqrt n\). In particular, starting at the counted inner circle \(T_0\), every successive pair of positive-axis integer phases brackets exactly one simple negative zero. The last test has index \(n\), and there are no further zeros. This supplies a single real-axis isolating grid for the whole region of large negative zeros.

Indeed the cited quantitative result handles \(T\le\sqrt n/50\) and the theorem above handles every compact interval of \(T/\sqrt n\) in \((0,\infty)\). It remains to consider a sequence with \(d_n=T^2/n\to\infty\); below write \(d\) for \(d_n\). If \(s=n/T\) tends to infinity, \(P,Q\sim s\) by the exterior mode inequalities. Write \(\mu=m/T-Q\). The scalar mode inequalities give \(|\mu|\le1/2+O(1/Q)\): comparison with the logarithmic means \(1/\log(1+1/Q)\) and \(1/\log(1+1/(Q-1))\) gives the two endpoints. Analogous statements apply to \(P\) with its own continuous center \(n/(T+\log Q)\).

First suppose \(d\le Q^{2/5}\). Normalize \(C\) by its positive modulus, writing \(c=C/|C|=e^{-i\phi}\), and \(c'=C'/|C|=(A-iB)c\), where
\[
 \phi=(m+1)\arctan(\pi/T)-Q\pi,\qquad
 A=-Q+\frac{(m+1)T}{T^2+\pi^2},\qquad
 B=\frac{(m+1)\pi}{T^2+\pi^2}\sim\pi/d .
\]
Here \(A=\mu+O(1/T)\), \(\phi=\pi\mu+O(1/T)\), since \(m/T^3=O(1/T)\). Formula (1) holds with absolute \(O(Q^{-2})\) errors after dividing its second equation by \(|C|\) and replacing \(C,C'\) by \(c,c'\). In fact the Gaussian moment bounds improve as \(d\to\infty\), \(|C'/C|\) remains bounded, and the derivation from (2) divided by \(C\) used only upper bounds on the moments, the finite factorial ratios and \(1/m=O(Q^{-2})\). The true \(F\) expansion is uniform along these sequences by its identical scalar moment proof, where the Eulerian and exterior triangle tails are negligible. Denote \(J/|C|\) by \(J_0\).

Use real \(S,D_0\) to solve the two exact equations
\(V=S\Re c+D_0\Im c,\ V'=S\Re c'+D_0\Im c'\).
The determinant is \(-B\), so \(S,D_0=O(d)\). More importantly,
\[
                    S=V\cos\phi+(A V-V')\sin\phi/B\ \gg 1 .       \tag{4}
\]
For \(|\mu|\le1/4\), the two neighbors in \(V\) have weights \(O(e^{-c_1d})\) and all further weights and their differentiated sum have the same bound. This follows from \(m\log(1+1/Q)-T=(T/Q)(\mu-1/2+O(1/Q))\) and its backward analogue, followed by scalar log-concavity. Thus \(V=1+O(e^{-c_1d}),\ V'=O(e^{-c_1d})\), while \(A\sin\phi\ge-O(T^{-2})\) and \(\cos\phi\ge0.6\). This proves (4) there. If \(\mu>1/4\), retain the upper neighbor of weight \(0\le b\le1\): \(V=1-b+O(e^{-c_2 d}),\ V'=-b+O(e^{-c_2d})\), and \(A V-V'=A+(1-A)b+o(1)\ge0.2\), \(\sin\phi>0.6\). For \(\mu<-1/4\) retain the lower neighbor: \(V=1-b+o(1),\ V'=b+o(1)\), giving \(A V-V'\le-0.2,\ \sin\phi<-0.6\). Both prove (4).

The exact test has \(\Im J_0=0\); thus (1) and the defining equations give \(F=S J_0+O(d/Q^2)\). Moreover \(|J_0|\gg1/(Qd)\). If \(|U|>1/4\) this follows immediately since \(|U'|=O(1)\). Otherwise scalar log-concavity at large \(d\) gives \(|U'|\ge0.6\): only one of the two adjacent weights can exceed \(e^{-c_3d}\), their product being \((1-1/P^2)^n\), and all more distant weights and their derivatives are exponentially small. Then \(|\Im(\bar c J_0)|=B|U'|/Q+O(Q^{-2})\gg1/(Qd)\). Consequently \(F/J_0>0\), using \(d^2=o(Q)\).

Now suppose \(d>Q^{2/5}\) and \(s\to\infty\). Passing to a subsequence, either \(s\) stays a fixed positive distance from the half-integers or \(s=L+1/2+o(1)\) with \(L=\lfloor s\rfloor\). Both scalar continuous centers differ from \(s\) by \(o(1)\), since \(\log s/d\to0\) and \(s/T=1/d\). Away from the half-integers their integer modes are both \(M\), the nearest integer to \(s\). All other scalar weights and moments are \(O(e^{-c_4d})\): the two adjacent log-ratios have strict gaps of order \(d\) by the expansions used for (4), and the rest follows by log-concavity. Hence \(F=1+o(1)\) by the exterior expansion, and \(H_n(-e^T)\) has sign \((-1)^n\), since its two centered indices coincide. On the circle of radius \(r=|(1+e^T)/(T+i\pi)|\) the dominant degree in \(G_n\) is \(n+2-M\), again with relative total error \(O(e^{-c_5d})\). Indeed the absolute factorial weight at offset \(h\) differs, relative to the central term, from \(u_h\) by at most \(2e^{2|h|}\) using (2); its central Eulerian ratio tends to one. Strong log-concavity of the scalar weights absorbs the added exponential linear tilt. Thus at an integer test \((n+2-M)\arctan(\pi/T)/\pi=s+o(1)\) must approach an integer, necessarily \(M\). The test sign in \(G_n\) is \((-1)^{n+2-M-M}=(-1)^n\).

In the half-integer case the only two potentially significant indices in \(G_n\) are its degrees \(K=n+2-L,\ K-1\). Their complementary radial sum is \(O(e^{-c_6 d})\) relative to the larger of these terms. The same proof applies since both scalar modes belong to \(\{L,L+1\}\), and the steps going outwards from that pair have strict log-ratio gaps of order \(d\). Write \(\varepsilon=\arctan(\pi/T)\), and let \(\rho\) be the positive radial weight of degree \(K-1\) divided by that of degree \(K\). At a test the imaginary-part equation is
\[
          -\sin(K\varepsilon)+\rho\sin((K-1)\varepsilon)
                    =O(e^{-c_6d}\max(1,\rho)).
\]
Both sine values equal \((-1)^L(1+o(1))\), since \(K\varepsilon/\pi=s+o(1)\). Hence \(\rho\to1\), and then \(\rho=1+O(1/T+e^{-c_6d})\) by their angle difference. The real part of the two-term expression after division by its radial coefficient and the sign \((-1)^K\) is consequently
\[
      \cos(K\varepsilon)-\rho\cos((K-1)\varepsilon)
              =-\frac{\sin\varepsilon}{\sin((K-1)\varepsilon)}
                       +O(e^{-c_6d});
\]
here the full sine ratio was used before subtracting. Since \(T=ds\) and \(d>Q^{2/5}\), this remainder is \(o(1/T)\). The sign of \(G_n\) is \((-1)^{n+1}\).

Finally \(v=\exp[n\log(1+1/L)-T]\) satisfies
\[
      v=\rho\,\frac{(n-L+1)(1+e^{-T})}{\sqrt{T^2+\pi^2}}
                       (1+O(n e^{-T/2}))=L+1/2+o(1).
\]
The first identity uses the same two Eulerian weight ratios as in the fixed-rank formula (4) of the real-axis criterion. For the second note \(s/T=1/d\to0\) and \(s e^{-c_6d}\to0\). The [effective four-cell bound](effective_outer_ranks.md) applies since \(n\ge24(L+1)^2\log(8(L+1))\) eventually and \(1/[8(L+1)]<v<8(L+1)\). After removing the positive monomial and scale the genuine reciprocal value is \(Q_L(v)+o(1)\), where
\[
              Q_L(v)=1-v/L+(L/(L+1))^{L-1}v(v/(L+1)-1)
                          \longrightarrow -1/(2e).
\]
Thus \(H_n\) also has sign \((-1)^{n+1}\).

If \(s\) stays bounded above and bounded away from zero, the [fixed-cluster proof](exterior.md) has a unique maximizing scalar integer \(L\) or the tie \(L,L+1\) at \(T/n\to\log(1+1/L)\). In the first case a test must have \(s\to L\), by dominance of degree \(n+2-L\); in the second the sine-ratio argument above gives \(v\to1/\log(1+1/L)\). These are precisely the two signs already proved at fixed rank in the real-axis criterion. For clarity in the latter case, the complementary degrees are exponentially smaller relative to the larger of the two; this holds also when \(T-n\log(1+1/L)=o(n)\) is unbounded, by the same radial tail argument as at fixed offset. The sine values tend to the same nonzero \(\sin(\pi/\log(1+1/L))\), forcing \(\rho\to1\) and hence a bounded offset. Finally \(s\to0\) gives no test. The top degree \(n+1\) dominates and its argument is \((n+1)\pi-\pi s(1+o(1))\); the relative tail is \(O(nT\,2^n e^{-T})=o(s)\) by consecutive factorial weight bounds (or \(E(n,h)\le 2^{nh}\) and \((n-h)!/n!\le1\)). This proves the global test rule.
