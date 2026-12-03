# Every positive cancellation strength on the reachable edge

Fix $j\ge4$ and a positive integer $K$. For all sufficiently large $n$, the first $K$ real roots of $F_d=B-d(1-t)C$, in increasing order, are simple and negative **simultaneously for every real $d>0$**. Each satisfies $A(z)C(z)<0$ and is strictly increasing in $d$. Thus the edge comparison includes arbitrary sequences $d=d_n>0$, with no bound on their growth or decay. The onset depends only on $j,K$. We use the genuine three rows and common scaling of [the fixed-strength proof](reachable-edge.md).

Write $n-(j-1)=jM+b$, $c=(b+1)\bmod j$, $a=(b-1)\bmod j$. Put $s=1$ if $b<j-1$ and $s=-1$ otherwise. The normalized rows $G_A,G_B,G_C$ converge to the exponential sections $G_a,G_b,G_c$. Their derivatives converge on compacts too, and $sG_b=G_c'$. In the increasing coordinate $t=-LM^{j+1}/u^j$, $L=j!/(j+1)^j$, $u>0$, the exact equation away from the zeros of $C$ is
\[
 Q_M(u)=\frac{s uG_B(u)}{(1+u^j/(LM^{j+1}))G_C(u)}
       =-d\,|e_M|LM^{j+1}.                                              \tag{1}
\]
Here $D_C/D_B=e_Mu^{j-1}$, $\operatorname{sign}e_M=-s$, and $|e_M|M^{2j-2}\to((j+1)/j)^{j-1}$. The right side ranges over every negative real number.

For $b<j-1$, the intervals on which (1) can have a solution start at a zero of $G_B$ and end at the succeeding zero of $G_C$. Their limiting endpoints are $(u_{b,k},u_{c,k})$. For $b=j-1$ there is the initial interval $(0,u_{0,1})$, followed by intervals with limiting endpoints $(u_{j-1,k},u_{0,k+1})$. At finite $M$ the endpoint zeros are those of the actual scaled rows. Their order on any fixed edge interval follows by uniform convergence, simplicity, and the signs near zero after factoring out the known powers $u^a,u^b,u^c$. Choose the outer cutoff just past the $K$-th right endpoint and before the next $G_B$ zero. On the intervening complementary intervals $sG_B/G_C>0$. At any nonzero left endpoint $F_d\ne0$ because $B=0,C\ne0$. At the right endpoint $C=0,B\ne0$.

On each limiting candidate interval, $G_cG_c'\le0$ and $G_cG_c''<0$ in its interior. For the second sign, $G_c''$ is $G_a$ up to the sign of a wrap in the derivative cycle. Its zeros lie outside the listed intervals by cyclic ordering. The nonzero left endpoint is a simple extremum of $G_c$, with curvature opposite to its value by the same cyclic order and the positive leading terms at zero. On the initial extra interval $G_0>0$ and $G_0''=-G_{j-2}<0$. The numerator in the derivative of the limiting logarithmic slope is
\[
   G_cG_c'+uG_cG_c''-u(G_c')^2.
\]
It is strictly negative up to both endpoints away from the origin, including at a pole where it equals $-u(G_c')^2$. Its finite-$M$ counterpart is $N'_MT_M-N_MT'_M$ for $N_M=suG_B$, $T_M=(1+u^j/(LM^{j+1}))G_C$. Uniform convergence on slightly enlarged compact intervals keeps that numerator negative throughout the corresponding moving intervals.

At the left end of the extra interval put $x=u^j$. There $Q_M=-x L_M(x)$, where $L_M$ converges analytically near zero to a function positive at zero. Indeed $G_B/u^{j-1}$ and $G_C$ are polynomials in $x$ with nonzero limiting constant terms. Thus $dQ_M/dx<0$ on a fixed interval at zero. In the other residues the numerator and denominator have matching positive sign near zero. This accounts for roots all the way to $t=-\infty$.

On each candidate interval $Q_M$ decreases continuously from 0 to $-\infty$. Equation (1) places exactly one simple root there for every $d>0$, strictly increasing with $d$ in both coordinates. The $A$ row has no zero in the interval or at either positive endpoint. At zero its known power has a positive cofactor. The $C$ row has no zero before the right endpoint. At an interior point the signs of the common-scaling prefactors give $AC<0$ by the same cyclic ordering. This strict sign therefore holds throughout the open interval, even for $d$ placing the anchor arbitrarily close to an endpoint.

**Crossover.** If $d_n/M^{j-3}\to\lambda\in(0,\infty)$, the limiting edge anchors in $u$ are the unique solutions on the above intervals of
\[
         uG_c'(u)/G_c(u)=-\lambda L((j+1)/j)^{j-1}.
\]
When the ratio of scales tends to infinity the anchors approach the right endpoint zeros of $G_c$. When it tends to zero the ordinary anchors approach their left endpoint zeros of $G_b$. For $b=j-1$ the extra one satisfies
\[
 t_{\rm esc}\sim-\frac{(j/(j+1))^{j-1}}{(j-1)!}\frac{M^{2j-2}}{d_n}.
\]
This follows by substituting the convergent nonzero values of the two factored rows at $x=0$ in (1). The number of controlled anchors is fixed as the row index tends to infinity.
