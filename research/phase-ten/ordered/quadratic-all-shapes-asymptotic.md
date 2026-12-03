# A uniform all-shape asymptotic theorem at threshold two

There exists an integer \(N_0\) such that every \(n\ge N_0\) and **every** \(0<\kappa\le1\) give \(\lfloor n/2\rfloor\) simple negative roots of \(R_{n,2}^{(\kappa)}\). Together with the [common all-row interval](explicit-quadratic-shapes.md) and the known ordered endpoint, the remaining all-row conjecture at threshold two involves only finitely many rows and the bounded open shape range \(1/16<\kappa<1\). This proof is qualitative in the row floor.

More generally set \(U(v)=2(e^v-1-v)/v^2\), \(U(0)=1\). For \(0<a_0\le a\le1\) and \(0<\eta_0\le\eta\le M<\infty\), the coefficient
\[
 P_n(x)=[w^n](1-w-xw^2U(\eta w))^{-a}
\]
has precisely \(\lfloor n/2\rfloor\) simple negative zeros once \(n\) exceeds a common integer depending only on \(a_0,\eta_0,M\). The exponent \(a\) and tail scale \(\eta\) are independent. The proof constructs the entire sequence of separating marks without having to estimate the minimum distance between neighboring row roots.

## The nearest roots of the denominator

Write \(x=-b\eta^2/2\), \(b>0\), and use \(v=\eta w\). The denominator becomes \(D(v)=1-v/\eta+b(e^v-1-v)\). Put
\[
 \alpha=\frac{\eta(b-1)}{\eta b+1},\qquad
 b=\frac{\eta+\alpha}{\eta(1-\alpha)},\qquad
 T(\alpha)=\frac{\eta+\alpha}{1+\eta}e^{-\alpha}.
\]
A zero of \(D\) is characterized by \((v+\alpha)e^{-(v+\alpha)}=T(\alpha)\).
On \((-\eta,1)\), \(T\) increases through \(e^{-1}\) at a unique \(\alpha_0<1-\eta\), has its maximum at \(1-\eta\), and falls to \(e^{-1}\) at \(1\). Indeed its maximum is \(e^{\eta-1}/(1+\eta)>e^{-1}\). The lower crossing is simple and varies continuously with \(\eta>0\). As \(\alpha\) runs from \(\alpha_0\) to \(1\), \(b\) increases strictly to infinity and \(x\) decreases strictly.

For \(\alpha_0<\alpha<1\), \(T>e^{-1}\), and there are no real roots. For any root in the upper half-plane put \(y=\operatorname{Im}v\). Necessarily
\[
 v+\alpha=y\cot y+iy,\qquad
 g(y)=\frac{y}{\sin y}\exp(-y\cot y)=T,\qquad \sin y>0.
\]
The imaginary-axis conditions follow by making the imaginary part of \((v+\alpha)e^{-(v+\alpha)}\) zero and using positivity of its real part. The logarithmic derivative of \(g\) is \(((y\cot y-1)^2+y^2)/y>0\). Exactly one such \(y\) lies in \((0,\pi)\), and each subsequent one has \(y>2\pi\). The positive-real modulus \(s=|v+\alpha|=y/\sin y\ge1\) satisfies
\[
 y^2=s^2-\log^2(s/T),\qquad
 |v|^2=s^2-2\alpha\log(s/T)+\alpha^2 .
\]
Both right sides increase strictly for \(s>1\). For the first use \(\log(s/T)\le1+\log s\le s\); for the second use \(\alpha<1\). Thus the pair with the smallest imaginary parts is exactly the unique pair of nearest zeros. Its real part stays positive. A crossing at \(v=iy\) would force \(\sin y=(1+1/(\eta b))y\), which is impossible, and at \(\alpha_0\) the pair starts at the positive double root \(1-\alpha_0\). Denote the upper member by \(h e^{i\theta}\), \(h>0,\ 0<\theta<\pi/2\).

At the second endpoint put \(d=1-\alpha\). The equations give \(\log(T/e^{-1})=\eta d/(1+\eta)+O(d^2)\), \(\log(g(y)/e^{-1})=y^2/2+O(y^4)\). Thus \(h^2\sim 2\eta d/(1+\eta)\), its real part is \(O(d)\), and \(\theta\to\pi/2\). The estimates are uniform on the stated compact \(\eta\)-range. At \(\alpha_0\) we use \(\theta=0\). The angle is continuous and reaches both endpoints; monotonicity of the angle itself is unnecessary.

Set \(Q_\theta(z)=1-2\cos\theta\,z+z^2\) and
\[
 D(hz)=1-(h/\eta)z+\tfrac12 bh^2 z^2 U(hz)=Q_\theta(z)H(z).
\]
At \(\alpha=1\) take the continuous values \(h=0,\ bh^2/2=1,\ H=1\). The quotient is analytic through the coalescing pair at \(\theta=0\), by Cauchy's integral for division on any circle around the pair with nonvanishing \(Q_\theta\). On some common disk \(|z|\le q_1\) with \(q_1>1\), \(H\) is uniformly bounded and bounded away from zero. To see the gap, on any compact set of parameters away from \(\alpha=1\), any sequence of additional zeros approaching modulus one would converge, after division by the actual pair, to another nearest zero, including at the double endpoint. At \(\alpha_0\) the double root is exactly double because \(D''=be^v\ne0\), and the same two strictly increasing modulus functions separate all other branches. At \(\alpha=1\), the normalized denominator converges locally uniformly to \(1+z^2\). This gives the common gap by compactness. Use the logarithm of \(H\) vanishing at zero, with \(H(0)=1\). It varies continuously on any smaller closed disk, is real at 1, and is uniformly bounded there. The function \(H(1)\) is strictly positive.

## The separating phase outside the coalescing pair

Let \(b_n(a)=(a)_n/n!\), \(\zeta=e^{i\theta}\), \(0<\theta\le\pi/2\), and \(C_n=[z^n]D(hz)^{-a}\) with the continuous convention at \(\alpha=1\). Uniformly in all parameters, for \(n\ge2\),
\[
 C_n=2 b_n(a)|2\sin\theta\,H(\zeta)|^{-a}
 \left[\cos\left(n\theta+a(\theta-\pi/2)+a\,\operatorname{Im}\log H(\zeta)\right)
           +O\left(\frac{1}{n\sin\theta}\right)\right].                 \tag{1}
\]
For \(a<1\) integrate around a fixed circle \(1<q<q_1\) slit radially from each of \(\zeta,\bar\zeta\). The outer circle costs \(O(q^{-n})\) since both denominator factors there have modulus at least \(q-1\), uniformly even at small angles. The contribution from the upper slit is
\[
 \frac{\sin\pi a}{\pi}\,\zeta^{-n}\int_1^{q}
 (t-1)^{-a}t^{-n-1} H(t\zeta)^{-a}(1-te^{2i\theta})^{-a}\,dt .
\]
The lower slit is its conjugate. On \(1\le t\le q\), the derivative in \(t\) of the last two factors is bounded by \(C(2\sin\theta)^{-a}/\sin\theta\), since \(|1-te^{2i\theta}|^2=(t-1)^2+4t\sin^2\theta\). Freeze them at \(t=1\). On \([1,\infty)\) the integral of the first two factors with prefactor equals \(b_n(a)\) by the beta integral; its mean \(t-1\) is \((1-a)/(n+a-1)\). The omitted \(t>q\) part of the frozen integral is exponentially small uniformly for \(a_0\le a<1\), since \(t-1\) is bounded below, and \(b_n(a)\ge a_0/n\). These estimates give (1); at \(a=1\) take the continuous limit, or evaluate the two simple poles directly. The complex power uses the branch continuous from inside the unit disk, with \(\arg(1-e^{2i\theta})=\theta-\pi/2\).

## The first bounded number of separators

For \(x_0\) in any fixed bounded interval and \(\theta=x_0/n\),
\[
 \frac{C_n}{b_n(2a)}
      =H(1)^{-a}\Phi_a(x_0)+o(1),\qquad
 \Phi_a(x_0)=\int_0^1 \cos\big((2v-1)x_0\big)
                  \frac{v^{a-1}(1-v)^{a-1}}{\mathrm B(a,a)}\,dv.         \tag{2}
\]
The error is uniform, including a varying \(H\) in the compact family. For the factor \(Q_\theta^{-a}\) alone the normalized coefficient of degree \(n\) is \(\mathbb E\cos((2J-n)\theta)\), where conditional on the beta \((a,a)\) variable \(v\), \(J\) is binomial \((n,v)\). The beta integral gives coefficient weights \(b_j(a)b_{n-j}(a)/b_n(2a)\), and \(\mathbb E|J/n-v|\le1/(2\sqrt n)\). The same limit holds for each coefficient of degree \(n-k\) normalized by \(b_n(2a)\), with fixed \(k\). The coefficients of \(H^{-a}\) decay uniformly as \(O(q^{-k})\) on a smaller fixed disk. For \(k\le n/2\) the absolute ratio \(b_{n-k}(2a)/b_n(2a)\) is at most two by telescoping when \(2a\le1\), and at most one otherwise. For the remaining \(k\) it is at most \(1+n/(2a_0)+n\), by the same estimate and the \(k=n\) term. These bounds allow summation and give the multiplier \(H(1)^{-a}\) in (2).

For each \(l\ge0\) put \(x_l=(l+1/2)\pi\). Then \((-1)^l\Phi_a(x_l)>0\) for \(0<a\le1\). Indeed set \(y=1-|2v-1|\). Its density is a positive constant times \(k_a(y)=[y(2-y)]^{a-1}\) on \((0,1)\). The signed integral is therefore proportional to \(\int_0^1 k_a(y)\sin(x_l y)\,dy\). The weight is decreasing. Integration by parts against the nonnegative primitive \((1-\cos(x_l y))/x_l\) bounds the integral below by \(k_a(1)/x_l>0\); the product tends to zero at the singular endpoint. For finitely many \(l\) and \(a\in[a_0,1]\), the margin has a positive minimum by continuity.

## Counting every root

Let \(\Psi=n\theta+a(\theta-\pi/2)+a\,\operatorname{Im}\log H(\zeta)\). The difference \(\Psi-n\theta\) is uniformly bounded, by a fixed \(M_0\). Choose a fixed integer \(L\) so large that when \(\Psi=l\pi,\ l>L\), the error in (1) is below \(1/2\); this uses \(n\sin\theta\ge (2/\pi)n\theta\ge(2/\pi)(l\pi-M_0)\). For each sufficiently large \(n\), follow the path in increasing \(\alpha\) to the first angle \(x_0/n\), then the first \(x_1/n\), successively through \(x_L/n\). They exist by continuity and give \(L+1\) alternating signs by (2). At that final small angle \(\operatorname{Im}\log H(\zeta)=O(\theta)\) by the uniform derivative bound and the reality at \(1\). Hence
\[
 \Psi=(L+1/2-a/2)\pi+O((L+1)/n)<(L+1)\pi .
\]
At the other endpoint \(\Psi=n\pi/2\). Along the remaining continuous path take successive first crossings of \((L+1)\pi,\ldots,\lfloor n/2\rfloor\pi\). They give the required strict alternating signs by (1). A possible final endpoint \(\alpha=1\) can be replaced by a finite parameter just below it by continuity. At each interior parameter \(C_n=(h/\eta)^n P_n(-b\eta^2/2)\), and these negative marks occur in decreasing order. The degree bound \(\deg P_n\le\lfloor n/2\rfloor\) completes the count. Taking \(\eta=a=\kappa\) on \([1/16,1]\) and using the all-row theorem below \(1/16\) gives the Gamma assertion.
