# An explicit all-height onset

The uniform theorem in [large-rank-theorem.md](large-rank-theorem.md) holds for **every \(n\ge10^{34}\)**. The comparison in Section 1 first gives \(n\ge40000H\); the [sharper short-prefix proof](short-prefix.md) gives **\(n\ge8H\)**. In the bounded-frequency edge regime the proof uses worst-case bounds to match each finite node to a Bessel zero. The independent finite-node enclosure in [finite-certificate.md](finite-certificate.md) covers every \(n\le256\); phase eight covers every \(H\le17\). The [two-flag result](two-flag-theorem.md) adds the entire slice \(H=n-3\).

We retain the notation of the proof. Heights \(H\le17\) have their inherited all-rank proof. For the remaining estimates assume \(H\ge18\). Sections 1 and the short-prefix part of Section 3 prove the independent linear region. Elsewhere \(n\ge10^{34}\).

## 1. Comparison to the fixed-height limit in the linear region

Suppose \(H\le n/8\). Compare the reverse state \(w_j\) of Section 3 of the main proof with the free state \(w^0_j=(\cos j\theta,\sin j\theta)\). A telescoping difference of rotation products has \(j-1\) summands, each with exactly one factor \(\mathrm{Rot}(\theta)\operatorname{diag}(3/(n-k),0)\) and all remaining stretch norms of product at most \((8/7)^3<3/2\). An angular derivative may fall on any of at most \(j\) rotations or the initial unit vector and leaves the corresponding factor norm bound intact. Thus
\[
 \|w_j-w^0_j\|\le6j/n,\qquad
 \|\partial_\theta(w_j-w^0_j)\|\le6j^2/n .
\]
In the region \(1/2\le r\le19/20\), \(u>3/10\), so \(|D_{j,S}(V_j-U_{j-1})/r|\le120j/n\), using \(|D_{j,S}|\le3\). For \(r\le1/2\), \(u\ge\sqrt3/2\) gives \(|V_j-U_{j-1}|\le7j/n\) and \(|(V_j-U_{j-1})'|\le13j^2/n\), with prime now differentiation in \(r\). By (6) below both \(|A_k|,|d_k|\le\min(1,16(1+k)^{-3/2})\). Thus \((k+1)|A_k|,(k+1)|d_k|\le16^{2/3}<7\), and \(|A_k'|\le 7/u<9\). For \(0\le i\le2,\ k=j-i\ge0\), \(j|A_k|\le8\). By the definitions this yields \(j|D_{j,S}|\le24,\ |D'_{j,S}|\le30\). Either \(D_{j,S}\) or \(V_j-U_{j-1}\) is odd: integrate its derivative from 0 to \(r\) to bound the divided product by \(312j/n\). These bounds sum over at most two masks in any quotient; the drift change costs at most \(6H/n\). Hence for \(r\le19/20\)
\[
 |Q_G-Q_G^*|\le\frac{312H(H+1)+6H}{n}
                 \le 331H^2/n .
\]
The lower bounds in Section 2 of the main proof are at least \(H/100\) for \(H\ge18\); the smallest is \(H/14-1\ge H/100\). Thus this region is positive for \(n\ge40000H\). For \(r\ge19/20\) the short-prefix estimate in Section 3 works already at \(n\ge8H\). This proves the linear region and covers all \(H\le10^{18}\) when \(n\ge10^{34}\).

## 2. The center and interior \(r\le19/20,\ H>10^{18}\)

Here \(u>3/10\). For all \(k\ge0\),
\[
 |A_k|,\ |d_k|\le 12(1+ku)^{-3/2}.                                    \tag{6}
\]
For \(ku<2\) use the integral bound 1. Otherwise the continuous Jacobi energy in Section 3 of the main proof is at most \(8/k\) at the center. Indeed \(\binom{2l}l/4^l\le1/\sqrt{l+1}\) by induction, so in even rank the central energy is at most \((2l+3/2)^2/(l+1)^3\le8/k\); in odd rank use \(k^2/(l+1)^3\le8/k\). The potential is at least \(13k^2/16\). Thus \(|Y|\le4k^{-3/2}\), \(|Y'|\le3k^{-1/2}\), giving (6) upon differentiating \(u^{-3/2}Y\).

Through \(j\le n/2+2\) every reverse subproduct has norm at most 10. The angular derivative of an individual rotation times diagonal factor has norm at most the norm of its diagonal. Product differentiation, including \(w_1=(r,u)\), therefore gives \(\|\partial_r w_j\|\le10j/u\). It follows that \(|V_j|\le34,\ |V'_j|\le 500(j+1)\) on this spectral interval. For \(0\le i\le2,\ j\ge i\), (6) gives
\[
 |A_{j-i}|\le500(1+j)^{-3/2},\qquad |A'_{j-i}|\le1700(1+j)^{-1/2}.
\]
Indeed \((1+j)/(1+(j-i)u)\le 3/(3/10)=10\), with the same factor usable for \(d_{j-i}\). The relaxed constants displayed suffice also for \(i=j=0\).

For the first half the \(D\) factors have magnitude at most \(1500(1+j)^{-3/2}\) and derivative at most \(7000(1+j)^{-1/2}\). For the reflected half, each reverse parenthesis of Section 3 has magnitude at most 102 and derivative at most \(3000(l+3)\). Multiplying one differentiated odd factor by the other undifferentiated one, as in that section, bounds every normalized summand in \(C_S\) by \(10^7(1+\min(j,n-j))^{-1/2}\). Hence \(|C_S|\le4\cdot10^7\sqrt H\). The smallest drift is at least \((H-2)/4\), while two combined error sums cost at most \(8\cdot10^7\sqrt H\). The drift is strictly larger for \(H>10^{18}\).

## 3. The upper spectrum \(r\ge19/20\)

If \(H\le n/8\), the reverse product is \(P\le(8/7)^3<3/2\). Here \(u<1/3,\ d<3/7\). Each \(1\) term costs at most \(dP/r<1\). Each \(12\) term costs at most \((d+u/4)P/r<11/12\le1+\alpha y\). Each \(2\) term costs at most \((2d+u/4)P/r<31/18\le\alpha b\). The bounds use \(D_{j,2}=D_{j,1}+rD_{j-1,1}-y A_{j-2}\). The counts of terms are exactly \(H-1,H-2,H-2\) for \(C_1,C_{12},C_2\), so all three quotients are positive.

For \(H>n/8\), first suppose \(nu\ge10^4\). For \(a=1,3/7\), decreasing-sum comparison bounds \(\sum_{k\ge0}\min(a,12(1+ku)^{-3/2})\) by \(a+3\cdot12^{2/3}a^{1/3}/u\), respectively less than \(17/u,13/u\). Thus \(\sum |A_k|<17/u\) and \(\sum_{j\ge1}|D_{j,1}|<13\), from (6) and \(|D_{j,1}|\le du\). On the first half \(u|V_j|\le10\); before division by \(r\), the costs for \(C_1,C_2,C_{12}\) are bounded by \(130/u,303/u,173/u\), respectively. For example the \(yA_{j-2}\) product costs at most \(10\cdot17/4\). In the reflected half the coefficient pair in (3) has norm at most \(1+3/(n-l)<1.1\), so \(|V_l-rV_{l+1}|\le11\). The two-step and \(12\) parentheses are bounded by 25 and 14, respectively. The reflected costs are therefore at most \(187/u,425/u,238/u\). Dividing by \(r\ge19/20\), the largest combined cost (for \(C_1+C_2\)) is at most \(1100/u\le0.11n\). Every drift in (1) is at least \(11(H-2)/12>0.11n\).

## 4. Quantitative transfer at \(nu<10^4,\ H>n/8\)

Set \(\lambda=n\theta,\ \Lambda=2\cdot10^4\). Since \(r\ge19/20\), \(\lambda\le\Lambda\). Uniformly for semicircle variables \(|v|\le1\), \(z=r+iuv\) satisfies \(|z-e^{i\theta v}|\le2\theta^2\) by Taylor's inequality, and both factors have modulus at most 1. Consequently
\[
 |z^j-e^{i\lambda j v/n}| \le 2\Lambda^2/n\le 10^9/n=:e\quad(0\le j\le n).
\]
At the node this implies \(|g(\lambda)|\le e\). It forces \(\lambda>2\), since \(g(s)\ge1-s^2/8\) by the semicircle variance \(1/4\).

We locate a true Bessel zero without assuming that an asymptotic index agrees with a Jacobi index. Write \(Y(s)=s^{3/2}g(s)\) and \(E=Y'^2+(1-3/(4s^2))Y^2\). It is increasing for \(s>0\); \(E(2)>1\) since \(g(2)\ge1/2\). We have \(|Y(\lambda)|\le\Lambda^{3/2}e<1/10\), whence \(|Y'(\lambda)|>0.99\). In particular \(|g'(\lambda)|>10^{-7}\), using
\(\lambda^{3/2}|g'(\lambda)|\ge0.99-(3/2)\sqrt\lambda e\). On the interval of radius \(2\cdot10^7e\) the derivative changes by at most this radius, since \(|g''|\le1\). Moving in the direction which reduces \(|g|\), the intermediate value theorem now gives a zero \(c\) with
\[
 2<c<3\cdot10^4,\qquad |c-\lambda|\le10^{17}/n,\qquad |g'(c)|\ge10^{-8}.
\]

Here are bounds sufficient to transport (5). For \(0\le j\le n\),
\[
 |z^j-e^{icjv/n}|\le 2\cdot10^{17}/n.
\]
Replacing \(j\) on the left by \(j-1\) or \(j-2\), when nonnegative, costs at most another \(2\Lambda/n\) in the comparison using its original frequency \(\lambda\). Also \(n(1-z)=-i\lambda v+O(2\Lambda^2/n)\) and \(|nu-\lambda|\le\Lambda^2/n\); here the big-O constant is 1. In \(nR=r\,\mathbb E[n(1-z)z^{n-1}]\) these estimates give \(|nR+c g'(c)|\le10^{22}/n\). The factor \(r\) costs at most \(n(1-r)\le\Lambda^2/n\) on \(n A_{n-1}\). For the three individual masks \(S=1,2,12\) put \(m=1,2,1\), respectively. The same estimates in \(nD_{j,1}=i n u \mathbb E[vz^{j-1}]\), and then \(D_{j,2}=D_{j,1}+rD_{j-1,1}-yA_{j-2}\) and \(D_{j,12}=D_{j,1}-yA_{j-2}\), give
\[
 |nD_{j,S}A_{n-j}-m c g'(cj/n)g(c(1-j/n))|\le10^{23}/n .
\]
For example each phase discrepancy times \(nu\) costs less than \(10^{22}/n\), each one-step change in \(c g'(cj/n)\) costs at most \(c^2/n\), and \(n|y|\le\Lambda^2/(4n)\).

At the true zero \(c\), \(E(c)=c^3g'(c)^2>1\). Therefore the limiting denominator \(|cg'(c)|>1/\sqrt{3\cdot10^4}>1/200\), and the exact one \(|nR|>1/250\). The limiting numerator is at most \(6\cdot10^4\). The error in each normalized summand is at most \((250\cdot10^{23}+50000\cdot6\cdot10^4\cdot10^{22})/n<4\cdot10^{31}/n\). The limiting normalized integrand on \([0,1]\) has derivative bounded by \(2m c/|g'(c)|\le 1.2\cdot10^{13}\) and modulus at most \(m\cdot10^8\). Consequently right Riemann sums with mesh \(1/n\), including omission of the at most two initial terms, cost less than \(2\cdot10^{13}/n\). In the constant drifts \(|\alpha-2|<6/n,\ |b-1|<1/n,\ |y|<1/n\). With \(h=H/n\) we obtain for \((G,m_G)=(1,1),(2,3),(12,1)\)
\[
 \left|\frac{Q_G}{n}-m_G\frac{L_c(ch)}{c}\right|\le10^{32}/n<1/64 .
\]
The strict Bessel bound gives \(L_c(ch)/c>h/8>1/64\). This completes the effective proof.
