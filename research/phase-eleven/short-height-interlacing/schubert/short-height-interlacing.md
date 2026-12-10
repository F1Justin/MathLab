# Adjacent Schubert ranks for two columns of bounded relative height

**Theorem.** There is an absolute constant \(C\) such that the rank-\(n\) board \(1^p,2^q,H,K\) strictly interlaces its empty-row extension if \(1\le H\le K<n\) and \(n\ge C K^2\). The two rows have simple negative \(Z\)-zeros, and the row difference strictly interlaces the smaller row. The bound is independent of \(p,q\), the column weights, and the first height. In particular the heights may grow with the rank, and each fixed height bound works simultaneously for all weights once the ranks are sufficiently large.

The same argument gives eventual strict interlacing for a finite set of mask groups supported in a fixed prefix, with arbitrary nonnegative group weights, provided each nonempty group has a strictly positive free Jacobi quotient for \(0<x<1\). A group means a sum of fixed positive multiples of nonempty masks. The empty mask has coefficient one and the group weights are shared by the two rows.

## Exact change of phase from one rank to the next

Write \(x=\cos\theta\), \(u=\sin\theta\), \(a=e^{i\theta}\), and \(A_m=P_m^{(1,1)}(x)/(m+1)\). Let \(D_m=uA_m'(x)/m\) and \(U_m=A_m+iD_m\). The normalized Jacobi recurrence and its derivative identity give
\[
 U_{m+1}=a(A_m+i b D_m),\qquad b=\frac m{m+3}.
\]
Indeed \(A_{m+1}=xA_m-bu D_m\) and \(D_{m+1}=(A_m-xA_{m+1})/u\). The amplitude \(U_m\) is nonzero at every angle because the Jacobi roots are simple.

For a fixed height bound \(h\) let \(B_{m,0}=1,\ B_{m,1}=a\), and apply the backward Jacobi recurrence through index \(h\). Then \(A_{m-j}=\Re(U_m\overline{B_{m,j}})\). In the cut expansion for a mask, replace the final factor \(A_{m-j}\) by \(B_{m,j}\), keeping the earlier factors and the cut signs. Denote the resulting amplitude by \(L_{m,J}\). For the weighted row \(F_m\) the exact formula is
\[
 F_m(x)=\Re(U_m\overline{L_m}),\qquad L_m=1+\sum_{J\ne\varnothing}w_J L_{m,J}.
\]
Here \(w_J\) denotes the aggregated nonnegative mask weight. The free amplitude is \(L(\theta)=1+\sum w_J H_J(a^2)\), where \(H_J\) is the [boundary polynomial](../../../priority-frontier/schubert/rook_jacobi.md#boundary-polynomials-for-a-fixed-board-and-an-explicit-mixed-height-theorem). It is obtained by replacing \(B_{m,j}\) by \(a^j\).

Suppose \(F_n(x)=0\) and \(L_n,L_{n+1}\ne0\). Put \(\epsilon=3/(n+3)\), \(q=iD_n/U_n\), and \(\rho=\overline{L_{n+1}}/\overline{L_n}\). The ratio of the two complex values whose real parts define the rows is exactly
\[
 Z=a(1-\epsilon q)\rho .                                           \tag{1}
\]
We have \(0\le\Re q\le1\) and \(|q|\le1\). The factor \(a(1-\epsilon q)\) has modulus at most one because \(A_n\) is real and \(b\le1\). If \(L_n=C_0-iD_0\), the old root equation gives
\[
      \Im q=\frac{C_0 D_0}{C_0^2+D_0^2}.                            \tag{2}
\]
It suffices to prove \(\Im Z>0\) at a possible first common root with \(x\ge0\). The old complex value is then nonzero and purely imaginary, so its product by \(Z\) has nonzero real part.

## Transfer uniform in the weights

Let \(S=\sum_{J\ne\varnothing} w_J\min J\). We use bounds with absolute implicit constants when every mask has at most four marks. This covers \(1^p,2^q,H,K\), since at most two short columns and at most two long columns can be selected. For a general fixed family of groups the constants may depend on that family.

For \(j\le h\), the vector \((B_{m,j},(xB_{m,j}-B_{m,j-1})/u)\) advances by the rotation with rows \((x,u),(-u,x)\), preceded by a stretch by \(1+3/(m-j)\) in the second coordinate. For \(m\ge10h\), the product of stretch norms is bounded by \(\exp(3h/(m-h))\). Its deviation from the unstretched transfer costs \(O(j/m)\). Changing \(m\) by one changes each stretch by \(O(m^{-2})\), so the consecutive transfer difference costs \(O(j/m^2)\). For the first \(k\le3\) derivatives in \(\theta\), each bound acquires at most an additional factor \(O(h^k)\). This follows by differentiating the telescoping product, distributing the \(k\) derivatives among at most \(h\) uniformly bounded rotations, with every stretch independent of \(\theta\). The earlier Jacobi factors in a cut term have \(k\)-th derivative \(O(h^k)\) because \(a^j A_j\), as a polynomial in \(a^2\), has beta-binomial coefficients. Thus the derivative bounds for \(L_n-L,L_{n+1}-L_n\) are \(O(h^{k+1}S/n),O(h^{k+1}S/n^2)\). For the values themselves one can retain the first mark in the transfer estimate.

In a mask with first mark \(t\), the coefficient of \(B_{n,t}\) is \(-A_t\). For a later mark \(j\), the coefficient of \(B_{n,j}\) is \(-F_{j,J_{<j}}\), of modulus \(O(t/j)\). To prove that bound, pair the cut expansions according to whether the first possible cut \(t\) was used. Each pair begins with \(A_v-A_tA_{v-t}\), with \(v\) the first remaining cut or \(j\), followed by Jacobi factors of the other segment lengths. On \(x\ge0\), the semicircle integral gives \(|A_v-A_tA_{v-t}|=O(tu)\) for all \(v\ge t\). For \(v\ge2t\), telescope the recurrence \(A_{i+1}=xA_i-(i/(i+3))uD_i\) from \(v-t\) to \(v\). The [Jacobi envelope](../../../phase-nine/schubert/large-rank-theorem.md#3-growing-heights-outside-the-bounded-index-upper-edge) then gives
\[
 |A_v-A_t A_{v-t}|\ll tu(1+vu)^{-3/2}.
\]
Here the factor \((1-A_t)A_{v-t}\) obeys the same bound. If a later segment has length at least \(j/4\), its Jacobi envelope times \(O(tu)\) is \(O(t/j)\). Otherwise the first segment has \(v\ge j/4\). Use the refined bound for \(v\ge2t\), or the bound 2 when \(j<8t\). Summing the bounded number of paired terms proves the claim. The initial coefficient has the same \(O(t/j)\) bound when \(j=t\). Multiplying by the two unweighted transfer errors and summing gives
\[
  |L_n-L|=O(S/n),\qquad |L_{n+1}-L_n|=O(S/n^2).                     \tag{3}
\]

At \(u=0\) each nonempty amplitude vanishes. Let \(t=\min J\). In the free amplitude, the first-cut contribution \(1-a^t A_t\) equals \(-iut+O(t^2u^2)\) near \(\theta=0\), by Taylor expansion of its beta-binomial generating polynomial at \(a^2=1\). Every later cut coefficient is \(F_{j,J_{<j}}\) at some \(t<j\le h\). The semicircle representation \(A_m=\mathbb E(x+iuV)^m\) bounds \(|A_j-A_t A_{j-t}|\) by \(2t(j-t)u^2\). In fact this difference is the covariance of two powers of \(x+iuV\). Using an independent copy, its modulus is at most half the product of the two Lipschitz constants \(t,j-t\) times \(\mathbb E|iu(V-V')|^2\). The first-cut expansion and \(|A_i|\le1\) now show by induction on the at most four marks that each later cut coefficient is \(O(thu^2)\). Consequently \(H_J(a^2)=-iut+O(thu^2)\).

The real parts of the transfer differences are even in \(\theta\) and vanish at zero, and the imaginary parts are odd. Apply the second and first derivative bounds, respectively, to \(L_n-L\) and to \(L_{n+1}-L_n\). With \(Y=uS\) and \(n\ge h^2\), this gives, uniformly near \(\theta=0\),
\[
\begin{aligned}
C_0&=1+O(huY),&
D_0&=Y[1+O(hu+h^2/n)],\\
\Delta C_0&=O(h^3uY/n^2),&
\Delta D_0&=O(h^2Y/n^2).
\end{aligned}                                                       \tag{4}
\]
The \(\Delta\)'s are differences to rank \(n+1\). For \(u\le u_0=c_0/h\) with a sufficiently small absolute \(c_0>0\), and \(n/h^2\) large, (4) gives \(C_0^2+D_0^2\asymp1+Y^2\). Substitution into (2) and ordinary complex division give
\[
\begin{aligned}
\Im q
  &\le \frac{Y}{1+Y^2}+O\left(hu+\frac{h^2}{n}\frac{Y}{1+Y^2}\right),\\
|\rho-1|&=O(h^2/n^2),\\
|\Im\rho|
  &=O\left(\frac{h^2}{n^2}\frac{Y}{1+Y^2}+\frac{h^3u}{n^2}\right).
\end{aligned}                                                       \tag{5}
\]
For the last line the imaginary numerator is \(\Delta D_0 C_0-\Delta C_0 D_0\). This retains an extra factor near the endpoint even at arbitrarily large total weight.

## Excluding an endpoint collision

Scale all nonempty group weights by a common scalar from zero. At a first loss of strict interlacing, the two rows still have only real roots in \((-1,1)\), with weak alternating order. The endpoint values are fixed and their leading coefficients stay positive. A collision within either row forces a shared root by the weak alternating order. By parity it is enough to consider \(x\ge0\).

At a shared root \(x>0\), the old row has the paired roots \(x,-x\), so its logarithmic derivative at 1 bounds \(2/u^2\). Paths with one up-down pair give
\[
\frac{2}{u^2}\le F_n'(1)=\frac{n(n+3)}4+
  \frac12\sum_{J\ne\varnothing}w_J\,\min J\,(n-\max J)
 \le\frac{n(n+3)}4+\frac{nS}2 .
\]
Set \(T=S/n\) and \(A=1+3/n\). Then \(Y^2\ge8T^2/(A+2T)\). For \(n\ge30\) this gives the uniform bound
\[
\frac{3Y}{nu(1+Y^2)}
 \le\frac{3T(A+2T)}{A+2T+8T^2}\le\frac9{10}.                        \tag{6}
\]
For the second inequality subtract over the common positive denominator. The numerator is at least \(9/10-3T/2+6T^2/5>0\), using \(1\le A\le11/10\).

At the endpoint region \(0<u\le u_0\), let \(Z_0=a(1-\epsilon q)\). Its imaginary part is bounded below by \(bu-\epsilon\Im q\) when \(\Im q\ge0\), and by \(bu\) when \(\Im q<0\). By (5)–(6) it is at least \(bu/10-O(h^2u/n)\). Also (6) makes \(|\Im\rho|=O(h^2u/n)\). Thus \(\Im(Z_0\rho)>0\) as soon as \(n/h^2\) exceeds a sufficiently large constant. The uniform bound in (6) is essential when weights grow enough to move the extreme roots much closer to the endpoint than \(1/n\) in angle.

## The rest of the spectrum

At \(s=-1\), each \(H_J(s)\ge1/2\). In the [boundary walk](../../../priority-frontier/schubert/rook_jacobi.md#boundary-polynomials-for-a-fixed-board-and-an-explicit-mixed-height-theorem) the first step is up, and the probability of ever returning to zero from state 1 is \(1/2\). This follows from the harmonic function \(j\mapsto 1/(j+1)\) by stopping at 0 or \(M\), then sending \(M\) to infinity. In particular, every mask admits the event of no return.

For \(\Re s\le-1/2,\ |s|\le1\), the beta-binomial polynomial \(D_j(s)=\mathbb E(1-T+Ts)^j\) has uniformly bounded derivative, independently of \(j\). Indeed \(|1-T+Ts|^2\le1-3T(1-T)\). In the differentiated expectation the beta density near either endpoint is \(O(t^{1/2})\), so bounding the derivative by \(j\mathbb E|1-T+Ts|^{j-1}\) gives \(O(j^{-1/2})\) for \(j\ge2\). The degree-one case is immediate. Each \(H_J\) with at most four marks is a sum of at most 16 products of at most four such factors. Its derivative is thus absolutely bounded on the same region. Integrating along the chord of length \(2x\) from \(-1\) gives \(\Re H_J(a^2)\ge1/4\) for \(0\le x\le x_0\), with an absolute \(x_0>0\). A general finite family admits an analogous neighborhood by continuity.

For the finite-generator assertion, the rest is a compact interval in \(0<x<1\) once the endpoint region is removed. Positivity of each group's free quotient says that its boundary amplitude has negative imaginary part there. For small \(S\) the constant 1 in \(L\) gives a positive lower bound on \(|L|/(1+S)\). For larger \(S\), use the sum of imaginary parts. In the near-center region use the preceding real-part bound. Equation (3) then yields \(L_n\ne0\), \(\rho=1+O(n^{-2})\) and \(\Im Z>0\) at every remaining angle for sufficiently large rank, including the center \(x=0\).

For the quantitative assertion, let \(h=\max(2,K)\), and define \(s_G\) for a group by summing \(\min J\) over its masks with multiplicities. The free quotient for \(H_G=\sum H_J\) is \(-\Im H_G(a^2)/(xu)\), by the last-mark expansion and the free substitution \(A_{n-j}/A_{n-1}\mapsto\sin(j\theta)/u\). We use the estimates below on \(x\ge x_0,\ u\ge c_0/h\). Short columns of height one or two belong to the short families throughout.

For groups selecting both long columns and a short column, the first mark is at most two. Thus \(s_G=O(KH)\), and \(Q_G^*\gg K\) by the [full free double-column theorem](../../../phase-ten/schubert/free-angular-interpolation.md) and [uniform double-column margin](../../../phase-ten/schubert/iterated-separated-flags.md#a-uniform-double-column-starting-margin). This gives \(uQ_G^*/s_G\gg u/H\gg h^{-2}\).

For the double group with neither short decoration, a stronger margin at small \(u\) follows from the same proof:
\[
 Q_{\varnothing,H,K}^* \gg K\,\min(H^2,u^{-2}).
\]
Indeed a sequence violating the bound would have \(H\to\infty\), because \(Q^*/K\) has the uniform positive lower bound. If \(Hu\to0\), the pairwise lower bound proportional to the first mark gives \(Q^*\gg KH^2\). If \(Hu\to\infty\), the quoted scaled limit is \(u^2Q^*/K\to2\). In the remaining case pass to \(Hu\to X\in(0,\infty)\). For \(Ku\to\infty\), \(u^2Q^*/K\) has the strictly positive prefix integral as limit. For \(Ku\to Y<\infty\), the normalization \(u^3 Q^*\) has the strictly positive triangular limit, and \(u^3 K\min(H^2,u^{-2})\to Y\min(X^2,1)>0\). These cases give the bound. Since \(s_G=O(KH^2)\), it yields \(uQ_G^*/s_G\gg \min(u,1/(H^2u))\gg h^{-2}\).

For single-height groups with a short decoration, the [free single-column bounds](../../../phase-ten/schubert/free-frequency-cutoff.md#a-uniform-lower-bound-for-every-decorated-first-cut) give \(Q_G^*\gg H\), while \(s_G=O(H)\). The three short groups have free quotients \(1,(1+5x^2)/2,1-u^2/2\) and bounded \(s_G\). Both cases give \(uQ_G^*/s_G\gg u\). For the undecorated single group, the [scaled prefix bound](../../../phase-ten/schubert/free-frequency-cutoff.md#the-empty-increment-above-the-center) already gives \(Q_0^*\gg\min(H^2,u^{-2})\) when \(x\ge1/2\). Here \(H=1\) has quotient one. For \(x_0\le x\le1/2\), it suffices to give a fixed positive lower bound. For \(\phi=2\theta\) and \(N=m+1\ge2\), the triangular term in the sine expansion after division by \(xu\) is
\[
 \frac{N-\sin(N\phi)/\sin\phi}{1-\cos\phi}.
\]
Its numerator equals \(\sum_{j=0}^{N-1}[1-\cos((N-1-2j)\phi)]\). Each disjoint adjacent pair contributes at least \(2(1-|\cos\phi|)\). Since \((1-|\cos\phi|)/(1-\cos\phi)\ge x_0^2\), the divided term is at least \(m x_0^2\). The nonnegative mixing weights are \(\delta_m=b_m-2b_{m+1}+b_{m+2}\), where \(b_\ell\) are the [beta-binomial prefix coefficients](../../../phase-nine/schubert/large-rank-theorem.md#2-fixed-heights-and-the-infinite-rank-limit). Their weighted sum telescopes to \(\sum m\delta_m=b_1\ge1/2\). This proves \(Q_0^*\ge x_0^2/2\) on the central interval, where \(u^{-2}\le4/3\). Combining the intervals and using \(s_G=H(H+1)/2\) gives \(u Q_0^*/s_G\gg\min(u,1/(H^2u))\gg h^{-2}\).

Thus on \(x\ge x_0\), \(u\ge c_0/h\), the sum of nonempty groups has negative imaginary part of magnitude \(\gg h^{-2}S\). For small \(S\) the empty term controls the modulus. The same lower bound \(|L|\gg h^{-2}(1+S)\) also holds in the near-center region by its real part. Now (3) gives \(|L_n|\gg h^{-2}(1+S)\) and \(\rho=1+O(h^2/n^2)\) for \(n\ge C h^2\). From (1), \(\Im Z\ge u-O(n^{-1}+h^2/n^2)>0\) on those angles. Together with the endpoint argument this excludes every first collision.

In the original variable the row difference is \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\). The constant and leading coefficients of the two rows are one, so its degree is at most \(n-1\). At each root of \(Z_n\) its value is \(Z_{n+1}(t)/t\), with alternating signs. Thus the row difference has one simple zero in every gap between successive roots of \(Z_n\).
