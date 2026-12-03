# Relative fourth-node row bounds and the quadratic transfer

Let \(h=\theta\le.008,\ c=j_{1,4},\ Y=Kh>3\pi,\ s=jh,\ t=kh\). Use the [actual scaled numerators \(M_n\) and their second-order expansion](fourth-node-second-order.md). For every admissible first row with \(s\le1/4\) the sum \(\sum_{k=j+1}^K M_n(jh,kh)\) is strictly positive, for each raw mask. This controls all such first heights without losing one row's mass in an absolute estimate.

The [terminal sections](fourth-node-hermite.md) certified \(L_d(Y)=dY-\int_0^Yg'(t)g(c-t)dt>.2965\) throughout. On \([c-1/4,c]\), \(|g'|<.04,\ |g''|<.020\). Indeed start from \(|g'(c)|<.034,\ \|g''\|\le.25\), use \(|g(z)|\le(c-z)\sup|g'|\) and \(|g''|\le |g|+3|g'|/(c-1/4)\); iterating gives successively \(|g''|<.047,.023,.020\) and then \(|g'|<.040\). Thus \(d-g'(t)g(c-t)<.035\) through \(t\le s\).

For empty, divide the row by its positive \(s\). Write
\[
 D_{k,j}=(A_k-A_{k-j})/s,\qquad B_j=(1-A_j)/s,\qquad R_k=A_{n-k}.
\]
The early summand is \(-A_jR_j/s\), and the late one is \(-[D_{k,j}+B_j A_{k-j}]R_k\). The [divided-difference comparison](fourth-node-aggregate.md) gives
\[
 \left|D_{k,j}-[g(t)-g(t-s)]/s\right|<.377h,\qquad
 |R_j/s-g(c-s)/s|<.13h^2 .
\]
Here the forward derivative shift is at most \(1.5h/4\), the added forward derivative remainder at most \(.283(3/8)h^2\). In the reverse difference the common true and Bessel node zero cancels the constant; the derivative error is at most \((.283\cdot.375+.25/c)h^2\). The endpoint derivative bound \(\max_{[-1,1]}|A'_j|=j(j+3)/4\) gives \(0\le B_j\le (s+3h)/8\). It follows that \(-A_jR_j/s\ge d-.012s-.14h^2\).

The right-endpoint sum of \(h|R_k|\) over any such row is at most 5.04. Indeed \(\int_0^\infty|g|<5\), its Lipschitz bound is .375, and replacing each reverse factor costs \(.312h^2\). Likewise \(h\sum|A_{k-j}R_k|<1.84\): the limiting product has absolute integral at most \(16/(3\pi)<1.70\), Lipschitz bound .75 and replacement cost at most \(.563h+.882h^2\) per site. Finally the \(h\)-sum of \(g'(t)R_k\) differs from its integral on \([s,Y]\) by at most \(.375h+2.3h^2\). This is endpoint trapezoid with \(|(g'(t)g(c-t))''|<.54\) and the reverse replacement \(.375(.312)h^2\) per unit length. The difference between the Bessel forward mean and \(g'(t)\) costs at most \(s/8\) at each site. In total the true empty row after multiplication by \(h/s\) is at least
\[
 \begin{aligned}
 L_d(Y)&-.035s-Y(.012s+.14h^2)
            -5.04(s/8+.377h)-1.84(s+3h)/8-.375h-2.3h^2\\
 &>.2965-1.056s-2.97h-4.2h^2>0 .
 \end{aligned}
\]
The last evaluation uses \(s\le.25,\ h\le.008,\ Y<13.324\).

For a marked mask the early forward factor has \(|f_j^n|\le s/4+h+3h^2\). The preceding bounds on \(R_j\) and on the convolution yield an early-row correction of magnitude at most
\[
 (s/4+h+3h^2)[Y(.04s+.312h^2)+1.84].
\]
In the remaining two terms the drift debit is \(Y(.0077h+4.2h^2)\); the marked single-product discrepancy from \(\int_s^Yg'g(c-t)\,dt\) is below \(2.16h+53h^2\). Indeed the signed first-order product integrates to at most \(\|\eta\|_2\|g\|_2h<1.78h\), its right-sum error is at most \(.92Yh^2/2\), the ordinary trapezoid endpoints cost \(.375h\), and the raw single-product quadratic error plus the trapezoid curvature cost \((3.312+.54/12)Yh^2\). Their sum fits the stated constants. Hence the marked row times \(h\) exceeds \(.2965-.035s\) less these three displayed debits, which is positive at \(s=.25,\ h=.008\).

## The intermediate first heights

For \(X=Hh\ge1/4\) compare the complete true triangle with \(F_f(X,z)=dE_i(X,Y)\) from the [one-dimensional Hermite reduction](fourth-node-hermite.md). Keep the absolute quadratic remainder \(h^2(10A+6X)\) for empty and \(h^2(23A+6X)\) for marked with \(A=X(Y-X/2)\). At \(X\ge3\) the signed first-correction and edge budgets are the ones in the [comparable-height proof](fourth-node-second-order.md), with \(\delta=Y-X\); those bounds on the first correction, the boundary and the omitted strip hold for every \(\delta\ge0\).

For \(X\le3\), \(|g'(c-s)|<.06,\ |g(c-s)|<.06s\). This follows from \(|g'|=2|J_2(v)|/v\le2\sqrt{2/\pi}/[v^{3/2}\sqrt{1-15/(4v^2)}]\) at \(v\ge c-3>10.32\). For empty, the two late derivatives in \(N/1.5\) telescope as \(g'(t)-g'(t-s)\); their integral against the absolute reflected \(g\) is at most \(s\|g''\|_2\|g\|_2<.50s\). The two additional factors cost at most \(1.70s/4\) and \(.76s^2/8\), from \(|g'(s)|\le s/4,\ |1-g(s)|\le s^2/8\). Keeping the exact norm \(\|g''\|_2\|g\|_2=(16/(3\pi))\sqrt{3/35}<.498\), one obtains
\[
 \left|\iint_D N_0\right|
 \le1.5\int_0^X[(.498+1.7/4)s+(.06Y/4+.76/8)s^2]ds
 <(.694+.15X)X^2 .
\]
For the upper row \(W(X)\), its early part costs at most \(.06YX\). Telescoping \(g(t)-g(X)g(t-X)\) costs \(.76X+1.7X^2/8\) in absolute integral. The final edge \(\int_0^X[M(s,Y)-M(s,s)]ds\) costs \(.375X^2/2+X^3/24\) by pointwise telescoping. Hence \(|B_M|<(1.56+.401X+.042X^2)X\).

For marked the early single in \(N\) costs \(.06YX^2/2\), the other single \(1.78X\). The two triples cost \(1.70X\) and \(1.5(.76)X^2/8\), and the drift .0077\(YX\). Their sum is below \((3.6+.55X)X\). Using \(W'(s)=-M(s,s)+\int_s^Y M_s(s,t)dt\), its absolute value is bounded by
\[
 .034+.015s^2+2(.25)(.06Y)s+.25(1.70)+(.76/4)s
             <.46+.59s+.015s^2 .
\]
The terminal edge costs \(.106X+X^2/8\) by the derivative envelope at \(Y>3\pi\). Thus \(|B_M|<(.57+.43X+.006X^2)X\), and the initial omitted strip costs at most \(2.5h\) as before.

All these costs are affine in \(Y\) and polynomial in \(X\) on the two fixed ranges. For \(h=.008,\ X\le3\), their second \(X\)-derivative has magnitude below one, also after including the stated quadratic costs; above 3 their second derivative is smaller still. The terminal Hermite and \(X\)-interpolation debits in the previously audited checker therefore apply. Its quadratic option compares the signed three-section integral to precisely these budgets, using the local expressions at \(X\le3\) and the unrestricted ones above 3. The short origin proof covers \(X\le1/4\); the analytic diagonal comparison with \(h\le.008,\ Y-X<.324\) covers \(X\ge13\). Thus a positive quadratic worker receipt proves every fourth-node group sign at every rank \(n\ge1670\), where \(h<13.36/n\le.008\).
