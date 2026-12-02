# One exceptional column at any intermediate terminal height

There is \(d_0\) such that for every fixed integer \(d\ge d_0\) there is \(N_d\) with the following property. For every \(n\ge N_d\), allow arbitrarily many physical long columns of height \(n-1-d\), at most one exceptional column of any integer height \(n-1-f\) with \(0\le f\le d\), and arbitrary numbers of short columns of heights 1 and 2. Every assignment of finite nonnegative column weights gives \(n\) simple negative roots. All four present signed groups have their strict outward signs at every positive true node, for every feasible selection count. The rank floor is independent of \(f\), the multiplicities, and the weights. The existing [finite profiles](terminal-cardinality-certificate.md) also handle all integers \(0\le d\le8\), with no one-exception restriction in those nine heights. The new proof gives an existential \(d_0\).

Put \(z(s)=e^{is}g(s)\), \(g(s)=2J_1(s)/s\), \(Z(X)=\int_0^X z(s)\,ds=C(X)+iS(X)\). For \(0\le x\le X\) define the continuous average
\[
 A(x,X)=\int_0^1 z(x+t(X-x))Z((1-t)(X-x))\,dt .
\]
In particular \(A(X,X)=0\). The three inequalities are
\[
       C(X)-\Re A(x,X)>0,\qquad 0<S(X)-\Im A(x,X)<4.                 \tag{1}
\]
The only range requiring a numerical certificate is \(1\le X\le64\).

## The two analytic ends

On \(0<X\le1\), \(|A|\le(X-x)/2\), \(C(X)\ge(1-X^2/8)\sin X> X/2\) and \(S(X)\le X^2/2\). Positivity of the imaginary difference follows from
\[
 S(X)\ge (1-X^2/8)(1-X^2/6)X^2/2,\qquad
 \Im A\le \int_x^X \frac{t-x}{X-x}\,t\,dt\le X^2/3 .
\]
The first follows from the semicircle variance and the sine series. The second uses \(|g|\le1,\ \sin t\le t\) and \((t-x)/(X-x)\le t/X\), with value zero on the diagonal. The difference is at least \(X^2/32\).

For \(X\ge64\) one has \(C(X)\ge1/\sqrt X\) and \(D(t)=(J_0^2+J_1^2)^{1/2}\le1.1/\sqrt t\) for \(t\ge3\). To see both, put \(h_\nu(t)=\sqrt{\pi t/2}J_\nu(t)\) for \(\nu=0,1\). The Bessel equation and its leading oscillatory normalization give the integral equation from \(+\infty\) with kernel bounded by \(|4\nu^2-1|/(4s^2)\). Iterating it gives
\[
 |h_\nu(t)-\cos(t-\nu\pi/2-\pi/4)|\le
                       \exp(|4\nu^2-1|/(4t))-1 .
\]
The norm of the two cosine coordinates is one. For \(t\ge3\) the two errors are bounded by \(0.09,0.29\), giving \(D\le\sqrt{2/\pi}(1+\sqrt{0.09^2+0.29^2})/\sqrt t<1.1/\sqrt t\). At \(t\ge64\) they are below \(0.005,0.012\), so \(C(t)=2(J_0\sin t-J_1\cos t)\ge2\sqrt{2/\pi}(1/\sqrt2-0.017)/\sqrt t>1/\sqrt t\). For the oscillatory normalization in this argument, the integer-order Fourier integral is \(i^{-\nu}\pi^{-1}\int_0^\pi e^{it\cos s}\cos(\nu s)\,ds\). Near either endpoint substitute \(v=1\mp\cos s\). The resulting density is its endpoint sign times \(1/\sqrt{2v}+O(\sqrt v)\), with the derivative of the remainder \(O(v^{-1/2})\). A smooth partition, one integration by parts, and \(\int_0^\infty e^{-itv}v^{-1/2}\,dv=e^{-i\pi/4}\sqrt{\pi/t}\) give \(h_\nu(t)-\cos(t-\nu\pi/2-\pi/4)=o(1)\). Multiplying the integrand by \(i\cos s\) gives the companion derivative normalization. These give the terminal conditions for the integral equation without using an estimated asymptotic remainder.

Use \(|Z(t)|\le\pi\): for \(t\le\pi\) integrate \(|z|\le1\), and for \(t\ge\pi\) the identity \(Z(t)=2i-2e^{it}(J_1(t)+iJ_0(t))\) and \(D(t)\le1/2\) from the [one-ceiling proof](one-exceptional-full-height.md) suffice. Also \(S(t)\le3\) everywhere. On \([0,\pi]\) it increases by positivity of \(g\), and \(S(\pi)=2(1+J_0(\pi))<2\), since \(J_0'=-J_1<0\) through \(\pi\) and \(J_0(3)<0\); for later times use \(D\le1/2\). The Jacobi/Bessel envelope gives \(|g(t)|\le2t^{-3/2}\) for \(t\ge2\), hence \(\int_0^\infty |g|<5\).

If \(x\ge X/4\), then \(|A|\le16\pi X^{-3/2}<1/\sqrt X\) and \(S(X)\in[2-2.2/\sqrt X,2+2.2/\sqrt X]\), proving (1). If \(x<X/4\), then \(|A|<5\pi/(X-x)\), which already gives both imaginary bounds. For the real inequality, write \(B=(X-x)A\). The identity for \(Z\) gives
\[
 \Re B\le 2(S(x)-S(X))+
                        2\int_x^X |g(t)|D(X-t)\,dt .
\]
Splitting the integral at \(X/2\) bounds it by
\[
 \frac{5\cdot1.1\sqrt2}{\sqrt X}
   +\frac{2^{5/2}}{X^{3/2}}(3+2.2\sqrt{X/2}).
\]
The first term uses the total absolute integral of \(g\), and the second uses \(D\le1\) through 3 and its inverse-square-root bound later. At \(X=64\) the two terms sum to less than \(1.15\), and thereafter decrease. Thus \(\Re B<2(1+2.2/8)+2.30<5\), whereas \((X-x)C(X)>3\sqrt X/4\ge6\). This proves (1) on the whole outer interval.

## The compact certificate

The [checker](check_exceptional_terminal.py) encloses each component of \(z,Z\) on rational grid points by an integer multiple of \(2^{-16}\) with error at most two units. It uses the preceding two closed \(J_0,J_1\) formulas for \(C,S\). At fixed grid \(X\), one reverse prefix sum integrates \(z(s)Z(X-s)\) by the trapezoidal rule for every grid \(x<X\); the diagonal value of \(A\) is exactly zero. The error in an averaged component is at most \(22\cdot2^{-16}\) from products, using \(|z|\le1,\ |Z|<4\). Adding its one input \(C\) or \(S\) is covered by \(32\cdot2^{-16}\). All integer sums have explicit overflow bounds and the final averages round down.

The semicircle law gives \(|z'|\le1\), \(|z''|\le5/4\), since these are the first two raw moments of the nonnegative frequency \(1+V\). The integrand along \(s\) thus has second derivative bounded by \((5/4)\pi+3<7\). The mean trapezoidal error is less than \(1/m^2\) for mesh width \(1/m\). Both partial derivatives of the continuously normalized \(A\) are bounded by \((\pi+1)/2\), directly from its unit-interval integral. Rounding both coordinates to the nearest lattice point preserves the triangle and costs at most \((\pi+2)/(2m)<3/m\) in each tested expression. A positive numerical floor after subtracting \(3/m+1/m^2+32\cdot2^{-16}\) proves (1) on every point of the compact triangle.

The [directed Kanako certificate](../verification/exceptional-terminal-64.json) passed with \(m=64\). In the order \(C-\Re A,\ 4-S+\Im A,\ S-\Im A\), the minimum integer floors were \(603974568,\ 9107566133,\ 626373050\) over \(4294967296\). They occurred at grid indices \((4072,4075),(107,4013),(0,64)\) respectively. Each floor exceeds the full error \(195/4096\) by more than \(9/100\). The guarded worker process tree peaked at \(77778944\) bytes.

## From the triangle to all selected counts

Use the [exact terminal formula](one-exceptional-full-height.md) with \(h=d-f\), \(\gamma=(h-1)\tau^2/(1+(h-1)\tau)\), and \(p=\gamma/\tau\):
\[
 E=1+(\tau-\gamma)P_f+\gamma(P_d-C_{f,d}/(h-1)).
\]
The case \(h\le1\) imposes just the common-tallest deadline. If the new theorem failed along \(d\to\infty\), pass to \(f/d\to b\in[0,1]\). The established exceptional theorem covers \(b=0\). Assume \(b>0\).

On \(u\ge u_0>0\) the two coordinates of \(P_d-P_f\) are \(O_{u_0}(f^{-1/2})\). Indeed the geometric remainder for \(Z_f\) is a bounded smooth factor times \(\mathbb E[(1-T+Ta^2)^{f+1}/T]\), \(T\sim{\rm Beta}(3/2,3/2)\). Its magnitude and first angular derivative are \(O_{u_0}(f^{-1/2})\), using \(|1-T+Ta^2|\le e^{-2u_0^2T(1-T)}\) and, for the derivative of the power, \((f+1)\mathbb E|1-T+Ta^2|^f=O_{u_0}(f^{-1/2})\). Splitting at \(T=1/2\) proves these estimates by ordinary gamma integrals. The remainder's imaginary part vanishes at \(r=0\), so division by \(ru\) there costs only this derivative. For the restricted triangle divided by \(h-1\), use \(\sum |p_j|\le C\). On the central strip \(|p_i|=O(i^{-3/2})\), \(|\partial_\theta p_i|=O(i^{-1/2})\) by the [angular difference formula](free-frequency-cutoff.md). Differentiating the product costs \(O(f^{-1/2}+f^{-3/2}\sqrt h)=O_b(f^{-1/2})\) after division, since \(h=O_b(f)\); away from the central endpoint the absolute bound suffices. Hence \(E-(1+\tau P_d)\) costs \(O_{u_0,b}(\tau f^{-1/2})\) in both coordinates. The full factors satisfy \(|\Re T/J|=O_{u_0}(1/\tau)\) and the common-deficit baseline has a uniform \(0.11J\) margin. This covers the strip.

Let \(u\to0\). At \(du\to\infty\) the estimates \(u\Re P_f,u\Re P_d\to0\) and \(u^2 S_f^*,u^2 S_d^*\to2\) follow from \(f/d\to b>0\). Also
\[
 |C_{f,d}|/(h-1)\le C(fu)^{-3/2}\min(h,1/u)=o(1/u),
\]
since the first factor ranges only over \(i>f\). Thus \(\Re E=1+o(\tau/u)\) and \(u^2\Im E/(ru\tau)\to2\). For bounded \(\tau/u\) the universal full-group inequality gives a lower limit of at least \(1/2\) after division by \(J\). For \(\tau/u\to\infty\) the previous short-mask estimate \(\Re T/J\ge c\tau\) gives a positive term of order \((\tau/u)^2\), absorbing the real error. The same estimate for densities separated from zero follows by endpoint compactness.

At \(du\to0\), all \(p_\ell\to1\) uniformly for \(\ell\le d\), giving \(\Re E=1+(1+o(1))(\tau f+\gamma h/2)\). Each normalized imaginary single summand is \((1+o(1))\ell\), and each double one \((1+o(1))(i+j)\) uniformly. The limiting leading weight for \(S_d^*-\Im C_{f,d}/((h-1)ru)\) is at least \(\sum_{\ell\le f}\ell\), since the subtracted weight at \(\ell\) is \(\ell(\ell-f-1)_+/(h-1)\le\ell\). Therefore the imaginary coordinate of \(E\) is positive and \(O(\tau d^2)\); the full-group lower inequality costs \(O((du)^2)\).

Finally take \(du\to X\in(0,\infty)\) and put \(x=bX>0\). The same Riemann sums as in the previous theorem, with lower cutoff \(f\), give
\[
 \Re E=1+(\tau/u)[(1-p)C(x)+p(C(X)-\Re A(x,X))+o(1)],
\]
\[
 \frac{u^2\Im E}{ru\tau}=(1-p)S(x)+p(S(X)-\Im A(x,X))+o(1).
\]
If \(x=X\), the triangular term multiplied by \(u/(h-1)\) is \(O(uh)=o(1)\), which gives the same formulas even for bounded \(h\). We have \(C(x)>0,\ 0<S(x)<4\) at each \(x>0\). By (1) the real bracket has a positive lower limit and the imaginary bracket lies in a compact subinterval of \((0,4)\), for all \(0\le p\le1\). When \(\tau/u\) is bounded, \(\tau\to0\) and the full-group inequality gives a strictly positive lower limit. When \(\tau/u\to\infty\), \(\Re T>0\) and both coordinates of \(E\) have positive sign. This excludes the last possible sequence. The common dilute theorem handles vanishing selected density in the limit of actual ranks at each fixed \(d\), and the fixed-profile transfer handles every positive limit. Selections omitting the exceptional column use the common-height theorem. The finite number of choices of \(f\) at fixed \(d\) permits the common rank threshold in the theorem.
