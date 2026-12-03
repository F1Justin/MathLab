# A complete sharp-size WT construction of radius at most 1.97 times the core radius

For every sufficiently large \(a\), the canonical mass-normalized cutoff \(b_a\) has a real even compactly supported mass-one repair \(V_a\) of exact energy \(4/3\) such that
\[
 \operatorname{rad}(V_a)\le197a/100+o(1),\quad
 \|V_a-b_a\|_1+\|V_a-b_a\|_2=O(\delta_a),\quad V_a*V_a\ge0,
 \qquad \delta_a=a^{-3/2}e^{-\rho a}.
\]
Its autocorrelation error is \(\asymp\delta_a\), its exterior first moment and best complete WT cost excess are both \(\asymp a\delta_a\), and a compact deterministic symmetric table of declared radius \(O(a)\) realizes the upper bound with both covers. Thus at any sufficiently large prescribed radius \(R\) the achieved autocorrelation and complete-cost rates are respectively \(R^{-3/2}e^{-100\rho R/197}\) and \(R^{-1/2}e^{-100\rho R/197}\). The exact minimum radius enlargement remains open.

We give explicit data in the [Green-potential construction](half-plane-cut-radii.md). Two improvements are needed over the [1.99 construction](one-percent-repair.md): the next branch point leaves room for a longer vertical slit, and the real-space cost of a uniform source is estimated at each position, keeping its lower value at either endpoint.

## Admissible cut height

Use \(b=13/25=0.52\). The [branch-point parameterization](gaussian-first-sign.md) gives height \(\log(v/\sin v)\) at the positive solutions of \((v/\sin v)e^{-v\cot v}=e^{-1}\), one on each positive lobe beyond the first. The left side is strictly increasing along each lobe. At \(v=4\pi+6/5\), \(v/\sin v<16\) and \(v\cot v>13(0.35)>4.5\), using \(\sin(6/5)>0.9\), \(\cos(6/5)>0.35\). Hence its logarithm is below \(\log16-4.5<-1\). All branch points beyond the first pair have height greater than \(\log(4\pi+6/5)>2.62\) (use \(\pi>3.14\) and \(e^{2.62}<13.75\)). The established bound \(2<\rho<2.1\) therefore leaves the full slit \([0,b]\) and its upper contour below the next pair. The jump divided by the square-root singularity is bounded on this compact slit. The real positive minimum root frequency satisfies \(y>7\), as in the canonical branch enclosure.

## Uniform source and its budgets

All decimals below denote exact rationals. Take
\[
 u_c=1.025,\quad u_0=1.109,\quad u_1=1.261,\quad
 s=1.895,\quad X=1.90,\quad e=0.034,\quad \tau=0.064 .
\]
The source is uniform on \([A,C]=[1.11,1.26]\) with total mass \(m=0.084\), strictly inside \((u_0,u_1)\). Its density \(0.56\) is below even the original density ceiling \(y/(2\pi)\). Set \(w=C-A=0.15\), \(d=w/2\), \(v_0=(A+C)/2=1.185\), \(r_0=2(s-v_0)=1.42\). In the Green notation Jensen's inequality for the convex function \(v\mapsto\log((2s+e-v)/(e+v))\) on the source gives
\[
      g=G(-e)\ge m\log(2639/1219)>0.0647 .
\]
For \(x=A+tw\) in the source, the mean of \(-\log|x-v|\) under its uniform probability measure is \(1-\log w+h(t)\), where \(h(t)=-t\log t-(1-t)\log(1-t)\). The derivative of the Green potential is
\[
 G'(x)=\frac m w\log\frac{(2s-x-C)(C-x)}{(2s-x-A)(x-A)} .
\]
It changes sign from positive to negative at its unique maximum, where \(x-v_0=(r_0-\sqrt{r_0^2+4d^2})/2\ge-d^2/r_0\). Jensen's upper bound for the numerator logarithm and \(h(t)\le\log2\) therefore give
\[
  \max G\le m\left[1+\log\frac{r_0+d^2/r_0}{d}\right]<0.3317,
  \qquad L=\max(0,\max G-g)<0.267 .
\]
For the physical norms, keep the \(t\)-dependence of the entropy. Using \(\rho>2\), Jensen for the numerator throughout the interval, and \(\max_{0\le t\le1}\{h(t)-ct\}=\log(1+e^{-c})\), we find
\[
 \min_{x\in[A,C]}\{\rho(x-1)-G(x)+g\}
 \ge2(A-1)+g-m\left[1+\log\frac{2s-A-v_0}{w}
                                     +\log(1+e^{-2w/m})\right]>0 .
\]
Indeed the two logarithms are below \(2.31\) and \(0.031\), giving a lower bound above \(0.004\). The other cut budgets are
\[
       \rho e>0.068,\qquad b(X-u_1)-L>0.0652,\qquad \rho(1+u_0)>4 .
\]
They all strictly exceed \(\tau\). The few logarithm comparisons above can be checked using \(z=(x-1)/(x+1)\) and the first 64 terms of \(\log x=2\sum_{i\ge0}z^{2i+1}/(2i+1)\), with remainder bounded by \(2|z|^{129}/(129(1-z^2))\). For the exponential in the entropy bound use \(2w/m>3.5\) and \(e^{3.5}>1000/31\) by its positive Taylor series. No grid of pulse or lag values is involved.

## All Gaussian lag comparisons

Let \(B=1.97,\ H=1.42,\ \zeta=1/10000\), \(v=(B-H)^2/(2(\rho+\zeta))\). Then \(0.072<v<0.076\), \(v(\rho+y)^2/2>0.072(9)^2/2>\rho+\zeta\), and \(\rho(2-B)+\zeta<0.0631<\tau\). At \(H\) the coarse-tilt margin before subtracting \(L\) exceeds \(0.84\); at \(X\) it is at least
\[
     2\left(0.90-(48/55)^2\right)-\zeta>0.276>L.
\]
The outer mixed zone is \(2H\le x\le B+u_1=3.231\). Throughout this interval its last comparison is positive, since
\[
 \rho(x-H-1)-v\rho^2/2-(x-2H)^2/(4v)
  >0.84-0.076(2.1)^2/2-0.391^2/(4\cdot0.072)>0 .
\]
These are all hypotheses of the complete-radius criterion (7) in the Green-potential construction. Its fixed-width real pulses, Gaussian shoulder, normalization, and covering argument yield the claims. One may take \(a=(R-1)/B\) to enforce a prescribed radius bound.
