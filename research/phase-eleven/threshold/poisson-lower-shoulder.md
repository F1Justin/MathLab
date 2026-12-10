# Closing the slope-one gap below the Poisson center

Use \(P_{n,j}\), \(r=W(n)\) and the centered saddle comparison of [the Poisson center theorem](poisson-center.md). Here suppose \(s=r-j\) satisfies \(s/\sqrt r\to\infty\) and \(s/r\to0\). Let \(A_j(z)=\sum_{1\le a<j}z^a/a!\) and \(B_j(z)=\sum_{a\ge j}z^a/a!\). Define \(\rho>0\) by \(\rho A'_j(\rho)=n\). Let \(L,X_b\) be Poisson(\(\rho\)) variables conditioned respectively on \(1\le L<j\) and \(X_b\ge j\). Put
\[
  \mu=A_j(\rho),\quad m=\mathbb E L,\quad V=\operatorname{Var}L,
  \quad \delta=(\mathbb E X_b-m)/m,\quad Q=\mu V/m^2.
\]

**Theorem.** In the coordinate \(u=\delta B_j(\rho)t/Q\), there are at least \(c Q\) simple nonreal zeros near \(u=-i\pi\) for all sufficiently large pairs. They approach \(\Im u=-\pi\), with local horizontal spacing \(1/Q+o(Q^{-1})\). Here \(Q\sim n/(r s^2)\). Combined with the Poisson center theorem this proves that **every** sequence with \(j/W(n)\to1\) is eventually non-real-rooted. At least one of the two asymptotic descriptions applies along a subsequence of any such sequence, and the two descriptions can coexist in their common range.

## Location and concentration of the unmarked saddle

Write \(J=j-1\). The saddle satisfies \(\rho>r\), since truncating the positive derivative series at \(r\) gives \(r A'_j(r)<r e^r=n\). For any fixed \(a>0\), at \(z=r+a s\) the highest term alone gives
\[
     \log(z A'_j(z))\ge\log(J z^J/J!)=r+a s+O(s^2/r+\log r).
\]
The equality on the right follows from Stirling and \(J=r-s-1\). The error is \(o(s)\), so this exceeds \(\log n=r+\log r\). Hence \(\rho=r+o(s)\). Let \(\tau=1-J/\rho\sim s/r\), so \(J\tau^2\to\infty\).

The unnormalized law of \(Y=J-L\) has weights \((1-\tau)^a\prod_{i=0}^{a-1}(1-i/J)\) for \(0\le a<J\), and zero thereafter. The product differs from one by at most \(a(a-1)/(2J)\). For \(a\ge J\) this bound also applies to the extended zero product for all relevant large \(J\). Summing against the geometric weights shows total variation distance \(O((J\tau^2)^{-1})\) from the geometric law on the nonnegative integers with tail \((1-\tau)^a\). More generally the \(k\)-th moment differs from its geometric counterpart by \(O_k(\tau^{-k}/(J\tau^2))\), using the same bound with the factor \(a^k\), including the normalization error. In particular \(\mathbb E Y\sim\tau^{-1}\) and \(V=\operatorname{Var}Y\sim\tau^{-2}\). Fixed absolute moments of \(Y\), including after multiplication by \(e^{C Y/m}\) for fixed \(C\), are \(O_{C,k}(\tau^{-k})\), since \(m\sim r\) and \(m\tau\sim s\to\infty\).

The probability \(\Pr(\operatorname{Poisson}(\rho)\ge j)\) tends to one by Chebyshev since \(\rho-j\sim s\gg\sqrt\rho\). Thus \(\mathbb E(X_b-\rho)=O(\sqrt\rho)=o(s)\). Also \(\mathbb E Y=O(r/s)=o(s)\). Consequently \(\delta\sim s/r\) and, from \(\mu m=n\), \(Q\sim n/(r s^2)\). Define \(\varepsilon=Q/(\mu\delta)\sim r/s^3\to0\).

## The centered expansion

Set \(z=\rho e^{v/m}\), and let \(c(u)=-\log(1+\varepsilon u)\) as in the center theorem. Relative to a common normalization the coefficient integral has exponent
\[
 S(v,u)=\mu\left[(1+\varepsilon u)\frac{A_j(z)}{\mu}-1-v
   +\varepsilon u\left(\frac{B_j(z)}{B_j(\rho)}-\frac{A_j(z)}{\mu}\right)\right].
\]
The two normalized sums are the transforms \(\mathbb E e^{vL/m}\) and \(\mathbb E e^{vX_b/m}\). For every fixed \(C>0\) the exponentially weighted third centered moment of \(L/m\) is \(O_C(s^{-3})\), by the geometric estimate. The exponentially weighted second centered moment of the unmarked law is \(O_C(s^{-2})\), and that of \((X_b-m)/m\), centered here at \(m\) rather than at its own mean, is \(O_C(\delta^2+1/r)\). The latter estimate follows by the Poisson moment estimate from the center theorem and \(|\rho-m|/m=O(\delta)\). Both second-moment bounds are \(o(\delta)\). Taylor expansion therefore gives
\[
 \frac{A_j(z)}\mu=e^v\left[1+\frac{V}{2m^2}v^2+o(V/m^2)\right],
 \quad \frac{B_j(z)}{B_j(\rho)}-\frac{A_j(z)}\mu
             =e^v[\delta v+o(\delta)|v|^2].                            \tag{1}
\]
The first expansion is on compacts, and the second is an absolute remainder bound for all bounded real parts, by the same integral Taylor estimate as in the center theorem. Periodicity of \(\exp S\) with period \(2\pi i m\) allows recentering to \(v=c(u)+w\). Using \(\mu\varepsilon\delta=Q\), equation (1) gives exactly the shared expansion
\[
 S(c(u)+w,u)+\mu c(u)=\mu(e^w-w-1)+Q e^w(w^2/2+u w)+o(Q).
                                                                    \tag{2}
\]

## Uniform loss away from the centers

For the unmarked law and any tilt by \(\exp(\Re(c)(L-m)/m)\), let \(\chi(\theta)\) be its characteristic function. Then
\[
                     1-|\chi(\theta)|\gg\min(\theta^2/\tau^2,1)
                            \quad (|\theta|\le\pi).                    \tag{3}
\]
Indeed the tilt replaces \(\rho\) by \(\rho e^{\Re(c)/m}\) and changes \(\tau\) by \(o(\tau)\), so the same geometric estimates apply uniformly. When \(|\theta|\ge \tau/2\), the geometric characteristic function has modulus \(\tau/|1-(1-\tau)e^{i\theta}|\) bounded away from one, and the total variation error is \(o(1)\). When \(|\theta|\le\tau/2\), two independent copies of the deficit have probabilities bounded below of falling respectively in \([0,1/(4\tau)]\) and \([1/(2\tau),3/(4\tau)]\), again from the geometric comparison. Their difference there has size comparable to \(1/\tau\). Apply \(1-|\chi|^2=\mathbb E[1-\cos(\theta(Y-Y'))]\) on this event and divide by \(1+|\chi|\). This proves (3), including the seam by periodicity.

On the recentered contour let \(w=i y\), \(|y|\le\pi m\), \(u\) in a fixed disk. After removing \(-\mu c(u)\) the bound for the first term of the exponent uses
\[
 \left|(1+\varepsilon u)A_j(z)/\mu\right|
 =\mathbb E e^{\Re(c)(L-m)/m}\cdot
               |\chi((y+\Im c)/m)| .
\]
The first factor is \(1+O(|c|^2/s^2)\) by centering and the second moment bound. For \(H\le |y|\le s\), (3) therefore costs at least \(c_1 Q y^2\) for suitable fixed positive \(c_1\) and large pairs. The marked difference in (1) costs at most \(O(Q|y|)+o(Qy^2)\). For \(|y|\ge s\), (3) loses a fixed positive fraction of \(\mu\); the marked term has magnitude \(O(\mu\varepsilon)=o(\mu)\) by the tilted moment bounds. This proves the same tail condition as for the center, with \(H\) large and fixed. Apply the two-saddle and Rouché step of the [center proof](poisson-center.md#counting-the-zeros) to (2).

Finally, suppose a sequence with \(j/r\to1\) had infinitely many real-rooted rows. On those rows either \((r-j)/\sqrt r\) stays bounded above along a subsequence, or it tends to infinity along a subsequence. In the first case the center theorem applies. For bounded \(|j-r|/\sqrt r\) this follows directly from the Poisson local limit estimate, and if \((j-r)/\sqrt r\to+\infty\), then \(r p_{j-1}/p=\mathbb E[X-r\mid X\ge j]\ge j-r\to\infty\). The second case is the result proved here. Both exclude that sequence of real-rooted rows.
