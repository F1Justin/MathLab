# Same-index Jacobi–Bessel transfer and a rank bound of ten million

**Theorem.** For every integer \(n\ge10^7\), every \(1\le H<n\), all \(p,q\ge0\), and all finite nonnegative column weights, the board \(1^p,2^q,H\) has \(n\) simple negative \(Z\)-zeros. The conclusion extends to nonnegative nonincreasing last-column profiles by Abel summation. For the full height range this reduces the previous sufficient rank from \(10^{34}\) to \(10^7\).

Use the notation and node-sign reduction of [the uniform theorem, §1](large-rank-theorem.md). In particular \(A_k=P_k^{(1,1)}/(k+1)\), \(r=\cos\theta>0\) is a zero of \(A_n\), \(u=\sin\theta\), \(R=rA_{n-1}(r)\), \(y=-u^2/4\), \(b=1-5u^2/4\), and \(\alpha=(2n+1)/(n-1)\). The [short-prefix theorem](short-prefix.md) handles \(H\le n/8\). We assume \(H>n/8\). In the three decorated quotients \(Q_1,Q_2,Q_{12}\) the masks, in order, are \(D_{j,1},D_{j,1}+D_{j,2},D_{j,12}\), summed over \(2\le j\le H\) because \(D_{2,2}=D_{2,12}=0\). Their multiplicities at the upper edge are \(m=1,3,1\). The constant drifts are \(H-1,\ H-1+(H-2)\alpha b,\ (H-2)(1+\alpha y)\).

## Central and interior nodes

Suppose \(0<r\le1/2\). Use the reverse polynomial state \(w_j=(rV_j-V_{j-1},uV_j)\), where \(V_j=A_{n-j}/A_{n-1}\) at the nodes. Its transfer product through \(j\le n/2+2\) has norm bounded by
\[
 \frac{n(n+1)(n+2)}{(n-j+1)(n-j+2)(n-j+3)}<9.
\]
Each of at most \(j\) angular derivatives of an individual rotation or the initial vector has the same bound on its norm as the undifferentiated factor. Thus \(\|\partial_\theta w_j\|\le9j\). Uniformly on \([0,1/2]\), \(|V_j|<11\) and \(|V'_j|\le9j/u^2+9r/u^3\le12(j+1)\), with prime denoting differentiation in \(r\). Each grouped mask satisfies \(|D|\le7j^{-3/2},\ |D'|\le9j^{-1/2}\) by the certified [central mask bounds](short-prefix.md). One of \(V_j,D\) is odd. Integrating its derivative from zero bounds \(|DV_j/r|\) by \(126/\sqrt j\) through \(j\le n/2\).

For \(j>n/2\) let \(l=n-j\ge1\). The exact reflected product is \(A_l W_l\), with \(W_l\) respectively
\[
 V_l-rV_{l+1},\qquad 2V_l-rV_{l+1}-bV_{l+2},\qquad V_l-rV_{l+1}-yV_{l+2}.
\]
The absolute coefficients and their absolute derivatives sum to at most \(2.75\) and \(2.25\), respectively. Hence \(|W_l|<31,\ |W'_l|\le 46(l+3)\). On this interval
\[
 |A_l|\le4(l+1)^{-3/2},\qquad |A_l'|\le4(l+1)^{-1/2}.
\]
For \(l\ge3\) use the increasing energy of \(Y=u^{3/2}A_l\) and its central bound \(3/l\) proved in the [short-prefix proof](short-prefix.md). The potential is at least \(l^2\). Thus \(|A_l|<2.16 l^{-3/2}\) and \(|A_l'|\le(2.49+2.16/l)l^{-1/2}\) by differentiating \(u^{-3/2}Y\) and using \(u\ge\sqrt3/2,\ r\le1/2\). The first three polynomials \(1,r,(5r^2-1)/4\) give the remaining bounds. Again one factor is odd, since \(V_l\) has parity \(l-1\). The reflected cost divided by \(r\) is at most \(368/\sqrt{l+1}\), using \((l+3)/(l+1)\le2\).

When \(H\le n/2\) the total absolute cost is at most \(252\sqrt H\). Otherwise both half-sums together cost at most \(2(126+368)\sqrt{n/2}<700\sqrt n\). Every drift exceeds \(0.49(H-2)\). In the first case \(H>n/8\ge1{,}250{,}000\) suffices. In the second case \(700\sqrt n<0.49(n/2-2)\) for \(n\ge10^7\).

For \(1/2\le r\le19/20\), use the two half-sums in [the preceding effective proof, §3](effective-onset.md). Their bounds before division by \(r\) use \(|r|,u\le1\), the reverse product bound 10 and \(1+3/(n-l)<1.1\) on \(l\le n/2+1\). Thus they apply here. For the largest combined sum they give at most \((130+303+187+425)/(ru)<7000\), since \(u>0.3\). The drift exceeds this bound. The same estimates already cover \(r\ge19/20,\ nu\ge10^4\), where the cost is at most \(0.11n\) and the drift is at least \(11(H-2)/12\).

## Same-index spectral comparison

Write \(M_k=k+3/2\), \(T(\theta)=(\theta/\sin\theta)^{3/2}\), and
\[
 h_k(x)=T(x/M_k)^{-1}A_k(\cos(x/M_k)),\qquad g(x)=2J_1(x)/x.
\]
Both functions equal 1 at zero and have derivative 0 there. The Jacobi equation gives
\[
 h_k''+\frac3x h_k'+(1-e_k)h_k=0,\qquad
 e_k(x)=\frac{3}{4M_k^2}\left(\csc^2(x/M_k)-(x/M_k)^{-2}\right).
\]
For \(0<x/M_k\le\pi/2\) we have \(0\le e_k\le M_k^{-2}\). Indeed \(\sin t\le t\), and \(\cot t\le1/t\) gives \(\csc^2 t\le1+t^{-2}\). The equation for \(g\) has \(e=0\).

Put \(M=M_n\), \(\lambda=M\theta\), and index the Jacobi node from the endpoint \(r=1\), starting with 1. If its index is \(i\) and \(c\) is the \(i\)-th positive zero of \(J_1\), then
\[
 c\le\lambda\le c(1-M^{-2})^{-1/2},\qquad 0\le\lambda-c\le\theta/M.       \tag{1}
\]
In fact \(x^{3/2}h_n\) is the \(i\)-th Dirichlet eigenfunction on \((0,\lambda)\) for \(-d^2/dx^2+3/(4x^2)+e_n\), with eigenvalue 1, by its \(i-1\) interior zeros. For the unperturbed operator the \(i\)-th eigenvalue is \((c/\lambda)^2\), by scaling the regular Bessel solution. At the singular endpoint the regular solution behaves as \(x^{3/2}\), while the other solution behaves as a non-square-integrable multiple of \(x^{-1/2}\). The operators have the same closed quadratic form domain. The min–max comparison with the constant perturbations 0 and \(M^{-2}\) proves (1).

For every \(k\), subtract the Bessel equation. The difference \(w=h_k-g\) satisfies \(w''+3w'/x+w=e_k h_k\). Its energy gives \((\sqrt{w^2+w'^2})'\le |e_k h_k|\), in the integrated sense at zeros of the energy. The semicircle representation bounds \(|A_k|\le1\), hence \(|h_k|\le1\). At \(x=M_k\theta\) this proves
\[
 |h_k'(x)-g'(x)|,\ |h_k(x)-g(x)|\le\theta/M_k,\qquad
 |h_k(x)-g(x)|\le \theta^2/2.                                           \tag{2}
\]
The last bound integrates \(|w'(t)|\le t/M_k^2\). These estimates also hold for \(k=0\).

## Transporting all three masks at once

It remains to treat \(r\ge19/20,\ nu<10^4\). Since \(\theta\le u/r\) we have \(c\le\lambda<10600\), \(K:=c^{3/2}<1.2\cdot10^6\), \(\theta<10600/n<0.002\). Set \(a=c/n\). Equation (1) gives \(0\le a-\theta\le1.5\theta/n\). The first Bessel zero exceeds \(\pi\), so \(n\theta>3\). The Bessel energy at a zero gives \(1/|g'(c)|\le K\), as proved in [the effective proof, §4](effective-onset.md). Also \(0\le T-1\le\theta^2,\ 0\le T'/T\le\theta\). Indeed \(\sin\theta-\theta\cos\theta=\int_0^\theta t\sin t\,dt\le\theta^3/3\), giving \(T'/T=3(1/\theta-\cot\theta)/2<0.6\theta\).

For \(i\ge1\) set \(B_i=D_{i,1}/(uT)\) and \(B_*=-R/(uT)\). Exact Jacobi differentiation gives
\[
 B_i=\frac{i+1/2}{i+2}h'_{i-1}((i+1/2)\theta)
       +\frac{T'/T}{i+2}h_{i-1}((i+1/2)\theta),\qquad
 B_*=r\frac{M}{n}h_n'(\lambda).                                         \tag{3}
\]
Indeed \(D_{i,1}=u\partial_\theta A_{i-1}/(i+2)\), and at a node \(A_{n-1}=-u\partial_\theta A_n/n\). Thus the denominator uses a derivative at the matched zero. By (1), (2) and \(|g''|\le1/4\), \(|h_n'(\lambda)-g'(c)|\le1.25\theta/n\). Therefore
\[
 \left|B_*/g'(c)-1\right|
 \le 1.5/n+\theta^2+1.001\,(1.25)K\theta/n<\theta,
 \qquad \left|Tg'(c)/B_*-1\right|<2\theta.                              \tag{4}
\]

Fix \(2\le j\le H\). The two limiting arguments are \(s=aj\) and \(c-s=a(n-j)\). At least one is at least \(c/2\). On either argument's \(2\theta\)-neighborhood within \([0,\infty)\) use the ordinary bounds \(|g|\le1, |g'|\le1/2, |g''|\le1/4\), from the semicircle integral and its variance. On the neighborhood of an argument at least \(c/2\) we have the stronger bounds
\[
 |g|\le12/K,\qquad |g'|\le10/K,\qquad |g''|\le18/K.                    \tag{5}
\]
For \(c<5\) the ordinary bounds suffice. Otherwise \(x\ge c/2-2\theta\ge0.49c\), and \((0.49)^{-3/2}<3\). Use \(|g(x)|\le2 x^{-3/2}, |g'(x)|\le3x^{-3/2}\) for \(x\ge2\) and \(g''=-g-3g'/x\). The envelopes are proved in [the Bessel prefix proof, §4](large-rank-theorem.md); for \(2\le x\le3\), its semicircle bound \(|g'|\le3/7\) gives the second envelope directly.

The following table records absolute errors. Each \(h_k\) is evaluated at \(M_k\theta\). The second column applies at every index, and the third applies when the corresponding limiting argument is at least \(c/2\).

| Approximation | All arguments | Argument at least \(c/2\) |
|---|---:|---:|
| \(h_{n-j}\) by \(g(c-s)\), or \(h_{j-2}\) by \(g(s)\) | \(1.01\theta\) | \(21\theta/K\) |
| \(B_i\) by \(g'(s)\), for \(i=j,j-1\) | \(2\theta\) | \(52\theta/K\) |

To verify the table, all phases in (3) and both \(h\)-phases differ from their limiting arguments by at most \(2\theta\), since \(0\le a-\theta\le1.5\theta/n\). For \(h\) use (2) and the bound on \(g'\). At a large argument \(M_k\ge n/3\), so the error in (2) is at most \(3\theta/n\le0.36\theta/K\). For \(B_i\), the phase shift costs at most \(\theta/2\), the error in \(h'\) at most \(2\theta/3\), the coefficient change at most \(3\theta/8\) by \(|g'(x)|\le x/4\), and the final term at most \(\theta/3\). At a large argument the four bounds, in units \(\theta/K\), are respectively \(36,0.36,15,0.36\), since \(1/(i+2)\le3/n\) and \(n\theta>3\). This proves the entries. In particular either \(h\) factor is at most \(13/K\) at a large argument.

Let \(f_j=g'(s)g(c-s)/g'(c)\). Its absolute value is at most 10 by (5). If \(s\ge c/2\), the table bounds the error in \(B_i h_{n-j}\) relative to the unnormalized product \(g'(s)g(c-s)\) by \((52+10\cdot1.01)\theta/K\). If \(c-s\ge c/2\) it gives \((2\cdot13+21/2)\theta/K\). Combining with (4), for \(i=j,j-1\),
\[
 \left|\frac{D_{i,1} A_{n-j}}{R}+f_j\right|<90\theta,
 \qquad \left|\frac{y A_{j-2} A_{n-j}}{R}\right|<4\theta.                \tag{6}
\]
For the second assertion use \(|y|=u^2/4\), \(u\le\theta\), and the large-argument bound \(13/K\) on one of the two \(h\) factors. Finally \(D_{j,2}=D_{j,1}+rD_{j-1,1}-yA_{j-2}\), and \(D_{j,12}=D_{j,1}-yA_{j-2}\). Since \((1-r)|f_j|\le5\theta^2\), the error in approximating a grouped summand by \(-m f_j\), divided by \(m\), is less than \(94\theta\) for every group.

For \(v\in[0,1]\), the same factor split gives
\[
 \left|\frac{d}{dv}\frac{g'(cv)g(c(1-v))}{g'(c)}\right|\le23c
\]
by (5). The error per right-endpoint Riemann cell, after dividing by cell length, is at most \(23a/2<12\theta\). The integrand vanishes at zero, so discarding \(f_1\) costs at most \(24\theta/H<\theta\) after averaging. Direct substitution of the drifts gives relative error from \(mH\) at most \(3/H+4/n+3\theta^2<10\theta\), using \(b=1-5u^2/4\), \(\alpha-2=3/(n-1)\). Thus with \(h=H/n\), every decorated quotient satisfies
\[
 \left|\frac{Q}{mH}-\frac{L_c(ch)}{ch}\right|<120\theta,\qquad
 L_c(t)=t-\int_0^t\frac{g'(s)g(c-s)}{g'(c)}\,ds.                       \tag{7}
\]
For \(c\ge160\) the [Bessel prefix inequality](large-rank-theorem.md) gives \(L_c(ch)/(ch)>1/4\), while \(120\theta<120(10600)/10^7<1/4\). For \(c<160\) the same inequality gives \(L_c(ch)/(ch)>1/8\) and (1) gives \(\theta<161/n\). All three quotients are positive. The undecorated coefficient and the sign count from the uniform theorem complete the proof.

Inequality (1) applies to every positive Jacobi node in every rank. The numerical rank restriction in the theorem enters through the reflected central bounds and the accumulated transfer errors in (7). The remaining middle-height problem lies at finite rank below \(10^7\).
