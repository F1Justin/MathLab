# Every moving root at threshold four from an explicit row

Let \(P_j=P_{j,4}\) count partitions of \(j\) labels by the number of blocks of size at least four, and set
\[
 A=P_{m+3},\qquad B=P_m,\qquad C=P_{m-3},\qquad F_d=B-d(1-t)C.
\]
For **every integer \(m\ge2003\)** and **every real \(0<d\le m/25\)**, all zeros of \(F_d\) are simple and negative and satisfy
\[
                        A(t)C(t)<0.                                    \tag{1}
\]
The original row index is \(n=m+3\). For \(n\ge2006\) this gives the actual \(p=7,d=1\) comparison \(10B(t)^2-A(t)C(t)>0\) at every root. The [four-step coefficient identity](quadratic-strength.md) below strengthens the cancellation interval to \(0<d\le m^2/50000\). The proof uses the previously certified ordinary-row contours and the [middle pencil comparison](effective-middle.md).

## Motion of the roots

Write \(H=B/[(1-t)C]\). By directed ordinary interlacing, every residue at a zero of \(C\) is strictly negative. The residue at \(1\) equals \(-B(1)/C(1)<0\). Since \(\deg C\le\deg B\le\deg C+1\), the polynomial part is constant. Thus \(H'>0\) on every real interval between poles. It increases from \(-\infty\) to \(+\infty\) between two consecutive poles. At \(-\infty\) its limit is a negative constant if \(\deg B=\deg C+1\), and zero if \(\deg B=\deg C\). At the rightmost pole it jumps to \(-\infty\), and its limit at \(+\infty\) is nonpositive. Thus \(H=d>0\) has exactly one solution left of the first pole and one between consecutive poles, all simple, and these exhaust \(\deg C+1=\deg F_d\). Every solution increases strictly and continuously with \(d\).

As \(d\downarrow0\) the branches start at the ordinary \(B\)-roots, where directed interlacing gives \(AC<0\). The one extra branch, when \(\deg B=\deg C\), starts at \(-\infty\). In that case \(\deg A=\deg C+1\), so \(AC\) is negative there. A branch cannot pass a zero of \(C\), since \(F_d=B\ne0\) at that pole. Its sign in (1) persists until it passes an \(A\)-zero. Strict positivity of \(H'\) rules out a double contact or exchange of root branches.

## The outer four ranks in a common physical coordinate

Use the [five windows in each residue](../../../snapshot/research/partitions/effective_outer.md) for the rows \(m+3,m,m-3\), all at least 2000. The parameter of row \(N\) has
\[
 t=-\frac{24\lfloor N/4\rfloor^5}{2500 X_N^4}.
\]
In the common coordinate \(X=X_m\), each window endpoint is multiplied by \((\lfloor m/4\rfloor/\lfloor N/4\rfloor)^{5/4}\). The floors differ by at most one, are at least 500, and the multiplicative change in either direction is less than \(0.003\). All displayed endpoints are at most \(16.65\), so their absolute changes are less than \(0.05\). Before rescaling the successive gaps in the interleaved four-residue table are at least \(0.21\). Hence their common-coordinate order is
\[
      (0,k)<(1,k)<(2,k)<(3,k)<(0,k+1)
\]
through the needed ranks. The first fourth-rank window starts above \(10.55\).

Set \(b=m\bmod4\). The \(A,B,C\) residues are \(b-1,b,b+1\) cyclically. On a positive-level branch, the moving root is to the right of its starting \(B\)-zero and to the left of the succeeding \(C\)-zero. For \(b=0,1,2\) the relevant endpoint windows are \((b,k),(b+1,k)\), and for \(b=3\) they are \((3,k),(0,k+1)\), with the additional interval from \(-\infty\) to \((0,1)\). None contains an \(A\)-zero by the strict order. All intervals meeting \(X\le10.5\) use ranks at most four, since a starting fourth-rank zero already exceeds \(10.55\). This proves (1) on that set for every \(d>0\), including on the extra branch. The physical coordinate increases with \(t\). At the middle contour's left endpoint \(R=250/m\) the [certified radius comparison](../../priority-frontier/partitions/effective_bulk.md) gives \(X<9.3\). The middle theorem proves (1) from this endpoint through \(R=13\).

## Quantitative separation at the inner fold

We use the base row \(m\) and the upper-half coefficient integral \(U\) on the [certified inner contour](../../priority-frontier/partitions/interlacing_four.md). Its range is from the radius-13 join to the terminal action \(\Theta=-1\). Write \(z=a+iy\), \(R=|z|\), \(q=\arg z\), \(s=\sin(3q)>0\), \(c=\cos(3q)\). Here \(a\ge12\), \(0<y<\pi\). Multiplication by \((R/z')^l\) in the integral defines \(U_l\). There is one common positive factor such that \(R^l P_{m+l}(t)/(m+l)!\) equals it times \(\Re(e^{i\Theta}U_l)\). The old centered integral is \(B_3=(e^{-3iq}U-U_3)/s\).

We extract two margins from the [existing strict interval tests](../../priority-frontier/partitions/check_interlacing_four.py). Write \(U^0,B_3^0\) for the exact integrals on the accepted central top path \(|w|\le16\), with the original real contour coordinate \(w=(\Im z'-y)/\eta\). The old tests inflate each scalar component by \(1/40\) and the flux modulus by \(1/5\). Consequently
\[
 \Re U^0-|B_3^0|>1/5+1/40,\qquad
 \Re(e^{-i}U^0)>(\cos1+\sin1)/40.                                     \tag{2}
\]
For the *actual* discarded integrals, the same analytic majorants give
\[
                   |U-U^0|<1/100,\qquad |B_3-B_3^0|<4/25.              \tag{3}
\]
In detail, put \(r=\sqrt{1+(\pi/12)^2}<1.035\), \(J=(24/23)\sqrt{5/4}<1.17\),
\(D=r^3(24r/23)^4\sqrt{5/4}/(1-(\pi/12)^2)<1.85\), and \(h=18/13\). The respective old top-tail bounds are \(J(40/16)e^{-6.4}\) and \(JD(0.9)40e^{-6.4}\). Add to them, respectively,
\[
 (\pi+1)\sqrt\pi\,12^{3/2}e^{-7.2}h^{1/2}e^{-5h},
 \qquad 2r(\pi+1)\sqrt\pi\,12^{17/6}e^{-7.2}h^{5/6}e^{-5h}.
\]
The bounds \(e^{6.4}>580,e^{7.2}>1300,e^{5h}>1000\) follow by summing the exponential series through degree 24. One may use \(12^{17/6}<1200\), \(h^{5/6}<1.4\), \(\sqrt\pi<1.78\) and \(\pi+1<4.15\). These give (3). Equations (2) and (3), with \(\cos1+\sin1>1/2+5/6\), imply
\[
      \Re U-|B_3|>1/20,\qquad \Re(e^{-i}U)>7/300.                      \tag{4}
\]

For the backward shift set \(D_-=(U_{-3}-e^{3iq}U)/s\). On the entire top path \(z'=z+\delta z\), the old contour bounds give scalar amplitude at most \(J\), real exponential at most \(e^{-w^2/40}\) and \(|\delta z|\le\sqrt{5/4}(0.9)y|w|\). The contour stays in \(|\Re z'-a|\le1/2,\ 0\le\Im z'\le6\), so \(|z'/z|<1.2\). Also \(s=(y/a)[3-(y/a)^2]/[1+(y/a)^2]^{3/2}>2.6 y/a\). Factoring the difference of cubes gives
\[
 \frac{|(z'/R)^3-e^{3iq}|}{s}
  \le\frac{(1+1.2+1.2^2)|\delta z|}{as}<1.5|w|.
\]
On the horizontal connector and circular arc \(|z'/z|<1.12\), so the same centered insertion is less than \(a/y\), covered by the old closing allowance \(2ra/y\). Hence \(|D_-|<1.17(1.5)40+0.16<75\), by \(\int_{\mathbb R}|w|e^{-w^2/40}dw=40\). The same scalar majorant gives \(|U|<1.17\sqrt{40\pi}+0.01<14\).

Write \(X+iY=e^{i\Theta}U\). If \(A(t)=0\), then \(cX+sY=s\Re(e^{i\Theta}B_3)\). Since \(|U|\le |X|+|Y|\), (4) gives
\[
       |X|\ge \frac{s(|U|-|B_3|)}{s+|c|}>s/40,
 \qquad
 \left|\frac{\Re(e^{i\Theta}U_{-3})}{X}\right|
                 <1+40(14+75)<3600.                                    \tag{5}
\]
These two normalized tests refer to the same saddle and contour even though \(A\) and \(C\) have different row indices.

It remains to bound the actual coefficient \(\lambda=d(1+x)R^3/(m)_3\), \(t=-x\), in the normalized pencil \(X-\lambda\Re(e^{i\Theta}U_{-3})\). The [fold saddle relation](../../../papers/editions/large-blocks/large-blocks.tex) gives \(m\ge a^4/[2(a+1)]\), whence \(R^3<2.5m\). The elementary integral bound \(|z(e^z-1-z-z^2/2)|>R^4/48\) in the middle proof also holds here because \(0<y<\pi\). From the saddle equation,
\[
 xR^3 <48(m/R+1+R+R^2/2).
\]
Here \(R\ge12\), and \(1+R+R^2/2<m/10\): at \(m=2000\) the bound \(R\le(2.5m)^{1/3}<18\) suffices, and after division by \(m\) all three powers decrease. Thus \((1+x)R^3<12m\) and \(\lambda<13d/m^2\le13/(25m)\). By (5), \(3600\lambda<1\) for all \(m\ge2003\). In particular no \(A\)-root on this entire contour can solve \(F_d=0\) at any of the permitted strengths.

At the terminal point \(\Theta=-1\), the scalar is greater than \(7/300\) and \(|\Re(e^{-i}U_{-3})|<89\). Since \(89\cdot13/(25m)<7/300\), this gives \(F_d>0\) there. The ordinary contour degree count places this point strictly to the right of the last \(B\)-zero. The last \(C\)-zero is still farther left by ordinary interlacing. Thus on the last positive-level branch the terminal point has \(H>d\); its root lies strictly to the left. All roots are therefore negative and covered before the terminal cut.

Following any moving root up from \(d=0\), its initial product is negative by the ordinary root order or the degree argument at \(-\infty\). Every point up to the radius-13 cut already has (1) whenever it solves the pencil. A branch entering the inner interval inherits its strict sign at the join. A branch starting there inherits the ordinary sign. Equation (5) prevents any later zero of \(A\) along either branch, and the pole argument prevents a zero of \(C\). This proves (1) everywhere.
