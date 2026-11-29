# Exact covering deficits for all periods with a ternary tower and two other primes

29 November 2026

For all $a\ge1$ and all distinct primes $q,r\ge5$, put $n=3^a$, $M=(n-1)/2$ and $L=(n+1)/2$. Choose one residue class for every divisor $d>1$ of $nqr$, and let $u(nqr)$ be the minimum number of residues left uncovered. Then
$$
 u(3^a qr)= Lqr-n(q+r)+M+D_a,\qquad
 D_1=0,\qquad D_2=3,\qquad D_a=4\cdot3^{a-2}\quad(a\ge3).
$$
In particular $u(9qr)=5qr-9q-9r+7$. The first three terms are precisely $nqr$ times the signed independence polynomial of the gcd graph, obtained by substituting $(M/n,1/q,1/r)$ into the [three-prime Bell formula](cover_cycles.md). The excess is caused by compulsory intersections. Only the first three ternary digits are needed to force its full amount, even for arbitrarily large $a$.

## Counting the excess in each slice

View residues as a $q$-by-$r$ grid over each leaf of the ternary tree of depth $a$, with least significant digit first. For $1\le i\le a$, write $C_i,X_i,Y_i,Z_i$ for the chosen ternary prefixes of length $i$ for $3^i,3^iq,3^ir,3^iqr$, respectively. Above a fixed leaf these can delete the entire grid, a row, a column and one point. The classes $q,r$ first remove one fixed row and column, leaving $A=q-1,\ B=r-1$ with $A,B\ge4$. There is one extra root point for $qr$.

At a leaf let $p,u,v,s$ count the active prefixes of types $C,X,Y,Z$. Define a slack $\delta$ by writing its uncovered count as
$$
              (1-p)(AB-1)-Bu-Av-s+\delta .
$$
Every prefix family has $M$ active leaf incidences, counted with multiplicities. The sum of all terms other than $\delta$ is $L(AB-1)-M(A+B+1)=Lqr-n(q+r)+M$.

When $p\ge1$ the true count is zero, so $\delta=(p-1)(AB-1)+Bu+Av+s$. Two pure prefixes, or a pure prefix with a row or column, cost at least four units. If $p=0$, choose $m\le\min(u,A)$ active rows and $k\le\min(v,B)$ active columns. These cover at most $Bm+Ak-mk$ cells, including when they repeat or fall outside the residual grid. Each other row or column can cover at most $B$ or $A$ cells, and the root point and other points at most $1+s$. Hence $\delta\ge mk$. In particular slack is nonnegative, a row and column cost at least one, and two rows and a column cost at least two on their common leaves. A new constraint deeper in the tree cannot cancel those charges.

Write $h_i=3^{a-i}$. For $a\ge2$, consider $C_1,X_1,Y_1$.
* If $C_1$ equals a row or column prefix then the cost is at least $4h_1$.
* If all three are distinct, $C_2$ must meet an earlier pure, row or column prefix, at cost at least $4h_2$.
* Otherwise $X_1=Y_1=H\ne C_1$, costing at least $h_1$. This already suffices at $a=2$. For $a\ge3$ consider $C_2,X_2,Y_2$. If one is under $C_1$, it incurs at least four per leaf there. If one is under $H$, slack rises from one to at least two on its leaves. Either choice adds at least $h_2$. If all are under the third first digit and any coincide, those leaves again add at least $h_2$. In the remaining case they are all distinct. Every leaf now lies under an earlier pure, row or column prefix. Hence $C_3$ forces at least four per leaf on its cylinder. At most one per leaf was previously charged there, and $3h_3=h_2$.

This proves $\sum\delta\ge D_a$ including $a=1$ by nonnegativity.

## A simultaneous construction at every depth

Digits below are written low-to-high, and $b_i$ denotes a word of $i$ twos. At $a=1$ take $(C_1,X_1,Y_1,Z_1)=(0,1,2,1)$. At $a=2$ take the following words.

| Depth | $C$ | $X$ | $Y$ | $Z$ |
|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 1 |
| 2 | 20 | 21 | 22 | 21 |

For $a\ge3$, set $C_i=b_{i-1}0$ and $Z_i=b_{i-1}1$, and use

| Depth | $X$ | $Y$ |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 10 | 21 |
| $i\ge3$ | $b_{i-1}1$ | $21b_{i-3}0$ |

Choose digit 0 for both root lines, $(1,1)$ for the root point, and $(2,2)$ for the nonroot points. Use row digit 3 except for digit 4 at $X_2$ when $a\ge3$. Use column digit 3 except for digit 4 on $Y_i$ with $i\ge3$. The $C_i$ are mutually disjoint, and every nonpure prefix avoids them. The point prefixes are disjoint and their grid coordinates avoid all active lines. Where two rows or two columns have nested prefixes, their grid digits differ. Thus slack on a surviving leaf is exactly $uv$. For $a=1$ there is no intersecting row and column. For $a=2$ only $X_1,Y_1$ meet; for $a\ge3$ only $X_1,Y_1$ and $X_2,Y_1$ meet. Their costs are $0$, $3$ and $h_1+h_2$, respectively. All assignments use only outer digits $0,\ldots,4$.

## Independent verification and provenance

A first API analysis derived the $9qr$ formula for $q,r\ge11$ by Shearer's inequality and integrality. The project independently derived the nine-slice formula for all $q,r\ge5$. A separately commissioned API audit supplied the arbitrary-height construction and the three-level lower proof. The prefix intersections and inequalities have been rederived. The external case $u(315)=74$ was already computed by Öztürk, and the trureturing archive records $u(945)=191$. The formula includes both. The earlier literature also studies the general covering function and bounds for odd complete families. [Öztürk's exact computation at 315](https://www.researchgate.net/publication/412316619_A_symmetry-reduced_decision_procedure_and_computational_results_for_odd_covering_systems_the_Erdos-Selfridge_problem_Erdos_Problem_7) · [Prior work at 945](https://the-omega-institute.github.io/trureturing-mdbook/Problems/erdos-7-odd-covering-systems.html) · [McNew and Setty](https://doi.org/10.1090/mcom/4209)

Run <code>python3 cover_defect.py</code> for direct CRT construction and counting, including all heights through eight for $q=5,r=7$. Run <code>python3 cover_defect.py --audit-prefixes</code> with NumPy for a second lower proof that makes no first-digit case split. At depth $b=\min(3,a)$ enumerate all choices of one prefix at each level for pure, row and column classes. For their counts $p_0,u_0,v_0$ at a depth-$b$ leaf, slack on every descendant is bounded below by $15(p_0-1)+4(u_0+v_0)$ if $p_0>0$, and by $u_0v_0$ otherwise. In the latter case $u_0,v_0\le3$; if a later pure prefix intervenes, $4(u_0+v_0)\ge u_0v_0$ still holds. Summed over leaves, the pure multiplicity term depends only on their union because $\sum p_0$ is fixed. The verifier uses the canonical unlabelled ternary tree of that union, equivalent under independent child permutations. Exact integer minimization returns $0,3,12$ at depths $1,2,3$. Every depth-three leaf has $3^{a-3}$ descendants, proving the lower bound for all higher orders a second way.

[Typeset manuscript](../../papers/covering/ternary-tower.pdf) · [Standalone LaTeX source](../../papers/covering/ternary-tower.tex)
