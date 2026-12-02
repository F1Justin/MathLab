# A nonuniform source gives a complete WT repair at radius 1.966

For every sufficiently large core radius \(a\), the mass-normalized canonical cutoff has an even bounded mass-one repair of exact energy \(4/3\), nonnegative autocorrelation at every lag, and radius at most \((983/500)a+o(1)\). Its window repair is \(O(\delta_a)\) in \(L^1+L^2\), its autocorrelation error is \(\asymp\delta_a\), and both its exterior first moment and its minimum complete table excess are \(\asymp a\delta_a\). A deterministic symmetric table with both covers achieves the upper order. At a prescribed window radius \(R\), these autocorrelation and cost rates are \(R^{-3/2}\exp(-500\rho R/983)\) and \(R^{-1/2}\exp(-500\rho R/983)\). The [arcsine barrier](arcsine-radius-barrier.md) bounds the same construction below by a factor strictly greater than 1.95.

## A longer admissible slit

Use the first branch enclosure \(7.46<y<7.465,\ 2.088<\rho<2.09\) from the [branch audit](arcsine-radius-barrier.md). On the next lobe the value \(v=4\pi+1.3\) satisfies \(v>13.86\), \(v/\sin v<14.45\) and \(v\cot v>13.86(0.267)>3.70\), using \(\sin1.3>0.96,\cos1.3>0.267\). Since \(\log14.45<2.68\), this value is before the second root. Thus \(y_2>13.86\) and \(\rho_2=\log(y_2/\sin y_2)>2.62\). The root equation further gives
\[
       e^{2\rho_2}=y_2^2+(1+\rho_2)^2>13.86^2+3.62^2>e^{5.32},
\]
so \(\rho_2>2.66>\rho+0.57\). Later lobes have \(y_q>6\pi\), hence heights at least \(\log(6\pi)>2.66\). The entire first slit of length \(b=0.57\) and its upper contour are admissible.

## Affine source

All decimals below are rationals. Use \(B=1.966,H=1.522,X=1.912,s=1.910,e=0.036,\tau=0.0713,\zeta=0.0001\). Take \(u_c=1.025,u_0=1.1125,u_1=1.2705\). On \([A,C]=[1.113,1.270]\) place the mass \(m=0.0925\) with density in \(t=(v-A)/w,\ w=C-A=0.157\), equal to \(m(1+\sigma(2t-1))\,dt\), \(\sigma=0.02\). Its physical density is at most \(m(1+\sigma)/w<0.602<y/(2\pi)\), and its support is strictly interior to the declared interval. Write \(v_0=(A+C)/2=1.1915,d=w/2,r_0=2(s-v_0)=1.437\).

First use the uniform density of the same mass, with potential \(G_0\), gain \(g_0\). The [uniform source formulas](green-radius-197.md) give
\[
 g_0\ge m\log(2.6645/1.2275)>m(0.7748)=0.071669,
 \qquad \max G_0\le m\left[1+\log\frac{r_0+d^2/r_0}{d}\right]<0.36186 .
\]
The affine law has mean \(v_0+\sigma w/6\). Jensen applied to \(c(v)=\log((2s+e-v)/(e+v))\) at the shifted mean, together with \(|c'|<1.3\) between the two means, gives \(g=G(-e)>0.07160\).

Uniformly on the source, \(|G-G_0|<0.00173\). To verify it, subtract an endpoint value of the numerator logarithm inside \(\int_0^1 (2p-1)\log(2s-x-A-wp)dp\). Its absolute value is at most \(w/(4(s-C))<0.062\) by the derivative bound and \(\int|2p-1|=1/2\). For the singular denominator the constant \(\log w\) drops out. Exact integration gives
\[
 \int_0^1(2p-1)(-\log|t-p|)dp
       =t-\tfrac12+t(1-t)\log\frac{t}{1-t}.
\]
The endpoint values are continuous limits and the absolute value is at most \(1/2+1/\exp(1)<0.868\), by \(t\log(1/t)\le1/\exp(1)\) and reflection. Multiplying \(0.062+0.868\) by \(m\sigma\) proves the claimed error. In particular \(L=\max(0,\max G-g)<0.292\).

For the physical norm retain the uniform entropy pointwise. By Jensen on the numerator and \(\max_t\{h(t)-ct\}=\log(1+e^{-c})\), \(h(t)=-t\log t-(1-t)\log(1-t)\),
\[
 \rho(x-1)-G(x)+g
 >2.088(0.113)+0.07160-0.00173
 -0.0925\left[1+\log(1.5155/0.157)+\log(1+e^{-2.088(0.157)/0.0925})\right]>0.0007 .
\]
Indeed the two logarithms are below 2.269 and 0.029 respectively. The other losses satisfy \(\rho e>0.075,\ b(X-u_1)-L>0.57(0.6415)-0.292>0.0736\), and \(\rho(1+u_0)>4\), all strictly larger than \(\tau\).

## Gaussian comparisons and covers

Use \(v=(B-H)^2/(2(\rho+\zeta))\), so \(0.0471<v<0.048\). The global positive-slope comparison holds because \(v(\rho+y)^2/2>0.0471(9.54)^2/2>2.0901\). The switching cost \(\rho(2-B)+\zeta<0.07116<\tau\). At \(H\) the coarse margin exceeds \(2.088(0.522)>1\), and at \(X\) it exceeds
\[
                2.088\bigl(0.912-(65/74)^2\bigr)-0.0001>0.293>L .
\]
For \(2H\le x\le B+u_1\), \(x-2H\le0.1925\) and the last comparison has lower bound \(2.088(0.522)-0.048(2.09)^2/2-0.1925^2/(4\cdot0.0471)>0.78\). Thus both sets of strict conditions in the [Green criterion](half-plane-cut-radii.md) hold. For reproducible elementary enclosures of the few logarithms one may use the 64-term atanh series with remainder \(2|z|^{129}/(129(1-z^2))\), \(z=(x-1)/(x+1)\); the required exponential bounds also follow by positive Taylor sums and their geometric tails.

The criterion yields all-lag nonnegativity, fixed-width correction pulses, and the positive lag band at distance \(a+O(1)\). Its smoothing and energy dilation move the physical radius by \(o(1)\). The exact two-cover theorem with \(2^{-q}\le\delta_a\) and \(q=O(a)\) gives declared table radius \(O(a)\) and optimal cost \(\asymp a\delta_a\). Choose \(a=(R-1)/B\) for the prescribed-radius claim. [Normalization, both covers and cost comparison](../verification/green-radius-197-review.md)
