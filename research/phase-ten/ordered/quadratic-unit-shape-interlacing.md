# The full threshold-two interlacing window throughout the unit shape interval at large orders

There is a single \(N\) such that for every \(n\ge N\) and every \(0<\kappa\le1\), rows \(R_{n,2}^{(\kappa)}\) and \(R_{n+s,2}^{(\kappa)}\) have simple, strictly interlacing negative zeros, simultaneously for \(s=1,2\). The orientation is that of the [all-row small-shape theorem](quadratic-interlacing-window.md). The same large-order conclusion holds for the general two-parameter \(P_n\) of the [single-row theorem](quadratic-all-shapes-asymptotic.md) with \(a,\eta\) in any rectangle \([a_0,1]\times[\eta_0,M]\) of positive parameters. The required large-order floor may depend on the rectangle.

We use the single-row proof's common angle \(\theta\), \(\zeta=e^{i\theta}\), \(Q_\theta(z)=1-2z\cos\theta+z^2\), normalized denominator \(Q_\theta H\), and coefficient \(C_m=[z^m]H^{-a}Q_\theta^{-a}\). All row indices are evaluated at the *same* mark and \(\theta,H\). All roots of each physical row occur before its final separating parameter along the real \(\alpha\)-path. In fact the degree is exhausted by roots in the disjoint intervals of the single-row proof. The normalized marks \(\alpha\) increase strictly as physical marks decrease.

## Coalescing denominators

Suppose \(n\theta\to x\in[0,\infty)\), and pass to a convergent subsequence of parameters, with limiting exponent \(a_*\ge a_0\). For \(s=1,2\),
\[
 \frac{n}{H(1)^{-a}}
 \left(\frac{C_{n+s}}{b_{n+s}(2a)}-\frac{C_n}{b_n(2a)}\right)
                 \longrightarrow s x\Phi_{a_*}'(x).                  \tag{1}
\]
Here \(b_n(\lambda)=(\lambda)_n/n!\), and \(\Phi_a\) is the beta Fourier integral in the single-row proof. Write \(Z=2V-1\) with \(V\sim{\rm Beta}(a,a)\), \(u=\cos\theta+i Z\sin\theta\). The normalized coefficient of \(Q_\theta^{-a}\) alone at degree \(m\) is \(\mathbb E u^m\), by the binomial representation. For each fixed shift \(k\ge0\), \(u^{n-k}\to e^{ixZ}\) uniformly as a function of \(Z\in[-1,1]\), while \(n(u^s-1)\to i s x Z\) uniformly. The beta laws vary weakly continuously on the chosen shape interval. This gives the derivative in (1).

To include \(H^{-a}\), write \(e_k=[z^k]H^{-a}=O(q^{-k})\) uniformly at some \(q>1\). For \(k\le n/2\) let \(D_{n,k}=b_{n-k}(2a)/b_n(2a)\), which is bounded by two. Each factor of
\[
 \frac{D_{n+s,k}}{D_{n,k}}=
 \prod_{h=1}^s\frac{1+(2a-1)/(n-k+h)}{1+(2a-1)/(n+h)}
\]
differs from one by \(O(k/n^2)\). At fixed \(k\) also \(D_{n,k}\to1\). In the normalized difference of the two \(k\)-terms, multiplying by \(n\) consequently costs a bounded amount uniformly on \(k\le n/2\), and gives the preceding derivative for each fixed \(k\) after removal of \(e_k\). The rest of the convolution, including the at most two extra terminal coefficients, is \(O(n^2q^{-n/2})\) after that multiplication by the uniform bounds for the ratios in the single-row theorem. Summation recovers \(\sum e_k=H(1)^{-a}\), uniformly bounded away from zero. This proves (1).

If both \(C_n,C_{n+s}\) vanished, the single-row limit and (1) would give \(\Phi_{a_*}(x)=x\Phi_{a_*}'(x)=0\). At \(x=0\) the first assertion fails. At \(x>0\) the beta integral satisfies
\[
 x\Phi_a''+2a\Phi_a'+x\Phi_a=0 .
\]
Integrate the derivative in \(z\in[-1,1]\) of \((1-z^2)^ae^{ixz}\) and use the density proportional to \((1-z^2)^{a-1}\). Uniqueness for the regular differential equation and \(\Phi_a(0)=1\) exclude a common zero. This handles every bounded \(n\theta\).

## Difference of the two cut amplitudes

Suppose \(n\sin\theta\to\infty\). Take \(1<q\) inside the common zero-free disk for \(H\). Set
\[
 F(t)=H(t\zeta)^{-a}(1-te^{2i\theta})^{-a}\quad(1\le t\le q)
\]
and continue it constantly on \(t\ge q\). Write \(M_n=\mathbb E_nF(t)\), where \(\mathbb E_n\) denotes integration against the probability density proportional to \((t-1)^{-a}t^{-n-1}\) on \((1,\infty)\) for \(0<a<1\). At \(a=1\) take the point mass at one. The two-slit formula, including its exponentially small outer circle, gives
\[
 C_n=2b_n(a)\left(\operatorname{Re}(\zeta^{-n}M_n)
               +O(q_2^{-n}(\sin\theta)^{-a})\right)                  \tag{2}
\]
for a smaller fixed \(q_2>1\). Here \(b_n(a)\ge a_0/n\); the constant continuation on the tail changes the formula by an exponentially small amount. Also \(|M_n|\asymp(\sin\theta)^{-a}\) on the indicated sequences, by the single-row argument.

There is an extra power of \(n\) in the difference of two neighboring amplitudes:
\[
                |M_{n+s}-M_n|\le
                   \frac{C(\sin\theta)^{-a}}{n^2\sin\theta}.          \tag{3}
\]
Indeed its numerator before division by \(\mathbb E_n t^{-s}\) is the covariance of \(t^{-s}\) and \(F(t)\). Their Lipschitz constants are at most \(s\) and \(C(\sin\theta)^{-a-1}\), respectively, including the constant extension. For independent copies the absolute covariance is at most the product of the Lipschitz constants times \({\rm Var}_n(t)\). Direct beta integration gives
\[
 \mathbb E_n(t-1)^2=\frac{(1-a)(2-a)}{(n+a-1)(n+a-2)}=O(n^{-2}).
\]
Further \(\mathbb E_n(t^{-s})=b_{n+s}(a)/b_n(a)\) stays bounded away from zero. These estimates also cover \(a=1\). This proves (3).

At a putative common zero, \(\zeta^{-n}M_n\) is purely imaginary up to the exponentially small relative error in (2). Its rotation through \(-s\theta\), equations (2)–(3) at the two degrees, and its modulus lower bound force
\[
        |\sin(s\theta)|\le \frac{C}{n^2\sin\theta}+O(q_2^{-n}).        \tag{4}
\]
For \(s=1\) this contradicts \(n\sin\theta\to\infty\). For \(s=2\) it gives the same contradiction when \(\cos\theta\) stays away from zero.

A physical root approaching \(\theta=\pi/2\) cannot have \(n(\pi/2-\theta)\to0\). For even \(n\), the single-row phase \(\Psi=n\theta+a(\theta-\pi/2)+a\,\operatorname{Im}\log H(\zeta)\) would approach \(n\pi/2\) modulo \(2\pi\) along a parity-fixed subsequence, giving nonzero cosine in the single-row estimate. Here \(H\to1\) at the endpoint; compactness and absence of purely imaginary roots show that \(\theta\to\pi/2\) forces approach to that endpoint. For odd \(n\), every physical row root occurs *before the first* crossing of \(\lfloor n/2\rfloor\pi\) by this continuous phase. The bounded-angle initial separators start with bounded phase, and passing through the successive larger phase values is mandatory by continuity, so that last crossing is indeed the first crossing of its level on the whole path. Thus \(\Psi<\lfloor n/2\rfloor\pi\) at these roots. If \(n(\pi/2-\theta)\to0\), then \(\Psi=n\pi/2+o(1)\), a contradiction. In particular any putative sequence of (4) with \(s=2\) and \(\theta\to\pi/2\) would require \(\cos\theta=O(n^{-2})\), which has just been excluded.

## Transporting the order

The two estimates exclude common negative roots of rows \(n,n+1\) and of rows \(n,n+2\) at all sufficiently large ranks, uniformly on the parameter rectangle, by sequential compactness. The single-row theorem gives fixed degree and simplicity there. Enlarge the rectangle, if necessary, to include \((a,\eta)=(10^{-4},10^{-4})\). At that point both shifts strictly interlace in every row by the explicit small-shape window. Along a path in the rectangle all roots stay simple, finite and negative. Their mutual order can change only at a common root. This gives both shifts and their orientation on the whole rectangle. Taking the diagonal through shape one and adjoining the already proved all-row window below \(10^{-4}\) proves the Gamma assertion.
