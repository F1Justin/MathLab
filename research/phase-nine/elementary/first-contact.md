# The exact asymptotic strength of the first contact

Fix \(j\ge4\), \(r=j-1\) and the ordinary rows \(A=P_{n,j},B=P_{n-r,j},C=P_{n-2r,j}\). For sufficiently large \(n\), let \(d_n^*\) be the first positive \(d\) for which a strictly negative zero of \(B-d(1-t)C\) is a zero of \(A\). Then
\[
                 d_n^*\sim\frac{n^{j-2}}{2(j-2)!}.                       \tag{1}
\]
For \(0<d<d_n^*\) the entire pencil is strictly negative-rooted and \(AC<0\) at each anchor. At \(d=d_n^*\) a strictly negative anchor has \(AC=0\), and immediately above this value some strictly negative anchor has \(AC>0\). At threshold four the constant is \(1/4\). This contact concerns the stronger sign \(AC<0\); at the contact \(10B^2-AC=10B^2>0\).

The [all-rank proof](all-rank-anchors.md) gives \(C\prec B\prec A\) and strictly increasing simple anchor branches. At a zero \(-x\) of \(A\) we have \(B\ne0\). Set
\[
 L_n=\max_{A(-x)=0}\left((1+x)\frac{C(-x)}{B(-x)}\right)_+,\qquad (v)_+=\max(0,v).
\]
Every positive term in this maximum gives a genuine contact, with strength its reciprocal, since \(B(-x)=d(1+x)C(-x)\). We prove \(n^{r-1}L_n\to2(r-1)!\). The earlier left-tail theorem excludes positive terms at \(x\ge D_j n\), as such a term would produce a positive-strength anchor with \(A=0\) there. At the other zeros, the common contour of the all-rank proof gives exactly
\[
 n^{r-1}(1+x)\frac{C(-x)}{B(-x)}=
 \frac{n^r}{(n-r)_r}\;\frac{(1+x)R^r}{n}\;\frac{I_{-2r}}{I_{-r}}.       \tag{2}
\]

On a compact interval of limiting saddle radii let \(z=R e^{iq}\), \(T=e^z-1-\sum_{h=1}^r z^h/h!\) and \(H=zT'(z)\). The ordinary-row saddle facts give \(0<q<\pi/j\), \(H<0\) real, \(\Im T(z)>0\), and \(x/n=\tau=-1/H\). The two centered negative insertions at an \(A\)-zero give \(I_{-2r}/I_{-r}=2\cos(rq)+o(1)\), uniformly on each compact radius interval. [Ordinary-row angular minimum and saddle estimates](../../../papers/editions/large-blocks/large-blocks.tex)

We show \(\tau R^r (\cos(rq))_+<(r-1)!\). When \(\cos(rq)>0\), one has \(rq<\pi/2\). If \(R\le1\), the identity
\[
 H=\frac{z^{r+1}}{(r-1)!}\int_0^1(1-u)^{r-1}e^{uz}\,du
\]
places the argument of the integral between 0 and \(\Im z=R\sin q\), since this interval has length less than \(\pi\). The argument of the product then lies strictly between 0 and \((r+2)q<\pi\), contradicting \(H<0\). Hence \(R>1\). The identity \(T=H/z-z^r/r!\) and \(\Im T>0\) now give
\[
 |H|>\frac{R^{r+1}\sin(rq)}{r!\sin q}
     >\frac{R^r\cos(rq)}{(r-1)!},
\]
where \(\tan(rq)>r\tan q>r\sin q\) follows from strict convexity of the tangent. This proves the compact-radius bound.

Consider next any sequence of zeros with saddle radius tending to infinity. Let \(s_n\) solve \(zS'(z)=n\), \(S=\sum_{h=1}^r z^h/h!\), so \(s_n^r/n\to(r-1)!\). In the growing circular regime \(R=|b+iy|\), with \(b\le s_n-M_0\), bounded \(y\), and \(xe^b\ll_j n/b\). Thus \(R^r/n\le(r-1)!+o(1)\) and \(xR^r/n=O_j(b^{r-1}e^{-b})=o(1)\). In the bounded-offset and fold regimes \(R=s_n+O_j(1)\), while \(x=O_j(s_n^{r-2}e^{-s_n})=o(1)\), giving the same bound on the middle factor of (2).

The last factor of (2) tends to 2 along these growing radii. On separated moving saddles and bounded-offset saddles away from the coalescence, the centered insertion errors tend to zero and \(q\to0\). Near the fold the errors tend to zero when \(L y^3\to\infty\), where \(L\asymp_j s_n^{r-2}\). At an \(A\)-zero the common scalar phase then has \(|\sin G|\to1\), so division of the two centered insertions gives \(2\cos(rq)+o(1)\to2\). When \(Ly^3\) stays bounded, the exact fold expansion \(x-x_*=O(x_*y^2)\) and \(\Delta/x_*\asymp L^{-2/3}\) put the zero in a fixed compact Airy coordinate interval. There the two difference insertions, divided by \(r\delta/a\) and \(2r\delta/a\) respectively, both converge to the same signed derivative of the Airy function. The limiting zero is simple, hence the unscaled ratio again tends to 2. Equivalently, the finite Airy side of each chosen cut consists of the fixed ranks covered in the all-rank proof. These alternatives also cover subsequences that oscillate between regimes by extracting further subsequences.

Together these estimates give \(\limsup n^{r-1}L_n\le2(r-1)!\). For the reverse inequality take the rightmost \(A\)-zero at the first Airy level. With the real fold radius \(R=a=s_n+1+o(1)\), one has \(R^r/n\to(r-1)!\), \(x\to0\), and \(I_{-2r}/I_{-r}\to2\). Its term is therefore positive for large \(n\) and attains the limiting constant. This proves (1).

The branch that reaches zero does so at \(B(0)/C(0)\ge\binom{n-r-1}{r-1}\sim n^{r-1}/(r-1)!\), strictly after \(d_n^*\) for large \(n\). Thus every anchor stays negative through the first contact. The initial signs are strictly negative by the all-rank proof, no branch crosses a pole of \(C\), and the maximum above characterizes all potential crossings of \(A\). At a first contact \(C\ne0\), the \(A\)-zero is simple and the local derivative of the moving anchor is strictly positive and finite. Consequently \(AC\) changes sign across the contact. The argument determines the leading constant and exhibits an asymptotically attaining Airy rank. It does not identify which finite rank makes the first contact at a given order.
