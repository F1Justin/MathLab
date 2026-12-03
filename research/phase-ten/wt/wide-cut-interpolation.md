# Cancellation of the actual cut on an entire ray of lags

There is a real even smooth correction \(E_a\), supported at \(11a/10\le |t|\le6a/5\), such that for all sufficiently large \(a\)
\[
 \|E_a\|_1+\|E_a\|_2\le e^{-(\rho+3/100)a},\qquad
 \int e^{\rho t}|E_a(t)|dt\le e^{a/10},
 \qquad
 |W*(b_a+E_a)(\xi a)|\le e^{-(\rho\xi+9/1000)a}
 \quad(\xi\ge13/8).                                                     \tag{1}
\]
This yields the explicit radius parameter \(B=2-1/800=1599/800\) in the [full WT construction](subdoubling-gaussian-window.md). The cancellation is uniform on a ray because the exact, finite-interval cut integral is analytic in a reciprocal source coordinate.

## Rational interpolation of the cut kernel

Use the [unsmoothed contour formula](exterior-cut-interpolation.md) with cut length \(b=1/3\). The next positive branch height exceeds \(\log(4\pi)>\rho+1/3\); for instance \(e^\rho<8.2,\ e^{1/3}<1.4,\ 4\pi>12\). The jump divided by \(s^{1/2}\) is a bounded function \(D(s)\) on \([0,b]\), by the simple first zero and absence of additional zeros on either slit. Formula (2) in that proof holds for this \(b\). For \(h>0\) put
\[
 h=(2-u)^{-1},\quad
 K_a(\xi,h)=h^{-3/2}\int_0^{ba} w^{1/2}D(w/a)
                         e^{-w(\xi-2+1/h)}\,dw .
\]
Thus when \(u=t/a\), the amplitude of the positive frequency cut, after extraction of \(a^{-3/2}e^{-\rho\xi a+i y\xi a}\), is the integral of \(K_a(\xi,h(u))\) against the pushforward of \(h(u)^{3/2}e^{(\rho-iy)t}C_a(t)\,dt\), where \(C_a=b_a+E_a\).

Let \(\mathcal D\) be the disk of center \(5/4\), radius \(31/25\), with leftmost point \(1/100\) and rightmost point \(249/100\). On its closure \(\operatorname{Re}(1/h)\ge100/249\). This follows by inversion of the boundary circle (or by minimizing the real part on the diameter). For \(\xi\ge13/8\),
\[
                   \operatorname{Re}(\xi-2+1/h)
                        \ge 100/249-3/8>0.
\]
Hence \(K_a\) is analytic on a neighborhood of the closed disk, using the branch real positive on its diameter, and uniformly bounded there for every \(a,\xi\) under consideration.

Set \(N=\lfloor a/50\rfloor\). Use two copies of the \(N+1\) equally spaced source nodes in \([111/100,119/100]\). Round each physical location to the nearest one with \(y t_j=0\bmod 2\pi\) on the first list and \(y t_j=\pi/2\bmod 2\pi\) on the second. The shifts cost less than \(1/2\) in physical distance, so the rounded scaled nodes \(v_j\) lie in \((11/10,6/5)\), and have separation at least \((8/100-N/a)|i-j|/N\ge |i-j|/(20N)\) on each list. The same separation holds after applying \(h\). Retain only \(t\ge-a/10\) from the core measure when computing the weights. The discarded negative tail has tilted total variation \(O(e^{-\rho a/5})\) because \(e^{\rho t}|W(t)|=O(e^{-2\rho|t|})\) there. The retained source coordinates \(z=h(t/a)\) obey \(10/21\le z\le1\), and the rounded node coordinates \(h_j=h(v_j)\) obey \(1<h_j\le5/4\).

On either list, let \(L_NK(z)\) be the Lagrange interpolant in \(h\) of \(K=K_a(\xi,\cdot)\). The residue formula gives
\[
 K(z)-L_NK(z)=\frac{1}{2\pi i}\oint_{\partial\mathcal D}
  \frac{K(\zeta)}{\zeta-z}
       \prod_{j=0}^{N}\frac{z-h_j}{\zeta-h_j}\,d\zeta .
\]
For \(\zeta\) on that circle, \(|\zeta-h_j|\ge h_j-1/100\), since the center is to the right of every node. Therefore
\[
 \frac{|z-h_j|}{|\zeta-h_j|}
  \le\frac{h_j-10/21}{h_j-1/100}
  \le\frac{5/4-10/21}{5/4-1/100}<\frac58 .
\]
The distance from the retained core interval to the circle is bounded below. Consequently the entire interpolation error is \(O((5/8)^{N+1})\) uniformly for \(\xi\ge13/8\). The Lebesgue sum affects only the size of the physical weights.

## Real correction and error budget

Integrate the Lagrange fundamental polynomials on the respective lists against the real and imaginary parts of the negative retained core measure. At a node divide the resulting real or purely imaginary coefficient by \(h_j^{3/2}e^{(\rho-iy)t_j}\). The actual masses are real on both lists because the carrier phases are 1 and \(-i\), respectively. The total variation of the tilted core measure is bounded. Since \(|z-h_j|<1\) and the transformed gaps exceed \(1/(20N)\), the sum of the Lagrange weights is bounded in absolute variation by \(C(20N)^N 2^N/N!\le C120^N\). Thus the positive-side atoms have ordinary variation \(\le C120^Ne^{-(11/10)\rho a}\) and tilted variation \(\le C120^N\).

Replace each atom by a fixed smooth even probability bump rescaled to radius \(e^{-6N}\), then add its reflection on the other side of the origin. Smoothing costs at most \(O(120^Ne^{-6N})\) in the cut amplitude: the \(t\)-derivative of \(e^{(\rho-iy)t}h^{3/2}K_a(\xi,h(t/a))\), divided by \(e^{\rho t}\), is bounded uniformly near all the physical nodes. Differentiate under the finite integral and use \(\xi-t/a\ge13/8-6/5>0\). Reflection costs \(O(120^N e^{-2(11/10)\rho a})\). Its amplitude is bounded either directly as an integral with \(\xi-t/a>0\), or by the same disk bound. Together the physical norms are at most
\[
 C120^N(1+e^{3N})e^{-(11/10)\rho a}
 \le e^{-(\rho+3/100)a},
\]
because \(\log120<5,\ N/a\le1/50,\ \rho>2\). The tilted variation is \(\le C120^N\le e^{a/10}\) for large \(a\).

The interpolation error is \(O((5/8)^{N+1})\) and \(\log(8/5)\ge2[(8/5)-1]/[(8/5)+1]=6/13\), with \((6/13)/50>9/1000\). The smoothing error and discarded core term have strictly larger decay exponents than \(9/1000\) as well. Finally, the top-line error after extraction of \(e^{-\rho\xi a}\) costs at most
\[
 C e^{a/10-b(\xi-6/5)a}\le C e^{-a(17/120-1/10)}
                          = C e^{-a/24}.
\]
Combining the conjugate cut and its upper-line remainder proves (1).

## The window radius

In the [Gaussian window](subdoubling-gaussian-window.md) set \(d=1/800\) and otherwise retain its definitions of \(B,H,v,I,D\). For \(0\le d'\le1/800\) the function \((\rho+d')(1-4d'/3)^{-2}\) has derivative less than 7 by \(2<\rho<2.1\). Thus \(I(2)-\rho\le7/800<9/1000\). The inequalities \(0.13<v<0.15\), \(18v>\rho+1/10\) and \(I(2)<\rho+1/20\) hold by direct substitution. Up to lag \(H a\) the original plateau proof applies. From \(H\) to \(13/8\), the coarse exponent for \(W*C_a\) is now \(\rho\xi-1/10\) by (1) and the canonical tail. The positive term of exponent \(\gamma+I\) absorbs it even for \(\gamma=\rho\): the margin of the unperturbed exponents is at least \(\rho(2-13/8)/3\ge1/4\), while their total degradation is at most \(1/10+7/800\). From \(13/8\) to 2 the margin in (1) exceeds the increase \(7/800\) of \(I\). From 2 to \(2H\) the same bound (1) is already exponentially better than \(e^{-2\rho a}\). Beyond \(2H\) the two elementary Gaussian tail bounds apply as before, since the variance is in the same indicated interval and \(B+6/5\le16/5\). This proves all the cut comparisons with \(B=1599/800\).

In particular the existing normalization and cover argument with \(p=e^{-\rho(1-d/4)a}\) works at this \(B\). Its exponent exceeds \(\rho/2+1/3200\); its sharp-size repair has limiting upper support ratio at most \(B/(1-d/4)<2-d/2\). Keeping \(\gamma=\rho\) in the critical cut comparisons is also available for the endpoint construction with its polynomial prefactor.
