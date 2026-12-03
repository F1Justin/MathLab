# An unrestricted column and the distance of its occupied cells from the endpoints

For a rank-\(n\) Schubert board let \(\mathcal H\) be any pairwise incompatible family of cells, meaning that no placement can take two of them. Its activity and its number of cells are unrestricted. Give all cells finite nonnegative weights. For \(e\in\mathcal H\) at time \(i_e\), write \(d_e=\min(i_e,n-i_e)\). With \(W=\sum_{\mathcal H}w_e>0\), set
\[
 \overline d=W^{-1}\sum_{\mathcal H}w_e d_e,\qquad
 T=\sum_{e\notin\mathcal H}\frac{w_e}{1+w_e}.
\]
At **every rank and every height**, if \(T\le\overline d/(12000n)\), the ordinary Jacobi critical points strictly interlace the weighted row, and all \(n\) physical zeros are simple and negative. For a single unrestricted cell at distance \(d\), one can use \(T\le d/(6000n)\). For an unrestricted ordinary column of height \(H\) with equal weights down the column one can use \(T\le H/(48000n)\), regardless of the other cell locations. Indeed \(\min(i,n-i)\ge\min(i,H+1-i)\) and the sum of the latter exceeds or equals \(H^2/4\).

The order \(H/n\) of the permissible activity is sharp for this particular common interlacer, even when both columns have constant weights. At the largest ordinary critical point the true switching weight on a full-height second column satisfies
\[
 b_{\rm crit}(n,H)=\frac{j_{2,1}^2(10H+14)}{72n^2}(1+o(1)),
 \qquad 1\le H=o(n),
\]
when the height-\(H\) first column has weight \(n^3\). Thus the weak column's critical total activity is asymptotic to \(j_{2,1}^2(10H+14)/(72n)\). The asymptotic holds along every such sequence, including fixed \(H\). At all sufficiently large ranks in this regime the two outermost ordinary critical points are the first to lose their sign. The whole specified interlacer is strict exactly below that single switching weight. This is a test of the specified interlacer. [Column-constant obstruction and proof](strong-column-interlacer-threshold.md)

## The unperturbed one-cut margin

Let \(A_m=P_m^{(1,1)}/(m+1)\), \(x=\cos\phi\ge0,\ u=\sin\phi\), and \(z_m=(m+3/2)u\). By parity this covers both sides. At every interior zero of \(A_n'\), if \(d=\min(i,n-i)\) and \(s=\min(1,du)\), then
\[
                 1-\frac{A_i A_{n-i}}{A_n}\ \ge\ \frac{s^2}{50}.       \tag{1}
\]
For \(d=1\) the left side equals \(u^2\). For \(d\ge2\) and \(z_d\ge31/10\), the [one-cut energy bound](../../priority-frontier/schubert/single_cut.md) gives a squared absolute quotient at most \(509224000/533403453<(49/50)^2\). For \(z_d<31/10\), the same proof gives \(A_d>0\) and \(A_{n-d}/A_n\le1\) whenever this ratio is positive. Its hypergeometric factorization \(A_d=x^{d\bmod2}\prod_k(1-\lambda_k u^2)\) has all factors positive in this band. The coefficient of \(u^2\) at zero is \(-d(d+3)/8\), by the endpoint derivative \(A_d'(1)=d(d+3)/4\). Consequently \(A_d\le e^{-d(d+3)u^2/8}\), using \(\log(1-y)\le-y\) also for the parity factor. Concavity gives \(1-e^{-v/8}\ge(1-e^{-1/8})\min(1,v)\) for \(v\ge0\), proving (1).

## Adding a cut to a specified gap

Write \(v_m=(A_m,uA_m'/m)\), \(v_0=(1,0)\). The [two-coordinate Jacobi bound](one-tenth-adjacent-activity.md) gives \(\|v_m\|\le\min(1,4z_m^{-3/2})\) for every \(m\), including \(m=0,1\) directly. The scalar component also obeys \(|A_m|\le 2z_m^{-3/2}\). The exact forward step \(A_{m+1}=xA_m-u\,m(v_m)_2/(m+3)\), and \(1-x\le u\), give both \(|A_{m+1}-A_m|\le2u\) and \(|A_{m+1}-A_m|\le8u z_m^{-3/2}\).

For a split \(a+b=l\), use symmetry and write \(a\le b\). Telescoping \(A_l-A_b\) and \(1-A_a\) shows
\[
 |A_l-A_aA_b|\le 4\min(1,au),\qquad
 |A_l-A_aA_b|\le 36\min(1,au)z_l^{-3/2}.                            \tag{2}
\]
Indeed the second estimate at \(au\le1\) costs at most \(12au z_b^{-3/2}\le12\cdot 2^{3/2}au z_l^{-3/2}\). For \(au\ge1\) use \(|A_l|+|A_b|\le2(1+2^{3/2})z_l^{-3/2}\). The first estimate follows directly from the two unweighted telescoping sums and the absolute scalar bound one.

Condition on selecting a fixed strong cell \(e\) at \(i\). The light placements compatible with it remain downward closed. In each inclusion–exclusion term for a nonempty light subset \(I\) of \(h\) distinct times, adding the strong time splits exactly one of the \(h+1\) original gaps. The smaller of the two resulting pieces has length at most \(d_e\). The paired term is the difference (2) times unchanged scalar factors. If the split gap was largest, use the second estimate. Otherwise use the first and \(|A_m|\le2z_m^{-3/2}\) on a largest unchanged gap. Since \(z_n/z_m\le h+1\) there, and \(|A_n|\ge3/(2\sqrt2)z_n^{-3/2}\) at a critical point, the absolute normalized paired term in either case is at most
\[
                   36\,s_e(h+1)^{3/2},\qquad s_e=\min(1,d_eu).
\]
The [placement deletion bound](one-third-cell-activity.md) gives \(\mathbb E\binom{|J|}{h}\le T^h/h!\) also in this conditional law. Since \((h+1)^{3/2}\le3^h\), its expected normalized row is at least \(s_e^2/50-36s_e(e^{3T}-1)\). The row with no strong cell has strictly positive normalized sign by the one-third theorem.

Return to unnormalized placements. Each strong branch has multiplier \(w_e Z_e\), where \(1\le Z_e\le\prod_{\rm light}(1+w_l)\le e^{T/(1-T)}<2\) at the stated thresholds. If \(\pi_e\) is proportional to \(w_e Z_e\), then
\[
  \frac{\sum\pi_e s_e^2}{\sum\pi_e s_e}
       \ge \sum\pi_e s_e\ge \frac{1}{2W}\sum w_e s_e
       \ge\frac{\overline d}{2n}.
\]
Here \(nu>\sqrt3\) at every ordinary critical point and \(d_e/n\le1/2\), so \(s_e\ge d_e/n\). For one strong cell the last factor \(1/2\) is unnecessary. At either threshold \(e^{3T}-1\le3T/(1-3T)<3.01T\). The positive term in the weighted sum thus dominates the entire perturbation. The empty placement gives the unaltered signs at \(x=\pm1\); the critical points and endpoints cut out \(n\) disjoint intervals of strict sign change. Mapping from \(x\) back to the original variable proves the theorem. Rank one has no admissible positive-time cell and is immediate.
