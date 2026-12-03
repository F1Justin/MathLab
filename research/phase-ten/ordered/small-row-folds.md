# Isolating transverse Gamma collisions on a fixed finite row

**Theorem.** Row \(n=15733,\ j=9\), of degree 1748, has **at least six distinct positive critical shapes**. Four are transverse double negative roots inside the region where the whole row has a nonreal root. At two of these four the local pair becomes nonreal as the shape increases. At two others it recovers two real roots. Two additional critical shapes are boundaries at which the full row is real-rooted and a negative root is multiple. The following decimal intervals contain the four certified rational fold boxes. Each underlying box has shape half-width \(10^{-8}\) and mark half-width \(10^{-12}\).

| Shape interval | Mark interval | Local change as shape increases | Certificate |
|---:|---:|---|---|
| \((6987.02,6987.03)\) | \((-0.628487,-0.628486)\) | Real pair becomes nonreal | [First shape](../verification/gamma-fold-15733-3.json) |
| \((7031.47,7031.48)\) | \((-0.629977,-0.629976)\) | Real pair becomes nonreal | [Second shape](../verification/gamma-fold-15733-1.json) |
| \((7152.31,7152.32)\) | \((-0.628342,-0.628341)\) | Nonreal pair becomes real | [Third shape](../verification/gamma-fold-15733-0.json) |
| \((7215.52,7215.53)\) | \((-0.631747,-0.631746)\) | Nonreal pair becomes real | [Fourth shape](../verification/gamma-fold-15733-2.json) |

Each 180-bit certificate gives a strict interval for the two derivatives controlling the collision, an interval for the shape derivative of the critical mark equation, and the center residuals. The four shape intervals are disjoint.

The second markings below prove \(R_t^2-RR_{tt}<0\) throughout **the identical rational shape interval** in each fold certificate. Each replay used \(n=15733,\ j=9,\ r=212/25\), outer radius \(7109/800\), 16384 points, 144-bit precision, and shape half-width \(10^{-8}\). The middle column is the exact \(K_0\) supplied to the streamed Fourier certificate.

| Fold near | Rational shape center \(K_0\) | Second mark \(t\) | Centered Laguerre ratio | Certificate |
|---:|---:|---:|---:|---|
| 6987 | \(3493510659348209277/500000000000000\) | \(-647569599/1000000000\) | \(0.000024\pm0.000000349\) | [Marker at 6987](../verification/gamma-fold-marker-15733-3.json) |
| 7031 | \(7031472054275572441/1000000000000000\) | \(-627851051/1000000000\) | \(0\pm0.0000463\) | [Marker at 7031](../verification/gamma-fold-marker-15733-1.json) |
| 7152 | \(7152319056927770509/1000000000000000\) | \(-19700787/31250000\) | \(0.011\pm0.000704\) | [Marker at 7152](../verification/gamma-fold-marker-15733-0.json) |
| 7215 | \(450970358545003769/62500000000000\) | \(-158467873/250000000\) | \(0.001\pm0.000411\) | [Marker at 7215](../verification/gamma-fold-marker-15733-2.json) |

All four products in the ratio denominators are strictly positive and each upper bound is less than \(1/80\). At the fold itself the local two roots coincide on the real axis, so the nonreal root supplied by the second mark belongs to another conjugate pair. Choose a small disk about such a nonreal root, disjoint from the real axis and from the local fold disk, with no zeros on its boundary. Root continuity preserves its count for all sufficiently close real shapes. On the nonreal side of each local fold there are therefore at least two nonreal conjugate pairs sufficiently near the critical shape.

For direct replay of the 180-bit fold boxes use the exact \(K_0\)'s above and, in the same increasing shape order, these mark centers:
\[
 -\frac{62848626606917985657}{10^{20}},\qquad
 -\frac{31498802533317156569}{5\cdot10^{19}},\qquad
 -\frac{31417092534867776743}{5\cdot10^{19}},\qquad
 -\frac{31587324618940990243}{5\cdot10^{19}}.
\]
For example the direct fold and second-marker commands at the lowest shape are

~~~sh
python3 -B check_small_fold.py --exact-center --shape 3493510659348209277/500000000000000 --mark=-62848626606917985657/100000000000000000000
python3 -B check_smaller_fourier.py --row 15733 --threshold 9 --radius 212/25 --shape 3493510659348209277/500000000000000 --shape-radius 1/100000000 --mark=-647569599/1000000000
~~~

The open nonreal component containing \(\kappa=7138\) has two distinct finite positive boundary shapes. At both the entire row is real-rooted, with a multiple negative root. This follows from the [small- and large-shape regions and the excluded interval](smaller-disconnected.md). Those two boundary shapes must be distinct from all four fold shapes, since the row is nonreal at every fold. This proves the six-parameter lower bound, irrespective of whether the four identified interior folds belong to the same nonreal component. The number of connected components of the full real-rooted locus is at least two; its exact value is open.

Fix \(n,j\), a rational proposed center \((K_0,T)\) with \(K_0>0\), and half-widths \(h_K,h_t>0\), \(K_0>h_K\). Write \(R(K,t)=R_{n,j}^{(K)}(t)\). The partition definition makes \(R\) a polynomial in \(1/K,t\), hence holomorphic on \(\{K\ne0\}\times\mathbb C\). The [fixed-row checker](check_small_fold.py) uses the five jets specified below.

## One fixed normalization

At each **final** box center choose a rational radius \(r>0\) and the two integers \(s,c\) from the exploratory peak of the circle. They define exactly one holomorphic function on a neighborhood of the entire box,
\[
            G(K,t)= e^{-s-c(t-T)}\,\frac{r^n}{n!}\,R(K,t).             \tag{1}
\]
Here \(s,c,T,r\) are constants in both derivative variables. In particular \(\partial_Kc=\partial_tc=\partial_Ks=\partial_ts=0\). In the implementation the calls to the coefficient integrator for the final center and final rectangle receive the identical nominal \((K_0,T)\) and circle radius. The independently varying interval widths do not enter the selection of \(c,s\). The factor \(e^{-c(t-T)}\) is included as a real interval, including in the two shape derivatives. There is no centering factor in \(K\). The preliminary rational Newton correction may use a different pair \(c,s\). It only proposes the final center and supplies no acceptance inequality.

Put \(B=S(z)+tL(z)\), \(H=1-B/K\), \(D=L/H\), \(W=-\log H-B/(KH)\). The uniform outer-disk test gives \(\Re H>0\) at real parameters in the box. By compactness, a complex parameter neighborhood of the box also admits the analytic logarithm used at the origin. Differentiating \(H^{-K}=\exp(-K\log H)\) gives
\[
 (\log H^{-K})_t=D,\qquad
 (\log H^{-K})_K=W,\qquad
 D_t=D^2/K,\qquad D_K=-DB/(K^2H).
\]
The Fourier coefficient of the common integrand \(e^{-s-c(t-T)}H^{-K}\), multiplied by the following factors, gives the five derivatives of (1) in the indicated order, with the same normalization for all entries:
\[
 \begin{array}{c|ccccc}
       &G&G_t&G_{tt}&G_K&G_{tK}\\ \hline
  \text{factor}&1&D-c&(D-c)^2+D^2/K&W&(D-c)W-DB/(K^2H).
 \end{array}
\]
The term \(-cW\) in the last entry comes from mark centering. The same coefficient bounds used on skipped nodes and aliases for the mark derivatives extend to the two shape multipliers because \(\Re H\ge h>0\) bounds \(|\arg H|\le\pi/2\), \(|H|\ge h\), and \(|H|\le1+(S(R)+|t|L(R))/K\). [Full Fourier bounds](finite-shape-test.md)

## Box criterion and multiplicity

Let \(f_0=G(K_0,T)\), \(g_0=G_t(K_0,T)\). Suppose that \(G_{tt}\) and \(G_K\) each have a strict fixed sign throughout the closed box. Denote their lower absolute bounds by \(m_{tt},m_K>0\) and set \(M_{tt}=\sup|G_{tt}|\), \(M_{tK}=\sup|G_{tK}|\). Sufficient strict inequalities are
\[
 A=|g_0|+M_{tK}h_K < m_{tt}h_t,\qquad
 |f_0|+h_t(A+M_{tt}h_t)<m_K h_K.                                   \tag{2}
\]
The shape derivative of \(G_t\) bounds \(|G_t(K,T)|\le A\) for every \(K\) in the box. Integrating \(G_{tt}\) to either horizontal side proves opposite strict signs of \(G_t\) there, with the sign on the upper side equal to that of \(G_{tt}\). Since \(G_{tt}\) keeps its sign, each shape slice has exactly one critical mark \(t_c(K)\) in its interior. The implicit function theorem makes \(t_c\) real analytic. Integrating \(G_K\) along the central mark and using the second inequality shows that \(G\) has opposite signs on the two vertical sides for every allowed mark. Indeed the displacement from \(G(K,T)\) in the mark direction is at most \(h_t(A+M_{tt}h_t)\). The function \(K\mapsto G(K,t_c(K))\) has derivative \(G_K(K,t_c(K))\), hence is strictly monotone and crosses zero exactly once. This gives exactly one real solution \((K_*,t_*)\) of \(R=R_t=0\) in the rectangle. Its mark multiplicity is exactly two because \(G_{tt}(K_*,t_*)\ne0\).

Set \(h(K)=G(K,t_c(K))\), \(a_*=\tfrac12G_{tt}(K_*,t_*)\). Near the solution,
\[
 G(K,t_c(K)+v)=h(K)+v^2 a(K,v),\qquad a(K_*,0)=a_*\ne0.
\]
The local coordinate \(v\sqrt{a(K,v)/a_*}\) has positive derivative on the real axis near the center and is holomorphically invertible. In this coordinate the two roots satisfy \(v_{\rm new}^2=-h(K)/a_*\). The side on which
\[
                  -2\frac{G_K(K_*,t_*)}{G_{tt}(K_*,t_*)}(K-K_*)>0
\]
has two distinct real roots locally. On the other side the two roots are conjugate nonreal. The coefficient \(-2G_K/G_{tt}\) at the fold is independent of the common nonzero factor (1), because \(R=R_t=0\) there. The interval quotient in the certificate encloses this coefficient.

At a verified fold, a strict reverse Laguerre inequality at a second fixed real mark throughout its shape box proves the existence of an additional nonreal pair at the fold itself. In that event its critical shape lies in the interior of the nonreal locus and is distinct from both boundary shapes of that component. Several disjoint certified shape boxes give distinct discriminant values even when all the corresponding local pairs are embedded in the same nonreal component. These tests do not require tracking the remaining roots.
