# Four arbitrary terminal heights with all short groups

There is an absolute $N$ such that, for every $n\ge N$, arbitrary numbers of columns of heights $1,2,n-4,n-3,n-2,n-1$ with independent nonnegative physical weights give exactly $n$ simple negative roots. Every present mixed group of every specified subset has its strict outward sign at all positive Jacobi nodes.

Classify a selected family by its three tallest deadlines. Only the rows $A=n-3,B=n-2,C=n-1$ can be constrained beyond the common central interval. If the tallest is at most $A$, all placements up to that maximum are possible. If it is $B$, the placements are all those up to $B$ unless the preceding deadline is $n-4$ and both $A,B$ are selected. If it is $C$, consider the next deadline, when present. A next deadline at least $B$ allows all pairs and can exclude only the triple $A,B,C$, when the third deadline is below $A$. A next deadline $A$ excludes precisely the pair $B,C$ and its supersets. A next deadline $n-4$ allows at most one of $A,B,C$. If there are fewer than three selected columns the same conditions are read on the feasible cardinalities, or follow directly from the fixed-count theorem. This exhausts the sorted deadlines. Common maximum, exclusion of $B,C$, and exclusion of the triple alone were established in the [top-three result](mixed-last-three-heights.md) and the [general full-terminal-set criterion](terminal-pivotal-prefix.md). It remains to treat two explicit terminal laws.

For any fixed positive limiting density $\tau$ use $q=1-\tau$, $x=r^2$, $X=1-x$, $u=\sqrt X$, $a=r+iu$ and $v=a^2$. The full group has $T=(r\tau+iu(1+\tau)/2)^2M$ and $J=\Im T/(ru)>0$. Its [terminal inequality](terminal-deficits.md) gives $\Re T\ge-(1+\tau)XJ/(4\tau)$. At $\tau=1$ the formulas extend continuously under the uniform law on the maximal allowed terminal choices. The relative factor for the raw second mask again tends to $1-\tau$.

If any one of the three rows, but no two, can be selected, the [pivotal formula](terminal-pivotal-prefix.md) gives $E=1+\gamma W$ with $\gamma=2\tau^2/(1+2\tau)\le2\tau/3$. At each pivotal row exactly one of the other two is marked, with equal conditional probabilities. For suffix lengths $1,2,3$ the three mean excursion coefficients are respectively $r,A_2-r^2/2,A_3-rA_2$. The latter is $2ry$, $y=-X/4$. Therefore
\[
      W=ra+(r^2/2+y)a^2+2rya^3
                   =\frac{12+9v+2v^2+v^3}{16}.
\]
The constant coefficient equals the sum of the others, so $\Re W\ge0$. Using $|\sin(2j\theta)|\le j\sin(2\theta)$, the linear coefficient 9 exceeds $2\cdot2+3\cdot1$. The same estimate from above gives $0\le\Im W/(ru)\le2(9+4+3)/16=2$. Thus the new numerator is at least $J[1-2\gamma(1+\tau)X/(4\tau)]\ge J/3$.

If $C$ is always forbidden, with at most one of $A,B$ permitted, its restoration contributes $\tau r a$. Conditional on the active two positions, the pivotal probability coefficient for either one is $\gamma=\tau^2/(1+\tau)$. A pivotal suffix of length two has the free polynomial $A_2$, as the other active row lies earlier in physical time. At length three the other active row is forced, giving $A_3-rA_2=2ry$. Hence
\[
       E=1+\tau r a+\gamma W',\qquad
       W'=A_2a^2+2r y a^3=\frac{6+5v+4v^2+v^3}{16}.
\]
With $z=\cos(2\theta)$ its real numerator is $2(1+z)+4z^2(2+z)\ge0$, and $\Im W'/(ru)=(1+z)^2/2=2x^2$. It follows that the corrected numerator is at least
\[
       J\left[1+\tau x-\frac{(1+\tau)X}{4}
                       \bigl(1+2\gamma x^2/\tau\bigr)\right]
                        \ \ge\ J/2 .
\]
Indeed $2\gamma/\tau\le1$ and $(1-x)(1+x^2)\le1$. Both derived margins admit the continuous spectral endpoint values. The positive-density terminal convergence now gives the actual signs at every positive limiting density. The [all-profile dilute theorem](dilute-mixed-terminal-heights.md) covers every selection sequence tending to zero density. Finitely many deadline patterns occur here, so this gives the common rank floor. The inherited short groups, endpoints and parity complete the full-board root count.
