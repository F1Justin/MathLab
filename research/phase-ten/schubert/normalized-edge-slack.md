# Recovering the true lower bounds from the edge certificates

**Theorem.** Every actual positive Jacobi node with \(\theta\le10^{-13}\) has the strict mixed signs for every pair \(1\le H\le K<n\). For every \(K\ge2\cdot10^{19}\), all \(n>K\), all \(H\le K\), all \(p,q\) and all independent finite nonnegative weights, \(1^p,2^q,H,K\) has \(n\) simple negative roots. For arbitrary heights the same holds whenever \(n\ge4\cdot10^{22}\).

The integer slack of the [first fifty Bessel triangles](../verification/all-bessel-triangles.json) controls both the initial cell and the entire remaining triangle. Together with absolute convolution estimates this improves the constants in the [weighted Jacobi–Bessel transfer](weighted-edge-transfer.md). The first-row test and its subsequent triangle edge share an integer initial value, which recovers the lower bound without new Bessel evaluations.

For the positive node \(c\) and \(0\le X\le Y\le c\), use the same primitives \(E_0,E_1\). In the remaining finite-rank transfer \(Y\ge1/3,\ n<2000K,\ Ku<10^6,\ c<3\cdot10^9,\ \theta\le10^{-13}\). In particular every forward and reverse pointwise weighted estimate of the preceding proof applies: those estimates only required \(\theta\le10^{-5}\) and \(\theta\sqrt{c+1}<1\).

## Uniform derivative margins for \(c\ge160\)

For \(Y\le c/2\),
\[
    \partial_Y E_0\ge 10^{-3}\min(X^2,1),\qquad
    \partial_Y E_1\ge 0.005 X.                                      \tag{1}
\]
Here the explicit margins follow directly from the [large-node comparison](fifty-interior-nodes.md). For \(X\ge1,\ Y\le14\), subtract its respective losses \(0.219,0.184,0.208\) from the certified free derivative \(0.22075879\). For \(X\le1,\ Y\le14\), each empty pair has integrand at least \(11s/48-0.011s-0.154(3s/8+s^2/8)>0.14s\). For \(Y\ge14,\ X\ge3\) use \(S(X)>1\): the correction is at most \((1.61/\sqrt Y+13/Y^{3/2})|q(Y)|\). On \(14\) to \(20\), \(20\) to \(40\), and above \(40\), the products at their left endpoints with the three bounds \(1.23,1.55,3\) are below \(0.84,0.79,0.92\). On \(1\le X\le3,\ Y\ge14\), the same interval bounds times \(6/Y^{3/2}+6/(Y-3)^{3/2}\) are below \(0.35\), while \(S(X)>0.37\). On \(X\le1,\ Y\ge14\), the loss is at most \(3(3+1/4)X^2/[2(14-1)^{3/2}]\), against \(35X^2/96\). This proves the first assertion.

For decorated, each pair at \(t\le25\) has lower bound \(0.005\). Through \(4.5\) the free lower bound is at least \(1/4\) and the perturbation at most \((9/8)0.046\). In the next intervals with endpoints \(4.5,6,12,20,25\) subtract \((9/8)\) times \(0.061,0.126,0.225,0.293\) respectively from \(1-(3/8)(13/8)-3/t_{\rm left}^{3/2}\). At \(Y\ge25\) use \(L(X)>X/4\) and the [uniform convolution bound](interior-triangle.md); the loss divided by \(X\) is at most \(3\max(3+(3/8)2^{5/2},3+142/25)/125<0.21\). This proves (1).

Since \(\partial_X E_i(X,X)=0\), integration along the diagonal and then horizontally in \(Y\) yields
\[
 E_0\ge \tfrac1{3000}\min(X^2,1)Y,\qquad E_1\ge0.0025 XY.            \tag{2}
\]
For the first inequality integrate \(\min(s^2,1)\) through \(X\), which contributes at least \(X\min(X^2,1)/3\). For \(Y\ge c/2\), where \(Y\ge80\), the explicit [reflected estimates](fifty-interior-nodes.md) give the same bounds: at \(X\ge3,\ 1\le X\le3,\ X\le1\) use respectively \(Y-76,\ (Y-X)0.37-7.55X,\ [35(Y-X)/96-15]X^2\). For decorated use \(Y(X/2-6.5)-200\) at \(X\ge20\), and \(X[(Y-X)/4-9.9]\) below. This proves (2) throughout every large-node triangle.

## The actual numerical slack and the first cell

Let \(M_0,M_1\) be the two returned minimum vertex slacks, \(m\) the mesh density and \(S=2^{20}\) the integer scale. The exact minima of \(M_0\) and \(M_1/m\) over the fifty archived records are \(4\,123\,668\) at node 38 and \(12\,481\,716\) at node 3, respectively. We only require \(M_0>4000000,\ M_1/m>11000000\). The [triangle checker](check_triangle.py) uses units \(1/(24m^3 S)\) for these slacks, including the diagonal edge correction, as in its [independent audit](../verification/triangle-review.md). Therefore for \(X\ge h=1/m\), both integrals exceed \(10^{-6}Y\). Indeed the first node has \(m=32,\ Y\le4\), and the rest have \(m=8,\ Y\le160\).

For \(X\le h\le Y\), let \(b_0,b_1\) denote the output integer lower bounds on \(e_0/s,e_1\) on the very first diagonal cell. At the next spatial row its previous diagonal entry equals \(b_0\) or \(3m b_1\), respectively, in the checker's integrated units. Its edge test is at most four times that previous diagonal entry; a possible diagonal correction only decreases this edge test. Since its minimum dominates the archived minimum, \(4b_0\ge M_0,\ 12m b_1\ge M_1\). Thus the first cell's integrands dominate \(0.85s,0.85\). The first-row signed suffix has nonnegative whole-plus-partial integral at every \(s\le h\), as checked by the original first-row test. Retaining only its initial triangle gives
\[
               E_0\ge0.85h X^2/6,\qquad E_1\ge0.85h X/2 .             \tag{3}
\]
Here \(h/Y\ge1/1280\) on these fifty triangles. In particular for \(1/256\le X\le h\) both \(E_i>4.3\cdot10^{-7}XY\). At \(X\le1/256,\ Y\ge1/3\) the [all-node origin inequality](interior-triangle.md) directly gives \(E_0>X^2Y/32,\ E_1>XY/16\).

## Uniform and local transfer losses

Retain the separate forward weight \(G(t)=w(t)p_c(t)\), and the triple weight \(J(s,t)=w(s)w(t-s)p_c(t)\) of the weighted-edge proof. Since \( (1+s)(1+t-s)\ge1+t\), \(J(s,t)\le G(t)\le1\) pointwise. The lattice sums of the first two weights are at most \(24Y\), while the summed triple multiplied by \(\theta^2\) is bounded both by \(144\) and \(Y^2/2\), hence by \(\sqrt{72}\,Y<8.5Y\). Keeping the separate single and triple error constants gives at most
\[
             (37000\cdot24+610000\cdot 8.5)\theta Y
\]
from point samples. For the continuum integration the two derivative bounds cost at most \(26000(1.001)(24+8.5)\theta Y\). The constant drift and discarded cells cost under \(4000\theta Y\). Thus the total adverse transfer is below \(7\cdot10^6\theta Y\).

When \(X\le1/8\) use the local bound instead. There \(W=G(s)+G(t)+J(s,t)\le3\), so the adverse point-sample and quadrature error is below \(2\cdot10^6 XY\theta\). The discarded diagonal area \(X\theta/2\) costs at most \(650X\theta\). For decorated, the two possibly omitted first rows cost at most \(2600Y\theta\), and the adverse constant drift at most \(2\theta^2XY\). Therefore the total cost is below \(2.1\cdot10^6\theta XY\) for empty and \((2.1\cdot10^6 X+2600)\theta Y\) for decorated, using \(Y\ge1/3\).

For the first fifty nodes with \(X\ge h\), the global loss at \(\theta\le10^{-13}\) is below their \(10^{-6}Y\) margin. For \(1/256\le X\le h\) the local cost divided by \(XY\) is at most \((2.1\cdot10^6+2600\cdot256)10^{-13}<2.8\cdot10^{-7}\), smaller than (3). At larger Bessel nodes use the global cost for \(X\ge1/8\), since (2) gives \(E_0/Y\ge1/(64\cdot3000)\), \(E_1/Y\ge0.0025/8\). On \(1/256\le X\le1/8\), (2) divided by \(XY\) gives at least \(1/(256\cdot3000)\) for empty and \(0.0025\) for decorated, again larger than the local cost. At any node for \(10^{-5}\le X\le1/256\), the empty local loss is \(2.1\cdot10^{-7}XY<X^2Y/32\), and the decorated local loss is less than \(XY/16\). At \(X<10^{-5}\) the [weighted first-row estimate](weighted-edge-transfer.md), \(2000X+50000\theta\), is below \(0.021\) here, and the retained normalized prefix exceeds \(0.11Y\) as before.

It follows that every actual positive Jacobi node with \(\theta\le10^{-13}\) has all the required strict signs, with no separate restriction on either height. In particular every \(K\ge2\cdot10^{19}\) gives the whole-board theorem at all \(n>K\): if \(Ku<10^6\) then \(\theta<10^{-13}\), and the remaining frequencies are already proved. This and \(n\ge2000K\) imply the unrestricted root count for every \(n\ge4\cdot10^{22}\).
