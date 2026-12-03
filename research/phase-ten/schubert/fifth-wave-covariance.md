# Every finite balance on a band in the fifth half-wave

Let \(A_i(r)=P_i^{(1,1)}(r)/(i+1)\), \(r=\cos\theta\). Whenever
\[
        0<\theta\le1/32,\qquad 115/8\le k\theta\le29/2 ,
\]
every integer \(1\le j<k\) satisfies \(A_j(r)A_{k-j}(r)<A_k(r)\). At every genuine rank-\(n\) positive Jacobi node in this band, \(k<n\), the empty two-column increment is strictly positive for **every** first height \(1\le H<k\).

Write \(g(x)=2J_1(x)/x\) and \(b(x)=8J_2(x)/x^2\). The [positive angular dilation](positive-bessel-dilations.md) and its [raised analogue](../verification/true-second-wave-certificate.md) give, at the actual integer degrees,
\[
 \left|A_i-g((i+3/2)\theta)\right|
       \le\frac{9\theta^2}{32-9\theta^2}<3/10000,\qquad
 \left|B_i-b((i+5/2)\theta)\right|
       \le\frac{25\theta^2}{48-25\theta^2}<1/1900 ,
\]
where \(B_i\) is the normalized \((2,2)\) Jacobi polynomial. We use the scalar inequalities
\[
 \begin{split}
 &g(x)>22/1000 &&(115/8\le x\le233/16),\
 &b(x)<-1/1000 &&(99/8\le x\le465/32),\
 &|g(x)|\le1/5 &&(25/8\le x<\infty).
 \end{split}                                                         \tag{1}
\]
Here are exact rational checks for the endpoints. Define
\[
 F_{s,M}(x)=\sum_{l=0}^M\frac{s!(-x^2/4)^l}{l!(l+s)!}.
\]
At \(x=115/8,233/16\) one has \(F_{1,25}(x)>22/1000\). At \(x=99/8,465/32\) one has \(F_{2,24}(x)<-1/1000\). Finally \(F_{1,4}(25/8)<1/5\). Each comparison is a finite rational inequality, obtained by multiplying by \(M!(M+s)!(4q^2)^M\) for \(x=p/q\). The ensuing tails start with decreasing magnitudes and their leading sign gives the displayed one-sided bounds. The scaled Bessel functions \(\sqrt{x}J_s(x)\) have Dirichlet zero gaps greater than \(\pi\) for \(s=1,2\), by their positive inverse-square potential. Each of the first two intervals has length less than \(\pi\), so the signs at its two endpoints persist. On a positive \(g\) interval \((x^3g')'=-x^3g<0\), placing the minimum at an endpoint. On a negative \(b\) interval \((x^5b')'=-x^5b>0\), placing the maximum at an endpoint. For the last assertion in (1), \(g'=-xb/4<0\) up to \(5.1\) by the [first raised lobe](true-second-wave.md), and \(|g(x)|\le2x^{-3/2}<1/5\) for \(x\ge5.1\) by the [Bessel envelope](arbitrary-exceptional-height.md).

By symmetry suppose \(j\le k/2\) and put \(s=j\theta\), \(t=k\theta\). The first inequality in (1) gives \(A_k>217/10000\).

* If \(s\le1\), the [finite raised covariance formula](true-second-wave.md) averages \(B_{k-2q-2}\) for \(0\le q<j\). Every scaled raised argument \((k-2q+1/2)\theta\) lies in \([99/8,465/32]\). The second inequality in (1) and the raised remainder give a strictly negative value for every entry. Hence \(A_j A_{k-j}<A_k\).
* If \(1\le s\le25/8\), the positive dilation gives \(0<A_j\le1\), since all its Bessel arguments lie below the first positive \(J_1\) zero. The other argument \(y=(k-j+3/2)\theta\) lies in \([45/4,271/20]\). The [fourth zero](fourth-wave-marked-pair.md) satisfies \(13.32369<c_4<13.32370\). Its predecessor is below \(c_4-\pi<45/4\), and \(g\le0\) up to \(c_4\) on this interval. Above \(c_4\), the bound \(|g'(y)|\le 3y^{-3/2}\) gives \(g(y)<15/1000\). Thus \(A_{k-j}<153/10000\), which suffices regardless of its sign.
* For \(s\ge25/8\), the smaller degree satisfies \(|A_j|\le1/5+3/10000\). The other argument is at least \(115/16\), so \(|A_{k-j}|\le 2(115/16)^{-3/2}+3/10000<21/200+3/10000\). The product of the bounds is below \(217/10000\). This proves the strict covariance for every balance.

At a true node let \(c_i\) be its corresponding positive \(J_1\) zero. The [angular bracket](positive-bessel-dilations.md) gives \(0\le(n+3/2)\theta-c_i<1/100\) at \(\theta\le1/32\), by (2) there and \(c_i>3\). Thus \(i\ge5\), and the Bessel zero gap implies \(n\theta\ge c_i-3\theta/2>c_4+\pi-3/64>16.4\). The [finite reverse estimate](reverse-summed-perturbation.md) then gives
\[
      \sigma<\frac{0.751(14.5)}{16.4(16.4-14.5)}<0.351,\qquad
      |uW_{k-1}-\sin(k\theta)|\le\frac{\sigma}{1-\sigma}<0.55 .
\]
Indeed \(3\theta/(4\sin\theta)<0.751\) and \(\sin t>0.9\) on the stated band. The reverse factor \(V_k\) is a positive multiple of \(W_{k-1}\), hence is positive. The [empty increment identity](true-second-wave.md) adds its strictly positive single-column prefix to \(V_k\sum_{j=1}^H(A_k-A_jA_{k-j})\). This proves the asserted actual increment. The argument treats the empty group on the stated band; the three decorated groups on the fifth half-wave require their own estimates.

## Every decorated row beyond the fifth node

On the same band, at each true node of index at least six, **every admissible individual pair of every original decorated mask** has strictly positive numerator. In particular all four groups have strictly positive increments throughout the stated band at these indices.

Put \(R_j=uV_j\), \(f_j=D_{j,S}/(m_Su)\), and \(N=n\theta\). The zero-gap argument above gives \(N>c_4+2\pi-3/64>19.5\). The [true reverse bounds](../verification/true-third-wave-certificate.md) give
\[
 |R_j|\le (1-s/N)^{-3/2}
              \left(1-\frac{0.751s}{N(N-s)}\right)^{-1},\qquad s=j\theta .
\]
The right side increases in \(s\) and decreases in \(N\); in particular \(0<R_k<8.8\). The normalized drift is at least \(r(1-5\theta^2/4)>0.998\). The other terms are \(f_j(R_j-A_{k-j}R_k)+f_kR_k\).

Here \(f_k>0\) for all three raw masks. In fact \(D_{i,1}/u=-(i-1)u B_{i-2}/4\) and at \(i=k,k-1\) both raised arguments \((i+1/2)\theta\) are in the second interval of (1). Thus both first-mask values exceed \(14(1/1000-1/1900)/4>0.0016\). The other original masks use the shift \(D_{k,12}/u=D_{k,1}/u+uA_{k-2}/4\) and the average of this shifted value with \(rD_{k-1,1}/u\). Since \(|A_{k-2}|<0.038\) by the forward envelope, the shift has modulus less than \(0.0003\), proving the claim.

The early absolute bound is \(|f_j|<0.433\) by the semicircle estimate \(4/(3\pi)\) and the shift \(u/4\). For \(s\ge4\), the [differentiated Jacobi comparison and order-two Bessel envelope](free-outer-decorated-pairs.md) give
\[
 |f_j|\le 1.0003\left[
  \frac{1.6}{(s-1/64)^{3/2}\sqrt{1-15/[4(s-1/64)^2]}}
                      +\frac{2\theta^2}{s}\right]+\frac1{128}.
\]
The shifted first mask at \(j-1\) is included by using \(s-1/64\) for the Bessel argument and \(j+1>s/\theta\) for the error denominator. Applying these monotone bounds at the indicated endpoints yields

| interval for \(s\) | \(|f_j|\) below | \(|R_j|\) below | \(|A_{k-j}|\) at most |
| --- | ---: | ---: | ---: |
| \([0,4]\) | 0.433 | 1.44 | 0.061 |
| \([4,7.25]\) | 0.241 | 2.08 | 0.106 |
| \([7.25,10.5]\) | 0.096 | 3.36 | 0.201 |
| \([10.5,12.5]\) | 0.057 | 5.1 | 1 |
| \([12.5,14.5]\) | 0.047 | 8.8 | 1 |

The first two forward bounds use \(2(t-s)^{-3/2}+3/10000\), and the third uses the final inequality of (1). In each row the first bound times the sum of the second and \(8.8\) times the third is less than \(0.86\). This leaves a strictly positive numerator for every physically admissible pair. These are individual increments on a band; reconstructing an entire fifth-half-wave prefix also requires the intervening earlier increments or an independent initial prefix value.

## The reflected fifth-node test

The [fifth-node checker](check_fifth_wave_marks.py) treats the remaining node directly. It verifies opposite signs of \(g\) at \(16.470,16.471\). The zero between them is the fifth because the preceding fourth zero exceeds \(13.32369\), their separation is less than \(2\pi\), and the zero gap exceeds \(\pi\). For this angular range, (2) of the angular bracket gives \(0\le x-c_5<0.001\) with \(x=(n+3/2)\theta\), so \(16.470<x<16.472\).

At this node \(d_n=D_{n,1}/u\) is negative. The checker proves this sign by enclosing \(-d_n=(x-5\theta/2)(u/\theta)B_{n-2}/4\) with raised argument \(x-\theta\). Multiplying a marked numerator by \(|d_n|/r\) gives
\[
      |d_n|C_S/m_S+
        f_j[A_{n-j}-A_{k-j}A_{n-k}]+f_kA_{n-k}.
\]
The two reflected forward arguments are exactly \(x-s,x-t\). The program evaluates the bracketed form and its expanded counterpart, keeping their larger lower bound. The first-mask identity and the two exact shifts above cover all three masks throughout each continuous rectangle.

The mesh has width \(1/32\) in \(s,t\), with one angular interval \(0\le\theta\le1/32\). For general integer \(p\ge1\), the normalized Bessel function \(g_p(y)=2^p p!J_p(y)/y^p\) has derivative \(-y g_{p+1}(y)/(2p+2)\) and \(|g_p''|\le1/(2p+2)\) by its symmetric beta second moment. Thus on a small interval with midpoint \(M\) and half-length \(h\), its departure from its midpoint value is at most \(M|g_{p+1}(M)|h/(2p+2)+h^2/(4p+4)\). The existing exact alternating checker encloses each midpoint, and both rounding steps to multiples of \(2^{-24}\) are outward. Adding the finite-degree dilational errors above yields the forward enclosure. These are pointwise enclosures throughout whole rectangles, including the triangular diagonal cells.

The Kanako run covered all 1,850 fifth-node cells. The three lower numerators were 147372, 144110 and 147372 over \(2^{24}\), all positive, with their minima in cell \((70,463)\). This gives the three stated marked increments on the band. [Exact worker receipt](../verification/bounded-convolution-31-33.log).
