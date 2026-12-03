# A finite radial moment formula at a full-column node

**All selection counts, empty short mask.** There is an absolute $n_0$ such that, at every rank $n\ge n_0$, for every $1\le m<n$ and every positive Jacobi node, the mixed coefficient of any specified $m$ full-height columns with empty short mask has its strict outward sign. Thus the board with arbitrarily many columns all of height $n-1$ and arbitrary independent nonnegative weights has the inherited strict alternating signs at the nodes whenever a positive effective weight occurs. The proof below treats the thin region of increasing selection counts, as well as fixed counts. For the three decorated groups the [all-node square-root bound](square-root-full-columns.md) is available.

Let $n=2N+\epsilon$, $\epsilon\in\{0,1\}$, $B=N+\epsilon+3/2$, $D=N+1/2$, $X=1-r^2$, and $r>0$ a root of $A_n$. Define the polynomial
\[
          f(x)={}_2F_1(-N,B;2;x),\qquad \phi(s)=f(Xs),
          \qquad M_j=\int_0^1s^j\phi(s)\,ds.
\]
The Jacobi equation or its terminating series gives $A_n(r)=r^\epsilon f(X)$, so $\phi(1)=0$ and $\phi'(1)\ne0$. Write $F_{n,m}$ for the empty-short-group coefficient of $m$ specified full-height columns in the Jacobi variable. At this node, for every $1\le m<n$,
\[
   \frac{F_{n,m}(r)}{r^\epsilon}=\sum_{j=0}^{m-1} c_{n,m,j}\, M_{j+1},                 \tag{1}
\]
where, with $M=m-j-1$ on the right,
\[
 c_{n,m,j}=-\frac{(m-1)!}{(B)_m}
    \frac{(n+1)_{j+1}(B-2)_{\underline{j+1}}D_{\underline M}}
         {(j!)^2 M!}\,
    \frac{m(j+2)-(n+2\epsilon)M}{j+1}.                            \tag{2}
\]
Rising and falling factorials are denoted by $(v)_k,(v)_{\underline k}$. In the range $m\le N$ all the falling products in (2) are positive; the sign change in the triangular weights is therefore controlled by the single linear expression $m(j+2)-(n+2\epsilon)(m-j-1)$.

## Derivation of the weights

For completeness put $T=zA(z)$, $F(T)=1+rT+(r^2-1)T^2/4$, so $T=zF(T)$ and $A=F(T)$. Giving every available positive row weight $1+w$ yields the generating function in $w$ for a full-height selection,
\[
       (1+w)^n[z^n]\frac{F(T)-1}{1+wF(T)}.
\]
This follows from the [return-count decomposition](dense-full-columns.md), since $C=(F-1)/F$. Lagrange inversion gives $(1+w)^{n+1}[t^{n-1}]F'(t)F(t)^n/(n(1+wF(t))^2)$. Extracting powers and differentiating $F^{n+k+1}$ gives the scalar factor $(k+1)/(n+k+1)$ times $[t^n]F^{n+k+1}=P_n^{(k+1,k+1)}(r)$ at index $k$. In the hypergeometric variable the normalized polynomial of shape $k+1$ is $r^\epsilon{}_2F_1(-N,B+k;k+2;X)$. Its value at $r=1$, including the scalar factor, is $\binom{n+k}{k}$. Consequently the coefficient of $x^p$ in $f$ is multiplied by
\[
 H_m(p)=\sum_{k=0}^m (-1)^k\binom{n+1}{m-k}\binom{n+k}{k}
                     \frac{(2)_k}{(B)_k}\frac{(p+B)_k}{(p+2)_k}.  \tag{3}
\]
As a function of $p$, this has a constant term and simple poles at $-2-j$, $0\le j<m$. Multiplication by $1/(p+2+j)$ on the coefficients of $f$ corresponds to $M_{j+1}$. The constant term multiplies $f(X)=0$, proving (1) from the residues of (3).

Here are the details of their evaluation. The residue of the last rising-factorial ratio at $p=-2-j$ is $(-1)^j(B-2-j)_k/[j!(k-1-j)!]$ for $k\ge j+1$. Put $k=j+1+l$ and $M=m-j-1$. On removing $-(n+1)_{j+1}(B-2)_{\underline{j+1}}/[j!(B)_{j+1}]$, the residual sum is
\[
 \sum_{l=0}^M(-1)^l\binom{n+1}{M-l}
       \frac{(n+j+2)_l(B-1)_l}{(B+j+1)_l l!}(j+2+l).
\]
Write $j+2+l=A(B+j+l)+A'(B-1+l)$, where $A=(j+3-B)/(j+1)$ and $A'=(B-2)/(j+1)$. The first term lowers the denominator parameter $B+j+1$ by one, and the second raises the numerator parameter $B-1$ by one. Both terminating series are now balanced. Using the finite Pfaff–Saalschütz identity
\[
 {}_3F_2(-M,a,b;c,1+a+b-c-M;1)=
              \frac{(c-a)_M(c-b)_M}{(c)_M(c-a-b)_M}
\]
in each case gives
\[
 \binom{n+1}M\frac{(j+1)_M(-D)_M}{(-n-1)_M(B+j+1)_M}
 \left[A(B+j+M)+A'(B-1)(D-M)/D\right].
\]
The bracket is $[m(j+2)-(n+2\epsilon)M]/(j+1)$, since $B-1=D+\epsilon$. This simplifies to (2). All denominators involved are nonzero for the stated integer range. The finite summation identity can be obtained directly by expanding a terminating ${}_2F_1(-M,a;c;t)$ at $t=1$, using the terminating Vandermonde identity on each derivative, and integrating against a beta weight for $b,1+a-c-M$, followed by rational continuation. Thus the formulas are finite rational identities.

## The true node supplies a boundary condition for the moments

Define $\mu_j=-M_j/[(1-X)\phi'(1)]$ and $D_j=(N+j+1)(N+\epsilon+1/2-j)$. For every integer $j\ge1$ one has
\[
                 X D_j\mu_j+j(j-1)\mu_{j-1}=1.                    \tag{4}
\]
In fact $s(1-Xs)\phi''+[2-(\epsilon+5/2)Xs]\phi'+XNB\phi=0$. Multiply by $s^j$ and integrate twice by parts. The endpoint $s=1$ contributes $(1-X)\phi'(1)$ and the endpoint at zero vanishes. The coefficient of $M_{j-1}$ is $j(j-1)$, and the coefficient of $M_j$ is $X[NB+(j+1)(\epsilon+1/2-j)]=X D_j$, proving (4).

In particular $\mu_j>0$ for every $j\ge N+\epsilon$ at every positive node admitting $n\ge2$. On this tail $D_{j+1}<0$. Solving (4) backward yields
\[
        \mu_j=\frac1{j(j+1)}+\frac{X|D_{j+1}|}{j(j+1)}\mu_{j+1}.
\]
The coefficient tends to $X<1$ at infinity. The integral defining $M_j$ is bounded and tends to zero for this fixed polynomial, so iteration makes the final boundary term vanish and leaves a strictly positive series. Also $\mu_1=1/(XD_1)>0$. In the lower range $b_j=XD_j\mu_j$ satisfies $b_1=1$ and $b_j=1-t_jb_{j-1}$ with $t_j=j(j-1)/(X D_{j-1})$. These are exact finite-rank analogues of the [Bessel node moments](many-flags.md).

## Strict monotonicity of the finite Jacobi node moments

Put $J=N+\epsilon$, $a=NB$, $c=\epsilon+3/2$, so $D_{j-1}=a+cj-j^2$. At every sufficiently large rank, uniformly at every positive Jacobi node,
\[
 b_1>b_2>\cdots>b_J>0>b_{J+1},\qquad
              0<2\mu_1<6\mu_2<\cdots<J(J+1)\mu_J.                 \tag{5}
\]
Here the second sequence is $j(j+1)\mu_j=1-b_{j+1}$. We give both boundary conditions, because the first-order recurrence in the middle can amplify an arbitrary initialization error.

First $\mu_J=[J(J+1)]^{-1}+O(J^{-3})$ uniformly in the node. Indeed for $j=J+l$ with $0\le l\le6$ the multiplier in the positive backward recurrence is at most $C(l+1)/J$. Its boundary term after seven steps is negligible: $|\mu_j|\le C n^3$ for every $j$. To see this, $|\phi(s)|=|A_n(\sqrt{1-Xs})|/(1-Xs)^{\epsilon/2}\le r^{-\epsilon}$. At the node, $u^2 A_n'=nA_{n-1}$ gives $(1-X)\phi'(1)=-n r^{1-\epsilon}A_{n-1}/2$. The [Christoffel–Darboux and endpoint bounds](positive-density-full-columns.md) yield $|A_{n-1}|\ge c_0u/n^2$, $u,r\ge c_1/n$. Thus $2/(nr|A_{n-1}|)\le C n^3$. Multiplying this last bound by seven $O(J^{-1})$ factors costs $O(J^{-4})$, and the six intermediate positive terms after the first contribute $O(J^{-3})$ in total. This proves the estimate. Since $D_J=(N+J+1)/2>0$, $D_{J+1}<0$, the positive integral tail gives $b_J>0>b_{J+1}$.

For $1\le j\le J$ write $p_j=(1+t_{j+1})^{-1}$, $p_0=1$, $q_j=p_{j-1}-p_j$. One has
\[
                               p_J<b_J<p_{J-1}.                    \tag{6}
\]
The backward recurrence and $\mu_{J+1}>0$ give $b_J>XD_J/[J(J+1)]=1/t_{J+1}>p_J$. For the upper bound the preceding uniform expansion gives $b_J\le (1+O(J^{-1}))XD_J/[J(J+1)]$. On the other hand $p_{J-1}=XD_{J-1}/[J(J-1)+XD_{J-1}]$, and $D_{J-1}=3(N+J)/2$. The ratio of that upper estimate to $p_{J-1}$ tends uniformly to $1/3$ since $0<X<1$. This proves (6) at every sufficiently large $n$.

For $j\le J$ set $A_j^*=Xa+(Xc-1)j+(1-X)j^2$. These are positive and strictly increasing at positive integer $j$, since $A_{j+1}^*-A_j^*=2j(1-X)+X(c-1)>0$. Algebra gives
\[
 q_j=\frac{Xj[2a+(c-1)(j+1)]}{A_j^* A_{j+1}^*}>0.
\]
Set $T_1=1$, $T_j=\prod_{i=2}^j t_i$, $Q_j=q_j/T_j$. This positive sequence is unimodal, with at most a two-point plateau. Indeed for $2\le j\le J$,
\[
 \frac{Q_j}{Q_{j-1}}=
 \frac{2a+(c-1)(j+1)}{2a+(c-1)j}\;X D_{j-1}\;
                  \frac{A_{j-1}^*/(j-1)^2}{A_{j+1}^*}.           \tag{7}
\]
Before any increase of the function $A_s^*/s^2=(1-X)+(Xc-1)/s+Xa/s^2$, the right side strictly decreases: its first factor and $D_{j-1}$ strictly decrease from $j=2$ onwards and $A_{j+1}^*$ strictly increases. If $Xc\ge1$ this monotonic interval covers all positive $s$. Otherwise the function decreases to $s_0=2Xa/(1-Xc)$ and then increases. For $j-1\ge s_0$ one has $Xa\le(j-1)/2$. When $j\ge3$, $D_{j-1}\le a$, $A_{j-1}^*/A_{j+1}^*<1$, and (7) is at most $(1+1/j)/[2(j-1)]<1$. If $j=2$ lies in this range then $XD_1\le X(a+1)\le(1+1/a)/2$, and (7) is less than one already for $a>3$. Thus all ratios after the decreasing interval lie below one, including the first integer at or beyond the threshold. This proves the unimodality assertion.

Let $E_j=(b_j-p_j)/T_j$. The recurrence gives $E_1=Q_1$ and $E_j=Q_j-E_{j-1}$. Through the strictly increasing side $E_j>0$ by induction. At the far end (6) gives $0<E_J<Q_J$. On the nonincreasing side of $Q_j$ this strict pair propagates backward because $E_{j-1}=Q_j-E_j\in(0,Q_j)\subseteq(0,Q_{j-1}]$, with the upper inequality strict. A two-point plateau is covered from the latter side. Hence $b_j>p_j$ everywhere, and $b_j-b_{j+1}=(1+t_{j+1})(b_j-p_j)>0$. This proves (5).

## The single sign change suffices

For $1\le m\le N$ the rational coefficient multiplier (3) has $H_m(0)=0$ by $[w^m](1+w)^{n+1}(1+w)^{-n-1}=0$. Its partial fractions therefore give
\[
        \sum_{j=0}^{m-1}\frac{c_{n,m,j}}{(j+1)(j+2)}
                         =H_m(-1)-H_m(0)=H_m(-1)<0.               \tag{8}
\]
To verify the sign, the $k$th rational factor in (3) at $p=-1$ is $(k+1)(B-1)/(B-1+k)=(B-1)-(B-1)(B-2)/(B-1+k)$. The constant cancels as above. Thus $H_m(-1)=-(B-1)(B-2)I$, where
\[
 I=[w^m]\int_0^1 t^{B-2}\left(\frac{1+w}{1+tw}\right)^{n+1}dt
 =\frac{(n+1)_{\underline m}}{(B-1)_{m+1}}
       \frac{(n+3-m-B)_{m-1}}{(n+2-m)_{m-1}}>0.
\]
For the equality expand $(1+(1-t)w/(1+tw))^{n+1}$, integrate the term with $j$ numerator powers using $\int_0^1t^{B-2+m-j}(1-t)^jdt=(B-1)_{m-j}j!/(B-1)_{m+1}$, and apply terminating Vandermonde to ${}_2F_1(1-m,B-1;n+2-m;1)$. Positivity uses $n+3-m-B=D+1-m>0$ in the stated range.

By (2), the $c_{n,m,j}$ are initially nonnegative and then negative, possibly negative throughout; the last one is strictly negative. By (5), $\nu_{j+1}=(j+1)(j+2)\mu_{j+1}$ is positive and increasing. At the index where the signs change, replacing all these factors by their common crossing value increases the sum $\sum_j c_{n,m,j}\nu_{j+1}/[(j+1)(j+2)]$. If all coefficients are negative use the first value. Equation (8) shows that this upper bound is strictly negative. Finally (1) and the derivative relation above give
\[
          \frac{F_{n,m}(r)}{y r A_{n-1}(r)}
                  =\frac{n}{2y}\sum_j c_{n,m,j}\mu_{j+1}>0,
              \qquad y=(r^2-1)/4<0.
\]
This proves the empty-group sign for $m\le N$. All remaining $m>N$ are covered for large $n$ by the independently established [positive-density result](positive-density-full-columns.md), completing the theorem.
