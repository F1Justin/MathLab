# A finite radial moment formula at a full-column node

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
The coefficient tends to $X<1$ at infinity. The integral defining $M_j$ is bounded and tends to zero for this fixed polynomial, so iteration makes the final boundary term vanish and leaves a strictly positive series. Also $\mu_1=1/(XD_1)>0$. In the lower range $b_j=XD_j\mu_j$ satisfies $b_1=1$ and $b_j=1-t_jb_{j-1}$ with $t_j=j(j-1)/(X D_{j-1})$. These are exact finite-rank analogues of the [Bessel node moments](many-flags.md). For smaller growing $m$, positivity of the particular combination in (1) is a further sign problem; (4) and the positive upper boundary constrain it.
