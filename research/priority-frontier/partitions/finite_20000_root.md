# A nonreal zero for 20,000 elements and threshold 9

Let \(P_{n,j}(t)=\sum_{\pi}t^{\#\{C\in\pi:\,|C|\ge j\}}\), where \(\pi\) runs through the set partitions of \([n]\). The degree-2222 polynomial \(P_{20000,9}\) has exactly one zero, counted with multiplicity, in the disk
\[
 \left|t-\bigl(-0.51445632717+0.00113548603\,i\bigr)\right|<10^{-10}.
\]
Consequently this root and its conjugate are simple. This gives a finite counterexample to [Per Alexandersson’s question](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) and lowers the known failing threshold in this project from [17](finite_alias_counterexample.md) to 9. The smallest failing threshold remains undetermined.

## A finite coefficient calculation

Use \(n=20000\), \(j=9\), and denote the center and radius of the displayed disk by \(c\) and \(\delta\). Define
\[
 A(z)=\sum_{h=1}^{8}\frac{z^h}{h!},\quad B(z)=e^z-1-A(z),\qquad
 H(z,t)=\exp(A(z)+tB(z)).
\]
The labelled exponential formula gives \(P_{n,9}(t)=n![z^n]H(z,t)\). To bound this coefficient and its first two derivatives, take exact rational radii \(r=9.04\), \(R=10.1\), an integer \(N=131072\), and \(\zeta=e^{2\pi i/N}\). Write \(F(t)=r^n[z^n]H(z,t)\). For any entire function \(G\), orthogonality of the \(N\)-th roots of unity gives
\[
 \frac1N\sum_{k=0}^{N-1}G(r\zeta^k)\zeta^{-nk}
 =r^n[z^n]G+\sum_{h\ge1}r^{n+hN}[z^{n+hN}]G .                  \tag{1}
\]
Here \(0\le n<N\), so there are no terms of lower degree. For \(|t-c|\le\delta\) and \(G(z)=B(z)^s H(z,t)\), \(s=0,1,2\), Cauchy’s inequality and the nonnegative coefficients of \(A,B\) bound the modulus of the sum over \(h\ge1\) by \(B(R)^s E\), where
\[
 E=\exp\{A(R)+(|c|+\delta)B(R)\}
          \frac{(r/R)^{n+N}}{1-(r/R)^N}.                         \tag{2}
\]

At \(z_k=r\zeta^k\) put \(h_k=H(z_k,c)\zeta^{-nk}\) and \(b_k=B(z_k)\). The following three quantities therefore bound the center value, its slope and the curvature throughout the disk:
\[
 \begin{aligned}
 |F(c)|&\le U=\left|N^{-1}\sum_k h_k\right|+E,\\
 |F'(c)|&\ge L=\left|N^{-1}\sum_k b_k h_k\right|-B(R)E,\\
 \sup_{|t-c|\le\delta}|F''(t)|&\le V=N^{-1}\sum_k |h_k|\,|b_k|^2e^{\delta|b_k|}+B(R)^2E .
 \end{aligned}
\]
The curvature bound uses \(|H(z_k,t)|\le |H(z_k,c)|e^{\delta|b_k|}\), including on the boundary. The [Arb checker](check_20000_root.py) verifies \(L>0\), \(U/L<10^{-12}\), and \(\delta V/(2L)<10^{-5}\). All terminating decimals specify exact rationals enclosed from the outset. The checker evaluates each root of unity by sine and cosine, then multiplies along blocks of 32 points with outward rounding.

On \(|t-c|=\delta\), integration of the second derivative along the line segment from \(c\) gives
\[
 |F(t)-F'(c)(t-c)|\le U+\delta^2 V/2<\delta L\le |F'(c)(t-c)|.
\]
Rouché’s theorem gives one zero counted with multiplicity. Both disks avoid the real axis. Conjugation gives the corresponding lower-half-plane count.

To reproduce with Python and `python-flint` 0.9.0, run

```sh
python3 research/priority-frontier/partitions/check_20000_root.py
```

The center was found by examining the four largest angular contributions near the negative marking axis and then applying Newton iteration. Equations (1) and (2) certify it independently of those approximations.
