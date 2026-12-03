# Fixed-degree rational tests for the entire free upper triangle

Let \(u=\sin\theta, r=\cos\theta\) for \(0\le\theta\le\pi/2\), and \(3\le H\le K\). Throughout \(Hu\le17/20\), **every individual admissible raw pair has the strict free sign**, with no upper bound on \(K\). At \(r\ge63/64\) all groups strictly increase with the second height whenever the added index \(k>H\) has \(ku\ge25\). In this angular region, positivity at all heights therefore reduces to the scaled triangle \(17/20<Hu\le Ku<25\). On \(1/2\le r\le63/64\) the [broader frequency bound](free-frequency-cutoff.md) gives the cutoff 128. Each bounded-frequency strip admits a fixed-degree polynomial sufficient test in the two integer height variables and one continuous spectral variable. Its degree is independent of both heights, and the construction retains the original two masks in the combined group.

## A pointwise first-height strip

Put \(X=Hu\le17/20\); then \(u\le17/60\) and \(r>23/24\). The semicircle representation \(A_i=\mathbb E Z^i,\ Z=r+iuV\), with \(\mathbb E V=0,\ \mathbb EV^2=1/4\), gives
\[
 |D_{i,1}|/u\le\min(3/7,(i-1)u/4).
\]
For the second estimate subtract \(r^{i-1}\) inside \(\mathbb E[VZ^{i-1}]\), and use the difference-of-powers formula and \(|Z|\le1\). The two exact mask shifts yield \(|D_{i,2}|/u\le\min(6/7+u/4,(i-1)u/2)\) and \(|D_{i,12}|/u\le\min(3/7+u/4,iu/4)\). These use \(|A_{i-2}|\le1\). For a pair \(j<k\), the correction to the raw constant drift \(C\) is
\[
 [F_j U_{j-1}+F_k U_{k-1}-F_j A_{k-j}U_{k-1}]/r .
\]
Since \(|U_{j-1}|\le j\) and \(|U_{k-1}|\le1/u\), its magnitude times \(r\) is at most \((1+X)|F_j|/u+|F_k|/u\). For the raw first, second and two-short masks this is respectively at most
\[
 (1+X)X/4+3/7,\qquad (1+X)X/2+6/7+u/4,\qquad (1+X)X/4+3/7+u/4 .
\]
At \(X\le17/20,\ u\le17/60,\ r>23/24\) these are strictly below the respective \(rC=r,\ r(2-5u^2/2),\ r(1-u^2/2)\) by rational substitution.

For the empty mask, \(|A_k-A_jA_{k-j}|\le ju/2\) by the [semicircle covariance bound](angular-two-cut.md). When \(j\ge2\),
\[
 A_j\ge1-\frac{j(j+3)u^2}{4(1+r)}\ge1-\frac{(5/2)X^2}{4(1+r)}>3/4,
 \qquad U_{j-1}/j\ge1-\frac{(X/r)^2}{6}>5/6 .
\]
The first bound uses the Jacobi derivative bound at one and the second uses \(\theta\le u/r\). Thus the first term contributes more than \(j/2\) before division by \(r\), exceeding the possible covariance loss. At \(j=1\) the first term is \(r>1/2\). The endpoint \(u=0\) follows by the free polynomial values. These estimates prove the assertion for all raw masks separately.

## The full first half-wave

If \(r\ge63/64\) and \(K\theta\le\pi\), **every admissible raw pair is strictly positive**. For the empty mask fix \(j<k\), \(z=j\theta, w=k\theta\). Differencing both powers in the semicircle covariance gives \(|A_k-A_jA_{k-j}|\le j(k-j)u^2/4\). Since \(0<z<w\le\pi\), multiplying the empty pair by \(ru\) leaves a main term \(A_j\sin z\) and a possible loss bounded by
\[
 \tfrac14 z(w-z)\sin w\le\tfrac14 z(w-z)(\pi-w)\le z(\pi-z)^2/16 .
\]
At \(z\le\pi/2\) it suffices that \(A_j>\pi(\pi-z)^2/32\), since \(\sin z\ge2z/\pi\). The lower bound \(A_j\ge1-(z^2+0.54z)/[4(1+63/64)]\) follows from \(ju\le z, u<0.18\). Subtracting \(\pi(\pi-z)^2/32\) from this quadratic gives a concave function strictly positive at both 0 and \(\pi/2\), as is seen using \(\pi<22/7\).

For \(\pi/2\le z<\pi\), \(\sin z\ge2(\pi-z)/\pi\), so it suffices that \(A_j>\pi z(\pi-z)/32\). Put \(d_0=(1-r)/2\) and \(T=j(j+3)d_0\le T_*(z)=(32/127)(z^2+0.54z)<3\). The [Jacobi expansion at one](marked-arches.md) gives the uniform lower bound
\[
 A_j\ge1-T/2+T^2/12-T^3/144-d_0T/3
       \ge 1-(193/384)T_*(z)+T_*(z)^2/16=:\mathcal A(z).
\]
The successive absolute terms decrease after the first power since \(T<3\). The same lower bound for \(j=1,2\) follows directly by dropping the zero later factors (for \(j=1\), \(T=4d_0\)). The quadratic used for the lower bound decreases through \(0\le T\le3\). Both \(\mathcal A(z)\) and \(\pi z(\pi-z)/32\) decrease for \(z\ge\pi/2\). The following conservative rational bounds follow by evaluating the first expression at the right endpoint and the second at the left, using \(\pi<22/7\).

| angular interval | lower bound for \(\mathcal A\) | upper bound for \(\pi z(\pi-z)/32\) |
| --- | ---: | ---: |
| \([\pi/2,2.3]\) | 0.32 | 0.25 |
| \([2.3,2.6]\) | 0.22 | 0.20 |
| \([2.6,2.8]\) | 0.15 | 0.14 |
| \([2.8,3]\) | 0.10 | 0.095 |
| \([3,\pi]\) | 0.06 | 0.043 |

This proves the strict empty sign and also gives \(A_m>0\) for all degrees \(m\le K\) on this first half-wave.

For the decorated terms, write \(B_l=P_l^{(2,2)}(r)/P_l^{(2,2)}(1)\). The Jacobi derivative identities give \(D_{i,1}=-(i-1)u^2 B_{i-2}/4\) for \(i\ge2\) and \(B_l\ge1-l(l+5)u^2/[6(1+r)]\). In the last estimate one uses \(|B_l'(r)|\le B_l'(1)\) from the positive-parameter Jacobi integral. For \(i\le9\) we have \(B_{i-2}>3/4\), using \(iu<9(0.18)\). For \(i\ge10\), using \(iu\le\pi\) gives \(B_{i-2}\ge1-(\pi^2+0.18\pi)/[6(1+63/64)]>0.12\). Thus \((i-1)B_{i-2}>1\ge A_{i-2}\) whenever \(i\ge3\). It follows that \(D_{i,12}=D_{i,1}+u^2A_{i-2}/4\le0\) and \(D_{i,2}=D_{i,12}+rD_{i-1,1}\le0\). The nonnegative shift also gives \(|D_{i,12}|/u\le3/7\) and \(|D_{i,2}|/u\le6/7\). In each raw mask the subtracted triple \(F_j A_{k-j}U_{k-1}/r\) is nonpositive. The two possible single-term losses together are bounded by \(2(3/7)/r\) in the first and two-short masks and by \(2(6/7)/r\) in the second mask. Their respective drifts \(1,1-u^2/2,2-5u^2/2\) strictly exceed those bounds. This proves the full half-wave assertion, including its upper endpoint.

## All larger second frequencies at the outer angles

Assume \(r\ge63/64\), so \(u<0.18\), and put \(X=Hu,\ Y=ku\ge25\). For the empty increment its scaled main term is \(r u^2S_H\), as in [the increment identity](free-frequency-cutoff.md). If \(X\le17/20\) the pointwise result above applies. When \(17/20\le X\le2\), every \(j\le H\) has
\[
 A_j\ge1-\frac{X^2+3Xu}{4(1+r)}>0.35,\qquad
 U_{j-1}/j\ge1-(X/r)^2/6>0.30.
\]
Therefore \(r u^2 S_H=u^2\sum_{j=1}^H A_jU_{j-1}>X^2/20\). Since \((k-j)u\ge Y-X\), the absolute error from the other two terms is bounded by
\[
       2X\big[Y^{-3/2}+(Y-X)^{-3/2}\big]<4X/23^{3/2}<X^2/20.       \tag{4}
\]
Here and below the Jacobi bound \(|A_j|\le2(ju)^{-3/2}\) is used at scaled indices above two.

For \(2\le X\le\pi\) use the half-mass Fejér identity in [the same proof](free-frequency-cutoff.md). Each retained frequency \(v=(m+1)2\theta\) has \(v\ge X\). As \(2\theta/\sin(2\theta)\le r^{-2}\), the sine ratio is at most \((64/63)^2/2\). The main term exceeds \((63/256)[1-(64/63)^2/2]>0.118\); (4) before its second inequality costs at most \(2\pi[25^{-3/2}+(25-\pi)^{-3/2}]<0.113\). For \(\pi\le X\le5\), the ratio is nonpositive up to \(v=2\pi\) and at most \((64/63)^2/(2\pi)\) thereafter. The main term exceeds 0.205 and the same error is below \(10(25^{-3/2}+20^{-3/2})<0.192\).

For \(5\le X\le8\) the large-\(X\) prefix estimate \(2r-8\sqrt2/(\pi\sqrt X)\) exceeds 0.357, while the error in (4) is at most \(16(25^{-3/2}+17^{-3/2})<0.357\). For \(8\le X\le12\) the same lower bound exceeds 0.69, and splitting the convolution at \(k/2\) gives total error at most \((2X+60)/Y^{3/2}\le84/125<0.68\). For \(X\ge12\) the lower bound exceeds 0.92 and the error is at most \(2/\sqrt{25}+60/25^{3/2}=0.88\). These cases prove strict increase of the empty quotient. Here \(H=1,2\), if used as starting prefixes, automatically fall in the small-\(X\) case since \(u<0.18\) and \(r>23/24\).

For the decorated masks the individual first-row contribution \(C+F_jU_{j-1}/r\) already exceeds \(1/2\). Indeed \(|D_{j,1}|/u\le3/7,\ |D_{j,2}|/u\le6/7+0.18/4,\ |D_{j,12}|/u\le3/7+0.18/4\), and their raw drifts are \(1,2-5u^2/2,1-u^2/2\). At scaled degree \(iu\ge12.5\), the differentiated central-energy bound in [the frequency proof](free-frequency-cutoff.md) gives \(|D_{i,1}|/u, |D_{i-1,1}|/u<2.1(iu)^{-3/2}\): the earlier degree times \(u\) is at least \(iu-0.36\), so the bound on its factor is \((\sqrt3+3/(12.5-0.36))[12.5/(12.5-0.36)]^{3/2}<2.1\). The shifted \(u A_{i-2}/4\) costs at most \(0.095(iu)^{-3/2}\). Each raw marked factor is therefore bounded by \(4.3(iu)^{-3/2}\) after division by \(u\), and by 1 with no degree restriction. One of \(ju,(k-j)u\) is at least \(Y/2\). The two remaining terms per pair divided by \(r\) have total absolute cost at most \((64/63)4.3(1+2^{3/2})/25^{3/2}<0.14\). Every new raw decorated pair is strictly positive, proving the increment assertion. In particular the fixed-degree reduction below only needs \(B\le25\) on this outer angular band, with \(D\le86\).

## A height-independent degree on each frequency strip

Fix any integer \(B\ge1\). Suppose \(Ku\le B\) and \(K\ge3B\), and put \(s=u^2,\ \sigma=K^2s\). For each group expand the free quotient at \(s=0\) as \(Q^*_{G,H,K}=\sum_{p\ge0} b_{G,p}(H,K)s^p\). The coefficients are exact rational polynomials in \(H,K\), with
\[
 \deg b_{\varnothing,p}\le2p+3,\qquad
 \deg b_{G,p}\le2p+2\quad(G\text{ decorated}).                    \tag{1}
\]
Define \(J=\sum_{j=1}^H j(K-j)\) in the empty group. In a decorated group put \(J=\sum_{j>s_0}^H(K-j)\), where \(s_0\) is the smallest last short row among its original masks. Thus the combined group counts every allowed pair once, including its exceptional first-mask-only row \(j=2\). For each present group let \(D=3B+11\). Then
\[
 \left|Q^*_{G,H,K}-\sum_{p=0}^D b_{G,p}(H,K)(\sigma/K^2)^p\right|
                              < J/60000 .                          \tag{2}
\]
A single fixed rational polynomial sufficient for positivity throughout this strip is
\[
 \sum_{p=0}^{D} b_{G,p}(H,K)\sigma^p K^{2D-2p}
                    - J K^{2D}/60000\ \ge\ 0.                      \tag{3}
\]
Its total degree in the integer gaps \(H-3,K-H\) is at most \(2D+3\) for empty and \(2D+2\) for decorated, and its continuous degree is at most \(D\). The ranks do not occur. Any narrow band \(\sigma_0\le\sigma\le B^2\) may use the same polynomial. For heights \(K<3B\) and at fixed \(B\), only finitely many pairs remain. For \(B=4\), Kanako certified (3) for the empty group throughout \(9\le\sigma\le16,\ 26\le K,\ 3\le H\le K\). All 1,272 Newton columns had nonnegative Bernstein coefficients at \(D=23\) before any degree elevation. This proves the strict free empty sign in this frequency band at every such height. [Exact certificate record](../verification/scaled-four-empty.json)

For (1), the Taylor coefficients of \(A_j(\sqrt{1-s})\) and \(U_{j-1}(\sqrt{1-s})\) are respectively
\[
 \frac{(-1)^p}{4^p p!(p+1)!}\prod_{v=0}^{p-1}(j-2v)(j+3+2v),
 \qquad \frac{j(-1)^p}{(2p+1)!}\prod_{v=0}^{p-1}\big[j^2-(2v+1)^2\big] .
\]
They follow by substituting \(s=1-r^2\) in the Jacobi and Chebyshev equations, with values 1 and \(j\) at \(s=0\). No parity split is required, including at the terminating orders in one of the parities. The highest power of \(j\) in the coefficient of order \(p\) of \(A_j\) equals that of its bounded shifts. Therefore \([s^p]F_{j,S}\) for a decorated mask has degree at most \(2p-1\) for \(p\ge1\) and vanishes at order zero. Factors \(r,1/r,b,y\) have coefficients independent of the indices. Each empty pair coefficient has degree at most \(2p+1\) in \(j,k\). Each decorated pair coefficient has degree at most \(2p\), counting its constant drift also. Summation over \(s_0<j\le H,\ j<k\le K\) increases those degrees by at most two by the ordinary power-sum identities. Summing the two original masks separately handles their distinct lower endpoints.

For (2) work on the complex circle \(|s|=R=4B^2/K^2\le4/9\), with the analytic square root \(r=\sqrt{1-s}\) taking value one at zero. For either choice of \(\sqrt s\), \(|r\pm i\sqrt s|\le\sqrt{1+R}+\sqrt R\le e^{\sqrt R}\), and \(1/|r|\le3/\sqrt5<1.35\). Analytic continuation of the semicircle formula gives \(|A_i|\le e^{i\sqrt R}\); here and in the following bounds the integer \(i\) denotes the degree. The finite geometric sum for \(U_{i-1}\) gives \(|U_{i-1}|\le i e^{i\sqrt R}\). For independent copies \(Z,Z'\), the covariance identity \(A_k-A_jA_{k-j}=\tfrac12\mathbb E[(Z^j-Z'^j)(Z^{k-j}-Z'^{k-j})]\) gives \(|A_k-A_jA_{k-j}|\le2j\sqrt R\, e^{k\sqrt R}\) by differencing the short power. Its holomorphic meaning uses the bilinear product, without complex conjugation. The empty pair therefore has modulus at most \(1.35(1+4B) j e^{4B}\).

In the nonempty case the integral difference defining \(D_{i,1}\) gives \(|D_{i,1}|\le(3/7)\sqrt R\,e^{i\sqrt R}\). The two shift identities and \(|r|<1.21,\sqrt R\le2/3\) then yield \(|F_i|\le2\sqrt R\,e^{i\sqrt R}\) for each raw mask and also for their relevant combined factor at \(j\ge3\). The combined drift \(3-5s/2\) has modulus below 5, as do the separate and exceptional drifts. The three nonconstant terms cost at most \(1.35\cdot12B e^{4B}\) per pair. It follows that in every group the full quotient on the Cauchy circle is bounded by \(22(1+B)e^{4B}J\). As \(0\le s\le R/4\), the Cauchy coefficient bound and geometric summation make the relative Taylor tail at most \((22/3)(1+B)e^{4B}4^{-D}\). Finally \(e^4<55\) and \((B+1)(55/64)^B\le(1-55/64)^{-1}\). At \(D=3B+11\) the resulting bound is at most \(22\cdot64/(27\cdot4^{11})<1/60000\), proving (2).
