# Every full-height selection count with a first-row short mark

There is an absolute rank threshold above which, at every positive Jacobi node, the mixed coefficient of $m$ specified full-height columns together with the first short-row mark has strictly positive outward quotient for every $0\le m\le n-2$. Thus an arbitrary number of columns of height one may be included with arbitrary full-height columns and arbitrary nonnegative physical weights at all sufficiently large ranks, using also the [empty-group result](full-column-radial-moments.md). We use the radial moments, notation and their strict monotonicity from that proof.

For the generating polynomial $P^1_n(w)=\sum_m P^1_{n,m}w^m$, its initial return component is $B_1=yz^2 A=yT^2/F(T)$, where $T=zF(T)$ and $F(T)=1+rT+yT^2$. The return-count identity gives
\[
 P^1_n(w)=y(1+w)^{n-1}[z^n]\frac{T^2}{1+wF(T)}
  =y(1+w)^{n-1}\sum_{k\ge0}(-w)^k\frac{k+2}{n+k}
                       P_{n-2}^{(k+2,k+2)}(r).                      \tag{1}
\]
For the second equality, changing variables $z=T/F(T)$ in the coefficient integral inserts $(1-yT^2)F^{n-1}$. The identity $[T^a](1-yT^2)F^M=(M+1-a)[T^a]F^{M+1}/(M+1)$ follows by differentiation. In the radial variable the normalized Jacobi polynomial of (1) is $r^\epsilon {}_2F_1(1-N,B+k;3+k;X)$. Relative to $f(x)={}_2F_1(-N,B;2;x)$, the coefficient multiplier for $P^1_{n,m}/(yr^\epsilon)$ is therefore
\[
 H_m^1(p)=\frac{(n-1)(N-p)}N\sum_{k=0}^m(-1)^k\binom{n-1}{m-k}
          \frac{(n)_k(k+2)}{(B)_k}\frac{(B+p)_k}{(p+2)_{k+1}}.   \tag{2}
\]
The constant part in $p$ vanishes after applying it to $f$ at a node. Its residues $c^1_j$ at $p=-2-j$, $0\le j\le m$, give
\[
      \frac{P^1_{n,m}}{yrA_{n-1}}=\frac n2\sum_{j=0}^m c_j^1\mu_{j+1}.
\]
With $M=m-j$ these residues are
\[
 c_j^1=\frac{(n-1)(N+j+2)}N
 \frac{(n)_j (B-3)_{\underline j}}{j!(B)_j}
 \frac{(j+1)_M (D-1)_{\underline M}}{M!(B+j)_M}
 \frac{(m+1)(j+2)-(n-2+2\epsilon)M}{j+1}.                         \tag{3}
\]
Indeed after taking the residue at $-2-j$ and setting $k=j+l$, the remaining sum is exactly the one evaluated in the [empty radial formula](full-column-radial-moments.md), with $n,B,D$ replaced by $n-2,B-1,D-1$ and its upper summation index by $M=m-j$. The signs from the pole and $(-1)^k$ now cancel at $k=j$. For $m\le N-1$ every falling product in (3) is positive, and its one linear factor changes at most once from negative to positive. The final coefficient is strictly positive.

There is a strictly positive comparison mass:
\[
                \sum_{j=0}^m\frac{c_j^1}{(j+1)(j+2)}
                      =H_m^1(-1)-H_m^1(0)>0.                       \tag{4}
\]
Put $I_\beta=[w^m](1+w)^{n-1}\int_0^1 t^{\beta-1}(1+tw)^{-n}dt$. The same finite Pfaff–Saalschütz summation with parameters $-m,n,\beta;n-m,\beta+1$ gives exactly $I_\beta=(n-m-\beta)_m/(\beta)_{m+1}$. In particular $I_1,I_{B-1}>0$ for $m\le N-1$. From (2), $H_m^1(0)=(n-1)I_1$, while
\[
 H_m^1(-1)=\frac{(n-1)(N+1)(B-1)}{N(B-2)}
                         [I_1+(B-3)I_{B-1}].
\]
The latter follows by partial fractions of $(k+2)/[(k+1)(k+B-1)]$. Since $(N+1)(B-1)>N(B-2)$ and $B>3$ at large rank, (4) follows. The increasing positive sequence $(j+1)(j+2)\mu_{j+1}$ and the single negative-to-positive crossing in (3) now make the actual sum at least its positive crossing value times (4). This proves the claim for $m\le N-1$. The remaining $m$ have positive density, already covered at all nodes. For the indicated full board the one-row short columns can select at most one first short mark; every contributing long subset has now been treated.
