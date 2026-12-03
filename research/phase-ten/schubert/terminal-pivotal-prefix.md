# A free-prefix identity for general terminal deadlines

Fix the last $d$ positions, numbered backwards, and use the conditional Bernoulli law in the [terminal influence formula](terminal-girth.md) at $0<\tau<1$. Write $\mathcal A$ for the subsets satisfying $|D\cap[h]|\le c_h$ for every $h$. For a nonadmissible terminal set $T$ with at least one admissible single deletion, let $h(T)$ be its earliest violated prefix. At every violated prefix the excess is exactly one, and the positions whose removal restores admissibility are precisely $T\cap[h(T)]$. Indeed later deletions cannot repair the first violation, and an earlier deletion decreases the count in every violated prefix. Put $E=T\cap[h(T)]$ and
\[
  b_E^*(r)=\frac1r\sum_{\ell\in E}
                  F_{\ell,E_{<\ell}}(r)U_{\ell-1}(r).
\]
Here $F_{\ell,S}$ is the excursion of length $\ell$ constrained positive at $S$, with $F_{\ell,\varnothing}=A_\ell$. This is precisely the [free quotient of the marked set](iterated-separated-flags.md). The full geometric multiplier $E_{\mathcal A}$ has the exact identity
\[
 \frac{\Im E_{\mathcal A}(r+iu)}{ru}
  =\frac{\tau}{\mathbb P_\tau(\mathcal A)}
    \sum_{\substack{T\notin\mathcal A\\T\text{ has an admissible deletion}}}
       \tau^{|T|-1}(1-\tau)^{d-|T|+1}\,b_{T\cap[h(T)]}^*(r).          \tag{1}
\]
To prove it, combine all terms of the influence formula whose union after adding the pivotal $\ell$ is $T$. Their factors have the same Bernoulli mass. The constraints in the length-$\ell$ suffix read as compulsory marks at $T_{<\ell}$ **after reversing the path**, and thus its polynomial is $F_{\ell,T_{<\ell}}$. Finally $\Im(r+iu)^\ell/(ru)=U_{\ell-1}/r$. All removable central or angular endpoint values follow by polynomial continuity. Equivalently, for fixed admitted $D$, all its possible additions that fail are exactly its vacant rows up to the largest saturated prefix. These descriptions use only the nested deadline inequalities.

For the constraint $|D|\le k<d$, all nonadmissible sets admitting a deletion have size $k+1$ and their entire marked set belongs to the first violated prefix, since that prefix ends where the last mark was inserted. Let
\[
 \gamma=\tau(1-\tau)\frac{\mathbb P(\operatorname{Bin}(d-1,\tau)=k)}
                              {\mathbb P(\operatorname{Bin}(d,\tau)\le k)}.
\]
Then $E_{\mathcal A}=1+\gamma W_{d,k}$ with exact identities
\[
 \frac{\Im W_{d,k}(r+iu)}{ru}
   =\frac{Q^*_{\varnothing,d,\ldots,d}(r)}{\binom{d-1}k},\qquad
 W_{d,k}(a)=\sum_{s=1}^{d-k}
       \frac{\binom{d-s}k}{\binom{d-1}k}
       \sum_{\substack{j_1,\ldots,j_s\ge1\\j_1+\cdots+j_s\le d}}
                                 \prod_{\nu=1}^s h_{j_\nu}.           \tag{2}
\]
The numerator on the first right side selects $k+1$ equal-height long columns of height $d$ in the free model. Indeed the sum of $b_T^*$ over all $(k+1)$-subsets is this complete group. For the second identity the $k$ other marks relative to a pivotal position are uniform among its $d-1$ other positions. A composition into $s$ first-return components requires its $s-1$ internal zeros to avoid these marks, which has probability $\binom{d-s}k/\binom{d-1}k$. The angular first-return factors are $h_1=ra$, $h_j=ya^j A_{j-2}$, $y=-u^2/4$, for $j\ge2$. In particular the imaginary part in (2) has its positive sign at $k=1$ by the [full free double-column theorem](free-angular-interpolation.md) for $d\ge3$; $d=2$ follows directly from its unique pair. Formula (1) identifies the additional free coefficients required in general.

## Banning only simultaneous occupancy of all terminal rows

For every fixed $d\ge1$, the terminal pattern allowing every proper subset of the last $d$ rows, with only their complete simultaneous occupancy forbidden, has all four actual mixed signs above a rank floor depending on $d$, at every selection density. This criterion on specified selected columns is exact for every $d$. Its hypothesis on occupied rows can, for example, be realized by $d-1$ selected columns of full height and the rest of common height $n-1-d$.

Take $k=d-1$ in (2). Then $W_{d,d-1}(a)=\sum_{j=1}^d h_j=:W_d(a)$ and $\gamma=\tau^d/(1+\tau+\cdots+\tau^{d-1})\le\tau$. With $v=a^2$ one has $ra=(1+v)/2$ and $ya^2=(1-v)^2/16$. For $d\ge2$ put $h=d-2$ and use the semi-circle/beta polynomials $p_\ell(v)=a^\ell A_\ell(r)=\mathbb E(1-T+Tv)^\ell$ with $T\sim\mathrm{Beta}(3/2,3/2)$. Thus
\[
              W_d(a)=\tfrac{1+v}{2}+\tfrac{(1-v)^2}{16}Z_h(v),
              \qquad Z_h(v)=\sum_{\ell=0}^h p_\ell(v).
\]
As a polynomial in $v$, **all its coefficients $w_j$ are nonnegative**, their sum is 1, and $\sum j w_j=1/2$. To see the nonnegativity at $j\ge2$, let $b_j=[v^j]Z_h$ with zero extension. Then $16w_j=b_j-2b_{j-1}+b_{j-2}\ge0$ by the [finite beta-binomial convexity](terminal-deficits.md). The constant coefficient is $1/2+b_0/16$. For the linear coefficient, summing the finite geometric series at a fixed $T$ gives
\[
 b_0-b_1=(h+1)\mathbb E(1-T)^h,\qquad
 4-b_0=\mathbb E[(1-T)^{h+1}/T]=(2h+3)\mathbb E(1-T)^h .
\]
The last equality is the beta integral and $\mathbb E(1/T)=4$. Hence $w_1=1/2-(2b_0-b_1)/16>1/4$. The mass and first moment follow by evaluating at $v=1$ and differentiating there. For $d=1$ they hold directly with $W_1=(1+v)/2$ and $w_0=w_1=1/2$.

It follows that $\Re W_d\ge2w_0-1\ge0$ and
\[
                   0\le\frac{\Im W_d}{ru}\le1 .
\]
Indeed $v=e^{2i\theta}$ and $|\sin(2j\theta)|\le j\sin(2\theta)$. The linear term dominates the combined adverse part since $w_1-\sum_{j\ge2}j w_j=2w_1-1/2\ge0$. For each full group take $T_0=(r\tau+iu(1+\tau)/2)^2M$ and $J=\Im T_0/(ru)>0$. The [universal full-group inequality](terminal-deficits.md) is $\Re T_0\ge-(1+\tau)u^2J/(4\tau)$. Consequently the numerator after multiplication by $1+\gamma W_d$ is at least
\[
          J\,[1-\gamma(1+\tau)u^2/(4\tau)]\ge J/2 .
\]
This holds throughout the closed angular interval. Its continuous $\tau\uparrow1$ limit samples each of the $d$ maximal admissible sets with equal weight. The positive-density transfer and the [common dilute bound](dilute-mixed-terminal-heights.md) yield all actual mixed signs with the stated rank quantifier.
