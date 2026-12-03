# The inverse truncated exponential is Thorin–Bernstein at every cutoff

Let \(j\ge2\), \(Y_j(w)=\sum_{k\ge j}w^k/k!\), and let \(W_j(t)>0\) be the inverse of \(Y_j\) on the positive line. There is a probability measure \(\tau_j\) on \((0,\infty)\), with smooth strictly positive density, such that on the slit plane
\[
      W_j(t)=\int_0^\infty\log(1+t/a)\,d\tau_j(a),\qquad
      W_j'(t)=\int_0^\infty\frac{d\tau_j(a)}{t+a}.
 \tag{1}
\]
In particular \(W_j\) is a Thorin–Bernstein function, and its derivative is the Stieltjes transform of a probability measure. Write \(W_j(-a+i0)=r e^{i\theta}=x+i b_j(a)\). Then
\[
 \tau_j((0,a])=\frac{b_j(a)}{\pi},\qquad
 \frac{d\tau_j}{da}
    =\frac{r^{\,j-1}\sin((j-1)\theta)}
              {\pi (j-1)!\,|Y_j'(r e^{i\theta})|^2}.
 \tag{2}
\]
The geometric mean of \(\tau_j\) is one. If \(A_j\) has law \(\tau_j\), then \(A_j^{1/j}\) converges in distribution to the uniform law on \([0,e]\).

## The representing density

The [global first-arc inverse](negative-mark-comparison.md) gives \(W_j\) holomorphic on \(\mathbb C\setminus(-\infty,0]\); its simple boundary branches extend analytically across every open interval of the cut away from zero. In the upper half-plane \(0<\arg W_j<\pi/j\) and \(0<\Im W_j<\pi\). At the negative cut, \(W_j(-a+i0)\) is its upper principal preimage. The identity
\[
         Y_j'(w)=Y_j(w)+w^{j-1}/(j-1)!
\]
implies \(\Im W_j'(t)<0\) throughout the upper half-plane. Its upper boundary value at \(-a\) has imaginary part \(-b_j'(a)<0\), precisely \(-\pi\) times the density in (2).

At zero \(W_j(t)=(j!t)^{1/j}(1+O_j(|t|^{1/j}))\), uniformly up to both banks, by the local analytic inverse after extracting the \(j\)-th root. At infinity \(W_j=O_j(\log|t|)\) uniformly. Indeed \(|\Im W_j|\le\pi\), \(\Re W_j\ge0\), and
\[
                 e^{\Re W_j}\le |t|+O_j((1+|\Re W_j|)^{j-1}).
\]
Thus \(W_j'(t)=1/(t+W_j(t)^{j-1}/(j-1)!)=O_j(1/|t|)\) at infinity and \(O_j(|t|^{1/j-1})\) at zero. Cauchy's formula on a keyhole contour for \(W_j'\) has vanishing end circles. Its boundary jump gives the second formula in (1) with the positive density (2). Along \(t>0\), \(tW_j'(t)\to1\), so monotone convergence gives total mass one. Also \(b_j(0+)=0\), whence integration gives its distribution in (2) and \(b_j(\infty)=\pi\). Integration of the Stieltjes formula along the positive axis gives the logarithmic formula in (1) by Tonelli and \(W_j(0+)=0\), then by analytic continuation on the slit plane.

At \(a\downarrow0\), (2) gives
\[
 \tau_j'(a)\sim\frac{(j!)^{1/j}\sin(\pi/j)}{\pi j}\,a^{1/j-1}.
\]
At \(a\to\infty\), \(e^{W_j(-a+i0)}=-a+O_j((\log a)^{j-1})\), so \(x=\log a+o(1)\), \(b_j(a)\to\pi\), and (2) gives
\[
                 \tau_j'(a)\sim \frac{(\log a)^{j-2}}{(j-2)!\,a^2}.
\]
Thus the real powers with finite expectation are precisely \(-1/j<p<1\), and \(\int|\log a|\,d\tau_j(a)<\infty\). For positive \(t\to\infty\), \(W_j(t)-\log t\to0\). Subtract \(\log t\) in (1) and use \(\log(1+a/t)\le\log(1+a)\) for \(t\ge1\); dominated convergence gives \(\int\log a\,d\tau_j(a)=0\).

## The high-cutoff distribution

Fix \(0<z<1\) and take \(r=jz\) at the principal negative angle \(\theta_j(r)\). For the Poisson variable of parameter \(r\) conditioned to be at least \(j\), put \(L=K-j\). Its successive mass ratios are at most \(z\), so \(\mathbb EL\) is bounded by a constant depending on \(z\). Since \(0<\theta_j<\pi/j\), the characteristic function of \(L\) at that angle equals \(1+O_z(1/j)\). The negative phase is exactly \(j\theta_j+\arg\mathbb E e^{i\theta_j L}=\pi\); hence \(\theta_j=\pi/j+O_z(j^{-2})\). If \(a_j(z)=|Y_j(r e^{i\theta_j})|\), then (2) gives
\[
       \Pr\{A_j\le a_j(z)\}=r\sin\theta_j/\pi=z+O_z(1/j).
\]
Meanwhile the defining Taylor series gives \(a_j(z)=(jz)^j/j!\) times a positive factor bounded above and below uniformly in \(j\) for fixed \(z\): the positive sum of all relative weights is between one and \(1/(1-z)\), and the centered-off-\(j\) characteristic factor tends to one. Stirling's formula yields \(a_j(z)^{1/j}\to ez\). Squeezing the distribution functions between any two such quantiles proves \(A_j^{1/j}\Rightarrow{\rm Uniform}[0,e]\). Equivalently \((\log A_j)/j\) converges to one minus a mean-one exponential variable.
