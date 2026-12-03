# The exact finite table cost of a decreasing two-cell window

Let \(u=a\mathbf1_{[0,1)}+b\mathbf1_{[1,2)}\), where \(a>b>0\), \(a+b=1\), and put \(r=b/a\). The window autocorrelation is everywhere nonnegative. Work in the causal coordinates of the [decreasing-window theorem](monotone-window-cost.md). Let the left shoulder be one on \([M-2,\infty)\), for a nonnegative integer \(M\), so that at most the \(M\) unit cells beginning with \([-2,-1)\) are available to the left cover before the plateau. The right shoulder and the declaration may be chosen freely within the usual finite WT requirements.

With \(k=2\lfloor M/2\rfloor\), the optimal actual finite-table surplus is
\[
 \boxed{\displaystyle
  \alpha_M=2-\frac{1-r}{1+r}\frac{1-r^k}{1+r^k},\qquad
  \alpha_M-2m=\frac{2(1-r)r^k}{(1+r)(1+r^k)},\quad
       m=\tfrac12+b .}                                                  \tag{1}
\]
The minimum ranges over arbitrary bounded real shoulders in these cells. The optimal finite table is constant on each cell. Thus the loss has the same geometric order as the tail amplitude of the infinite optimal shoulder, with the same value for each neighboring even and odd allowance. Multiplying (1) by \(\beta=a^2+b^2\) gives the actual product. Dilating the cells and the table by \(\beta/(4/3)\) gives exact normalized energy \(4/3\) and the same product.

## Reduction from all real lags

The right shoulder \(H=\mathbf1_{[0,\infty)}\) has exact unit cover against \(\widetilde u\). It already has the minimum possible right squared-energy surplus zero. Indeed the positive renewal measure \(\mu\) of the decreasing-window theorem satisfies \(u*\mu/2=H\) for this discrete waiting law too, by the same derivative identity. For any finite right shoulder its cross term with \(H\) in \(\int(P_R^2-H)\) is \(\int(\widetilde u*P_R-1)\,d\mu\ge0\), and the remaining term is \(\|P_R-H\|_2^2\). Fubini here concerns a compact shoulder difference and a locally finite measure.

Values of the left shoulder before \(-2\) can be set to zero. On the remaining cells replace the profile by its cell average, which can only decrease the squared energy. It preserves every cover value at nonnegative integer lags since the window is constant on unit cells. The cover of the resulting two step functions is linear between consecutive integers, so the integer inequalities enforce the whole cover. This also proves that step optimization gives the minimum over arbitrary original shoulders.

Write \(1+q_j\) for the value on the cell \([-2+j,-1+j)\), \(j\ge0\), with \(q_j=0\) for \(j\ge M\). For integer lag \(n=j-1\ge0\), the cover inequality is equivalent to
\[
                      s_j=q_j+r q_{j-1}\ge0,\qquad 1\le j\le M .
\]
The left surplus, including its two cells before zero, equals
\[
                  2+\sum_{j=0}^{M-1}(2q_j+q_j^2).
\]
Both shoulders can be placed at the ends of a finite ordinary WT table by enlarging the declared radius to hold their transitions.

## Exact positive multiplier certificate

For \(k\ge2\) take
\[
       q_j=c(-r)^j\quad(0\le j<k),\qquad
       c=-\frac{1-r}{1+r^k},\qquad q_j=0\quad(j\ge k).
\]
All constraints are equalities except \(s_k>0\). Set \(\lambda_0=\lambda_k=0\) and
\[
 \lambda_j=\frac{2(1-(-r)^j)(1-(-r)^{k-j})}{(1+r)(1+r^k)}
                  \quad(1\le j<k).
\]
These multipliers are positive. When \(M=k+1\) has one extra cell, also put \(\lambda_M=2/r\). Direct substitution gives stationarity
\[
              2(1+q_j)=\lambda_j+r\lambda_{j+1}\quad(0\le j<M),
                        \qquad \lambda_j s_j=0 .
\]
As the objective is strictly convex and all constraints are linear, these identities certify the unique optimum. Equivalently expand around the candidate. The linear part of the difference is the sum of the nonnegative multipliers times the feasible slacks of a competitor, and the quadratic part is the sum of squared differences. If \(M=0\) or 1, all optimal \(q_j\) are zero directly. In the latter case \(s_1=r q_0\) and \(\lambda_1=2/r\).

Summing the two geometric progressions in the surplus at the optimum gives the first formula (1). The exact unbounded-width optimum \(2m=1+2b=2-(1-r)/(1+r)\) also follows by taking the limit. When \(a,b\) are rational, every table value, multiplier and finite cost in this proof is rational.
