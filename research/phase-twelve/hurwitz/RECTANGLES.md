# A rectangular residue formula for the two-parameter series

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

We retain the notation $p,\alpha,C$ of (M2)–(M6) in [BT-WINDOW.md](BT-WINDOW.md). This paper gives an exact reduction of a content pole to a smaller disconnected series at a shifted parameter, and a uniform connected bound on a coefficient contour. The rectangle dimensions can both exceed one. A second paper uses the long-axis case of the same formula to estimate the phases of the roots.

## 1. The formula

Use convolution $*$ over subsets of the labelled cycles, with unit supported at the empty set. Write $|\mu|$ for the number of letters in a profile and $\ell(\mu)$ for its number of cycles. Put

```math
U=\exp_*\big(\alpha^{|\mu|-1}C_\mu\big),\qquad U_\varnothing=1 ,
```

where the exponent has value zero at the empty set. By (M6) we have

```math
U_\mu=(-1)^{|\mu|-\ell(\mu)}\alpha^{|\mu|} W_\mu.             \tag{P1}
```

Here $W_\mu$ is the Jack content sum before (M6). Thus for generic $\alpha$ all poles of $U_\mu(z,p;\alpha)$ are simple, at reciprocals of nonzero contents $i-1-\alpha(j-1)$ with $ij\le|\mu|$. This statement concerns the disconnected $U$; $C$ may have poles of higher order.

Let $M,l$ be positive integers with $n_0=Ml>1$. Write

```math
c=M-1-\alpha(l-1),\qquad c'=c+2\alpha l,\qquad
 p'=\frac{cp+\alpha l}{c'},\qquad U'_\nu=U_\nu(1/c',p';\alpha).
```

Work over the rational function field in $\alpha,p$. The shifted value $c'$ is never identically a box content. For the rectangle $\lambda=(l^M)$, define

```math
\begin{aligned}
  h'_\lambda&=\prod_{i=0}^{M-1}\prod_{j=1}^l(i+\alpha j),\\
  B_\lambda(p)&=(p-1)
     \prod_{\substack{0\le i<M,\ 0\le j<l\\(i,j)\ne(M-1,l-1)}}
                       \frac{cp-i+\alpha j}{c-i+\alpha j}.
 \end{aligned}
```

This is the rectangle's content product after removing the factor $1-cz$ from the denominator and setting $z=1/c$.

For $l$ variables $x_i$ put $\phi_s=\sum_i x_i^s$ for every integer $s$, and $\phi_\sigma=\prod_i\phi_{\sigma_i}$ for a profile. Write $\mathcal L_\alpha$ for normalized integration on the unit torus with density

```math
\prod_{i<j}|x_i-x_j|^{2\alpha}
                    \prod_i\frac{d\theta_i}{2\pi},\qquad x_i=e^{i\theta_i},
```

initially at positive real $\alpha$. Its value on every Laurent polynomial is continued rationally in $\alpha$, as proved below. It vanishes outside total degree zero by rotation invariance. Series inside this functional are always truncated by total degree.

**Theorem P.** Put $R_\mu=[(1-cz)U_\mu]_{z=1/c}$. For every profile $\mu$ one has

```math
\begin{aligned}
 R_\mu={}&\frac{\alpha^{n_0}B_\lambda(p)}{h'_\lambda}
    \mathcal L_\alpha\left[
      (x_1\cdots x_l)^{-M}
      \sum_{E\subseteq I}\phi_{\mu_{I\setminus E}}\,G_{\mu_E}(x)\right],\\
 G_\sigma(x)={}& e^{\alpha\phi_{-1}}
    \sum_{i\ge0}\frac1{i!}
       \sum_{\rho\in S_i}
          \prod_{\gamma\ {\rm cycle\ of}\ \rho}(-2\alpha\phi_{-|\gamma|})
                                 \ U'_{\sigma\sqcup\rho}.
 \end{aligned}                                                       \tag{P2}
```

Here $I$ labels the cycles of $\mu$, and $\sigma\sqcup\rho$ appends the cycles of the permutation $\rho$ to the profile. In particular only $|\mu_E|+i\le|\mu|-Ml$ occurs. The case $l=1$ uses just an ordinary constant term and no torus integral.

### 1.1. Two elementary facts about the functional

Let $\theta_i^\circ=x_i\partial_{x_i}$ and $D_a=\sum_i x_i^a\theta_i^\circ$. Integration by parts at real $\alpha>1$ gives for $a\ge1$

```math
\begin{aligned}
 \mathcal L_\alpha[(x_1\cdots x_l)^{-M}D_a F]
 =\mathcal L_\alpha\left[(x_1\cdots x_l)^{-M} F
 \left((M-a)\phi_a-\alpha\sum_{i<j}
       \frac{(x_i+x_j)(x_i^a-x_j^a)}{x_i-x_j}\right)\right].
 \end{aligned}                                                       \tag{P3}
```

Indeed $\theta_i^\circ$ is $1/\mathrm i$ times angular differentiation and the logarithmic derivative of the density in that coordinate is $\alpha\sum_{j\ne i}(x_i+x_j)/(x_i-x_j)$. Collision sets cause no boundary term for $\alpha>1$.

For a vector $k$ of integers of sum zero let $b(k)=\mathcal L_\alpha[x^k]$, $S=\sum_i k_i^2,\ T=\sum_{i<j}|k_i-k_j|$. Then $b(0)=1$ and, when $S>0$,

```math
(S+\alpha T)b(k)
    =-\alpha\sum_{k_i>k_j}(k_i-k_j)
          \sum_{s=1}^{k_i-k_j-1} b(k-s(e_i-e_j)).                   \tag{P4}
```

To verify the identity integrate the sum of the derivatives of the density times $\theta_i^\circ x^k$, differentiating the entire product in each coordinate. The scalar second-derivative term is $S b(k)$. In the remaining pair term symmetrize by exchanging $i,j$, and use

```math
\frac{(x+y)(x^t-y^t)}{x-y}
     =x^t+y^t+2\sum_{s=1}^{t-1}x^{t-s}y^s .
```

This gives (P4). The squared norm decreases by $2s(k_i-k_j-s)>0$ at every step. Therefore (P4) proves rational continuation, and (P3) continues as well.

We will need the normalizing value

```math
\mathcal L_\alpha[(x_1\cdots x_l)^{-M}\phi_1^{Ml}]
                =\frac{(Ml)!}{\prod_{i=1}^M\prod_{j=0}^{l-1}(i+\alpha j)}.
                                                                    \tag{P5}
```

Let $S_j=\mathcal L_\alpha[(x_1\cdots x_l)^{-M} e_j(x)\phi_1^{Ml-j}]$, $0\le j\le l$, with $e_j$ elementary symmetric. In coordinate $i$ integrate by parts with test function $(x_1\cdots x_l)^{-M}e_{j-1}(x_{\hat i})\phi_1^{Ml-j+1}$, omitting $x_i$ from the elementary symmetric function, and sum in $i$. This gives

```math
j(Ml-j+1) S_j=(l-j+1)(M+\alpha(j-1)) S_{j-1}.
```

Indeed $\sum_i x_i e_{j-1}(x_{\hat i})=j e_j(x)$. In a density pair the difference $e_{j-1}(x_{\hat i})-e_{j-1}(x_{\hat k})=(x_k-x_i)e_{j-2}(x_{\hat i,\hat k})$ supplies the term $-\alpha(j-1)(l-j+1)e_{j-1}$ after summation, zero at $j=1$. Multiplying the relations in $j$, $S_l$ is the desired value at $M-1$. Induct from $M=0$ to prove (P5).

### 1.2. Uniqueness of the residue equations

Exponentiating (M3) on labelled cycles yields for $a\ge1$

```math
\begin{aligned}
 z^{-1}U_{a,\nu}={}& {\bf1}_{a=1} z^{-1}p\,U_\nu
      -{\bf1}_{a>1}\alpha U_{a-1,\nu}
      +\sum_i\nu_i U_{a+\nu_i,\nu\setminus i}\\
  &+(1-\alpha)(a-1)U_{a,\nu}
       +\alpha\sum_{u+v=a,\ u,v\ge1} U_{u,v,\nu}.
 \end{aligned}                                                       \tag{P6}
```

For example, separate the connected block containing the distinguished part $a$. In the cut term the two new cycles are in the same or different blocks; after multiplying by $\alpha^{|\mu|-1}$ both cases have the common factor $\alpha$. The singleton block gives the first term. The equations for $R$ follow by multiplying (P6) by $1-cz$ and setting $z^{-1}=c$.

At fixed size $q$, consider the homogeneous system obtained from these equations by setting both terms of size $q-1$ to zero:

```math
(c-(1-\alpha)(a-1))f(a,\nu)
       =\sum_i\nu_i f(a+\nu_i,\nu\setminus i)
                  +\alpha\sum_{u+v=a} f(u,v,\nu).                    \tag{P7}
```

We require it for *every* choice of distinguished part. Over the rational function field it has only the zero solution unless $q=Ml$, and at that size its solution space has dimension at most one.

To see this, scale any nonzero solution to be regular at $\alpha=0$ with nonzero constant term $f_0$, and let $f_1$ denote its first-order coefficient. For a profile of smallest cycle count with nonzero $f_0$, the constant equation reads $(M-a)f_0(a,\nu)=0$ for each part. Thus $q=Mk$, the smallest count is $k$ and the profile is $M^k$. Normalize $f_0(M^k)=1$. Any profile with a part $>M$ has $f_0=0$, by using that part in the equation and inducting on the number of cycles. If $u+v=M$, use the equation at $a=u$ to obtain

```math
f_0(u,v,M^{k-1})=1,
```

since only the join with $v$ can survive. For profiles with fewer than $k-1$ cycles, $f_1=0$ by induction on cycle count: the constant terms on all cuts vanish and some part differs from $M$. If $k\ge2$, the equation at $a=2M$ in $(2M,M^{k-2})$ gives

```math
-M f_1(2M,M^{k-2})=1 .
```

Only the equal split contributes. Finally the coefficient at order one for $M^k$ is

```math
M-l=-(k-1)+(M-1)=M-k.
```

Here the join term is absent at $k=1$, and the cut term is absent at $M=1$. This forces $k=l$. Every nonzero rational solution thus has nonzero coordinate at $M^l$ (the profile of $l$ cycles of size $M$), giving the dimension assertion.

### 1.3. Verification of (P2)

Let $J_\nu(x)=\sum_{E\subseteq I_\nu}\phi_{\nu_{I_\nu\setminus E}}G_{\nu_E}(x)$ for this subsection only. Decompose $J_{a,\nu}$ according as the distinguished part supplies an ordinary power sum $\phi_a$, or belongs to the argument of $G$. In the latter case the contribution for a given $E\subseteq I_\nu$ is $\phi_{\nu_{I_\nu\setminus E}}G_{a,\nu_E}$. We record the cancellation under (P3).

In a join with an ordinary cycle outside $E$, assigning the merged cycle to an ordinary power sum gives $D_a\phi_{\nu_{I_\nu\setminus E}}$. Transfer the derivative by (P3), also differentiating $G_{\nu_E}$ with a minus sign. The terms with both cut parts ordinary have multiplier $\alpha\sum_{u+v=a}\phi_u\phi_v$. The identity

```math
\sum_{u+v=a}\phi_u\phi_v
      =(a-1)\phi_a+\sum_{i<j}
        \frac{2x_ix_j(x_i^{a-1}-x_j^{a-1})}{x_i-x_j}
```

shows that these terms, the multiplier in (P3) and the flip $(1-\alpha)(a-1)\phi_a$ combine to $c\phi_a$. Indeed for each pair the difference of the two fractions in the calculation is $-x_i^a-x_j^a$.

For any profile $\sigma$, direct differentiation of the exponential and the cycle weights in (P2) gives

```math
-D_aG_\sigma
            =\alpha\phi_{a-1}G_\sigma
                         -2\alpha\sum_{u\ge1}\phi_{a-u}G_{u,\sigma}.
```

Differentiating one marked cycle of length $u$ multiplies by $u$, cancelling its cycle divisor. The first term cancels the ordinary lower term $-\alpha\phi_{a-1}G_\sigma$ for $a>1$, and gives $\alpha l G_\sigma$ at $a=1$. The terms with $u<a$ cancel exactly the cuts with one ordinary and one residual part. For $u=a$ the remaining term is $-2\alpha l G_{a,\sigma}$.

What remains after moving that term to the other side is (P6) for $G_{a,\sigma}$ at $z^{-1}=c',\ p=p'$, with the extra join sum

```math
-2\alpha\sum_{s\ge1}\phi_{-s}G_{a+s,\sigma}.
```

It holds by applying (P6) to $U'_{a,\sigma\sqcup\rho}$ and summing over $\rho$. Joins with the extra cycles give exactly this sum. The singleton source is $cp+\alpha l=c'p'$. This proves the residue equations after applying the functional. In each calculation the total degree being integrated requires only finitely many terms, so the manipulations are coefficientwise.

For $q<Ml$ both sides of (P2) vanish. At $q=Ml$, take the identity profile $1^{Ml}$. In (P1) the only contributing diagram is the rectangle. Its squarefree monomial coefficient is $(Ml)!$ by Knop–Sahi, so its coefficient of $P_1^{Ml}$ is 1. Formula (P1) now gives

```math
\alpha^{Ml}(Ml)!\,B_\lambda/(h_\lambda h'_\lambda).
```

This agrees with (P2) by (P5), since the product in its denominator is $h_\lambda$. The value is not the zero rational function. Uniqueness up to scale at that size and uniqueness at every larger size, proved in §1.2, complete the proof. $\square$

## 2. The connected version

We will use (P2) in two different ways, at an arbitrary nearby argument $z$, and exactly at $z=1/c$ when $l=1$ and the column is longer than half the total size. Put

```math
D_\mu(z)=\alpha^{1-|\mu|}
       (R*U(z)^{*-1})_\mu,\qquad C'_\sigma=C_\sigma(1/c',p';\alpha).
```

Here all other parameters of $U$ and $C$ are the original $p,\alpha$. Given an ordinary profile $\sigma$ and a permutation $\rho\in S_i$, form a sum $\mathcal B_{\sigma,\rho}(x;z)$ over partitions of their combined labelled cycles. In a block $B$ denote the combined profile by $\tau$ and the number of cycles from $\rho$ by $b'$. Use the block weights

```math
\begin{cases}
  (C'_\tau-C_\tau(z))/\alpha, & b'=0,\\
  (-2)^{b'}\alpha^{b'-1} C'_\tau\displaystyle
                 \prod_{\gamma\ {\rm from}\ \rho\ {\rm in}\ B}\phi_{-|\gamma|},
                     & b'\ge1.
 \end{cases}                                                        \tag{P8}
```

The weight of the partition is their product. Then

```math
D_\mu(z)=\frac{\alpha B_\lambda(p)}{h'_\lambda}\,
   \mathcal L_\alpha\left[
       (x_1\cdots x_l)^{-M}e^{\phi_{-1}}
       \sum_{E\subseteq I}\phi_{\mu_{I\setminus E}}\,
           \sum_{i\ge0}\frac1{i!}\sum_{\rho\in S_i}
                             \mathcal B_{\mu_E,\rho}(x;z)\right].     \tag{P9}
```

Indeed apply (P2) on each subset of the original cycles and convolve with the inverse on its complement. Replace each $x_i$ by $\alpha x_i$; this has no effect on a functional supported in total degree zero. For $q=|\mu|$, the external factor $\alpha^{1-q+Ml}$ times the scaling of the positive power sums, the rectangle and the negative power sums produces $\alpha^{1-|\mu_E|-i}$, leaving $(-2\alpha)$ per marked cycle. In the expansion of $U'$ an ordinary block can alternatively come from the inverse with a minus sign, while a block meeting a cycle of $\rho$ must come from $U'$. The exponential formula and the remaining power of $\alpha$ give precisely (P8) and (P9).

The function $U^0(z)=U(z)-R/(1-cz)$ has no pole at $1/c$ for generic $\alpha$, and its value at the empty set is 1. Thus in integrals around this point containing no other potential pole, the singular part of $C_\mu$ can be replaced by

```math
-\alpha\log_*\left(1_*-\frac{D(z)}{\alpha(1-cz)}\right)_\mu .
                                                                    \tag{P10}
```

In fact multiply $U^0$ by $U^{*-1}$ and take the cycle-set logarithm; the operator of multiplying a set function by $\alpha^{-|\mu|}$ commutes with convolution. The discarded $\alpha^{1-|\mu|}\log_* U^0$ is regular, since the logarithm is finite on every fixed nonempty target. All terms of $D$ require at least $Ml$ letters. No simple-pole assumption on the connected function is needed.

## 3. A uniform contour estimate

Fix a sufficiently large integer $d$, and allow complex $\alpha$ satisfying

```math
|\alpha|\le 1+2d^{-8},\qquad
  |a+b\alpha|\ge d^{-30}
             \quad(0<|a|+|b|\le d^5,\ a,b\in\mathbb Z).             \tag{P11}
```

For any real $\alpha_0\in[-1,1]$ a circle centered there with radius between $d^{-8}$ and $2d^{-8}$ satisfies (P11) at every point. The $O(d^{10})$ nonconstant factors each exclude a radial interval of length at most $2d^{-30}$. Define

```math
J=d^{9/10},\qquad \nu_q=60+50\lfloor(d-q)/J\rfloor,\qquad
     B=2000,\qquad P=\max(1,|p|).
```

The letter $B$ in the following bound is a numerical constant, distinct from the rectangle weight.

**Lemma P.1.** There is an absolute $A$ such that for every target $\mu$ on $1\le q\le d$ letters with $a$ cycles, $J\le |Z|\le2d$, and

```math
|Z-(i-1-\alpha(j-1))|\ge d^{-\nu_q}\qquad(i,j\ge1,\ ij\le d),
```

one has

```math
|C_\mu(1/Z,p;\alpha)|\le
           (AP)^q d^{1-q}(d/|Z|)^{Bq}(q/|Z|)^{a-1}.                  \tag{P12}
```

In particular if $q=d,\ |Z|\asymp d,\ |p|\le2$, this gives $d^{-d}\exp(O(d))$, with the constant depending only on the fixed lower ratio $|Z|/d$.

### 3.1. Bounds at small sizes and at the innermost scale

For some absolute $c_0>0$ and any $|\alpha|\le2$, we have

```math
|C_\mu(1/Z,p;\alpha)|
       \le(KP)^q |Z|^{1-q}(q/|Z|)^{a-1}\qquad(q\le c_0 |Z|).        \tag{P13}
```

Here and below $K$ denotes positive absolute constants independent of $A$. A proof uses the same summable convolution as (G2) of [POWER-WINDOW.md](POWER-WINDOW.md). For detail, bound the absolute series term by term by truncating at any length, writing $z_0=1/|Z|$, and using the inductive majorant

```math
(2P)^q(64z_0)^{q+a-2}q^{a-3}.
```

The base case $q=1$ is immediate. If $z_0\le1/(128q)$, the normalized join contribution is at most $1/64$, a connected cut costs at most $128z_0^2 q(q-1)$, the flip at most $3qz_0$, and the removal term at most $4/64$ since $((q-1)/q)^{a-3}\le4$. For a disconnected cut, extending its first size to all $u=1,\ldots,q-1$ for each choice of ordinary cycles, then summing the resulting binomial weights as in (G2), gives at most

```math
\frac1{64}\sum_{u=1}^{q-1}\frac{q^2}{u^2(q-u)^2}
                         <\frac14 .
```

The induction is on length truncation, bounding both factors of a product by the preceding truncation. The contributions sum to less than one. This proves (P13), and the proof works also for $|\alpha|\le3$ with the same small radius, by using $192z_0^2q(q-1)$ and $4qz_0$. In particular these estimates give holomorphy on slightly larger domains when used below.

When $J\le|Z|\le3d$, and the distance from all box contents of size at most $d$ is at least $d^{-150d^{1/10}}$, we have the crude bound

```math
|C_\mu|\le P^q d^{120q}.                  \tag{P14}
```

Indeed in (M6), each of the $2q$ hook factors costs at most $d^{30}$ after inversion by (P11). The power sum numerators cost at most $d^{12q}$ from the proof of (M7) (use $q^v(4d)^v L!$, $2^v$ indices and $(d+1)^s s!d^s$ for the conversion). Every denominator $Z-c$ in a content factor except possibly one coordinate pair is at least $d^{-30}/2$ by separation of distinct pairs. Each such box costs at most $P d^{33}$. The exceptional coordinate, if any, has $ij\ge J/3$, since $|c|\le(1+2d^{-8})ij$; it occurs at most $3q/J$ times in any partition product. Its extra cost is $d^{o(q)}$. The number of set partitions, their factorial coefficients, the choices of diagrams and the remaining scalar are bounded together by $d^{5q}$. This proves (P14). The same estimate holds for still larger $|Z|$ by the elementary bound on the content factors there.

For $J\le |Z|\le3J$ this implies (P12), since $(d/(3J))^{Bq}=d^{(200-o(1))q}$ and $(q/|Z|)^{a-1}\ge d^{-q}$ for large $d$. Bound (P13) also implies (P12) whenever $q\le c_0|Z|,\ |Z|\le2d$, with $A$ sufficiently large.

### 3.2. Scaling, pole circles and orientation

Induct on $q\le d$ at fixed $d,\alpha$, assuming the lemma at all smaller sizes. It remains to take $L=|Z|>3J,\ q>c_0 L$. For $F(t)=C_\mu(t/Z,p;\alpha)$ use the subtraction identity

```math
F(1)=\sum_{i=0}^{N-1}[t^i]F+
     \frac1{2\pi\mathrm i}\int_{|t|=L/L_0}\frac{F(t)}{(t-1)t^N}\,dt
       -\sum_*\frac1{2\pi\mathrm i}\int_{\Gamma_*}
                                     \frac{F(t)}{(t-1)t^N}\,dt ,
 \qquad N=Bq+a-1 .                                                   \tag{P15}
```

Choose $2J\le L_0\le5J/2$ at distance at least $d^{-4}$ from every possible $|i-1-\alpha(j-1)|$, $ij\le d$. At most $d^2$ exclusions occur. The sum is over nonzero distinct box contents $c_*$ with $ij\le q,\ |c_*|>L_0$, at the centers $t_*=Z/c_*$. Put

```math
\Gamma_*:\quad |t-t_*|=d^{-\nu_q-10}|t_*| .
```

The circles are disjoint and inside the outer circle by (P11) and the choice of $L_0$; they exclude 1 by the distance assumption of the lemma. Formula (P15) is the residue theorem at 0, 1 and these poles.

Write $\mathcal T$ for the proposed right side of (P12). The Taylor sum in (P15) is at most $\mathcal T/4$ by (P13) on $|t|=L/(K_0d)$, taking $K_0>4/c_0$ fixed. Indeed the bound there is $(KP)^q d^{1-q}(q/d)^{a-1}$. Summing its Cauchy bounds through $N-1$ costs at most $(K_0d/L)^N$, leaving only a fixed constant to the power $q$ for $A^q$ to absorb. The outer integral is $o(\mathcal T)$ by (P14), since its ratio to $\mathcal T$ is bounded by

```math
K d^{121q}(L_0/d)^{Bq}(L_0/q)^{a-1}=o(1).
```

The outer radius exceeds $6/5$. We estimate the remaining integrals next.

On one such pole circle put $Z_t=Z/t,\ \Lambda=|Z_t|$, so $\Lambda=(1+O(d^{-\nu_q-10}))|c_*|$ and $(2-o(1))J\le\Lambda\le d$. Orient its box so that the taller dimension is first. Precisely, if its coordinates are $(i,j)$, set

```math
\begin{array}{c|cccc}
      &M&l&\beta&\sigma\\ \hline
 i\ge j&i&j&\alpha&1\\
 i<j&j&i&1/\alpha&-\alpha
 \end{array}
 \qquad \tau=|\sigma|,\qquad c=M-1-\beta(l-1).
```

Then $\sigma c=c_*,\ \beta\sigma^2=\alpha$, and

```math
Ml\le q,\quad M\ge J/2,\quad l\le2d^{1/10},\quad
  \tau\ge \tfrac12 d^{-1/10},\quad |\beta|\le2d^{1/10},\quad
                    \Lambda\asymp \tau M.                            \tag{P16}
```

In fact $|c_*|\le(1+2d^{-8})(i+j)$ gives $M\ge J/2$. In the second orientation $|\alpha|M\ge|c_*|-l$, giving the claimed bounds. In either orientation the small dimension and the additive constants in the content have size $o(J)$ in the original scale. The rectangle area $Ml=ij$ exceeds $J$ since $|c_*|>2J$ and $i+j-2\le ij$.

Apply (P9)–(P10) in parameter $\beta$, at argument $\sigma t/Z$. For a target of size $n$ with $a_*$ cycles let

```math
\widehat D_\mu(t)=\sigma^{2-n-a_*}
                          D_\mu(\sigma t/Z;\beta).
```

By (M5), $C_\mu(t/Z;\alpha)=\sigma^{2-n-a_*}C_\mu(\sigma t/Z;\beta)$. Accordingly in the small integral (P15) the function $F$ can be replaced by

```math
-\alpha\log_*\left(1_*-
                \frac{\widehat D(t)}{\alpha(1-c_*t/Z)}\right)_\mu . \tag{P17}
```

To check this, each convolution factor obtains the same normalization; the surplus factor for $h$ blocks is $\sigma^{2-2h}\beta^{1-h}=\alpha^{1-h}$. Genericity as required for (P10) follows here from (P11) for all contents, hook factors and the finitely many moment denominators used below.

The shifted modulus parameter and polynomial variable in the original orientation are

```math
Z'=c_*+2\sigma\beta l,\qquad
                 p'=(c_*p+\sigma\beta l)/Z' .
```

Thus $|Z'-Z_t|\le K|\sigma\beta|l$ and $|p'-p|\le KP |\sigma\beta|l/\Lambda$. This uses $|\alpha|\ge d^{-30}$ in the first orientation. The distance of $Z'$ to all box contents in the original orientation exceeds $d^{-30}$, up to allowing equality. Indeed $Z'=M-1+\alpha(l+1)$ or $-l-1-\alpha(M-1)$; each difference is a nonzero affine form of (P11). The distance of $Z_t$ to all those contents is at least $d^{-\nu_q-11}$ by the small-circle radius and (P11). Both moduli belong to $[J,2d]$ and are $\Lambda+O(l)$. Each tail size $v$ in (P9) is at most $q-Ml$, so $\nu_v\ge\nu_q+50$. Hence the induction bound applies to both arguments in the original orientation.

### 3.3. Bounding the moment and rectangle factors

For all Laurent monomials in (P9) with total degree zero,

```math
|\mathcal L_\beta[x^k]|
                              \le \exp(O(d^{1/2}\log d)).           \tag{P18}
```

Indeed $|k_i|\le2d$, and this bound does not increase in (P4). There $S,T$ are nonnegative integers with $0<S,\ S+T\le d^5$. By (P11), $|S+\beta T|\ge d^{-31}$, also in the reciprocal orientation. The inequality $T\le l^{3/2}\sqrt S$ follows by Cauchy–Schwarz and $\sum_{i<j}(k_i-k_j)^2=lS$. For $S\le S_0=1+4|\beta|^2l^3=O(d^{1/2})$, use (P4) directly. The norm decreases by at least two and the sum of absolute multipliers at each step is at most a fixed power of $d$, proving (P18) there.

For $S>S_0$, $|S+\beta T|\ge S/2$. Use induction with majorant $E\max(1,S)^b$, where $E$ is the bound for $S\le S_0$ and $b=16(1+|\beta|)l^2$. For a transfer of $s$ units across a difference $u=k_i-k_j>0$, the ratio of the majorants is at most $\exp(-b s(u-s)/S)$. This follows from the norm decrease $2s(u-s)$ and $S\ge2$, also when the new norm is zero. Summing in $s$ gives at most

```math
2\sum_{s\ge1} e^{-b s u/(2S)}\le4S/(b u).
```

Thus the total relative cost in (P4) is at most $8|\beta|l^2/b\le1/2$. The majorant proves (P18) since $b=O(d^{3/10})$.

For the outside factor of (P9), now at $\beta$, we have

```math
\left|\frac{\beta B_\lambda(p)}{h'_\lambda}\right|
                    \le (KP)^{Ml} M^{-Ml}\exp(o(J)).                \tag{P19}
```

For a fixed column $j$, the factors $i+\beta j$, $0\le i<M$, have modulus at least $i/2$ for $i>2|\beta|l$. The others have modulus at least $d^{-31}$ by (P11). Thus their product is bounded below by $M! 2^{-M}\exp(-O((1+|\beta|l)\log d))$. For the content product in a column every numerator has modulus $O(PM)$ by (P16). The denominators are distances from a fixed complex point to consecutive integers, with the corner omitted as specified in $B_\lambda$. At most one of the remaining distances needs the lower bound $d^{-31}$; in increasing order the others are bounded below by constant multiples of $1,2,\ldots$. Therefore the total content product has bound $(KP)^{Ml}\exp(O(l\log d))$. The corner factor $p-1$ is bounded by $2P$. Combining with $M!\ge(M/e)^M$ proves (P19), since $l(1+|\beta|l)\log d=o(J)$.

### 3.4. The shifted blocks

In an individual term of (P9) let $a_R$ count ordinary cycles contributing the positive power sums. Let $s\ge0$ be the exponent chosen in the expansion of $e^{\phi_{-1}}$. Then the total size of the tail blocks is $n-Ml-s$, and they have $a_*-a_R$ ordinary cycles. For a block of size $v$ with $a'$ ordinary and $b'$ marked cycles, extract the factor $\sigma^{v+a'}$ from (P8), using (M5). The remaining weights in the original orientation are exactly

```math
\begin{cases}
 \displaystyle\frac{C_\tau(1/Z',p';\alpha)-C_\tau(1/Z_t,p;\alpha)}{\alpha},
                                                  & b'=0,\\
 \displaystyle\frac{(-2\beta\sigma)^{b'}}{\alpha}C_\tau(1/Z',p';\alpha)
                      \prod_{\gamma\ {\rm marked}}\phi_{-|\gamma|},
                                                  & b'\ge1 .
 \end{cases}                                                        \tag{P20}
```

In (P20) only, the subscript $\tau$ in $C_\tau$ denotes the block profile. The product of the extracted factors and the prefactor in $\widehat D$ is $\sigma^{2-Ml-s-a_R}$. Thus in absolute value we can absorb $\tau^{-Ml}$ in (P19), obtaining the factor $(KP)^{Ml}\Lambda^{-Ml}\exp(o(J))$ by (P16). For the positive power sums the cost is $(l/\tau)^{a_R}$, and the exponential costs $(l/\tau)^s/s!$. We use the sum of absolute Laurent coefficients before (P18).

For fixed assignments of the ordinary cycles to the blocks and fixed block sizes, let $i$ count the marked letters of a particular block. Sum over permutations of its marked letters with divisor $i!$. These are the correct local divisors: distributing all marked letters to an ordered block list gives the multinomial coefficient which cancels the global factorial in (P9). There is also an ordering divisor for each set of blocks, which we will need for small blocks only.

Call the block large if $v>c_1\Lambda$, where $c_1>0$ is an absolute constant much smaller than $c_0$. For each specified permutation, apply (P12) by §3.2. After the factors associated to marked cycles are summed, the bound on a large block is

```math
(AP)^v d^{-v}(d/\Lambda)^{Bv}(v/\Lambda)^{a'}
    d^{O(1)}\exp\big(O(vl(1+\log d)/\Lambda)\big).                  \tag{P21}
```

Indeed the relative changes of $P,\Lambda$ cost $\exp(O(vl/\Lambda))$. Division by $\alpha$ costs at most $d^{30}$ and converting the exponent $a'+b'-1$ to $a'+b'$ costs at most $1/c_1$. The Laurent factors and $|2\sigma\beta|\le4$ give an additional $(4l)^{b'}$. The marked permutation sum uses

```math
\frac1{i!}\sum_{\rho\in S_i} y^{\ell(\rho)}
              =\prod_{j=1}^i\frac{y+j-1}{j}\le e^{y(1+\log d)}
                    \quad(0\le i\le d,\ y\ge0)
```

at $y=4lv/\Lambda$, proving (P21). There are at most $d/(c_1\Lambda)=O(d^{1/10})$ large blocks, and their combined extra logarithmic cost is $O(d^{2/10}\log d)=o(J)$.

For $v\le c_1\Lambda$ we have the bound

```math
(KP)^v (l/\tau)\Lambda^{1-v}(v/\Lambda)^{a'} .   \tag{P22}
```

For an ordinary block, use (P13) in a polydisk about $Z_t,p$ of radii $\Lambda/4,P$. By Cauchy differentiation, the difference in (P20) supplies the additional factor $K|\sigma\beta|l/\Lambda$ in view of §3.2. As $|\sigma\beta|/|\alpha|=1/\tau$, increasing the exponent $a'-1$ to $a'$ leaves a factor $1/v\le1$. For $i>0$, use (P13) at the shifted argument. The magnitude of the marked coefficient times its Laurent norm is at most $\tau^{-1}(4l)^{b'}$, so now use

```math
\frac1{i!}\sum_{\rho\in S_i} (4l)^{\ell(\rho)}(v/\Lambda)^{\ell(\rho)-1}
            \le4l\exp\big((4lv/\Lambda)(1+\log d)\big)\le l K^v .
```

This proves (P22). In particular the possible loss when switching orientations occurs only once per block in this computation.

### 3.5. Allocations and the induction

We give the counting details to keep the induction cost on the removed rectangle rather than on the total remaining size. Prescribe $s$ and an ordered list of sizes and marked-letter counts of the large blocks. There are $d^{O(d^{1/10})}$ possible lists. We bound the sum over allocations of ordinary cycles after extracting $(n/\Lambda)^{a_*}$.

* Each removed ordinary cycle has relative cost $l\Lambda/(\tau n)$, so the sum over their subsets is at most $\exp(l\Lambda/\tau)$.
* For an ordered small block of specified size $v$, sum over choices of its $a'$ ordinary cycles. The relative factors give at most $\sum_{a'\ge0}n^{a'}(v/n)^{a'}/a'!=e^v$. Its marked-letter count is forced by the chosen cycles and the size.
* For the remaining $a_{\rm large}$ cycles sum over assignments to the prescribed large blocks. Ignoring size constraints, the sum of the products of $(v/n)^{a'}$ is at most 1 since the sizes sum to at most $n$. If there are no large blocks only an empty remainder is allowed.

These upper bounds apply by assigning the removed and small-block subsets first, bounding the large-block sum for each assignment, then dropping disjointness for the enlarged nonnegative small-block sums. The total small-block size $v_s$ is fixed. The number of positive compositions of it for any specified number $b_s$ of small blocks is at most $2^{v_s}$. Restoring the divisor $b_s!$, (P22) therefore costs at most

```math
(KP)^{v_s}\Lambda^{-v_s}
                    \sum_{b_s\ge0}\frac{(l\Lambda/\tau)^{b_s}}{b_s!}
             =(KP)^{v_s}\Lambda^{-v_s} e^{l\Lambda/\tau}.
```

Both costs $e^{l\Lambda/\tau}$ are $\exp(O(Ml))$, by (P16). For an upper bound by a common majorant we may use
$\Lambda^{-v_s}\le d^{-v_s}(d/\Lambda)^{Bv_s}$, since $\Lambda\le d$, and increase $A$ to absorb the absolute constant in the small-block factor.

Compare the result for $\widehat D$ with

```math
\mathcal V(n,a_*)=(AP)^n d^{-n}
                                (d/\Lambda)^{Bn}(n/\Lambda)^{a_*}.
```

Using (P18)–(P22), the ratio at fixed $s$, including all choices of large-block sizes, is at most

```math
e^{o(J)}(K/A)^{Ml}(\Lambda/d)^{(B-1)Ml}
          \frac{1}{s!}\left(\frac{l\,d}{\tau AP}
                                      (\Lambda/d)^B\right)^s .       \tag{P23}
```

The power with $s$ pays for the unused letters in the expansion of the exponential, which have no block factor. Summing it costs at most $\exp(l\Lambda/\tau)\le \exp(O(Ml))$ and can be absorbed into the constant $K$ multiplying the rectangle letters. The $o(J)$ terms here are bounded in modulus by $O(d^{1/2}\log d)$, independently of $A$. Choosing $A$ sufficiently large and using $Ml>J$ gives

```math
|\widehat D_\mu(t)|\le e^{-3Ml}\mathcal V(n,a_*).
```

Each convolution factor of (P17) thus costs a factor $e^{-3Ml}$ and uses at least $Ml$ letters. In expanding its logarithm on the $q$ letters we have at most $d/J$ factors. The powers of $1/\alpha$ and $1/(1-c_*t/Z)$, and the number of possible lists of sizes, cost at most $\exp(O(d^{2/10}\log d))$ together, by (P11) and the radius of $\Gamma_*$. For fixed sizes $n_i$, summing the product of the factors $(n_i/\Lambda)^{a_i}$ over cycle assignments costs at most $(q/\Lambda)^a$ since $\sum n_i=q$. We obtain a bound $e^{-J}\mathcal V(q,a)$ for the replacement in (P17).

Finally

```math
\frac{\mathcal V(q,a)|t|^{-N}}{\mathcal T}=\frac{q}{d\Lambda},
```

using $\Lambda=L/|t|$. The lengths of the small circles and the reciprocals of their distances to 1 cost at most $\exp(O((\nu_q+1)\log d))$. There are at most $d^2$ circles, so the last term of (P15) is $o(\mathcal T)$. This closes the induction and proves Lemma P.1. $\square$
