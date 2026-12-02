# A positive dilation measure for all finite Jacobi degrees

Let \(g(x)=2J_1(x)/x,\ g(0)=1\), and \(A_j=P_j^{(1,1)}/(j+1)\). For every \(0<\theta<\pi\) there is one positive absolutely continuous measure \(\nu_\theta\) on \((0,1)\) such that, simultaneously for all \(j\ge0\),
\[
 A_j(\cos\theta)=\left(\frac{\theta}{\sin\theta}\right)^{3/2}
       F_\theta((j+3/2)\theta),\qquad
 F_\theta(x)=g(x)+\int_0^1g(x\sqrt t)\,\nu_\theta(dt).             \tag{1}
\]
Its mass is \(\theta^2/32+O(\theta^4)\) at zero and at most
\(\sqrt{\tan(\theta/2)/(\theta/2)}-1\) everywhere. Its density and all constants below are independent of the rank, the degree and the index of a spectral node.

At every positive true Jacobi node, put \(x=(n+3/2)\theta\), and let \(c\) be the positive zero of \(J_1\) of the same index. Put
\[
               k_\theta=\frac38(1-\theta\cot\theta).
\]
Then the following explicit two-sided enclosure holds:
\[
 \left|x-c-\frac{k_\theta}{c}\right|
     <16\,\frac{\theta^4}{c^3}\quad(0<\theta<\pi/2).
 \quad\text{For }\theta\le1/4\text{ the constant }5\text{ suffices}.                 \tag{2}
\]
In particular the uniform unshifted forward error has one extra power of decay in the degree frequency. The rank-dependent endpoint and every reflected factor use the same transform (1). The final section gives the exact finite double-cut formula in these coordinates.

## The inverse Abel transform

Write \(r=\cos\theta,\ u=\sin\theta,\ M_j=j+3/2\), and \(I_j=\int_0^\theta(\cos t-r)^{1/2}\cos(M_jt)\,dt\). Integrating \(\partial_t[(\cos t-r)^{3/2}\sin(M_jt)]\) gives
\[
          (j+3)I_{j+1}=(2j+3)r I_j-j I_{j-1}.
\]
With \(z=\sin(t/2)/\sin(\theta/2)\), \(\cos(3t/2)=\cos(t/2)(1-4\sin^2(t/2))\) gives \(I_0=\pi u^2/(4\sqrt2)\). These are the normalized Jacobi recurrence and its initial value after division by \(I_0\). This also proves directly the [Mehler–Dirichlet formula used in the single-height certificates](../../phase-nine/schubert/outer-continuum-certificate.md).

Upon setting \(t=\theta v\), complement the semicircle density by the multiplier \(H(1-v^2)\), where
\[
 H(y)^2=\frac{2[\cos(\theta\sqrt{1-y})-\cos\theta]}{\theta\sin\theta\,y},
 \qquad H(0)=1.
\]
Then \(A_j=(\theta/u)^{3/2}\mathbb E[H(1-V^2)\cos(M_j\theta V)]\) for a standard semicircle \(V\) on \([-1,1]\). The two sine factors of the cosine difference and the product for sinc give
\[
 H(y)=\prod_{m\ge1,\;\pm}(1+y/\gamma_{m,\pm})^{1/2},\qquad
 \gamma_{m,\pm}=(2\pi m/\theta)^2\pm2(2\pi m/\theta)>0.             \tag{3}
\]
Normalization follows by setting \(y=0\). The product and its logarithmic derivatives converge locally uniformly away from the negative zeros, since \(\sum1/\gamma_{m,\pm}<\infty\).

Define
\[
 \omega(y)=\frac2\pi\int_0^1\sqrt{\frac v{1-v}}\,
             [\,\tfrac32 H'(yv)+yv H''(yv)\,]\,dv .                  \tag{4}
\]
It is positive for every \(0\le y\le1\). In fact \(L=H'/H=\tfrac12\sum(\gamma+y)^{-1}>0\) and \(H''/H=L^2-\tfrac12\sum(\gamma+y)^{-2}\ge-L/(\min\gamma+y)\). Thus \(3H'/2+yH''>H'/2>0\). Abel inversion now yields exactly
\[
       \sqrt y\,[H(y)-1]=\int_0^y\sqrt{y-w}\,\omega(w)\,dw.         \tag{5}
\]
For a direct verification, apply the Abel operator with kernel \(y^{-1/2}\) to the derivative of either side. On the right the result is \((\pi/2)\int_0^y\omega(w)\,dw\), by the beta integral. On the left put \(w=yv\) and differentiate in \(y\); this gives precisely \((\pi/2)\omega(y)\) from (4). Both primitive values at zero vanish. The Abel operator is injective since its square is \(\pi\) times ordinary integration.

Take \(y=1-v^2,\ t=1-w\). The Fourier transform of the density \((2/\pi)\sqrt{t-v^2}_+\) is \(t g(x\sqrt t)\). Consequently (5) proves (1) with \(\nu_\theta(dt)=t\omega(1-t)\,dt\). Its mass equals \(\mathbb E[H(1-V^2)-1]\); \(1\le H(y)\le H(1)=\sqrt{\tan(\theta/2)/(\theta/2)}\) gives the stated bound. The sinc expansion gives \(H(y)=1+\theta^2 y/24+O(\theta^4)\) uniformly, and \(\mathbb E[1-V^2]=3/4\), giving the mass asymptotic.

## A simultaneous expansion at all degree frequencies

Assume \(0<\theta\le\pi/2\). From (3),
\[
 \max\gamma^{-1}\le\theta^2/(2\pi^2)<\theta^2/12,\qquad
 \tfrac12\sum\gamma^{-1}\le\theta^2/12.
\]
For the second inequality use \(\gamma_{m,\pm}\ge(2\pi m/\theta)^2/2\) and \(\sum_{m\ge1}m^{-2}=\pi^2/6\). Put \(a=\theta^2/12<0.206\). The Taylor coefficient majorant for \(\log H(y+v)-\log H(y)\) is \(\sum_{k\ge1}(a|v|)^k/k\), at every \(0\le y\le1\). Exponentiation and \(H(y)\le\sqrt{4/\pi}<1.13\) give \(|H^{(k)}(y)|\le1.13\,k! a^k\). In (4) the integration weight has mass one, including \(2/\pi\). Its \(l\)-th derivative has integrand \(v^l[(3/2+l)H^{(l+1)}(yv)+yv H^{(l+2)}(yv)]\). Hence
\[
 \|\omega\|_\infty<\theta^2/5,\quad \|\omega'\|_\infty<\theta^4/20,
 \quad\|\omega''\|_\infty<\theta^6/50,\quad
 \|\omega'''\|_\infty<\theta^8/100.                                 \tag{6}
\]
For example at \(l=1,2,3\) the upper constants before division by \(12^{l+1}\) are \(1.13(5+6a),1.13(21+24a),1.13(108+120a)\). In particular the mass of \(\nu_\theta\) is below \(\theta^2/10\) and on the real line \(|F_\theta^{(l)}-g^{(l)}|\le\theta^2/10\) for all integers \(l\ge0\), by the semicircle representation.

Write \(R=F_\theta-g\). Substituting \(t=s^2\) in (1) and using \((s^m J_m(xs))'=xs^m J_{m-1}(xs)\) gives
\[
 R(x)=\frac4{x^2}\left[\omega(0)J_2(x)
             +2\int_0^1s^3\omega'(1-s^2)J_2(xs)\,ds\right].         \tag{7}
\]
There is no boundary term at zero. The Bessel envelopes \(|g(x)|\le2x^{-3/2}, |g'(x)|\le3x^{-3/2}\) at \(x\ge2\), \(J_2(x)=-xg'(x)/2\), and the unit bounds from the Bessel integral show \(|J_2(x)|\le2(1+x)^{-1/2}\). Also \(|J_3(x)|\le4(1+x)^{-1/2},\ |J_4(x)|\le8(1+x)^{-1/2}\), by the recurrence from \(x=4\) onwards and the integral bound below \(4\). For \(x\ge1\) use \(1+xs\ge s(1+x)\) in (7) and (6). Together with the small-\(x\) mass bound this yields
\[
                     |F_\theta(x)-g(x)|\le12\theta^2(1+x)^{-5/2}
                           \qquad(x\ge0).                            \tag{8}
\]
For clarity, (7) bounds its right side before replacing \(x^{-2}\) by \(4/(1+x)^2\) by \(4[2\theta^2/5+(4\theta^4/20)(2/7)]/(x^2\sqrt{1+x})\). A derivative version follows by differentiating (7), since \(J_2'=J_1-2J_2/x\) has the same decay for \(x\ge1\).

Integrating (7) twice more gives
\[
 F_\theta(x)=\left(1-\frac{4\omega'(0)}{x^2}\right)g(x)
      -\left(\frac{k_\theta}{x}+\frac{16\omega'(0)}{x^3}\right)g'(x)
                  +R_3(x),\qquad
 |R_3(x)|<\frac{4\theta^6}{x^4\sqrt{1+x}}\quad(x>0).               \tag{9}
\]
Indeed \(\omega(0)=3H'(0)/2=3(1-\theta\cot\theta)/16\); \(J_3=-2g'-xg/2\) accounts for the two \(\omega'(0)\) terms. The residual is \(16/x^4\) times
\[
       \omega''(0)J_4(x)+2\int_0^1s^5\omega'''(1-s^2)J_4(xs)\,ds.
\]
The \(J_4\) estimate, \(\int_0^1s^{9/2}ds=2/11\) and (6) give the stated bound as \(16[8/50+(16/100)(2/11)(\pi/2)^2]<4\).

## At the actual node

Put \(d=x-c\). The [same-index Sturm theorem](../../phase-nine/schubert/sturm-transfer.md) gives \(0\le d\le\theta^2/x\). The decreasing Bessel energy \(g^2+g'^2\) on \([c,x]\) gives \(|g'(t)|\le|g'(c)|\) and \(|g(t)|\le(t-c)|g'(c)|\). Thus \(g''=-g-3g'/t\) gives
\[
 \left|g'(x)/g'(c)-1\right|\le3d/c+d^2/2,\qquad
 \left|g(x)/g'(c)-d\right|\le3d^2/(2c)+d^3/6.
\]
Apply (9) at \(F_\theta(x)=0\). The [node derivative bound](interior-triangle.md) is \(1/|g'(c)|\le c^{3/2}\). Also \(k_\theta\le\pi\theta^2/16<\theta^2/5\) since \(\sin\theta-\theta\cos\theta\le\theta^3/3\). In units \(\theta^4/c^3\), the \(g(x)\) approximation costs at most \(3/2+\theta^2/6\). Replacing \(k_\theta g'(x)/(xg'(c))\) by \(k_\theta/c\) costs at most \((4+\theta^2/2)/5\). The two \(\omega'(0)\) terms cost at most \(\theta^2/5+4/5\), and the last remainder costs at most \(4\theta^2\). Their sum is less than 16 throughout and less than 5 at \(\theta\le1/4\). This proves (2).

For the mixed empty coefficient, set \(T=(\theta/u)^{3/2},\ a=3\theta/2,\ s=j\theta,\ t=k\theta\). There is no need to estimate an inverse Jacobi derivative to study its sign. At a true node \(\xi=(n+3/2)\theta\) it has exactly the sign of the sum over its allowed pairs of
\[
 -\frac{ F_\theta(s+a)F_\theta(\xi-s)
              +F_\theta(t+a)F_\theta(\xi-t)
       -T F_\theta(s+a)F_\theta(t-s+a)F_\theta(\xi-t)}{g'(c)}.       \tag{10}
\]
The [finite mixed quotient](../../phase-nine/schubert/two-flag-theorem.md) is obtained from this sum by multiplication by the positive number \(-T^2g'(c)/(rA_{n-1})\). Positivity of that number uses the index signs of \(g'(c)\) and \(A_{n-1}\). Each marked forward factor is an explicit one- or two-step finite difference of the same \(T F_\theta\) via its raw short mask, and its full-rank drift can be kept exactly. Thus (7)–(10) apply at arbitrarily high Bessel index with no condition on \(\theta\sqrt c\). Proving the aggregate sign in (10) for the remaining finite ranks still requires control of both permitted cuts.
