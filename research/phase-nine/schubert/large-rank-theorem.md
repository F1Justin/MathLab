# A uniform large-rank theorem for decorated Schubert columns

**Theorem.** There is an absolute integer \(N\) such that for every \(n\ge N\), every \(1\le H<n\), every \(p,q\ge0\), and all finite nonnegative column weights, the transformed Motzkin–rook polynomial of \(1^p,2^q,H\) has \(n\) distinct zeros in \((-1,1)\). The corresponding \(Z\)-polynomial has \(n\) simple negative zeros. For at least one positive weight the positive transformed roots lie strictly outward of the positive Jacobi nodes, one in each gap up to the endpoint 1. The same conclusion holds for any nonnegative nonincreasing row profile in place of the last column, by Abel summation.

The quantifier \(N\) is independent of all the heights and weights. The [quantitative proof](effective-onset.md) gives \(N=10^{34}\) and the [short-prefix proof](short-prefix.md) covers every \(n\ge8H\). An [integer certificate](finite-certificate.md) covers all heights through rank 256. The phase-eight theorem covered \(H\le17\) in every rank. The prior fixed-cut localization for unit long-column weight left the upper-edge regimes open. The new analytic ingredient is the strictly positive *decorated* Bessel prefix in Section 4. The proof also handles independent unbounded finite weights and a moving cut simultaneously.

## 1. Node quotients

Use \(A_j=P_j^{(1,1)}/(j+1)\). At a positive root \(r=\cos\theta\) of \(A_n\), write \(u=\sin\theta\), \(y=-u^2/4\), \(b=r^2+y\), \(\alpha=(2n+1)/(n-1)\), and \(V_j=A_{n-j}/A_{n-1}\). All Jacobi values in the proof are at \(r\) unless indicated. \(V_0=0,V_1=1\). Extend \(V_j\) to polynomials off the nodes by the backward recurrence below. Write
\[
D_{j,1}=A_j-rA_{j-1},\quad D_{j,2}=A_j-b A_{j-2},\quad
D_{j,12}=A_j-rA_{j-1}-yA_{j-2}.
\]
Let \(C_S=\sum_{\max S<j\le H}D_{j,S}V_j/r\). The three decorated coefficients of the long column, after division by \(-rA_{n-1}\), are
\[
 Q_1=H-1+C_1,\quad Q_2=H-1+(H-2)\alpha b+C_1+C_2,\quad
 Q_{12}=(H-2)(1+\alpha y)+C_{12}.                                      \tag{1}
\]
Here \(Q_2\) groups short row choices 1 and 2 for the same height-two column, and \(Q_{12}\) corresponds to using two short columns. These are the exact phase-eight rook group identities. The fourth long-column coefficient \(Q_0=\sum_{j=1}^H A_j V_j/r\) is strictly positive in every rank by the existing Jacobi prefix theorem. The three short-column groups have positive quotients \(1,1+\alpha b,1+\alpha y\) for \(n\ge4\). Thus it suffices to rule out a sequence \(n\to\infty\) on which one of (1) fails at some node. Heights at most 17 already have their all-rank theorem (at the smallest heights identically absent groups are omitted). We assume \(H\ge18\). At positive weights the node sign is then \(-\mathrm{sgn}\,A'_n(r)\), since \(A_{n-1}(r)=u^2 A_n'(r)/n\). \(F(1)=1\); alternating signs and parity exhaust the degree. When all weights vanish \(F=A_n\). The change \(t=(x-1)/(x+1)\) gives the asserted \(Z\)-zeros.

## 2. Fixed heights and the infinite-rank limit

For fixed \(H\), \(V_j\to U_{j-1}(r)=\sin(j\theta)/u\) coefficientwise for \(1\le j\le H\), by
\[
 V_{j+1}=r V_j+(1+3/(n-j))(rV_j-V_{j-1}).
\]
The removable quotients by \(r\) are polynomials by parity. Their convergence is uniform on \([0,1]\). A star denotes the limiting expression, with \(\alpha=2\).

Let \(v\) have semicircular density \(2\sqrt{1-v^2}/\pi\) on \([-1,1]\), put \(t=(1+v)/2\), \(\phi=2\theta\), \(z=e^{i\phi}\), and \(w=1-t+tz\). The integral \(A_j=\mathbb E(r+iuv)^j\) gives \(e^{ij\theta}A_j=\mathbb Ew^j\). Write \(d=\mathbb E|v|=4/(3\pi)<3/7\). A geometric sum gives
\[
 C_1^*=\frac{\Im\,\mathbb E[(2t-1)(w^H-1)/t]}{\sin\phi},
 \qquad |C_1^*|\le dH.                                                   \tag{2}
\]
Indeed \(e^{ij\theta}D_{j,1}=(z-1)\mathbb E[(2t-1)w^{j-1}]/2\), and the missing \(j=1\) adds zero. In \(w^H\), conditionally binomial coefficients in powers of \(z\) are nonnegative with mean exponent \(Ht\). The estimate \(|\sin(l\phi)|\le l\sin\phi\) proves (2).

Set \(D^*=\sum_{j=2}^H A_{j-2}U_{j-1}/r\). We need \(Q_0^*,D^*\ge0\) and \(u^2D^*\le5\), including the limits at both endpoints. Here are the sine-sum details. In \(\sum_{a=0}^M\mathbb E w^a=\sum_l b_l z^l\) the \(b_l\) decrease and are discretely convex, extended by zero beyond \(M\). The tail identity
\[
 b_l=\mathbb E[\Pr(\operatorname{Bin}(M+1,t)\ge l+1\mid t)/t]
\]
follows by summing the coefficients of \((1-w^{M+1})/(1-w)\). It gives
\(b_l-b_{l+1}=(M+1)\mathbb E[\Pr(\operatorname{Bin}(M,t)=l\mid t)]/(l+1)\).
For \(t\sim{\rm Beta}(3/2,3/2)\) the ratio of consecutive nonzero differences is
\((l+3/2)(M-l)/[(l+2)(M-l+1/2)]<1\).
Also \(b_0<\mathbb E(1/t)=4\) and \(b_0-b_1=(M+1)\mathbb E(1-t)^M\le1\), the last bound following by the successive beta-moment ratio. For any such convex decreasing sine coefficients \((a_l)_{l\ge1}\), the sine sum is a nonnegative mixture of
\[
 \sum_{l=1}^m(m+1-l)\sin(l\phi)
 =\frac{(m+1)\sin\phi-\sin((m+1)\phi)}{2(1-\cos\phi)}
 \in[0,(m+1)\cot(\phi/2)] .
\]
The mixing weights are \(a_m-2a_{m+1}+a_{m+2}\), whose \((m+1)\)-weighted sum is \(2a_1-a_2\). Dividing the sine sum by \(ru\) yields \(Q_0^*\) with \(M=H,a_l=b_l\), and \(D^*\) with \(M=H-2,a_l=b_{l-1}\). Thus \(u^2D^*\le2b_0-b_1<5\).

In (1), \(C_{12}^*=C_1^*-yD^*\), as the inserted \(j=2\) terms cancel. Both \(Q_1^*,Q_{12}^*\) are positive; for the latter use \((H-2)/2-dH>0\) at every \(H\ge18\). Also \(C_2^*=Q_0^*-1-bD^*\). For \(b\le0\), \(Q_2^*\ge(H-2)/2-dH>0\). For \(0<b\le1/4\), \(u^2\ge3/5\) gives \(Q_2^*\ge H-2-dH-25/12>0\). For \(b>1/4\) use instead
\[
 C_2^*=C_1^*+E-yD^*,\qquad E=\sum_{j=2}^H D_{j-1,1}U_{j-1},
 \quad |E|\le d(H-1),
\]
where \(D_{1,1}=0\). The bound follows from \(|D_{i,1}|\le ud\). Now \(Q_2^*>(H-1)+(H-2)/2-2dH-d(H-1)>0\) for \(H\ge18\). These strict uniform margins exclude a bounded-height counterexample subsequence.

## 3. Growing heights outside the bounded-index upper edge

Put
\[
 w_j=(rV_j-V_{j-1},uV_j),\qquad
 w_{j+1}=\mathrm{Rot}(\theta)\operatorname{diag}(1+3/(n-j),1)w_j .
\]
The initial vector \(w_1=(r,u)\) has norm 1. Every subproduct through \(j\le n/2+2\) is bounded by an absolute constant, since
\(\prod_{k=1}^{j-1}(1+3/(n-k))=n(n+1)(n+2)/[(n-j+1)(n-j+2)(n-j+3)]\).
In particular \(|V_j|=O(1/u)\) in that range. Also
\[
 V_l-rV_{l+1}=u^2V_l-r(1+3/(n-l))(rV_l-V_{l-1})=O(1).                 \tag{3}
\]

We use \(|A_k|+|d_k|\ll(1+ku)^{-3/2}\), with \(d_k=uA_k'/k\) and \(d_0=0\). For \(ku<2\) the semicircle integral and its angular derivative give absolute bounds 1 on both factors. For \(ku\ge2\), put \(Y=u^{3/2}A_k(\cos\theta)\), \(M=k+3/2\). The Jacobi equation gives \(Y''+[M^2-3/(4u^2)]Y=0\). Its energy \(Y'^2+[M^2-3/(4u^2)]Y^2\) is nondecreasing to \(\pi/2\), where it is \(O(1/k)\) from the central values \(A_{2l}(0)=(-1)^l\binom{2l}l/[4^l(l+1)]\), \(A'_{2l+1}(0)=(2l+1)A_{2l}(0)\). The potential is comparable to \(k^2\). Bounding \(Y,Y'\) and differentiating \(A_k=u^{-3/2}Y\) proves the claimed estimate.

For \(j\le n/2\), \(D_{j,1}=-u (j-1)d_{j-1}/(j+2)\) by the Jacobi recurrence. Also \(D_{j,2}=D_{j,1}+rD_{j-1,1}-y A_{j-2}\). Consequently \(|D_{j,S}V_j|\ll(1+ju)^{-3/2}\) for all three masks. If \(j>n/2\), set \(l=n-j\). Exactly at nodes,
\[
 D_{j,1}V_j=A_l(V_l-rV_{l+1}),\qquad
 D_{j,2}V_j=A_l(V_l-bV_{l+2}),\qquad
 D_{j,12}V_j=A_l(V_l-rV_{l+1}-yV_{l+2}).
\]
The parentheses are bounded by (3), applied at \(l,l+1\), and by \(|yV_{l+2}|=O(u)\). Thus each reflected product is \(O((1+lu)^{-3/2})\). Summing the two half ranges gives
\[
 |C_S|\ll 1/(ru).                                                       \tag{4}
\]

When \(0<r\le r_*<1\) we also have \(|C_S|\ll_{r_*}\sqrt H\), including nodes approaching zero. To justify division by \(r\), every forward polynomial \(A_{j-i}\), \(0\le i\le2\), and each \(D_{j,S}\) is \(O_{r_*}((1+j)^{-3/2})\), with derivative \(O_{r_*}((1+j)^{-1/2})\). For \(A\) this follows directly from \(d_k\); for \(D\) differentiate its definition as a fixed combination of \(A\)'s. The reverse \(V_j\) is \(O_{r_*}(1)\) with derivative \(O_{r_*}(1+j)\) on the half range, by differentiating the product of bounded partial transfers, whose individual matrix derivatives are bounded there. In the first half either the \(D_{j,S}\) or \(V_j\) factor is odd. Integrate its derivative from 0 to \(r\). In the reflected half apply the same argument to \(A_l\) and its reverse parenthesis, one of which is odd. Each term divided by \(r\) is thus \(O_{r_*}((1+\min(j,n-j))^{-1/2})\). If \(H\le n/2\) the sum is \(O(\sqrt H)\); otherwise it is \(O(\sqrt n)=O(\sqrt H)\). For \(H\to\infty\), the positive drift terms in (1) dominate, since \(1+\alpha b,1+\alpha y\ge1/4\).

It remains to consider sequences \(r\to1\). If \(H\le n/8\), the transfer norm is at most \(P=(8/7)^3\) up to the cut. Since \(|D_{j,1}|\le du\), we have \(|D_{j,1}V_j/r|\le dP/r\). The \(12\) product has an additional \(O(u)\), and the sum of the \(1,2\) products is bounded by \(3dP/r+O(u)\). Here \(dP<2/3\), whereas the linear drifts per index tend to \(1,1,3\), respectively. This excludes a failure along a growing-height subsequence with \(H\le n/8\). If \(H>n/8\) and \(nu\to\infty\), (4) is \(o(H)\). This leaves \(H/n\to h\in[1/8,1]\) and bounded \(n\theta\).

## 4. A Bessel prefix inequality

Let \(g(x)=2J_1(x)/x=\mathbb E e^{ixv}\), with \(g(0)=1\). For every positive zero \(c\) of \(J_1\) and \(0<T\le c\),
\[
 L_c(T):=T-\int_0^T \frac{g'(y)g(c-y)}{g'(c)}\,dy > T/8 .              \tag{5}
\]

For \(c\ge160\) a direct bound gives \(L_c(T)>T/4\). On \(0\le y\le c/2\), set \(V(y)=(1-y/c)^{3/2}g(c-y)/[-g'(c)]\). Then \(V(0)=0,V'(0)=1\), \(V''+[1-3/(4(c-y)^2)]V=0\). Variation of constants from unit rotations and Gronwall give
\(\|(V,V')\|\le\exp(3/(4c))\). It follows that on this half interval
\[
 |g(c-y)/g'(c)|,\ |g'(c-y)/g'(c)|
 \ \le\ 2^{3/2}(1+3/c)e^{3/(4c)}<3.
\]
On \(0\le y\le c/4\) the bound for the first ratio improves to \((4/3)^{3/2}e^{3/(4c)}\); multiplying by \(|g'(y)|\le d\) gives \(<3/4\). To cover \(T\ge c/4\) use \(\int_0^\infty |g|<5\) and \(\int_0^\infty |g'|<5\). Indeed \(|g|\le1,\ |g'|\le d\), while \(|g(y)|\le2y^{-3/2}\) for \(y\ge2\) and \(|g'(y)|=2|J_2(y)|/y\le3y^{-3/2}\) for \(y\ge3\). The latter envelopes follow by applying the increasing energy of \(\sqrt y J_\nu(y)\) to the potential \(1-(\nu^2-1/4)/y^2\), for \(\nu=1,2\); the energy tends to \(2/\pi\) by the Bessel asymptotic and its derivative. Split the integral in (5) at \(c/2\), reflecting the upper part, to bound its absolute value by 30. Since \(T\ge c/4\ge40\), this supplies the claim. [Bessel asymptotics, NIST DLMF §10.17](https://dlmf.nist.gov/10.17)

For \(c<160\), `check_bessel.py` verifies (5) by directed Arb arithmetic. For each \(k=1,\ldots,51\) it tests opposite signs at \((k+0.15)\pi,(k+0.35)\pi\) and bisects 75 times. The 51st zero exceeds 160. No zero is missed: Sturm comparison of \(\sqrt x J_1(x)\) with \(\sin x\) puts the first zero after \(\pi\) and spaces successive ones by more than \(\pi\) (equivalently integrate the Dirichlet energy on consecutive zeros, including 0). The outer span of two consecutive brackets is \(1.2\pi<2\pi\).

On panels of width \(h=1/64\), Simpson quadrature estimates \(\int_0^a g'(y)g(c-y)\,dy\) with absolute error at most \(16a h^4/2880\), since every derivative of \(g\) has absolute value at most 1 by the integral representation. For the entire following panel \([a,a+h]\) the absolute normalized integrand is bounded by \((|g'(a)|+h)(|g(c-a)|+h)/|g'(c)|\). At \(a=0\) the verifier proves that this is less than \(7/8\). At every later point it verifies that its certified lower bound for \(L_c(a)-a/8\) stays positive even after adding the smaller of zero and the maximum possible one-panel downward change. This also covers the terminal partial panel. The 50 roots require 258861 panels. The output record is `bessel-result.json`.

## 5. Transfer from the continuous edge to the polynomial

Suppose \(n\theta\to c<\infty\) along the remaining subsequence. The semicircle integral gives \(A_j=g(cj/n)+o(1)\) uniformly for \(0\le j\le n\), since \((r+iuv)^j=e^{icvj/n}+o(1)\) uniformly also in \(|v|\le1\). Therefore \(g(c)=0\), excluding \(c=0\). At the nodes use the difference, not a first-order expansion with an unspecified rate:
\[
 n A_{n-1}=n(A_{n-1}-A_n)=
 \mathbb E[n(1-r-iuv)(r+iuv)^{n-1}]\longrightarrow -c g'(c)\ne0 .
\]
Similarly, \(nD_{j,1}=n i u\,\mathbb E[v(r+iuv)^{j-1}]\to c g'(cj/n)\) uniformly in \(j\) in the sense that the maximum difference tends to zero. The two-step identity in Section 3 gives \(nD_{j,2}=2c g'(cj/n)+o(1)\); \(nD_{j,12}=c g'(cj/n)+o(1)\). Riemann summation in (1) gives
\[
 n^{-1}(Q_1,Q_2,Q_{12})\longrightarrow
 (1,3,1)\,\frac{L_c(ch)}{c}.
\]
The factor is strictly greater than \(h/8\) by (5). This excludes the last possible subsequence and proves the uniform-in-height theorem.

## Remaining finite-rank problem

Every possible exception is confined to \(257\le n<\min(10^{34},8H)\), \(H\ge129\) and \(n-1-H>n/10\), using the [long-prefix and finite-height proofs](last-tenth.md). The finite region is far too large to enumerate with the supplied node verifier. A sharper direct transfer using the actual position of each Jacobi node could replace the worst-case estimates in the quantitative proof.
