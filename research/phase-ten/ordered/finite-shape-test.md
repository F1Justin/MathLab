# A finite test for disconnected Gamma shapes

For any fixed \((n,j)\) whose ordinary partition row has distinct real zeros, a single rational point with \(R_t^2-RR_{tt}<0\) at a finite shape proves that the real-rooted set of shapes is disconnected. The circle theorem supplies an all-real neighborhood of zero shape. Continuity of the coefficients in \(1/\kappa\) and simplicity at the ordinary point supply an all-real neighborhood of infinite shape. A strict reverse Laguerre inequality excludes the intervening shape. The component of the open nonreal set containing that point has two distinct finite positive endpoints. At each endpoint every root is real, with at least one multiple negative root. The leading and constant coefficients stay positive throughout. The ordinary hypothesis holds in particular for the published rows \(j=8\) at all orders and \(j=9,\ n\le18419\). [Ordinary proof and finite prefix](../../../papers/editions/large-blocks/large-blocks.tex) [Circle theorem](../../phase-nine/ordered/strong-mixing.md)

Let \(K\) be a positive integer shape, \(t=-a/b<0\) with positive integers \(a,b\), and \(r>0\) rational. Write \(S=\sum_{i=1}^{j-1}(rz)^i/i!\), \(L=e^{rz}-1-S\), and \(H=1-(S+tL)/K\). The three coefficients at \(z^n\) of
\[
 H^{-K},\qquad LH^{-K-1},\qquad (1+1/K)L^2 H^{-K-2}
\]
are \(r^n/n!\) times \(R,R_t,R_{tt}\) at this point. Formal series through degree \(n\) suffice, including when the complex analytic contour of radius \(r\) would cross a singularity. Directed real ball arithmetic proves the inequality if the product of the first and third coefficients is strictly positive and exceeds the square of the second. The [finite series checker](check_smaller.py) uses only these acceptance conditions. Each certificate simultaneously checks all requested row indices from the same three series.

There is an explicit excluded interval around any accepted integer shape, even without recomputing the formal series on parameter boxes. Set \(d=\lfloor n/j\rfloor,\ X=K/\kappa\), and
\[
 M=n^n\max(a,b)^d(K+2n)^{n-1},\qquad \eta=(8n^3 M^2)^{-1}.
\]
Then every \(K/(1+\eta)\le\kappa\le K/(1-\eta)\) is excluded. In fact
\[
   W_h(X)=K^{n-1}b^d\,\partial_t^h R_{n,j}^{(K/X)}(-a/b),
         \qquad h=0,1,2
\]
is an integer polynomial. A partition with \(s\) blocks and \(k\) marked blocks contributes the shape factor \(K^{n-s}\prod_{i=1}^{s-1}(K+iX)\). Its differentiated marking factor is the integer \((k)_{\mathrm{fall},h}(-a)^{k-h}b^{d-k+h}\) for \(k\ge h\). Bounding the number of partitions by \(n^n\) and the absolute coefficients at \(X=2\) gives \(\sum_i|[X^i]W_h|2^i\le n^h M\). On \(0\le X\le2\), this bounds \(|W_h|\le n^hM\) and \(|W'_h|\le n^{h+1}M\), using degree at most \(n-1\). Thus \(|(W_1^2-W_0W_2)'|\le4n^3M^2\). At \(X=1\) the witnessed difference is a negative integer, at most \(-1\). The stated interval in \(X\) keeps it at most \(-1/2\).

The [Fourier scout](scout_smaller.py) proposes indices. On each trial circle it uses the mark-centered derivative factors \(D-c\) and \((D-c)^2+D^2/K\), where \(D=L/H\) and \(c\) is real. Centering leaves the Laguerre difference unchanged. Its floating-point proposals are not used as certificate inputs except for the rational row, mark and shape.

## A streamed Fourier certificate at one row

The [ball Fourier checker](check_smaller_fourier.py) independently tests a proposal by a finite circle sum and a Cauchy bound. In this description \(S(z)=\sum_{m<j,\ m\ge1}z^m/m!\), \(L(z)=e^z-1-S(z)\), \(H=1-(S+tL)/K\), \(D=L/H\), and \(F=e^{-s}H^{-K}\). The integer \(s\) rescales all three coefficients by the same positive factor. The integer center \(c\) can also be chosen arbitrarily.

The checker chooses \(R>r\) with \(h=1-(S(R)+|t|L(R))/K>0\), so \(|D|\le L(R)/h=D_*\) throughout the outer disk. For \(N>n\) points on the circle of radius \(r\), the aliasing error of the \(n\)-th Fourier coefficient of \(F\), in the \(r^n\) normalization, is at most
\[
 E=e^{-s}h^{-K}\frac{(r/R)^{n+N}}{1-(r/R)^N}.
\]
This is the sum of the Cauchy bounds at \(n+N,n+2N,\ldots\). The coefficients with multipliers \(D-c\) and \((D-c)^2+D^2/K\) have errors at most \(E(D_*+|c|)\) and \(E((D_*+|c|)^2+D_*^2/K)\). These are analytic functions on the disk because \(|S+tL|<K\).

The same Cauchy bound holds with \(h=1-M/K>0\) when \(M\) bounds the real part of \(S+tL\) on the outer circle. Its real part is harmonic, hence the bound extends to the disk and gives \(\Re H\ge h>0\). To obtain \(M\), the checker evaluates the real part at 129 directed angular grid points on the upper half-circle. Between consecutive angles its second derivative has magnitude at most
\[
 (z\partial_z)^2S(R)+|t|\,\big[(R+R^2)e^R-(z\partial_z)^2S(R)\big].
\]
Linear interpolation therefore adds at most this bound times \((\pi/128)^2/8\) to the largest sampled upper endpoint. Conjugation covers the lower semicircle. The root-free disk can be substantially larger under this bound. All formulas remain valid for real \(\kappa\) in a specified positive interval when the positive-real-part lower bound is uniform there, using its analytic logarithm in the noninteger power.

Conjugate symmetry reduces the finite mean to the upper half of the grid, with weights one at angles zero and \(\pi\) and two in its interior. For a contiguous block of half-grid indices within \(b\) of its center \(m\), every corresponding circle point is within \(2\pi r b/N\) of \(r e^{2\pi i m/N}\). Evaluating \(H\) on the enclosing complex rectangle gives a lower bound \(h_0\) for its modulus. The entire block is discarded only if \(-K\log(h_0)-s<-84\log2\) is proved with \(h_0>0\). The weighted **mean** of all discarded terms is bounded by \(2^{-84}\) times the same three derivative factors as above. The remaining nodes are evaluated with complex balls in short blocks, including the exact Fourier phase \(e^{-2\pi i mn/N}\). The storage for this integration consists of the recursion path and three real sums.

Writing the three resulting real balls as \(f,g,h_2\), a strict check \(fh_2>0,\ g^2<fh_2\) proves the original inverse Laguerre sign. In fact these are the coefficients proportional to \(R,\ R_t-cR,\ R_{tt}-2cR_t+c^2R\), respectively, all with the same positive scaling.

## Curvature at a positive real saddle

For any \(r>0,\ t=-x\le0,\ K>0\), write \(S=S(r)\), \(L=L(r)\), \(D=r\partial_r\), and \(H=1-(S-xL)/K>0\). Put \(\Phi=-K\log H\). If \(D\Phi>0\), the Hessian of \(\Phi\) in \(t,\log r\) has strictly negative determinant. Thus at a simple positive real saddle with \(D^2\Phi>0\) the mark curvature of the optimized action \(\Phi-n\log r\), where \(D\Phi=n\), is strictly negative. The limiting curvature at such a saddle has the ordinary Laguerre sign.

Indeed put \(S_i=D^iS,\ L_i=D^iL,\ y=L_1/L\), and \(v=L_2/L-y^2\ge0\), the variance under the weights \(r^h/h!\) on \(h\ge j\). Direct differentiation gives
\[
  \det\nabla^2\Phi
   =\frac{L^2}{K H^3}
      [S_2-2y S_1+(S-K)y^2-xL v].
\]
Since \(H>0\) we have \(S-K<xL\). Since \(D\Phi>0\) we have \(xLy<S_1\). The bracket is consequently strictly less than \(S_2-yS_1<0\), because the powers in \(S\) are \(1,\ldots,j-1\) and \(y\ge j\). At a stable saddle the optimized second derivative is \(\det\nabla^2\Phi/D^2\Phi\), as follows by implicit differentiation at fixed \(n\). Finite-row negative Laguerre witnesses still require a direct coefficient check.

## Local shape collisions at a fixed row

In a rectangle centered at \((K_0,T)\), use the positive real normalization \(G=e^{-s-c(t-T)}r^n R/n!\) with \(c,s\) fixed at the central parameters. At one Fourier node write \(B=S+tL,\ H=1-B/K,\ D=L/H,\ W=-\log H-B/(KH)\). In addition to the value and first two mark derivatives, the shape and mixed derivatives of \(G\) have the respective multipliers
\[
          W,\qquad (D-c)W-\frac{D B}{K^2 H}.
\]
Indeed \(\partial_K\log(H^{-K})=W\) and \(\partial_KD=-DB/(K^2H)\). On the same outer disk, if \(\Re H\ge h>0\), write \(A=S(R)+|t|L(R)\). Then \(|B|\le A,\ |H|\le1+A/K\) and \(|\arg H|\le\pi/2\). The bound
\[
 |W|\le\log(1+A/K)+|\log h|+2+A/(Kh)
\]
also controls the mixed multiplier by triangle inequalities. It applies to both the alias bound and the skipped nodes. Multiplication by the real interval enclosure of \(e^{-c(t-T)}\) at the end includes the normalization on the entire parameter box.

The [fold checker](check_small_fold.py) takes a proposed center, applies one rationally rounded point Newton correction, then recomputes the center and box independently. Denote the box half-widths by \(h_K,h_t\). It verifies that \(G_{tt}\) and \(G_K\) each keep a strict sign and that
\[
 \begin{split}
 E_t&=|G_t(K_0,T)|+h_K\sup|G_{tK}|< h_t\inf |G_{tt}|,\\
 |G(K_0,T)|+h_t(E_t+h_t\sup |G_{tt}|)&<h_K\inf |G_K|.
 \end{split}
\]
Thus the two horizontal edges have opposite signs of \(G_t\), and each shape slice has a unique critical point \(t_c(K)\) by strict mark convexity or concavity. The vertical edges have opposite signs of \(G\) throughout. The derivative of \(G(K,t_c(K))\) is \(G_K\) and keeps its strict sign. There is exactly one double-root point in the box. Its multiplicity is precisely two and the leading coefficient of the local squared mark displacements per unit of shape is \(-2G_K/G_{tt}\). The side indicated by the sign of this coefficient has two distinct real roots locally; on the other side the two nearby roots are conjugate nonreal by conjugation and the persistence of the degree-two local zero count.
