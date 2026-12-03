# A finite-rank angular bound for individual mixed row pairs

At a positive Jacobi node set \(r=\cos\theta,\ u=\sin\theta,\ a=H\theta,\ P=(1-K/n)^{-3}\), with \(3\le H\le K<n\). Write \(q^S_{j,k}\) for the contribution of one allowed pair \(j<k\) to the mixed node quotient of the original short mask \(S\). For \(0<a\le1\) the following bounds hold simultaneously in all ranks:
\[
\begin{split}
 q^\varnothing_{j,k}&\ge\frac jr
   \left[(1-a^2/2)(1-a^2/6)-P/2\right],\\
 q^S_{j,k}/m_S&\ge1-5u^2/4-\frac P r(3/7+u/4+a/2)
        \quad(S=\{1\},\{2\},\{1,2\}).
\end{split}
\]
Here \(m_S=1,2,1\) in the displayed order; the combined height-two group is the sum of its admissible original masks. All the same bounds hold for free polynomials with \(P=1\), including at \(r=1\) by continuity.

In particular the following finite-rank domains have explicit strict margins at every actual positive Jacobi node they contain.

| Hypotheses | \(q^\varnothing_{j,k}\) | \(q^S_{j,k}\) |
| --- | --- | --- |
| \(K\le n/5,\ H\theta\le1/10\) | \(>j/64\) | \(>m_S/64\) |
| \(K\le n/16,\ H\theta\le1/2\) | \(>j/5\) | \(>m_S/16\) |
| Free model, \(H\theta\le1/2,\ K\ge H\) | \(>j/4\) | \(>m_S/8\) |

For these rational comparisons use \(u\le a/3,\ r\ge1-a^2/18\). In the first line the empty bracket is at least \((199/200)(599/600)-125/128>1/64\). In the second it is at least \((7/8)(23/24)-(16/15)^3/2>1/5\). Substituting the same bounds into the decorated inequality gives its entries. No assumption on the separation between successive Jacobi nodes is needed.

There is also a conclusion with **no separate rank restriction**: at any positive Jacobi node with \(K\theta\le1/3\), every empty pair exceeds \(j/8\) and every original decorated pair exceeds \(m_S/32\). Indeed the first positive node angle exceeds \(\pi/(n+3/2)\). For a direct comparison put \(M=n+3/2,\ w=(\sin\theta)^{3/2}A_n(\cos\theta)\). Before its first zero and before \(\pi/M\), the derivative of \(w'\sin(M\theta)-Mw\cos(M\theta)\) is \(3w\sin(M\theta)/(4\sin^2\theta)>0\), with limiting value zero for the expression at the origin. A first zero at or before \(\pi/M\) would give a nonpositive value there. Since \(K\ge3\), the assumed \(K\theta\le1/3\) gives \(\theta\le1/9,\ n\theta>\pi-1/6>8/3\); hence \(K/n<1/8\). In the two initial bounds take \(a\le1/3,\ u\le1/9,\ r\ge161/162,\ P\le(8/7)^3\). The empty bracket is at least \((17/18)(53/54)-256/343>1/8\); the decorated bound is at least \(319/324-(8/7)^3(162/161)(3/7+1/36+1/6)>1/32\).

**Proof.** Let \(V_i=A_{n-i}/A_{n-1}\) at the node, and \(w_i=(rV_i-V_{i-1},uV_i)\). Starting at \(w_1=(r,u)\), its exact step is a stretch of its first coordinate by \(1+3/(n-i)\), then rotation by \(\theta\). The product of the stretch factors through \(i=K-1\) is \(n(n+1)(n+2)/[(n-K+1)(n-K+2)(n-K+3)]\le P\). Thus \(u|V_i|\le P\) through \(K\). Whenever \(i\theta\le\pi/2\), the polar angle of \(w_i\) lies between zero and \(i\theta\): a first-quadrant stretch toward the horizontal axis decreases the angle, and the next rotation adds \(\theta\). In particular the first coordinate is nonnegative up to \(j\). The reverse recurrence, viewed as the Chebyshev recurrence with a forcing term, yields exactly
\[
 V_j=U_{j-1}+\sum_{i=1}^{j-1}\frac{3}{n-i}
               (rV_i-V_{i-1})U_{j-i-1}.
\]
All terms in the sum are nonnegative if \(j\theta\le\pi/2\), so \(V_j\ge U_{j-1}\). The free model has the equality \(V_i=U_{i-1}\).

For \(Z=r+\mathrm{i}uX\), where \(X\) has the semicircle distribution of variance \(1/4\), \(A_i=\mathbb E Z^i\). Since \(|Z|\le1\), the difference of powers for independent copies gives \(\operatorname{Var}(Z^j)\le j^2u^2/4\), and \(\operatorname{Var}(Z^{k-j})\le1\). Thus
\[
 |A_k-A_j A_{k-j}|\le ju/2
\]
by Cauchy–Schwarz. The normalized derivative bound \(\|A'_j\|_\infty\le A'_j(1)=j(j+3)/4\) follows from the normalized Jacobi derivative at parameters \((2,2)\). Hence \(A_j\ge1-j(j+3)\theta^2/8\ge1-a^2/2>0\) and \(U_{j-1}/j\ge1-a^2/6\) by \(\sin(j\theta)\ge j\theta-(j\theta)^3/6\). The empty pair quotient is \([A_j V_j+(A_k-A_j A_{k-j})V_k]/r\). Inserting the bounds proves the first line.

For a nonempty mask write \(F_i=D_{i,S}\). Its pair quotient is exactly
\[
 q^S_{j,k}=C_S+\{F_kV_k+F_j(V_j-A_{k-j}V_k)\}/r
\]
with \(C_S=1,\alpha(1-5u^2/4),1-\alpha u^2/4\) and \(\alpha=(2n+1)/(n-1)\in[2,3]\). For each of the three masks \(C_S/m_S\ge1-5u^2/4\), since \(u\le1/3\). Put \(d=\mathbb E|X|=4/(3\pi)<3/7\). The identity \(D_{i,1}=\mathrm{i}u\,\mathbb E[X Z^{i-1}]\) gives \(|D_{i,1}|\le du\); subtracting \(r^{i-1}\) inside that expectation also gives \(|D_{i,1}|\le(i-1)u^2/4\). With \(y=-u^2/4\) the other two masks satisfy \(D_{i,2}=D_{i,1}+rD_{i-1,1}-yA_{i-2}\) and \(D_{i,12}=D_{i,1}-yA_{i-2}\). Thus for each allowed original mask
\[
  |F_j|\le m_S j u^2/4,\qquad
  |F_k|\le m_S u(d+u/4).
\]
Using the reverse norm twice on the \(F_j\) term and once on the \(F_k\) term in the pair quotient proves the second inequality.
