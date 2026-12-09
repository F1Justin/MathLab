# A square-root bound for the number of unresolved Eulerian-square roots

At every integer degree \(n\ge1\), the ordinary Eulerian-square polynomial \(H_n(x)=\sum_{j=1}^n E(n,j-1)A_j(x)\) has at least
\[
                         \max(0,n-10000\sqrt n)
\]
simple, strictly negative roots. More precisely, for \(n\ge10^8\) it has at least \(n-500\sqrt n\) distinct strictly negative roots of modulus less than \(\exp(\sqrt n/50)\), of which at least \(n-1000\sqrt n\) are simple. This is an effective count. The [exterior theorem](effective_square_root_exterior.md) separately counts simple negative roots beyond \(\exp(100\sqrt n)\).

We use the real-negative axis in the [factorial-row pole formula](factorial_symbol.md). Set \(x=-e^T,\ N=1+e^T\), and write
\[
 H_n(-e^T)=\sum_{\ell\in\mathbb Z}G(\zeta_\ell),\qquad
 \zeta_\ell=-N/[T+(2\ell+1)\pi i],\qquad
 G(z)=n!\prod_{i=1}^{n+1}(z+\lambda_i).
\]
Here \(\lambda_i\ge0\), exactly two equal zero. Set \(r=|\zeta_0|,\ u_i=\lambda_i/(r+\lambda_i),\ m=\sum u_i,\ V=\sum u_i(1-u_i)\) and \(D=\log(nr),\ L=\log n\). By the product formula \(m,V\) are the mean and variance of \(h=n-j\) under the weights \(j!E(n,j-1)r^j\). The phase is \(\Phi(T)=\sum_i\arg(\zeta_0+\lambda_i)\) with arguments in \((0,\pi)\). We assume \(n\ge10^8\) below.

## Tilted moments with absolute constants

Throughout \(0\le T\le\sqrt n/50\) we have \(m<0.126n\). To see this, use monotonicity of \(m\) in \(r\), and \(r\ge2/\pi\) by the integral formula for the principal pole. At \(r=2/\pi\), the [Eulerian-binomial weight bounds](effective_growing_disk.md) give upper weights \(W_h=(n-h)!(h+1)^n r^{-h}\), with the common factor \(r^n\) suppressed. The genuine weights lie between \(W_h\) and \(W_h(2-\exp((n+1)e^{-n/(h+1)}))\), by symmetry and the Eulerian alternating sum. Take \(H=\lfloor n/(L+2)\rfloor\). The genuine weight there exceeds \(0.8W_H\), since \(n/(H+1)\ge L+2-(L+2)^2/n\). For \(h\ge n/8\),
\[
 \log(W_h/W_H)\le n\log((h+1)/(H+1))-(h-H)D+h
\]
using \((n-h)!/n!\le(e/n)^h\) and \((n-H)!/n!\ge n^{-H}\). The right side decreases from \(n/8\). Its value there, divided by \(n\), is at most
\[
 \log[(1/8+1/n)(L+2)]-(1/8-1/(L+2))(L-0.46)+1/8 <-0.2.
\]
The last expression decreases in \(L\ge\log 10^8\), as is seen by differentiation. Thus \(m\le n/8+2n^2e^{-0.2n}<0.126n\).

For \(5\le T\le\sqrt n/50\) we additionally claim
\[
                  V\le2\sigma^2,\quad m\le2n/D,\qquad
                  \sigma=\sqrt n/D>45.                         \tag{1}
\]
Here \(r>25\), by \(r=(1+e^T)/\sqrt{T^2+\pi^2}\) and its logarithmic derivative, and \(D\ge\max(T,21),\ D\le L+T\). The last inequality uses \(r\le e^T\), by the integral formula. For the lower bound \(D\ge T\), note \(\sqrt{T^2+\pi^2}< n\). The lower bound on \(\sigma\) follows from \(L/\sqrt n\le\log(10^8)/10^4\).

Let \(A(h)=\log(W_{h+1}/W_h)=n\log(1+1/(h+1))-\log(r(n-h))\), with its natural continuous extension. Since \(1/(h+2)\le\log(1+1/(h+1))\le1/(h+1)\), its signs at \(\lfloor0.992n/D\rfloor,\lceil1.008n/D\rceil\) are positive and negative respectively: at the upper endpoint \(-\log(1-h/n)<0.06\), and \(0.007D>0.14\). Pick an integer \(H\) between them satisfying \(A(H-1)\ge0\ge A(H)\). Then \(0.99n/D<H<1.01n/D\), since \(n/D>45\sqrt n\). The derivative is
\[
            -A'(h)=\frac n{(h+1)(h+2)}-\frac1{n-h}.
\]
It is positive on \([H/2-2,2H+2]\). On \(|h-H|\le10\sigma+2\) it lies between \(0.9/\sigma^2\) and \(1.1/\sigma^2\), since \((10\sigma+4)/(n/D)<0.0011\), and \(\sigma^2/(n-h)<0.003\). For \(|i|\le10\sigma+1\), summing the log ratios gives
\[
  e^{-0.55 |i|(|i|+1)/\sigma^2}\le W_{H+i}/W_H
      \le e^{-0.45 |i|(|i|-1)/\sigma^2}.
\]
Since \(A(H-1)\ge0\), \(n/H\ge D+\log(1-(H-1)/n)>D-0.06\). For \(|i|\le4\sigma\) the drop from \(n/H\) to \(n/(H+i+1)\) is at most \(n(4\sigma+1)/H^2<0.1\). Thus \((n+1)e^{-n/(H+i+1)}<1.18/r\), and the true weights there exceed \(0.94 W_{H+i}\). Their sum exceeds \(2.1\sigma W_H\), by summing the lower Gaussian bound and using \(2(0.94)\int_{2/\sigma}^4 e^{-0.55y^2}dy>2.1\).

For the corresponding second moment, the central numerator divided by \(W_H\) is at most
\(2\int_0^\infty(x+2)^2 e^{-0.45x^2/\sigma^2}\,dx+2<3.2\sigma^3\).
On either side from \(|i|=\lceil10\sigma\rceil\) to \(h=H/2,2H\), successive outward ratios are at most \(e^{-8/\sigma}\) by monotonicity of \(A\), starting with weight at most \(W_H e^{-43}\). Their combined contribution is less than \(0.001\sigma^3 W_H\): bound the geometric sum by \(2e^{-43}\sum_{t\ge0}(10\sigma+1+t)^2e^{-8t/\sigma}\). For \(h<H/2\) the log-weight bound \(n\log((h+1)/(H+1))+(H-h)D\) is increasing, with endpoint below \(-0.17n\). For \(h>2H\) the factorial upper bound used in the preceding paragraph decreases, with endpoint below \(-0.17n\), since \(HD/n\ge0.99,\ 2H/n<2.02/21\). Hence the outer regions contribute at most \(n^3 e^{-0.17n}W_H\). Division by the lower normalization gives \(\mathbb E(h-H)^2<2\sigma^2\). Both assertions of (1) follow, using \(m\le H+\sqrt2\sigma\).

## Subdominant poles at real tests

For \(\ell\ge1\) let \(z=4\pi^2\ell(\ell+1)/(T^2+\pi^2)\), \(q=(1+z)^{-1/2}\). Directly from the real numerator \(-N\) one has the exact identity
\[
       |G(\zeta_\ell)/G(\zeta_0)|^2
       =(1+z)^{-(n+1)}\prod_i(1+zc_i),\qquad
       c_i=\lambda_i^2/|\zeta_0+\lambda_i|^2.                  \tag{2}
\]
For \(0\le T\le5\), putting \(a=\lambda_i/r\), \(v=T/\sqrt{T^2+\pi^2}<0.847\) gives \(c_i\le7.5u_i\), since \(a(a+1)\le7.5(1-2va+a^2)\) by its quadratic discriminant. Each squared ratio factor equals \(1-(1-q^2)(1-c_i)\). Reserving the two zero shifts and using \(1-y\le e^{-y}\), the pole ratio is at most \(q^2\exp(-0.025n(1-q^2))\), since \(n-1-7.5m>0.05n\). The sum over \(\ell\ge1\) is less than \(1/2\), since \(1-q^2>0.69\) and \(\sum_{\ell\ge1}q^2\le T^2+\pi^2\).

For \(5\le T\le\sqrt n/50\), the small shifts \(\lambda_i\le r/2\) satisfy \(c_i\le9u_i^2\le4.5u_i(1-u_i)\). The large shifts \(\lambda_i\ge2r\) satisfy \(c_i\le1+9(1-u_i)\): writing \(a=\lambda_i/r\ge2\), one checks \((a+1)(2a-1)\le9(a-1)^2\). These shifts number at most \(1.5m\) and their summed \(1-u_i\) is at most \(1.5V\). The other shifts number at most \(4.5V\). For these, \(c_i\le(T^2+\pi^2)/\pi^2\), since \(|T+\pi i-N/\lambda_i|\ge\pi\). Thus their individual \(1+zc_i\) are at most \((2\ell+1)^2\). Applying (2) gives
\[
  2\log|G(\zeta_\ell)/G(\zeta_0)|
  \le -(n+1-1.5m)\log(1+z)
       +[4.5z+13.5z/(1+z)]V+9V\log(2\ell+1).
\]
If \(z\le1\), the right side is at most \(-0.1nz\), using \(\log(1+z)\ge z\log2\), (1), \(D\ge21,\ (T^2+\pi^2)/D^2\le1.03\), and \(\log(2\ell+1)/[4\pi^2\ell(\ell+1)]\le\log3/(8\pi^2)<0.014\). The last inequality follows from \(2\ell+1\le3^\ell\). Thus the entire sum here is less than \(1/4\) by a geometric series, since \(n/(T^2+\pi^2)>2400\).

If \(z>1\), radial comparison gives \(G(qr)/G(r)\le q^2\exp[-(1-q)(n-1-m)]<q^2e^{-0.25n}\). The radial-to-angular loss for each shift is
\[
 -\log\frac{|\zeta_0+\lambda_i|}{r+\lambda_i}
     =-\tfrac12\log(1-4u_i(1-u_i)\sin^2(\arg(\zeta_0)/2)).
\]
For \(\lambda_i\notin(r/2,2r)\) it is at most \(5u_i(1-u_i)\), using \(u_i(1-u_i)\le2/9\) and the secant bound for \(-\log(1-y)\) on \([0,8/9]\). For the other shifts it is at most \(\log(2+2T)\) by the half-angle formula. The total loss is at most \([5+4.5\log(2+2T)]V<0.13n\), since \(D\ge\max(T,21)\). Consequently each pole ratio is bounded by \(q^2 e^{-0.12n}\); summing \(q^2\le(T^2+\pi^2)/[(2\ell+1)^2\pi^2]\) gives a total below \(1/4\).

## Sign changes and multiplicities

In all cases the sum of the absolute ratios over \(\ell\ge1\) is less than \(1/2\). At \(\Phi(T)=k\pi\) the conjugate principal pair contributes exactly \(2(-1)^k|G(\zeta_0)|\), so \(H_n(-e^T)\) has sign \((-1)^k\).

The increasing [phase derivative](all_rows_radius_ten.md) satisfies \(\Phi'(T)\ge\pi(n+1-m)^2/[(n+1)(T^2+\pi^2)]\). The last integer phase \(T_*\) at or below \(\sqrt n/50\) therefore exceeds \(\sqrt n/50-1\). At the endpoint \(\arg\zeta_0=\pi-\arctan(\pi/T_*)\). The argument loss on adding \(\lambda_i\le r/2\) is at most \(\arcsin(\lambda_i/r)\le3u_i\); the other shifts number at most \(3m\) and each costs at most \(\pi\). Hence
\[
 \Phi(T_*)/\pi\ge(n+1)(1-1/T_*)-4m
     \ge(n+1)(1-1/T_*)-8n/T_* > n-499\sqrt n .
\]
The [all-degree disk count](all_rows_radius_ten.md) supplies an integer phase \(T_0\in(0,0.13]\) with exactly \(\Phi(T_0)/\pi\) enclosed roots, all simple and real, including the origin. From there each successive phase through \(T_*\) supplies a new, distinct negative root by the alternating signs. Removing the origin proves the asserted count of distinct negative roots. A degree-\(n\) polynomial with \(d\) distinct marked roots has at most \(n-d\) multiple marked roots, so at least \(2d-n\) are simple. For \(n<10^8\) the all-degree inequality is vacuous.

## A separating circle gives an entire square-root disk

In fact for every \(n\ge10^8\), **all** roots of \(H_n\) in
\[
                    |x|\le\exp(\sqrt n/50-1)
\]
are simple and negative apart from the simple zero at zero. There are at least \(n-500\sqrt n\) simple negative roots for \(n\ge10^8\): the proof counts them at a separating circle whose log-radius is between \(\sqrt n/50-1\) and \(\sqrt n/50\). The factor \(1000\) in the preceding simplicity bound can consequently be replaced by \(500\).

Write \(T_m=\sqrt n/50,\ T_m-1\le T\le T_m,\ x=e^{T+i\alpha},\ \zeta_\ell=(x-1)/(T+i\beta_\ell)\), \(\beta_\ell=\alpha+2\pi\ell,\ 0\le\alpha\le\pi\). Now take \(r=|\zeta_0|\) at the current angle. The proof of (1) applies unchanged since the scalar weight argument uses \(r>25,\ \log(nr)\in[\max(T,21),L+T]\), all of which hold for \((e^T-1)/\sqrt{T^2+\pi^2}\le r\le e^T,\ T\ge199\). In particular \(n/T^2\in[2500,2526]\). Put \(q_\ell=|\zeta_\ell|/r\) and \(z=q_\ell^{-2}-1\). The exact version of (2) replaces each \(c_i\) by
\[
 c_{\ell,i}=\frac{\lambda_i^2+2\lambda_i e^T\sin\alpha/(\alpha+\beta_\ell)}
                              {|\zeta_0+\lambda_i|^2}.
\]
When needed take limits at \(\ell=-1,\alpha=\pi\). Let \(\theta=\arg\zeta_0\). As proved in the [growing-disk estimate](effective_growing_disk.md), \(0\le\theta\le\pi-\arctan(\pi/T)\).

For \(\ell\ne0,-1\), the extra term in \(c_{\ell,i}\) is nonpositive or its denominator \(\alpha+\beta_\ell\ge2\pi\). Off the middle group \(r/2<\lambda_i<2r\) the positive part of this extra term sums to at most \(3(T+4)V\), by \(|\zeta_0+\lambda_i|\ge(r+\lambda_i)/3\) and \(e^T/r<T+4\). In the middle group,
\[
                            c_{\ell,i}<0.21 T^2 .
\]
Indeed the \(\lambda_i^2\) term is at most \(1+T^2/\pi^2\), by maximizing \(a^2/(1+2a\cos\theta+a^2)\) for \(a=\lambda_i/r\ge0\). If \(\theta\le\pi/2\) the extra term is at most \((T+4)/(2\pi)\). Otherwise \(\sin(\arg(x-1))\le \sin\theta\), because \(\arg(x-1)=\theta+\arg(T+i\alpha)\in[\theta,\pi]\). Thus it costs at most \(\sqrt{T^2+\pi^2}\tan(\theta/2)/(2\pi)\), by \(2a\sin\theta/(1+2a\cos\theta+a^2)\le\tan(\theta/2)\). The half-angle bound \(\tan(\theta/2)\le(\sqrt{T^2+\pi^2}+T)/\pi\) gives the assertion.

For \(z\le1\) apply the same separate small and large shift bounds to the \(\lambda_i^2\) term as in the real test. Inserting the nonnegative part of the extra term in \(\log(1+zc)\) costs at most \(z\) times its size. Therefore
\[
 2\log|G(\zeta_\ell)/G(\zeta_0)|
 \le -(n+1-1.5m)z\log2+z[18+3(T+4)]V
             +4.5V\log(1+0.21T^2 z) < -0.1 n z.
\]
For the last step \(T^2z\ge 4\pi^2 T^2/(T^2+\pi^2)>39.4\), so \(\log(1+0.21 T^2z)<0.057 T^2z\); use \(V\le2n/T^2,\ m\le2n/T\). For \(\ell=b\ge1\) or \(\ell=-1-b,\ b\ge1\), \(z\ge4\pi^2 b^2/(T^2+\pi^2)\). Summing the Gaussian upper bound costs less than \(e^{-1000}\). For \(z>1\) the radial and angular comparison remains valid at every angle, by the indicated bound on \(\theta\), giving \(q_\ell^2 e^{-0.12n}\). The sum of \(q_\ell^2\) over the omitted poles is at most \(2(T^2+\pi^2)\). In particular the total omitted ratio is below \(10^{-100}\).

For \(\ell=-1,\ \alpha<\pi\) the extra term in \(c_{\ell,i}\) is nonpositive. The three shift groups now give
\[
 \sum_{\lambda_i>0}(1-c_{\ell,i})
 \ge n-1-1.5m-18V-4.5V(1+T^2/\pi^2)>0.07n .
\]
Here the numerical bound follows already from \(1-3/199-45/199^2-9/\pi^2>0.071\). Write \(Q(\alpha)=G(\zeta_{-1})/G(\zeta_0)\). The product comparison gives
\[
 |Q(\alpha)|\le\exp[-0.035 n(1-q_{-1}^2)],\qquad
 1-q_{-1}^2=4\pi(\pi-\alpha)/(T^2+(2\pi-\alpha)^2).
\]
Throughout \(\pi-\alpha\ge10^{-35}\), this leaves \(1-|Q|>10^{-33}\), more than the omitted-pole error.

It remains to choose the radius once, so that the negative-axis phase can be controlled to the endpoint. At \(\alpha=\pi\) the function \(\log r(T)\) has derivative between \(0.99\) and 1 on our interval. There are at most \(51000\) shifts with \(\log(\lambda_i/r(T_m))\in[-2,1]\). Indeed each such shift contributes \(u_i(1-u_i)>0.1\) at \(T_m\), and (1) there gives \(V\le5000\). In the interval of \(\log r\)-values of length at least \(0.99\), there is thus a gap of length at least \(0.99/51001\) after deleting all positive-shift logarithms. In its middle half all shifts satisfy
\[
  |\lambda_i-r|/(\lambda_i+r)>10^{-6}
\]
(including shifts beyond the interval and the zero shifts). This half-gap has length in \(T\) at least \(0.99/102002\). The phase derivative there exceeds \(1800\pi\) by the preceding section. Its image therefore contains a point with \(|\cos\Phi(T)|>0.01\). Fix this \(T\) and let \(r_*=|\zeta_0(T,\pi)|,\ \epsilon=10^{-6}\).

For \(\pi-\alpha\le10^{-35}\), the two branches \(\ell=0,-1\) change from their endpoint values by at most \(4\cdot10^{-35}r_*\), since \(|\partial_\alpha\log\zeta_\ell|<3\). Each \(|\lambda_i+\zeta_\ell|\ge\epsilon(\lambda_i+r_*)/2\). Put \(w_{\ell,i}=\zeta_\ell/(\lambda_i+\zeta_\ell)\), \(a=i x/(x-1),\ b_\ell=i/(T+i\beta_\ell)\), with \(i\) in these two formulas the imaginary unit. Then
\[
  (\log Q)'=(a-b_{-1})\sum_i(w_{-1,i}-w_{0,i})
                        +(b_0-b_{-1})\sum_i w_{0,i}.
\]
The first sum has modulus at most \(40 V_*/(T\epsilon^2)\), since \(|\zeta_{-1}-\zeta_0|\le 7r_*/T\) and \(V_*=\sum_i\lambda_i r_*/(\lambda_i+r_*)^2\le5052\). The second is at most \(3(n+1)/\epsilon\), and \(|b_0-b_{-1}|\le2\pi/T^2\). These estimates give \(|(\log Q)'|<10^{17}\), independent of \(n\). At the endpoint \(Q(\pi)=e^{-2i\Phi(T)}\) and \(\Re(1+Q(\pi))=2\cos^2\Phi(T)>0.0002\). The derivative bound and omitted ratios preserve \(\Re(H_n/G(\zeta_0))>0\) on the endpoint strip. The preceding dominance proves the same on the rest of the upper semicircle.

Starting from the positive axis, \(G(\zeta_0)\) has net argument change \(\Phi(T)\), by the upper-half-plane arguments of its factors. The quotient begins positive and stays in the open right half-plane, while \(H_n(-e^T)\) is real. Hence the upper semicircle has net argument \(k\pi\) for the integer \(k\) nearest \(\Phi(T)/\pi\); there are exactly \(k\) roots inside by reflection. Each integer-phase test up to the final circle already supplies the indicated independent sign change. If the rounding goes upwards, \(H_n(-e^T)\) has the opposite sign to the last integer test, yielding the last crossing as well. Together with the known inner-disk roots these account for all \(k\) roots, each once. The lower bound on \(k\) follows from \(\Phi(T)/\pi> n-499\sqrt n\) as before.

## A real-axis criterion and its two outer tests at each fixed rank

There is a sufficient sign criterion with no upper radial restriction. For a given \(n\ge160\), retain the inner counted circle of log radius \(T_0\in(0,0.13]\) used above. If
\[
       (-1)^k H_n(-e^T)>0\quad\text{whenever}\quad
                   T>T_0,\qquad \Phi(T)=k\pi,                    \tag{3}
\]
then the entire row has only simple real zeros. Indeed the phase is strictly increasing and tends to \((n+1)\pi\) as \(T\to\infty\), since every shift is fixed and \(r\to\infty,\ \arg\zeta_0\to\pi\). Its final attained integer multiple is \(n\pi\). The sign changes from the inner count therefore account for \(n\) roots, including zero. Condition (3) is established above up to \(T=\sqrt n/50\) for \(n\ge10^8\). The following calculation verifies both types of test at every **fixed** outer rank as \(n\to\infty\).

Fix \(L\ge1\) and let \(t_L=\log(1+1/L),\ c_L=1/t_L\in(L,L+1)\). The tests at \(k=n+2-2L,\ n+1-2L\) satisfy, respectively,
\[
 \begin{split}
 T_{n+2-2L}
   &=\pi\cot\!\left(\frac{L\pi}{n+2-L}\right)+O_L(n e^{-b_L n}),\\
 T_{n+1-2L}
   &=nt_L+\log t_L+
       \frac{L-1+(\log t_L-\pi\cot(\pi/t_L))/t_L}{n}
       +O_L(n^{-2}) ,
 \end{split}                                                     \tag{4}
\]
for some \(b_L>0\), and both obey (3) for all sufficiently large \(n\).

To prove this, set \(\gamma=\pi-\arctan(\pi/T)\), so \(\zeta_0=r e^{i\gamma}\). In \(G\), the factor of degree \(n+1-h\) has radial weight proportional to \((n-h)!E(n,h)r^{-h}\). At \(T=n/L+O_L(1)\), \(h=L-1\) dominates all other terms by \(O_L(e^{-b_L n})\) in relative total. At \(T=nt_L+O_L(1)\), the same bound holds for the terms other than \(L-1,L\), relative to \(h=L-1\). For completeness, on any fixed finite set of \(h\)'s, \(E(n,h)=(h+1)^n(1+O_h(n e^{-n/(h+1)}))\) and \((n-h)!/n!=n^{-h}(1+O_h(n^{-1}))\). With \(\tau=T/n\), the limiting exponential weight is \((h+1)e^{-\tau h}\), whose unique maximum or two adjacent maxima have the indices just stated by consecutive ratios. For the whole tail one can use \((n-h)!/n!\le(e/n)^h,\ E(n,h)\le(h+1)^n\). Relative to the constant factor \(n!\), this gives the \(n\)-th-power bound \(\exp[n\log(h+1)-Th+O_L(h)]\) since \(r^{-1}=O_L(n e^{-T})\). Beyond a sufficiently large fixed \(h\) the successive ratios of this upper bound are at most \(e^{-c n}\) for fixed \(c>0\). This justifies the exponential errors, uniformly on each specified bounded offset interval.

In the single-term case, continue from argument zero along \(r e^{i\alpha},0\le\alpha\le\gamma\). Dividing by the dominant monomial leaves a function uniformly within \(O_L(e^{-b_L n})\) of one, so the unwrapped phase is \((n+2-L)\gamma+O_L(e^{-b_L n})\). The proposed cotangent radius is \(n/L+O_L(1)\); there the leading phase is exactly \((n+2-2L)\pi\), with derivative comparable to \(1/n\) in a fixed neighborhood. Bracketing and monotonicity prove the first line of (4). In the reciprocal double sum at this radius both coordinate indices have the unique limiting scalar maximizer \(L\). Only its \((L,L)\) term survives exponentially after normalization, as in the [fixed-cluster proof](exterior.md). The reciprocal sign is positive there because its exponent \(2L-2\) is even. Passing back to \(H_n\) multiplies by \((-1)^n\), proving (3).

In the adjacent-cell case write \(T=nt_L+u,\ M=n+2-L,\ \varepsilon=\pi-\gamma\). The ratio of the two radial weights is
\[
 \rho=\frac{E(n,L)}{(n-L+1)E(n,L-1)}
        \frac{\sqrt{T^2+\pi^2}}{1+e^T}
      =t_L e^{-u}\left[1+\frac{u/t_L+L-1}{n}+O_L(n^{-2})\right] .
\]
The angular factor after division by the degree-\(M\) term is \(1+\rho e^{-i\gamma}+O_L(e^{-b_L n})\). At each fixed \(u\ne\log t_L\), the unwrapped argument correction tends to \(0\) if \(\rho<1\), and to \(-\pi\) if \(\rho>1\) (use the corresponding binomial on the full arc). Meanwhile \(M\gamma=M\pi-c_L\pi+o(1)\). Since \(L<c_L<L+1\), the unique test at \(k=n+1-2L\) consequently has \(u\to\log t_L\). At the test the imaginary part vanishes. After division by the radial scalar and the sign \((-1)^M\), this gives
\[
               -\sin(M\varepsilon)+\rho\sin((M-1)\varepsilon)
                        =O_L(e^{-b_L n}).
\]
Both sine arguments tend to \(\pi c_L\), whose sine is nonzero. Taking their ratio gives \(\rho=1+\pi\cot(\pi c_L)/(n t_L)+O_L(n^{-2})\), and substitution into the weight ratio gives the second line of (4).

At this test the variable \(v=e^{-u}\) tends to \(c_L\). The [true four-cell limit](paired_edge.md) of the normalized reciprocal row at \(w=-e^{-nt_L}v\) is the positive monomial \(v^{2L-2}\) times
\[
         Q_L(v)=1-v/L+\bigl(L/(L+1)\bigr)^{L-1}v(v/(L+1)-1).
\]
It is strictly negative throughout \(L\le v\le L+1\), since both terms are nonpositive and at least one is strictly negative. Thus the reciprocal test sign is negative, and the sign in the original row is \((-1)^{n+1}\), as required in (3). This gives a direct comparison at the outer test where the nearest single pole by itself almost vanishes. For growing \(L\), uniform verification of (3) throughout the unproved middle range remains open.
