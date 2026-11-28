# Truncated Jacobi convolutions and wide Schubert boards of arbitrary height

There are absolute constants \(C,N_0\) with the following property. At every rank \(n\ge N_0\), let a Schubert board of any height \(1\le h<n\) contain at least \(Ch^2\) full-height columns. Its shorter columns may have any heights and multiplicities. Then \(A_{n-1}\) strictly interlaces its transformed \(Z\)-polynomial, where \(A_i=P_i^{(1,1)}/(i+1)\). Every \(Z\)-zero is simple and strictly negative. One may assign independent nonnegative multiplicative weights to the shorter columns. The ordinary matroid statement uses unit weights. The number of corners is unrestricted.

We use [Alexandersson's Motzkin–rook formula](https://www.symmetricfunctions.com/schubertMatroidZ.htm) in the notation of [the Jacobi model](rook_jacobi.md). Write \(x=(1+t)/(1-t)=\cos\phi\), \(u=\sin\phi\). A horizontal step has weight \(x\) and a matched up/down pair has weight \(-u^2/4\). For each non-nesting rook placement with marked times \(J\), let \(F_{n,J}\) be its transformed path polynomial requiring positive path height at every time in \(J\). The empty placement gives \(A_n\). These polynomials sum with their placement weights.

## A prefix at Jacobi nodes

Set \(N=n-2\). For every sufficiently large \(N\), at each root \(x\) of \(A_{N+1}\) and every \(0\le k\le N\),
\[
 B_{N,k}:=u^2\sum_{i=0}^k A_i(x)\frac{A_{N-i}(x)}{A_N(x)}
 \ \ge c\min\{1,((k+1)u)^2\} .                                                    \tag{1}
\]
Here \(c>0\) is absolute. Parity allows \(0\le x<1\). The recurrence is \(A_j=a_j xA_{j-1}-b_j A_{j-2}\), \(a_j=(2j+1)/(j+2)\), \(b_j=(j-1)/(j+2)\). The first-return decomposition gives \(A_n=x A_{n-1}-(u^2/4)\sum_{i=0}^N A_i A_{N-i}\), hence \(B_{N,N}=4b_n\) at the nodes. By reflection \(B_{N,N-k-1}=4b_n-B_{N,k}\). It suffices to treat \(0\le k\le (N-1)/2\) with the displayed lower bound and an upper bound separated from \(4b_n\) by an absolute positive constant.

Put \(R_i=A_{N-i}/A_N,\ R_{-1}=0\), \(U_i=\sin((i+1)\phi)/u\). The recurrence advances the vector \((R_i,(xR_i-R_{i-1})/u)\) by a vertical stretch of ratio \(1+3/(N-i)\) followed by the rotation with first row \((x,u)\) and second row \((-u,x)\). Omitting the stretches gives \(U_i\), with the same initial vector of norm \(1/u\). Up to \(i\le N/2\) the product of all stretches is bounded. Propagating each vertical error through the remaining comparison rotations gives
\[
 |R_i|+|U_i|\ll1/u,\qquad
 |R_i-U_i|\ll\frac1{Nu}\sum_{l=0}^{i-1}|\sin((i-l)\phi)|
 \ll\min\{i/(Nu),\,i(i+1)/N\}.                                  \tag{2}
\]

We use \(|A_i|\ll\min(1,(iu)^{-3/2})\) for \(i\ge1\). The integral \(A_i=\mathbb E(x+\mathrm i u(2V-1))^i\), \(V\sim{\rm Beta}(3/2,3/2)\), gives \(|A_i|\le1\). For \(Y=(\sin\phi)^{3/2}A_i(\cos\phi)\) the differential equation is \(Y''+qY=0,\ q=(i+3/2)^2-3/(4\sin^2\phi)\). Its energy \(Y'^2+qY^2\) is increasing up to \(\pi/2\), since its derivative is \(q'Y^2\). At the center this energy is \(O(1/i)\). Indeed the Gegenbauer generating function gives \(|A_{2m}(0)|=(3/2)_m/[m!\binom{2m+2}{2}]\ll(m+1)^{-3/2}\), and \(A'_i(0)=i A_{i-1}(0)\) for odd \(i\). When \(iu\ge2\), \(q\gg i^2\), giving the bound.

First take sequences with \(Nu\to\infty\). In \(B_{N,k}\) replace \(R_i\) by \(U_i\). For \(i\le M/u\) the error costs \(O(M^2/(Nu))\) by (2); the remaining part costs \(O(M^{-1/2})\) by the decay of \(A_i\), for every \(M\ge2\). The replacement error tends uniformly to zero. For \(s=e^{2\mathrm i\phi}\), \(v=1-V+Vs\), we have \(e^{\mathrm i j\phi}A_j=\mathbb E v^j\). Summing a geometric progression gives
\[
 u^2\sum_{i=0}^k A_i U_i=\tfrac12\mathbb E[(1-\Re v^{k+1})/V],
 \qquad \mathbb E(1/V)=4 .                                      \tag{3}
\]
For \((k+1)u\) bounded below by any positive constant the expression stays uniformly inside \((0,4)\). At fixed \(k\) and positive \(u\) this follows from \(|v|<1\) almost surely. When \(u\to0\) and \((k+1)u\to d>0\) finite, \(v^{k+1}\to e^{2\mathrm i d V}\) and the weighted mean has modulus strictly below 4. If \((k+1)u\to\infty\), the expectation of \(v^{k+1}/V\) tends to zero. Indeed remove \(V\in[0,\epsilon]\cup[1-\epsilon,1]\) at a uniformly vanishing cost, then integrate by parts with \(v'=s-1\) in the central integral for an \(O_\epsilon(1/((k+2)u))\) bound.

The case \((k+1)u\to0\) works for both bounded and unbounded \(Nu\). There is a positive absolute lower bound for \(Nu\) at the nodes: when \((N+1)\phi<\pi/2\), every integrand in the real part of the Jacobi integral is positive. Hence \(k=o(N)\). For \(i\le k\), \(U_i=(1+o(1))(i+1)\), (2) gives \(R_i=(1+o(1))(i+1)\), and \(A_i=1+o(1)\) uniformly by the integral. Thus \(B_{N,k}\sim u^2(k+1)(k+2)/2\).

It remains to treat sequences with \(N\phi\to c_*>0\) finite and \(k/N\to a\in(0,1/2]\). Write \(g(v)=2J_1(v)/v\), with \(g(0)=1\), the characteristic function of \(2V-1\). The integral shows \(A_i(\cos\phi)=g(c_*i/N)+o(1)\) uniformly for \(0\le i\le N+1\). At the nodes \(g(c_*)=0\), and \(N A_N=N(A_N-A_{N+1})\to-c_*g'(c_*)\) by inserting \(N(1-x-\mathrm i u(2V-1))\) in the integral. Bessel zeros are simple. A Riemann sum gives
\[
 B_{N,k}\longrightarrow I_{c_*}(ac_*),\qquad
 I_c(T)=\frac{\int_0^T g(y)g(c-y)\,dy}{-g'(c)} .
\]
The strict Bessel inequality below puts this in \((0,4)\). The alternatives give the uniform upper gap from \(4b_n\) by sequential compactness. They also prove (1), since outside the small-angle case the limit or lower limit is positive.

## The Bessel convolution inequality

At every positive zero \(c\) of \(J_1\), \(0<I_c(T)<4\) whenever \(0<T\le c/2\). Write \(h(y)=-g(c-y)/g'(c)\) and \(v(y)=(1-y/c)^{3/2}h(y)\). Then \(v(0)=0,\ v'(0)=1\) and \(v''+[1-3/(4(c-y)^2)]v=0\). Sturm comparison gives \(v(y)>0\) for \(0<y<\pi\) in the domain \(y<c\). The first positive zero of \(J_1\) exceeds \(\pi\) by the same comparison for \(\sqrt y J_1(y)\), starting from its regular zero at zero, or by integrating the Wronskian with \(\sin y\) until the first zero.

On \(0\le y\le c/2\) the sine-kernel Volterra equation gives \(|v(y)|\le e^{3/(4c)}\), \(|v(y)-\sin y|\le e^{3/(4c)}-1\). Convexity and the endpoint values give \((1-y/c)^{-3/2}-1<3.66y/c\) for \(y>0\). Compare with the exactly integrable model
\[
 I^0(T)=\int_0^T g(y)\sin y\,dy
 =2\{1-\cos T\,J_0(T)-\sin T\,J_1(T)\}.
\]
For \(T\ge2\) this lies in \((0.74,3.26)\), since \(J_0^2+J_1^2\) decreases with derivative \(-2J_1^2/y\), and its value at two is less than \(0.63^2\). For \(0\le T\le2\), \(I^0(T)\le I^0(2)<2\), with the endpoint Bessel inequalities checked by the accompanying program. For \(y\ge2\) one has \(|g(y)|\le2y^{-3/2}\): with \(Y=\sqrt y J_1(y)\) and \(q=1-3/(4y^2)\), the increasing energy \(Y'^2+qY^2\) tends to \(2/\pi\) by the [large-argument Bessel asymptotics](https://dlmf.nist.gov/10.17). We also have \(|g|\le1\) by the characteristic-function representation. Thus for \(c\ge320,\ T\le c/2\), using \(e^{3/(4c)}-1\le0.8/c\),
\[
 |I_c(T)-I^0(T)|
 \le \frac{3.66}{c}(2+4\sqrt{c/2})
    +\frac{2^{3/2}\,0.8}{c}(2+2\sqrt2)<0.65.
\]
This proves both bounds for \(T\ge2\) and the upper bound for \(T\le2\). Positivity for \(T\le2\) follows directly from the signs of \(g\) and \(v\).

For \(c<320\), [the companion Arb calculation](verify_prefix_bessel.py) isolates the first 102 positive zeros of \(J_1\) in \(((j+0.15)\pi,(j+0.35)\pi)\) by opposite endpoint signs and 70 bisections per root. The 102nd exceeds 320. There are no missing zeros: each consecutive pair of positive zeros has distance greater than \(\pi\) by Sturm comparison, and two successive certified brackets have total span \(1.2\pi\). For \(0<T\le1\) both factors are positive, and \(h\le(1-1/c)^{-3/2}e^{3/(4c)}<2\), using \(c>3.8\). On \(1\le T\le c/2\) the code integrates \(g(y)g(c-y)\) from zero with composite Simpson panels of width \(1/32\), dividing by \(-g'(c)=-2J_0(c)/c\). For a mesh value \(t\), the absolute quadrature error after normalization is at most \(16t/[180\cdot64^4 |g'(c)|]\). The characteristic-function representation gives \(|g^{(h)}|\le1\) for every \(h\) on the real line, so the fourth derivative of the raw product is bounded by 16. At each checked mesh point from 1 through the first one at or beyond \(c/2\), the resulting enclosure lies in \((1/8,4-1/8)\). Finally \(|I_c'|\le 2^{3/2} e^{3/(4c)}<4\) before \(c/2\), so comparison to the preceding mesh point covers every intervening real argument. The verifier checks 260229 panels using ball arithmetic at 128 bits.

## Arbitrary shorter columns

At the nodes of \(A_{n-1}\) the contribution \(F_*=F_{n,[h]}\) of a full row set has the sign of \(A_n=-b_n A_N\). Indeed its first return is after time \(h\), so \(F_*=-(A_N/4)B_{N,k}\) with \(k=n-h-1\). Put \(D_l=(1+lu)^{-3/2}\) and \(m_k=\min(1,((k+1)u)^2)\). We will prove, uniformly over all node angles and heights,
\[
 |F_*|\gg |A_N|m_k,\qquad
 |F_{n,J}|\le C_1^d |F_*|
 \quad(J\subseteq[h],\ d=h-|J|\ge1).                             \tag{4}
\]
The first assertion is (1). For the second we need the node amplitude
\[
 |A_N|\asymp uD_n .                                                \tag{5}
\]
Apply the same energy \(E=Y'^2+qY^2\) as above to index \(l=N+1\). Throughout the interval from the node to the center, \(lu\ge1\), since \(l\phi\ge\pi/2\) and \(u\ge2\phi/\pi\). Thus \(q\asymp l^2\) there, and \(0\le E'/E\le q'/q\). At the center, the even value and odd derivative formula above give \(E(\pi/2)\asymp1/l\) by Stirling's formula. Therefore \(E(\phi)\asymp1/l\) also. At the node \(Y=0,\ Y'=-l\sqrt u\,A_{l-1}\), by \((1-x^2)A'_l=l(A_{l-1}-xA_l)\); this proves (5). In particular \(|F_*|\gg n^{-3}\), since \(u\gg1/n,\ m_k\ge u^2\) and \(u^3(1+nu)^{-3/2}\gg n^{-3}\).

For any \(0<p<m\), putting \(K=m-p-1\), the unconstrained suffix after first return gives
\[
 |F_{m,[p]}|\ll u^2\min(K+1,1/u)D_m .                            \tag{6}
\]
In fact \(F_{m,[p]}=-(u^2/4)\sum_{i=0}^K A_i A_{m-2-i}\). In the product bound \(D_iD_{m-2-i}\), the larger index supplies a factor \(O(D_m)\). Summing the other factors costs \(O(1/u)\), or \(O(K+1)\) by the trivial bound. We also use \(|R_i|\ll i+1\) for \(0\le i\le N/2\), immediately from (2).

Split the paths for \(J\) by the exact subset of returns through time \(h\). There are at most \(2^d\) subsets. In any one, write \(0=l_0<l_1<\cdots<l_s=l\le h\) for its return times, with \(l=0\) for an empty subset. Each gap \(b=l_i-l_{i-1}\) contributes \(f_1=x\) for \(b=1\) and \(f_b=-(u^2/4)A_{b-2}\) for \(b\ge2\). Thus \(|f_b|\ll u^2 D_b\) for every gap of length at least two. The remaining factor is \(F_{n-l,[h-l]}\) when \(l<h\), and \(A_{n-h}\) when \(l=h\). Among all gaps and the remaining suffix there is a segment of length at least \(n/(s+1)\); its \(D\) factor is at most \((s+1)^{3/2}D_n\). For a unit gap one can include \(D_1\) at constant cost because \(D_1\ge2^{-3/2}\). Constants to the power \(s+1\), and all fixed polynomial factors in \(s+1\), can be absorbed in an absolute constant to the power \(d\) since \(s\le d,\ d\ge1\).

If \(d\ge N/8\), the trivial bound \(|F_{n,J}|\le1\) and \(|F_*|\gg n^{-3}\) prove (4). Indeed on the nonnegative integer heights the step operator \(xI+(\mathrm i u/2)(S+S^*)\), with \(S\) the unilateral shift, has norm at most \(\sqrt{x^2+u^2}=1\). Positive-height conditions insert orthogonal projections. Their path sum is the matrix element from zero to zero. We can now suppose \(d<N/8\).

When \(l<h\) and there is at least one nonunit gap, multiplication of (6) by its gap weights bounds the subset contribution by
\[
 O(C_2^d)\,u^4\min(k+1,1/u)D_n \ll C_2^d uD_n m_k .
\]
The last inequality holds separately for \((k+1)u\le1\) and \((k+1)u\ge1\). If all gaps are unit, then \(l=s\le d\). For \((k+1)u\ge1/16\), (6) bounds the contribution by \(O(C_2^d uD_n)\), which suffices. Otherwise \(k<N/4\) for all sufficiently large \(N\), because \((N+1)u\ge1\). Since \(l<N/8\), \(i+l\le N/2\) for \(i\le k\). In the exact prefix convolution use \(|A_{N-i-l}| \ll(i+l+1)|A_N|\) to obtain a bound \(O(u^2|A_N|(k+1)(k+l+1))\). This is \(O((d+1)|A_N|m_k)\).

When \(l=h\), the remaining factor has modulus \(|A_{n-h}|\ll D_{n-h}\). Two or more nonunit gaps give a bound \(O(C_2^d u^4 D_n)\), which suffices since \(m_k\ge u^2\). For a single nonunit gap and \((k+1)u\ge1/16\), the bound \(O(C_2^d u^2 D_n)\) also suffices. For a single nonunit gap and \((k+1)u<1/16\), write \(e=s-1\) for the number of unit gaps. The one gap of length \(h-e\) contributes \(-(u^2/4)A_{N-(k+e+1)}\). Since \(k+e+1\le N/2\), the subset contribution is \(O(u^2(k+e+2)|A_N|)\), hence \(O((d+2)|A_N|m_k)\). Finally, if all gaps are unit, then \(l=h=s\le d<N/8\), so \((k+1)u\ge1/2\) for large \(n\). The factor \(A_{n-h}\) vanishes for \(h=1\); for \(h\ge2\) its modulus is \(O((h+1)|A_N|)\) by (2). These cases prove (4) after summing return subsets.

Write \(w\) for the number of full-height columns. For a fixed subset of \(t\) shorter columns that can all be occupied, their placement on the first \(t\) rows is admissible, as moving them up preserves membership in the Ferrers shape. The other occupied columns are full-height and to their left, so the full-row count is \(\binom{w}{h-t}\). Choosing \(d\) rows to omit leaves at most \(\binom hd\binom w{h-t-d}\) placements with those same shorter columns, with a negative lower index giving zero. Dividing by the full count bounds the ratio by \(\binom hd[h/(w-h+1)]^d\); the shorter-column weights cancel for each fixed subset of positive weight. By (4) the aggregate modulus of the incomplete contributions, relative to the full-row contribution, is at most \(\exp(C_1h^2/(w-h+1))-1<1\) whenever \(w\ge Ch^2\) for a sufficiently large absolute \(C\). The sum then has sign \(A_n\) at every \(A_{n-1}\) node. At \(x=\pm1\) only the empty placement contributes, with signs \(1,(-1)^n\) at \(+1,-1\), respectively. These signs exhibit \(n\) distinct zeros in \((-1,1)\). The inverse \(t=(x-1)/(x+1)\) puts all of them on the strictly negative axis.
