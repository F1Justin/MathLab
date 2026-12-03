# The slope of the actual finite Jacobi node moments

Write $a=NB$, $z=Xa$, $\nu_j=j(j+1)\mu_j$ for the [finite radial moments](full-column-radial-moments.md). Fix $A<\infty$. Along every positive node and every sequence $j\to\infty$, $j\le A\sqrt n$, one has the uniform two-sided bounds
\[
     \nu_j\asymp_A \frac{j^2}{z+j^2},\qquad
     \nu_{j+1}-\nu_j\asymp_A\frac{zj}{(z+j^2)^2}.                 \tag{1}
\]
In particular the slope retains its order through $j^2\sim z$, where the underlying signed first-order recurrence has multiplier near minus one.

Use $p_j=(1+t_{j+1})^{-1}$, $q_j=p_{j-1}-p_j$, $e_j=b_j-p_j$, $T_j=t_2\cdots t_j$, $E_j=e_j/T_j$, $Q_j=q_j/T_j$. For $2\le j\le N+\epsilon$, the [two-ended monotonicity proof](full-column-radial-moments.md) gives $0<e_j<q_j$; the upper bound also follows from $b_j=1-t_j b_{j-1}<1-t_jp_{j-1}=p_{j-1}$. Since $D_j=a+O((j+1)^2)$, the resulting sandwich $p_j<b_j<p_{j-1}$ gives the first bound in (1). The explicit formulas there give, uniformly for $j\to\infty$, $j\le2A\sqrt n$,
\[
 q_j\asymp_A\frac{zj}{(z+j^2)^2},\qquad
 \log R_j=\log(z/j^2)+O_A(1/j),\quad R_j=Q_j/Q_{j-1}.
                                                                    \tag{2}
\]
For the second estimate, $D_{j-1}/a=1+O_A(j^2/n^2)$, and $A_{j-1}^*/A_{j+1}^*=1+O(1/j)$ in (7) of the radial proof, since $A_i^*=XD_{i-1}+i(i-1)$ is comparable to $z+j^2$ over these three indices. Likewise $q_{j+1}/q_j$ is bounded above and below by positive constants. The slope equals $b_{j+1}-b_{j+2}=(1+t_{j+2})e_{j+1}$, so it suffices to bound $(1+t_{j+1})e_j$ above and below by fixed multiples of $q_j$.

The upper bound follows from $e_j<q_j$ when $t_{j+1}\le1$ and $e_j=(q_{j+1}-e_{j+1})/t_{j+1}<q_{j+1}/t_{j+1}$ otherwise. If $\log(z/j^2)\ge\eta_0$ for a fixed positive $\eta_0$, then $R_j\ge e^{\eta_0/2}$ for large $j$ and $E_j=Q_j-E_{j-1}>Q_j-Q_{j-1}\ge cQ_j$. If $\log(z/j^2)\le-\eta_0$, use instead $E_j=Q_{j+1}-E_{j+1}>Q_{j+1}-Q_{j+2}\ge cQ_{j+1}$. After division this gives $e_j\ge c q_{j+1}/t_{j+1}$, sufficient by (2).

Here are the transition estimates. Take, for example, $\eta_0=1/100$ and let $|\eta|=|\log(z/j^2)|\le\eta_0$. Set $D=\lfloor(|\eta|+j^{-1/2})^{-1}\rfloor$, which is at least 40 for all large $j$ and at most $\sqrt j$. For $|s|\le9D$, (2) gives
\[
             \log R_{j+s}=\eta-2s/j+O_A(j^{-1}+s^2/j^2).
\]
Thus $Q_{j+s}/Q_j$ stays between fixed positive constants: the log of its absolute ratio costs at most $C_A[D|\eta|+D^2/j+D/j]$. If $\eta\ge0$, then $\log R_i\ge-C_A/j$ for $j-8D\le i\le j$, while for $j-8D\le i\le j-4D$ it exceeds $c/D$. For the latter claim, if $\eta\ge j^{-1/2}$ it is already comparable to $1/D$; otherwise $D\ge\sqrt j/3$, and the displacement gives the bound. Expand $E_j=Q_j-Q_{j-1}+Q_{j-2}-\cdots$ through an even number of terms covering those $8D$ indices; the remaining $E$ has positive sign. Each pair in the far half contributes at least $c Q_j/D$. The total possible loss in the near half is at most $C_A D Q_j/j=o(Q_j)$. Hence $E_j\ge c_A Q_j$. If $\eta<0$ use the backward expansion $E_j=Q_{j+1}-Q_{j+2}+Q_{j+3}-\cdots$ through $8D$ terms, again ending in a positive $E$. Forward displacements $4D\le s\le8D$ give $\log R_{j+s}\le-c/D$ and the near half loses at most $C_A D Q_j/j$. All used indices lie below $N+\epsilon$. This gives the same lower bound $E_j\ge c_AQ_j$. Since $t_{j+1}$ stays between fixed positive constants here, (1) follows.
