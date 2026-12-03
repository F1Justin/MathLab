# The critical-index oscillation on actual finite Jacobi rows

Let \(K\to\infty,\ H=o(K),\ \beta=K/n\to0\), and \(K^2/(WH^3)\to0\), with the two ordinary columns and switching weight \(b_*\) of the [joint finite-row theorem](joint-critical-height-scale.md). With \(D_H=(10H+14)/3\) one has the quantitative comparison
\[
 \frac{8K^2 b_*}{D_H}
    =\beta^2 B(\beta)+O\!\left(\frac{H}{K}+\frac{K^2}{WH^3}\right).  \tag{1}
\]
In particular suppose the error scale \(\eta=H/K+K^2/(WH^3)\) is \(o(\beta^2)\). For the analytic \(s(\beta),V(\beta)\), curvature \(F''(s_*)<0\) and distance \(d(\beta)\) of the [neighboring-index phase law](critical-index-switches.md),
\[
 \frac{8K^2 b_*}{D_H}
 =\frac{1}{V(\beta)}
    -\frac{F''(s_*)}{2F(s_*)^2}\,\beta^2 d(\beta)^2+o(\beta^2).
 \tag{2}
\]
If \(l\) is the index of any first-failing critical point on the positive side, then in this regime
\[
        (c_l-s(\beta)/\beta)^2=d(\beta)^2+o(1),\qquad c_l=j_{2,l}.
 \tag{3}
\]
Whenever \(s(\beta)/\beta\) stays a fixed positive distance from the relevant neighboring midpoint, the unique positive first-failing index is therefore the nearest Bessel index. The reflected critical point switches at the same weight.

## Propagation on the finite-height interval

Fix a compact interval of \(s=K\phi\) around \(s_*>0\). Let \(f(t,\epsilon)\) solve the ODE in the neighboring-index proof, with \(\epsilon=\beta/s\). At a true critical point the exact reverse coordinates \((R_k,p_k)\), \(R_k=A_{n-k}/A_n\), start at \((1,0)\) at \(k=0\); the first step produces \((x,-u)\), where \(x=\cos\phi,\ u=\sin\phi\). The update through \(k+1\) has matrix
\[
 e^{(s/K)J}\left(I+\frac{3}{n-k}E\right),\qquad
 J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad E=\operatorname{diag}(0,1).
\]
Its continuous counterpart on \(0\le w\le1\) is the two-coordinate system
\[
 Y'=(sJ+b(w)E)Y,\qquad b(w)=3\beta/(1-\beta w),
 \qquad Y(w)=(f(sw,\beta/s),\,f'(sw,\beta/s)).
\]
The exact continuous step from \(w=k/K\) over \(h=1/K\) equals \(e^{shJ}(I+h b(w)E)+O(\beta h^2)\), uniformly. To see this, factor out \(e^{stJ}\) on the step; the conjugated coefficient differs from its initial value \(b(w)E\) by \(O(\beta h)\), and its iterated integral from order two onwards costs \(O(\beta^2h^2)\). Here \(b=O(\beta),\ b'=O(\beta^2)\), while \(s\) is bounded. Both discrete and continuous products stay uniformly bounded through \(K\). Telescoping gives
\[
       R_k=f(sk/K,\beta/s)+O(\beta/K)\qquad(0\le k\le K).            \tag{4}
\]
The estimate holds at the actual moving critical index, including the small values of \(A_n\) on that sequence.

With \(S_i=1-A_iR_i\), the short-prefix recurrence gives
\[
 S_i=\frac{s^2}{8K^2}(5i^2+3i)
         +O\!\left(\frac{i^2}{K^2}\left[\frac Hn+\frac{H^2}{K^2}\right]\right)
                     \quad (1\le i\le H).
\]
The finite ordinary and raised dilation estimates give \(A_l=g(sl/K)+O(1/K)\) and \(B_l=q(sl/K)+O(1/K)\), uniformly through \(K\). This follows from their \(O(\phi^2)\) accuracy at the fixed degree shift and a bounded first derivative on the compact argument interval. The exact adjacent difference then yields \(K(A_{l-1}-A_l)=-sg'(sl/K)+O(1/K)\). Telescoping \(i\) times, using \(K(1-A_i)/i=O(i/K)\) and the bounded derivative of \(g'\), gives
\[
 \frac K i(A_iA_{k-i}-A_k)=-s g'(sk/K)+O(H/K)
                   \quad(1\le i\le H,\ i<k\le K).
\]
Multiplying by (4), dropping the first \(i\) intervals and taking the Riemann sum incurs \(O(H/K)\) after dividing the result by \(i\). Both \(f\) and its first derivative are uniformly bounded. Hence the mixed sum divided by \(i\) is \(-\int_0^s g'(t)f(t,\beta/s)\,dt+O(H/K)\). [Exact row formula and short-prefix estimates](joint-critical-height-scale.md)

In the affine row \(P+bQ\) normalized by \(HW A_n\), the diagonal part of the slope is \(O(H^2/K)\), the sole second-column part is \(O(K/(HW))\), and the unselected contribution to \(P\) is \(1/(HW)\). Dividing by the respective scales \(\langle i\rangle\) and \(\langle i\rangle D_H/(8K^2)\), these all cost \(O(\eta)\). Consequently the switch at this critical point satisfies
\[
       \frac{8K^2 b_l}{D_H}=\frac1{M(K\phi_l,\beta)}+O(\eta),         \tag{5}
\]
uniformly on a sufficiently small fixed neighborhood of \(s_*\). Its denominator is positive and bounded away from zero there.

## Comparing the actual lattice to the Bessel lattice

The normal form of the raised Jacobi equation at its \(l\)-th critical angle \(\phi_l\) has potential \(N^2-15/(4\sin^2\phi)\), where \(N=n+3/2\). On a fixed small \(\phi\)-interval, \(0\le(15/4)(1/\sin^2\phi-1/\phi^2)\le C\). The two regular Bessel solutions with squared frequencies \(N^2\) and \(N^2-C\) therefore bracket the true zeros:
\[
             c_l/N\le\phi_l\le c_l/\sqrt{N^2-C}
\]
whenever the right endpoint lies in that interval. Sturm comparison at the singular endpoint uses the regular solutions, all proportional to \(\phi^{5/2}(1+O(\phi^2))\) there. Equivalently, compare the regular Dirichlet eigenvalues on each truncated interval \((0,\phi)\) by the bounded potential difference and use zero counting. The lower bound also identifies the same index when starting with \(K\phi_l\) bounded, so the upper endpoint then lies in the small interval. It follows that
\[
              K\phi_l=\beta c_l+O(1/n)
\]
uniformly for the competing indices. Inserting this in (5) costs \(O(1/n)\subset O(\eta)\).

Every first-failing true index and every maximizing Bessel index lie in the above compact frequency neighborhood eventually, by the joint/successive localization and uniqueness theorem. Evaluate (5) at a Bessel minimizer to bound the true minimum above, and at a true minimizer to bound it below by the Bessel minimum. This proves (1); substituting the neighbor law gives (2). For (3), (5) and a nearest lattice trial first imply \(M(\beta c_l,\beta)\ge V(\beta)-O(\beta^2+\eta)\). Uniform strict concavity yields \(|\beta c_l-s(\beta)|=O(\beta)\) under the additional assumption. Taylor expansion at \(s(\beta)\) for both this index and the nearest trial now gives their squared-distance difference \(O(\beta+\eta/\beta^2)=o(1)\), proving (3) and the midpoint assertion.

The full second-order oscillation is attainable by physical finite rows. Fix \(H=1,\ W=n^3\), choose any sequence \(\beta'_d\downarrow0\) along which the continuous lattice distance tends to a prescribed value in \([0,\pi/2]\), and choose integers \(n_d\) so large that \(n_d(\beta'_d)^3\to\infty\). For \(K_d\) nearest to \(n_d\beta'_d\), the actual ratio changes by \(O(1/n_d)=o((\beta'_d)^2)\). The phase \(s(\beta)/\beta\) changes by \(o(1)\), and \(\eta=o(\beta^2)\). Thus for the finite rows covered by (2) the cluster set of
\[
 \frac{8K^2 b_*/D_H-1/V(\beta)}{\beta^2}
\]
is precisely \([0,-\pi^2 F''(s_*)/(8F(s_*)^2)]\) when all allowed sequences are considered, already with just one strong occupied-row possibility. The designated ordinary interlacer is the object losing strictness.
