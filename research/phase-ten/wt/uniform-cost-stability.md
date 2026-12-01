# Uniform-norm stability from the cover slack and a second difference

Let \(V\) be a bounded real single even WT window, of mass one and actual energy \(4/3\), with nonnegative autocorrelation \(B=V*V\). For any admissible table put \(\Delta=\alpha\beta-8/9\), with \(\beta=4/3\), and \(E=B-A\) for the ramp autocorrelation \(A\). For \(0\le\Delta\le1\),
\[
     \|E\|_\infty\le 8(55\mathrm e/2+1/\sqrt2)\sqrt\Delta.             \tag{1}
\]
Together with the existing \(L^1\) estimate and the exterior-moment bound, this implies
\[
       \Delta\gg (\|B-A\|_1+\|B-A\|_\infty)^2+T,\qquad
                        T=\int_1^\infty x B(x)\,dx .                   \tag{2}
\]
The same lower bound holds for arbitrarily large \(\Delta\) when the prescribed error is small: use the unconditional moment bound and the trivial bound \(\Delta\ge1\) in that case. Combined with the [simultaneously prescribed windows and tables](prescribed-tail-radius.md), this determines the order of the infimum over **all** windows and tables with the two prescribed numbers. All normalized single-even windows are covered, including when a positive uniform error dominates its \(L^1\) error.

The exponent \(1/2\) in (1) is sharp. For the [interior deformation examples](quadratic-cost.md) the normalized window autocorrelation satisfies \(\|B-A\|_\infty=\eta\|E_0\|_\infty+o(\eta)\) with a fixed nonzero smooth \(E_0\), while a complete table has \(\Delta=O(\eta^2)\). Thus no uniform bound with an exponent strictly above \(1/2\) can hold in this class.

## The one-sided cover controls negative defects

For a fixed even window any finite random table may be replaced by its mean and then averaged with its reflection about its own prescribed table center. Linearity and reflection around the center of the covered interval preserve both cover inequalities, support and plateau. Jensen's inequality only decreases the actual table energy. Thus it suffices to prove the upper bound using the resulting symmetric deterministic table and its \(\Delta'\le\Delta\). The [WT definition and reflection](../../../papers/wt-derandomization/radius-law.tex) and the [symmetric slack identity](../../phase-nine/wt/feasible-windows.md) use the same centering.

In the original coordinates let \(\psi\) be the window on \([0,v]\), even about \(v/2\), and \(P\) the left shoulder on \([0,\infty)\) extended by 1 past \(v\). With \(K=\delta_0+q(s)\mathbf1_{s\ge0}\,ds,\ 1\le q\le\mathrm e\), set \(\Omega=K*\psi/2\) and
\[
                F(s)=\int_0^v\psi(y)P(s+y)\,dy-1,\qquad s\ge0 .
\]
The given cover implies \(F\ge0\) up to \(v\), and \(F=0\) beyond \(v\). The exact slack identity gives
\[
    \|P-\Omega\|_{L^2(0,\infty)}^2\le3\Delta'/8,\quad
    \int_{[0,\infty)}F\,dK\le3\Delta'/8 .
\]
The factor \(3/8\) is the inverse of the two identical shoulder contributions multiplied by \(\beta=4/3\). Budget slack, if present, only increases the original cost. Convolving the ideal shoulder back with the window yields \(K*B/2\). The ramp identity \(K*A/2=1\) on the half-line therefore gives
\[
 F(s)-\tfrac12 E(s)
   =\int_0^v\psi(y)(P-\Omega)(s+y)\,dy
          +\tfrac12(q\mathbf1_{[0,\infty)}*E)(s).
\]
The first term is bounded by \(\sqrt{(4/3)(3\Delta'/8)}\) by Cauchy–Schwarz. The second is bounded by \(\mathrm e\|E\|_1/2\). The [normalized \(L^1\) stability bound](../../phase-nine/wt/strict-loss.md) gives \(\|E\|_1\le24\sqrt{\Delta'}+31\Delta'\le55\sqrt\Delta\). Extend \(F\) evenly by \(F_e(s)=F(|s|)\), and put \(t=(55\mathrm e/2+1/\sqrt2)\sqrt\Delta\). Since \(E\) is even,
\[
       |F_e(s)-E(s)/2|\le t,\qquad E(s)\ge-2t,\qquad
       \int_{\mathbb R} F_e\le 3\Delta/4.                              \tag{3}
\]
For the integral use \(q\ge1\). In particular the error cannot have a deep negative spike.

## A positive peak has a minimum area

For any real \(L^2\) autocorrelation \(G\), the second difference \(2G(x)-G(x+h)-G(x-h)\) is the correlation of the two translates, distance \(x\) apart, of the same difference of windows. Cauchy–Schwarz thus gives
\[
           |2G(x)-G(x+h)-G(x-h)|\le2(G(0)-G(h)).                       \tag{4}
\]
The ramp autocorrelation is Lipschitz with constant \(\ell=2\), and \(B(0)=A(0)\). Applying (3) gives \(B(0)-B(h)\le\ell|h|+2t\), while \(A(0)-A(h)\le\ell|h|\). Apply (4) to \(B,A\) and subtract, then use (3) again. At \(E(x)=M>0\) it follows that
\[
                F_e(x+h)+F_e(x-h)\ge M-2\ell|h|-4t .
\]
If \(M>8t\), the right side is at least \(M/4\) throughout \(0\le h\le M/(8\ell)\). The nonnegative integral in (3) then implies
\[
             M^2/(32\ell)\le3\Delta/4,\qquad M\le\sqrt{24\ell\Delta}.
\]
Since \(8(55\mathrm e/2+1/\sqrt2)>\sqrt{24\ell}\), this contradicts \(M>8t\). Equation (3) controls the negative part as well, proving (1). The [unconditional first-moment lower bound](../../phase-nine/wt/moment-cost.md) gives \(\Delta\ge4T/3\); taking the maximum of the two lower bounds proves (2). The argument uses the old \(L^1\) stability theorem and the exact slack identity as inputs, and does not require a regularity assumption on the input window beyond the WT conditions.
