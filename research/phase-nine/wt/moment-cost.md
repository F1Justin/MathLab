# How the location of autocorrelation error enters the WT cost

Let \(V\) be a bounded real even window of mass one, energy \(4/3\), and support in \([-r,r]\), \(r\ge1\). Suppose \(\|V\|_1\le M\), \(A_V=V*V\ge0\) everywhere, and
\[
 E=A_V-A,\qquad \varepsilon=\|E\|_1+\|E\|_\infty\le1/2,\qquad
 T=\int_1^\infty t A_V(t)\,dt .
\]
For every \(q\ge1\) there is a deterministic symmetric WT table with both covers, declared radius \(H=3r+q+1\), and actual cost
\[
             \frac43 T\ \le\ \Delta=\alpha\beta-8/9\
                       \le C_M(\varepsilon+T+2^{-q}).                    \tag{1}
\]
The lower bound holds for every admissible table for this window. Allowing the table width to vary gives an upper bound \(C_M(\varepsilon+T)\) for the infimum. Thus windows with \(T=O(\varepsilon)\) admit a linear cost conversion. When \(T\ge c\varepsilon\), the optimal cost for the specified window is comparable to its exterior first moment.

## A correction adapted to the lag

Use the renewal measure \(K=\delta_0+(2+g_0(s))\mathbf1_{s\ge0}ds\), with \(1\le2+g_0\le e\) and \(|g_0(s)|\le C2^{-s}\). All normalizations and the exact two-shoulder identity are as in the [full-table proof](feasible-windows.md). Let \(v=2H,\ \psi(y)=V(y-H),\ \Omega=K*\psi/2,\ u_0=H+r+q,\ s_0=2r+q\). The ideal excess cover on the positive half-line equals \(F_\Omega=K*E/2\). The zero mass of \(E\) gives
\[
 F_\Omega(s)=E(s)/2-\int_s^\infty E(t)\,dt+
          \tfrac12\int_{-\infty}^s g_0(s-t)E(t)\,dt,\qquad s\ge0.       \tag{2}
\]
In particular \(\|F_\Omega\|_\infty\le C\varepsilon\) and
\(\|F_\Omega\|_{L^1(0,\infty)}\le C(\varepsilon+T)\). For the latter bound use Young for \(g_0\) extended by zero on the negative half-line, and Tonelli on the tail integral in (2). Its absolute integral is at most \(\int_0^\infty t|E(t)|dt\le\varepsilon+T\), since \(A\) vanishes outside \([-1,1]\).

The negative part also admits a decreasing majorant. For a sufficiently large absolute \(C\) put
\[
 D(s)=C\left[\varepsilon 2^{-s/2}
               +\int_{\max(1,s/2)}^\infty A_V(t)\,dt\right],\qquad s\ge0 .
\]
For \(s\le2\) the first term dominates the preceding supremum estimate. For \(s\ge2\), the atom in (2) is nonnegative. Split the \(g_0\) integral at \(t=s/2\). The left part is bounded by \(C\varepsilon2^{-s/2}\), and the right part by \(C\int_{s/2}^\infty A_V\). The ordinary tail integral obeys the latter bound as well. Hence \(-F_\Omega\le D\), \(\|D\|_\infty\le C'\varepsilon\), and \(\int_0^\infty D\le C'(\varepsilon+T)\).

Set \(P_0=\Omega\) up to \(u_0\) and \(P_0=1\) afterwards. The absolute profile change is bounded by \(k(u)=C M2^{-q}\mathbf1_{u\ge u_0}2^{-(u-u_0)}\). Its contribution to the absolute change in cover at \(s\) is at most \(h(s)=\int|\psi(y)|k(s+y)dy\). For \(|s-t|\le1\),
\[
 h(s)\le h_1(t)=\int|\psi(y)| k_1(t+y)dy,\qquad
 k_1(u)=2C M2^{-q}\mathbf1_{u\ge u_0-1}2^{-(u-u_0)_+}.
\]
Both \(\|h_1\|_1\) and \(\|h_1\|_\infty\) are \(O_M(2^{-q})\). On \(I=[-1,s_0+1]\) set \(G(t)=D(\max(0,t-1))+h_1(t)\), extending \(G\) by zero off \(I\). Thus \(\|G\|_1\le C_M(\varepsilon+T+2^{-q})\), \(\|G\|_\infty\le C_M(\varepsilon+2^{-q})\). Whenever \(s\in[0,s_0]\) and \(|x|\le1\), one has \(G(s-x)\ge D(s)+h(s)\).

Take \(P=P_0+2\psi*G\). The added support lies in \([H-r-1,H+r+s_0+1]\subset[0,v]\). For \(0\le s\le s_0\) its cover increment is
\[
 2(A_V*G)(s)\ge2[D(s)+h(s)]\int_{-1}^1 A_V\ge D(s)+h(s).
\]
Here \(\int_{-1}^1A_V\ge1-\varepsilon\). For \(s\ge s_0\) the uncorrected cover is already one and the increment is nonnegative. The symmetric table assembled from the two copies of \(P\) therefore satisfies both covers.

For its excess \(F\), (2), the \(L^1\) and supremum bounds on \(h\), and \(\|A_V\|_1=1\) give \(\int F\,dK\le C_M(\varepsilon+T+2^{-q})\), accounting separately for the atom at zero. The squared residual obeys
\[
 \|P-\Omega\|_2^2\le 2\|k\|_2^2+8M^2\|G\|_1\|G\|_\infty
                  \le C_M(\varepsilon+T+2^{-q}).
\]
The exterior term in the exact slack identity is \(\int_1^\infty A_V(t)K([0,t-1])dt\). The density bounds give \(t\le K([0,t-1])\le et\) for \(t\ge1\). Multiplying the identity for \(\alpha-2/3\) by \(\beta=4/3\) proves both bounds in (1). For a general covering table the other terms in that identity are nonnegative. No limit table is required when taking the infimum over widths.

## The cost of the flat-shoulder windows

For the [flat-shoulder family](flat-shoulder.md), with fixed \(0<\gamma<\rho/2\) and \(p=e^{-\gamma R}\), one has \(T\asymp Rp\) and \(\varepsilon\asymp p\), including after smoothing and the exact energy normalization. Indeed on \(R/4\le x\le R/3\) the phase is zero and \(b*U_R\ge c/R\). The hard square is either zero or bounded below by \(-C e^{-\rho aR}\), with \(\rho a>\gamma\). Consequently \(J*J\ge c' p/R\) on the whole interval. Smoothing with a probability kernel of radius at most one preserves the same lower bound on the interval trimmed by two at both ends. Dilation by \(1+O(p)\) preserves a mass of order \(p\) at lags of order \(R\). This gives the two lower bounds. The upper bounds follow from \(\varepsilon=O(p)\), \(r=R+O(1)\) as support bound, and \(T\le2r\varepsilon\).

For these specified windows, (1) with \(2^{-q}\le p\) proves that their optimal table cost is \(\Theta(r e^{-\gamma r})=\Theta(\varepsilon\log(1/\varepsilon))\). The cost of a family that also optimizes the placement of the autocorrelation error remains open.
