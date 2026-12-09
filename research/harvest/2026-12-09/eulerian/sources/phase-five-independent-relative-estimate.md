# Audit result: the estimate holds

Under the stated mode-location and parameter hypotheses, I obtain
\[
\left| F(y)-U(y)V(y)+\frac{U'(y)V'(y)}{Q}\right|
 \le (e^{70}+1)\frac{S_U(\Im y)S_V(\Im y)}{Q^2},
 \qquad |\Re y|\le 2\cdot 10^{-6}.
\]
In particular, the proposed \(e^{90}\) is sufficient. The key distinction is **which errors may be estimated absolutely**. The degree-two term in the mixed-factor expansion cannot be estimated by summing absolute values at the requested scale. The error after retaining 256 terms can be.

Here \(n,P,Q\) are integers, logarithms are natural, \(S_U=S_{d_U}\) and \(S_V=S_{d_V}\) correspond to the two scalar triples in the question, and primes denote differentiation in \(y\). No uniqueness of the maximizing pair is needed.

## 1. Error budget and mode inequalities

Write \(\alpha=\Re y,\ b=\Im y\). The following bounds will be useful:
\[
\max(P,Q)<2h,\qquad n\le 80000h^2,\qquad
4s<n,\qquad T/3>10^4\log n.
\]
The second uses \(n=d_U P^2\); the last follows from \(T\ge\sqrt n/51\) and \(\log n\ge1200\). One elementary inequality used below to compare tails is
\[
\frac{e^{x/4}}{400000}>20100+130x\qquad(x\ge590).
\tag{1}
\]
It holds at 590 and the ratio of the left to the right side is increasing.

Regardless of \(b\), each envelope is at least \(e^{-20000}\), by \(d\ge 1/4000\) and \(\pi^2<10\). Consequently
\[
10h^{-120}<\frac{S_U(b)S_V(b)}{Q^2}.
\tag{2}
\]
Indeed \(10Q^2h^{-120}\le 40h^{-118}<e^{-40000}\). This conversion will be used **only after** obtaining absolute errors of order \(h^{-120}\).

For a scalar triple \((p,m,L)\), put
\[
g_\alpha(x)=m\log(1+x/p)-Lx+\alpha x,\qquad x>-p .
\]
The two adjacent moves in this coordinate at \((P,Q)\) are feasible, and \(g_0(1),g_0(-1)\le 0\) by maximality. In particular
\[
m\log(1+1/p)\le L\le -m\log(1-1/p),
\]
which gives the stated bound on \(t=m/p-L\). Also \(m\ge .99n\) for either scalar. Together with the location bound and the bounds on \(T\), this gives \(1/4000\le d\le20000\).

We will use the following chord inequality: if \(g_0''\le-\gamma\) between \(0\) and \(\pm r\), \(r\ge1\), then
\[
g_0(\pm r)\le-\gamma r(r-1)/2.
\tag{3}
\]
Apply concavity of \(g_0(x)+\gamma x^2/2\) on the ray, using its values at \(0\) and \(\pm1\). This avoids assuming that the *continuous* mode is at zero.

## 2. Scalar estimates, including both Poisson tails

Let \(G\) denote either \(U\) or \(V\). We first work on \(|\alpha|\le4\cdot10^{-6}\).

### \(d\le1\)

Set \(a=t+\alpha\), so \(|a|\le .52d\). For \(\xi=b-(2j+1)\pi,\ v=a+\mathrm i\xi\), the exact Poisson term is
\[
I(v)=\sqrt{\frac{2\pi}{d}}\,
 e^{\epsilon_m-vp}\left(1-\frac{v}{dp}\right)^{-m-1},
 \qquad 0<\epsilon_m<\frac{1}{12m}.
\tag{4}
\]
Indeed, integrating the scalar profile on \(x>-p\) with the frequency included gives \(p e^{m-vp}m!/(m-vp)^{m+1}\). The factorial bound is the Stirling remainder bound of Robbins, *A Remark on Stirling's Formula*, Amer. Math. Monthly **62** (1955), p. 26, (1)–(2). Poisson summation here can be applied by periodization: the profile extended by zero on \(x\le-p\) is \(C^2\), decays exponentially at the positive end, and the Fourier series is absolutely convergent. The alternating sign shifts the frequency lattice by \(\pi\). Thus \(G(y)=\sum_j I(v)\).

Take \(H=p^{1/8}\). For \(|\xi|\le H\), put \(z=v/(dp)\); then \(|v|\le 2H\) and \(|z|\le 8000p^{-7/8}<.01\). The logarithmic correction to the Gaussian term \( \sqrt{2\pi/d}\,e^{v^2/(2d)}\) is exactly
\[
\epsilon_m+z+\frac{z^2}{2}+(m+1)\sum_{\nu\ge3}\frac{z^\nu}{\nu}.
\]
Its modulus is at most
\[
\frac1{12m}+8000p^{-7/8}
 +\frac{(8000p^{-7/8})^2}{2}+32d^{-2}p^{-5/8}<.001.
\tag{5}
\]
Here the last summand before the inequality uses \(m+1\le2dp^2\), and the inequality uses \(p>e^{590}\). Hence in this range
\[
|I(v)|\le \sqrt{2\pi/d}\, e^{.14} e^{-\xi^2/(2d)}.
\]
For \(D_b=\operatorname{dist}(b,\pi+2\pi\mathbb Z)\), the absolute frequencies lie on two rays starting at \(D_b\) and \(2\pi-D_b\), with spacing \(2\pi\) on each. Thus
\[
\sum_j e^{-\xi^2/(2d)}
 \le \frac{2}{1-e^{-2\pi^2}}e^{-D_b^2/(2d)}
 <3e^{-D_b^2/(2d)}.
\tag{6}
\]
In particular there is no loss from two equally near frequencies at \(b=0\).

For the complement, put \(C=dp-a\), so \(H<C\le2dp\). The exact modulus in (4) is
\[
|I(a)|\,(1+\xi^2/C^2)^{-(m+1)/2}.
\]
**Reserve one inverse power for summability.** The remaining factor for \(|\xi|>H\) is bounded by
\[
(1+H^2/C^2)^{-(m-1)/2}\le e^{-H^2/(32d)}.
\]
This uses \(\log(1+u)\ge u/2\) for \(0\le u\le1\), and \(m-1\ge m/2\). On the two rays, integral comparison gives
\[
\sum_j(1+\xi^2/C^2)^{-1}
 \le 2\left(1+\int_0^\infty\frac{dx}{1+(2\pi x/C)^2}\right)
 \le 2+C .
\]
By (1) with \(x=\log p\),
\[
(2+C)e^{-H^2/(32d)}
 \le (2+2p)e^{-p^{1/4}/32}<e^{-20000}\le e^{-D_b^2/(2d)} .
\tag{7}
\]
This controls the whole infinite tail, including frequencies much larger than \(dp\), uniformly for arbitrarily large \(p\). Applying (5) at \(\xi=0\) to bound \(|I(a)|\), (6)–(7) yield \(|G(y)|\le 4e^{.14}S_d(b)\).

### \(d>1\), and differentiation across the strip

On \(|x|\le10\), \(-g_0''(x)=d/(1+x/p)^2\ge1/2\). By (3), \(g_\alpha(\pm10)<-20\); then concavity and \(g_\alpha(0)=0\) give \(g_\alpha(\pm r)\le-2r\) for \(r\ge10\) on the support. For integer \(r\le9\) the modulus of each summand is at most \(e^{36\cdot10^{-6}}\). The absolute sum is less than 21. In particular the two cases prove
\[
|G(y)|\le e^5 S_d(b)\qquad (|\alpha|\le 4\cdot10^{-6}).
\]
The \(d=1\) endpoint was included on the Poisson side; the proof does not pass through the discontinuity in the definition of the envelope by a limiting argument.

On a circle of radius \(10^{-6}\) about \(y\), \(S_d\) increases by at most a factor \(e^{.013}\): in the small-\(d\) case use the Lipschitz bound \(\pi/d\) for \(\log S_d\). The scalar series is holomorphic on \(\Re y<L\). Cauchy's estimate now gives
\[
|G^{(\ell)}(y)|\le e^6\ell!\,10^{6\ell} S_d(b)
 \qquad (|\alpha|\le2\cdot10^{-6}).
\tag{8}
\]

## 3. Reducing the Eulerian sum to the local mixed factor

Write \(i=A-P,\ j=B-Q\), and \(u_i,v_j\) for the full complex summands of \(U,V\). The corresponding normalized summand for the **power** weights is
\[
u_i v_j(1+j/Q)^{-i}
 =(-1)^{i+j}e^{y(i+j)}W(A,B)/W(P,Q).
\tag{9}
\]
For the Eulerian summand there are two additional factors \(\rho_{n,A}\rho_{n-A+1,B}\), where \(\rho_{m,k}=E(m,k-1)/k^m\).

Here is a useful one-sided error bound:
\[
0\le 1-\rho_{m,k}\le(m+1)e^{-m/k},\qquad 0\le\rho_{m,k}\le1 .
\tag{10}
\]
To see it, use \(k^m=\sum_{r=0}^{k-1}E(m,r)\binom{m+k-1-r}{m}\). This counts labelings of \(m\) objects by sorting first by label, then by object index; the sorted labels must increase strictly at descents of the resulting permutation. The \(r=k-1\) term is \(E(m,k-1)\). For \(r\le k-2\) the binomial is at most \(m+1\) times the corresponding one with \(k\) replaced by \(k-1\). Hence the discrepancy is at most \((m+1)(k-1)^m\), also valid for \(k=1\).

**Exterior.** Put \(\Phi(x)=x-1-\log x\) and \(W_*=e^{2T}s^{2n}e^{-2n}\). Then
\[
W(A,B)/W_* =e^{-n(\Phi(A/s)+\Phi(B/s))}B^{1-A}.
\]
At \((P,Q)\) this is at least \(e^{-.003n}\), since each \(\Phi\) is less than .001 there and \(P\log Q\le1.01n\log n/T<.001n\). Outside \([s/2,2s]^2\), at least one \(\Phi\) exceeds .19 and \(B^{1-A}\le1\). Allowing \(|i+j|\le n+1\) in the tilt, the total exterior contribution is at most \(n^2e^{-.15n}<h^{-120}\), including the Eulerian factors.

**Central box.** If \(p+x\in[s/2,2s]\), then
\[
-g_0''(x)\ge \frac{.99n}{4s^2}\ge\frac1{11000}.
\]
For an offset of absolute value \(r\) in this region, (3) thus gives
\[
g_\alpha(\pm r)\le -r(r-1)/22000+4\cdot10^{-6}r
 \le 1-r^2/60000 .
\tag{11}
\]
The harmless prefactor in (11) also handles \(r=1\); the raw untilted mode inequality at a neighboring integer need not remain unchanged under a tilt. Since \(|\log(B/Q)|\le 3|j|/Q\) in the central box, (9) has modulus at most
\[
e^2\exp[-(i^2+j^2)/100000]
\tag{12}
\]
there. In (10), \(m/k\ge T/3\) for both Eulerian factors throughout the box, including the varying \(m=n-A+1\). The total replacement error there is at most
\[
2(n+1)n^2 e^2 e^{-T/3}<h^{-120}.
\]

Take \(K=h^{1/8}\). The full integer offset box \(|i|,|j|\le K\) lies in the central box and in the triangular domain. By (12), the central terms outside the offset box cost at most \(n^2e^2e^{-K^2/100000}<h^{-120}\), by (1).

## 4. Taylor truncation and extension: only the polynomial travels

On \(|z|=h^{-1/4}\), \(|i|\le K\), one has \(|(1+z)^{-i}|\le e^{2Kh^{-1/4}}<2\). Since \((|j|/Q)/h^{-1/4}\le h^{-5/8}\), the Cauchy coefficient bound and the geometric series give
\[
\left|(1+j/Q)^{-i}-
 \sum_{\ell=0}^{255}\binom{-i}{\ell}(j/Q)^\ell\right|
 \le 4h^{-160}.
\tag{13}
\]
Multiplying by \(|u_i v_j|\le e^2\) and by \((2K+1)^2\) gives less than \(h^{-120}\).

For clarity, the following is a global tail bound for the **finite polynomial** in (13). Its sum of absolute monomials on the independent supports is bounded by
\[
256(257+|i|)^{256}(257+|j|)^{256}.
\tag{14}
\]
Write \(M=\lfloor K\rfloor\ge K/2\). For each scalar, (11) holds up to \(M\). At either \(\pm M\) it gives \(g_\alpha(\pm M)\le -M^2/70000\); by concavity,
\[
g_\alpha(\pm r)\le -Mr/70000\qquad(r\ge M)
\tag{15}
\]
as long as the index is on the scalar support. In particular (15) continues past the central box without requiring a global quadratic curvature bound.

Now \((257+r)^{256}\le e^{1500+r}\). The weighted absolute scalar sum on \(r>M\) is at most
\[
4 e^{1500}e^{-M^2/80000},
\]
by (15), \(M>560000\), and a geometric sum. The weighted sum on the *whole* support is at most \(e^{16510}(M+1)\): inside use \(r-r^2/60000\le15000\), and add the preceding tail. Applying the tail estimate to one coordinate and the whole-support estimate to the other in (14), in both orders, gives an extension error bounded by
\[
e^{20000}(M+1)e^{-M^2/80000}< h^{-120}
\tag{16}
\]
by (1). No binomial-series convergence is asserted for the extended indices.

Let \(D=d/dy\). The independent polynomial sums can now be evaluated term by term, giving the absolute-error conclusion
\[
\left|F(y)-\sum_{\ell=0}^{255}
 \frac{\big[\binom{-D}{\ell}U(y)\big] V^{(\ell)}(y)}{Q^\ell}\right|
 \le 5h^{-120}.
\tag{17}
\]
The five errors are the exterior, Eulerian replacement, central tail, Taylor remainder, and polynomial extension. This is where it is safe to apply (2).

## 5. Signed polynomial terms and conclusion

Put \(N=10^6,\ B_0=N(N+255)\). In \(\binom{-D}{\ell}=(-1)^\ell\prod_{a=0}^{\ell-1}(D+a)/\ell!\), each \(D^k\) has \(k\le\ell\). Bounding \(k!/\ell!\le1\) in (8) gives
\[
\left|\binom{-D}{\ell}U\right|\le e^6(N+255)^\ell S_U(b)
\qquad(0\le\ell\le255).
\]
Thus the terms of (17) from 2 through 255 have total modulus at most
\[
\frac{2e^{12}B_0^2}{1-255B_0/Q}\,
 \frac{S_U(b)S_V(b)}{Q^2}
 < e^{70}\frac{S_U(b)S_V(b)}{Q^2}.
\tag{18}
\]
Here \(\ell!\le2\cdot255^{\ell-2}\) in the indicated range, \(B_0<1.001\cdot10^{12}\), and \(Q>e^{590}\). The first two terms of (17) are exactly \(UV\) and \(-U'V'/Q\). Equations (2), (17), and (18) prove the result.

A further deduction is that one may retain the explicit correction
\[
\frac{(U''+U')V''}{2Q^2}
\]
and then bound the residual by \(e^{100}S_U(b)S_V(b)/Q^3\). In (18) start instead at 3 with \(\ell!\le6\cdot255^{\ell-3}\); also \(5Q^3 h^{-120}<e^{-40000}\).

## Comparison with an absolute method; status

There is a direct obstruction to using the absolute method on the first omitted mixed term. Set \(T=\sqrt n/51,\ y=0\); then \(d_U,d_V<1/2500\) by the location hypothesis. In the sum of absolute monomials of degree two, \(i=j=1\) alone contributes more than \(1/(2Q^2)\): indeed \(\binom{-1}{2}=1\) and \(g_0(1)\ge t-d/2\ge-2d\) for either scalar. But
\[
S_U(0)S_V(0)\le 8000\pi\,e^{-2500\pi^2}.
\]
Thus even the proposed \(e^{90}\) coefficient cannot cover that absolute monomial at order \(Q^{-2}\). The gain in (18) is not an improvement to the absolute mode-tail constant; it comes from retaining the alternating sums through differentiation. Absolute estimates remain effective for the tails in (17), where they carry many more inverse powers of \(h\). This is a comparison at the level of the estimates; the text of `research/priority-frontier/eulerian/explicit_eventual_cutoff.md` was not supplied, so I cannot give a checked line-by-line comparison to that file.

**Numerical evidence:** none; no code was run. The decimal bounds above are inequalities, not fitted or sampled constants.

**Open step:** the estimate is an upper bound with envelopes, not a lower bound on either scalar near a zero. For applications to zeros of \(R_n\), the next useful result would be a uniform lower bound on the real-zero slopes in units of \(S_d(0)\). It would let one test the predicted splitting of a near coincidence of scalar zeros by the coupling \(-U'V'/Q\).
