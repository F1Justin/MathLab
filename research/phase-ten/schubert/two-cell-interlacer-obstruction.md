# Two weighted cells that lose the ordinary Jacobi critical-point interlacer

For every rank \(n=3l\ge10000\), give two mutually compatible cells weight 11 and all other cells zero. Their row times are \(l,2l\). For instance take two columns of height \(2l\) and put these cells in the column order required by a two-rook placement. The total cell activity is \(T=11/6\). At an actual ordinary Jacobi critical point the transformed polynomial has the opposite sign from \(A_n\). In particular the critical-point interlacing conclusion of the [one-third theorem](one-third-cell-activity.md) can fail already at this two-cell activity. The first rank in the family is 10002. The obstruction concerns the stated interlacer; the location of all the polynomial's own zeros is a separate question.

All four subsets of the two cells are feasible. Thus under their normalized placement law each is independently selected with probability \(p=11/12\). Averaging the exact inclusion–exclusion formula at any \(x\) gives
\[
 G_n(x)=A_n(x)-2p A_l(x)A_{2l}(x)+p^2A_l(x)^3.                   \tag{1}
\]
Take \(M=n+3/2\), \(h=z/M\), and \(z\in[5.135,5.136]\), so \(0<h<.000514\). The [Mehler transform](positive-bessel-dilations.md) for \(\lambda=3/2,5/2\) gives
\[
 |A_m(\cos h)-g((m+3/2)h)|\le h^2,\qquad
 \left|C_{n-1}^{5/2}(\cos h)/C_{n-1}^{5/2}(1)-b(z)\right|\le h^2,
\]
where \(g(x)=2J_1(x)/x,\ b(x)=8J_2(x)/x^2\). Indeed the density relative to its limiting probability is \((h/\sin h)^\lambda H_h(1-v^2)^{2\lambda-2}\), between one and \((1-h^2/6)^{-5/2}(1-h^2/8)^{-3/2}\le(1-h^2/6)^{-4}<1+h^2\) at these angles. This uses \(H_h\le[\tan(h/2)/(h/2)]^{1/2}\le(1-h^2/8)^{-1/2}\).

The following are rational bounds from adjacent alternating polynomials. With \(v_0=5.1355\),
\[
 \begin{split}
 b(5.135)&>10^{-5},& b(5.136)&<-10^{-5},\\
 -.1324<g(v_0)&<-.1321,& .6757<g(v_0/3)&<.6759,\\
             .0985&<g(2v_0/3)<.1000 .
 \end{split}
\]
For either order \(d=1,2\) the bounding sums stop at \(k=13,14\) in \(\sum_{k\ge0}(-v^2/4)^k d!/[k!(k+d)!]\). Their tails decrease in magnitude. The five strict rational comparisons and the final margin are spelled out in the [short fraction checker](check_cell_interlacer_obstruction.py).

The opposite endpoint signs for \(C_{n-1}^{5/2}\) enclose a zero of \(A_n'\) at a true \(z\) in the displayed interval. The semicircle integral gives \(|g'|\le1/2\) by Cauchy–Schwarz. Also \((l+3/2)h=z/3+h\) and \((2l+3/2)h=2z/3+h/2\). The interval displacement \(|z-v_0|\le.0005\) and the two finite Jacobi errors therefore give
\[
 -.1327<A_n<0,\qquad .6753<A_l<.6763,\qquad A_{2l}<.1004.
\]
Using (1), the strict opposite sign follows from
\[
 G_n>-.1327-2(11/12)(.6763)(.1004)+(11/12)^2(.6753)^3>1/1000.
\]
The two polynomial values at \(x=\pm1\) have the original signs, since only the empty placement survives. If all \(n\) roots in \((-1,1)\) interlaced the ordinary critical points, every intervening closed interval would have the usual alternating endpoint signs. The discrepancy just proved contradicts that conclusion.

The two-cell family also gives an explicit limiting parameter boundary. For any simple zero \(c\in(5.135,5.136)\) of \(b\), put \(a=g(c/3)>0,\ d=g(2c/3)\), and
\[
           p_* =\frac{ad+\sqrt{a^2d^2-a^3g(c)}}{a^3}.
\]
The limiting ordinary sign at this node reverses for every fixed \(p>p_*\) up to one, and agrees for \(0\le p<p_*\). The other root of the quadratic is negative since \(g(c)<0\). The real finite Jacobi derivative zeros have representatives tending to \(c\), by uniform convergence of the scaled derivative and the simple sign change of \(b\). Thus every fixed \(p>p_*\) yields a strict finite-rank failure at all sufficiently large multiples of three, with activity \(2p\).

## One strong cell and one vanishing cell reach activity one

For every activity cap strictly above one the ordinary critical interlacer can already fail with **two mutually compatible cells**, with the second cell's weight tending to zero. This supplements the [whole-column hook obstruction](critical-interlacer-activity-barrier.md) by requiring only two weighted cells on the whole board.

Take even \(n\to\infty\), \(k=n/2\), and rows \(1,k\). Put \(p_1=1-n^{-2}\), \(p_2=C/n\) for a fixed positive constant \(C\) selected below, taking \(n>C\). Finite cell weights are \(p_j/(1-p_j)\), so the activity is \(1+C/n-1/n^2\). Let a true derivative zero have angle \(h_n\) with \((n+3/2)h_n\to c\) as above. Write \(r=\cos h_n,u=\sin h_n\). At a derivative zero the Jacobi identity gives \(A_{n-1}=rA_n\). Thus the exact average is
\[
 G_n=A_n(1-p_1r^2)+p_2 A_k\{rA_{k-1}-A_k-(1-p_1)rA_{k-1}\}.
\]
At every angle \(rA_{k-1}-A_k=(k-1)u^2 B_{k-2}/4\), with \(B_m=C_m^{5/2}(r)/C_m^{5/2}(1)\), by the Jacobi recurrence and its derivative formula. The same positive Mehler transforms as above give
\[
 n^2 G_n\ \longrightarrow\ g(c)(1+c^2)+C\,g(c/2)\,c^2 b(c/2)/8 .
\]
Here \(g(c)<0\). Also \(g(c/2),b(c/2)>0\): at \(y=(c/2)^2/4<1.65\) the alternating defining series are bounded below by \(1-y/2>.17\) and \(1-y/3>.45\), respectively. The preceding brackets give \(|g(c)|<.134\), so \(C=20\) already suffices: the positive coefficient is greater than \(20(.17)(5.135)^2(.45)/8>5\), and the adverse term has magnitude below \(.134(1+5.136^2)<3.7\). The limit is strictly positive, opposite to the ordinary value. This produces the stated obstruction under every fixed cap \(>1\) at all sufficiently large even ranks, with just one strong cell.

The five rational Bessel brackets were replayed on Kanako. The positive comparison before the last \(1/1000\) bound gave \(76091404339/48000000000000\). [Worker receipt](../verification/bounded-convolution-31-33.log).
