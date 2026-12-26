# Strict interlacing of deformed monotone Hurwitz polynomials in genus zero and for two cycles in genus one

## 1. Statement

Let $\mu=(\mu_1,\ldots,\mu_n)$ be any list of positive integers, $n\ge1$, and put $d=\sum\mu_i$. Fix a target permutation of cycle type $\mu$ in the symmetric group on $d$ letters. Write $H_\mu(t)$ for the polynomial obtained by summing

```math
\frac{t^{|\{b_1,\ldots,b_r\}|}}{\prod_i\mu_i}
```

over transposition factorizations $(c_1\,b_1)\cdots(c_r\,b_r)$ of the target, with $c_j<b_j$, $b_1\le\cdots\le b_r$, $r=d+n-2$, whose factors generate a transitive subgroup. The rightmost factor acts first. This is the genus-zero normalization of [CDM].

**Theorem 1.** For every $i$, the zeros of $H_\mu$ weakly interlace those of $H_{\mu+e_i}$. For $d\ge2$ the two polynomials have degree $d-1,d$ respectively, each has a simple zero at 0, and, writing their remaining roots as $\alpha_j,\beta_j$ in increasing order, one has

```math
\beta_1<\alpha_1<\beta_2<\cdots<\alpha_{d-2}<\beta_{d-1}<0 .
```

For $d=2$ this says simply $\beta_1<0$. For $d=1$ the pair is $1,t/2$, with the constant–linear convention.

This proves the genus-zero part of [CDM, Conjecture 3.14]. The single-cycle case is in [CDM, Proposition 3.17] and the two-cycle case in [Ab] and [ZL, §2]. The simple-zero statement for an individual profile is due to [ZL, Theorem 1]. Their proof uses three distinguished cycles and a labelled deletion polynomial. We use **one** distinguished cycle and recover both neighbors from the same linear map. An additional argument for each single-slot derivative makes the comparison strict. Proposition 6 below shows that this map preserves stability in arbitrary degree.

**Theorem 7.** The same conclusion for the roots and degrees holds for every two-cycle profile $(a,b)$ in genus one, using $r=a+b+2$, for either choice of the part to increase. No restriction on $a,b\ge1$ is needed. In particular this proves [CDM, Conjectures 3.13 and 3.14] in this case. The proof in §§8–10 uses a different argument, an explicit bilinear identity followed by a comparison of arguments of real two-vectors.

Set

```math
x=\frac{1+t}{1-t},\qquad G_\mu(x)=(1-t)^{-d}H_\mu(t).
```

Each $t^j$ becomes $2^{-d}(x-1)^j(x+1)^{d-j}$. For $d\ge2$, $1\le j\le d-1$, so $G_\mu$ is a polynomial of degree at most $d$ vanishing at both endpoints. We use the notation

```math
\mu=(a,k_1,\ldots,k_s)=(a,\nu),\quad I=\{1,\ldots,s\},\quad
 K=\sum_{i\in I}k_i,\quad d=a+K .
```

All auxiliary labels remain distinct when their lengths agree. We work with $d\ge2$ unless specified otherwise.

Let $P_j(x)$ be defined by

```math
(1-2xz+z^2)^{-1/2}=\sum_{j\ge0}P_j(x)z^j,\qquad
 \Theta_j=xP_j-P_{j-1}\quad(j\ge1).
```

The identities we need are

```math
\Theta_j'=(j+1)P_j,\qquad (x^2-1)P_j'=j\Theta_j. \tag{1}
```

Both follow by differentiating the generating series in $x,z$ and comparing coefficients. In particular $P_0=1$, $P_1=x$, and $((x^2-1)P_j')'=j(j+1)P_j$. Each $P_j$ has degree $j$ with positive leading coefficient by the binomial series. Integrating the latter differential equation against $P_l$, interchanging $j,l$ and subtracting gives orthogonality on $[-1,1]$ when $j\ne l$, since $x^2-1$ kills the boundary term. Thus $P_j$ has $j$ distinct interior roots. Otherwise multiplying by the linear factors at its interior sign changes gives a polynomial of constant sign and nonzero integral, contrary to orthogonality to all lower degrees. By (1) and Rolle's theorem, $\Theta_j$ has $j+1$ simple roots in $[-1,1]$, including both endpoints.

## 2. A common map for the two neighbors

Use variables $q_i$ with $q_i^2=0$, and $q_S=\prod_{i\in S}q_i$. There are unique series $V,Y$, with constant terms $1,x$ in the $q_i$, satisfying

```math
V=1-\sum_i q_i V^{-k_i}P_{k_i}(Y),\qquad
 VY=x-\sum_i q_i V^{-k_i}P_{k_i-1}(Y). \tag{2}
```

Indeed each step of substitution determines one further homogeneous degree. Define

```math
T f=[q_I] V^{-a} f(Y).
```

**Lemma 2.** With $T$ fixed as above,

```math
\begin{aligned}
 2(a+1)(d+1)G_{a+1,\nu}&=T\Theta_a,\\
 2a(d+s-1)G_{a,\nu}&=TP_a-x\,TP_{a-1},\\
 2aG_{a,\nu}'&=TP_{a-1}.
 \end{aligned} \tag{3}
```

In the second line the factor $x$ is outside $T$.

### 2.1. The planar equation

We derive the needed cut-and-join rule of [CDM, Theorem 3.7] to fix all weights. First the count is independent of the chosen target in its conjugacy class. In the group algebra put $J_b=\sum_{c<b}(c\,b)$. Since $J_b$ commutes with permutations of the first $b-1$ letters, the $J_b$ commute. Without transitivity the weighted series in length $z$ is

```math
\prod_b(1+(t-1)zJ_b)\bigg/\prod_b(1-zJ_b).
```

Expanding each factor records a run of equal upper entries. Both products are central by the identity
$\prod_b(1+uJ_b)=\sum_\pi u^{d-\#\mathrm{cycles}(\pi)}\pi$,
proved by inserting the largest letter into a cycle or fixing it. To impose transitivity subtract the contributions of all nontrivial partitions of the target cycles into orbits. Increasing relabelling on each orbit retains monotonicity, the upper-entry alphabets are disjoint, and the merge of the orbit words is unique. Induction on $d$, for all lengths at once, proves independence.

A transitive word on $d$ letters with $n$ final cycles needs at least $d+n-2$ transpositions. At least $d-1$ factors merge previously separate components of the graph of used transpositions, and each such step also merges permutation cycles. If $J$ steps merge cycles and $C$ split them, then $J-C=d-n$, giving the bound.

Take the largest letter in the distinguished cycle of length $m$. Except for the empty word on one letter, the last factor must contain that letter. Removing it joins the distinguished cycle to cycle $i$ in $k_i$ ways, or cuts it into ordered positive lengths $b,c$ with $b+c=m$, one way for each split with the largest letter in the first piece. After a join the shorter word is transitive since the two endpoints are on the same cycle. After a cut it cannot be transitive by the length bound, hence has precisely two orbits, each at its minimum length. Every distribution of the remaining cycles between the two pieces contributes the product of their counts. The removed factor contributes a new upper entry exactly when the largest letter was isolated in the shorter word. The correction to the product in that case is a factor $t-1$ times the uncorrected term. Dividing by the product of the undistinguished cycle lengths gives, for $S\subseteq I$,

```math
\begin{aligned}
 mH_{m,\nu_S}={}&{\bf1}_{m=1,S=\varnothing}
 +(t-1)(m-1)H_{m-1,\nu_S}\\
 &+\sum_{i\in S}(m+k_i)H_{m+k_i,\nu_{S\setminus\{i\}}}\\
 &+\sum_{\substack{b+c=m\\ b,c>0}}bc\sum_{J\subseteq S}H_{b,\nu_J}H_{c,\nu_{S\setminus J}} .
 \end{aligned}
```

Terms with first part zero are omitted. Write $[\,\cdot\,]_+$ for the strictly positive powers of $z$. For

```math
A=\sum_{m\ge1,S\subseteq I} mG_{m,\nu_S} z^m q_S,\qquad p=\sum_i q_i z^{-k_i}
```

the rule becomes

```math
(1+z)A=(1+x)z/2+A^2+[pA]_+. \tag{4}
```

Here $(1-t)^{-1}=(1+x)/2$, the linear correction becomes $-zA$ on the right before moving it, and no symmetry factors occur for the labelled variables.

### 2.2. Factoring the linearization

Put $L=1+z-p-2A$. By (4), $[L^2]_+=z^2-2xz$. In fact the terms in $[pA]_+$ cancel and $(1+z)p$ has no positive powers. We claim

```math
L=RB,\qquad B=\sqrt{1-2Yz/V+z^2/V^2},\quad
 R=[(1-p)/B]_{\le0}. \tag{5}
```

The constant and $z^{-1}$ coefficients of $R$ are $V$ and $V(VY-x)$ by (2). Consequently $[(RB)^2]_+=z^2-2xz$, and the nonpositive parts of $L,RB$ are both $1-p$. Their difference has only positive powers. At $q=0$ both have constant term 1 and square $1-2xz+z^2$. If the first nonzero homogeneous component of the difference has $q$-degree $l>0$, multiplying it by $2\sqrt{1-2xz+z^2}$ gives the degree-$l$ component of the difference of squares. This has only positive powers and has vanishing positive part, a contradiction. This proves (5).

Since $R$ has invertible constant coefficient and negative powers with nilpotent coefficients, $R^{-1}$ has only nonpositive powers. Thus $[L F]_+=U$ implies $[B F]_+=[U/R]_+$ for a positive-power $U$.

### 2.3. Three derivatives

For two scalar variables $u,v$ near 1 define

```math
\mathcal A=u\,A(vz/u,\,(q_i v^{k_i}/u^{k_i+1})_i,\,x/(uv)),
```

where the argument order is $z,q,x$. It satisfies

```math
(u+vz)\mathcal A=(uv+x)z/2+\mathcal A^2+[p\mathcal A]_+ .
```

Use subscripts for derivatives evaluated at $u=v=1$. Differentiating gives

```math
[2L\mathcal A_x]_+=z,\qquad [L(2\mathcal A_u-1)]_+=0,\qquad
 [L(2\mathcal A_v-z)]_+=-z^2 .
```

For the last equality $[zp]_+=0$ is essential. Dividing as in (5) and restoring the constant terms gives

```math
2\mathcal A_x=\frac{z}{VB},\quad
 2\mathcal A_u=1-\frac1B,\quad
 2\mathcal A_v=z-\frac{z^2/V-(VY-x)z/V}{B}. \tag{6}
```

At $z^a q_I$ the first identity gives $2aG'_{a,\nu}=TP_{a-1}$. The second gives $TP_a=2a((d+s-1)G_{a,\nu}+xG'_{a,\nu})$. At $z^{a+1}q_I$ the third gives

```math
2(a+1)((d+1)G_{a+1,\nu}-xG'_{a+1,\nu})
 =T\Theta_a-x[q_I]V^{-a-1}P_a(Y).
```

The derivative terms cancel by the first identity at $a+1$. This finishes Lemma 2.

## 3. A differential formula for arbitrary input

Write $F_i=\Theta_{k_i}$, $A_i=P_{k_i}$, $m_i=k_i+1$, $\Delta=x^2-1$. Use products $F_O,A_U$ over sets, with empty product 1, and $k(O)=\sum_{i\in O}k_i$. For $O\subseteq I$ write $U=I\setminus O,\ j=|O|,\ u=|U|$. Use $\partial=d/dx$.

**Lemma 3.** For every polynomial $f$,

```math
d!\,Tf=\sum_{O\subseteq I}(d+u-2)!\,
 \partial^{j}\left[
 F_O\left(a(a-1+k(O))f A_U+ f'\Delta A_U'\right)\right]. \tag{7}
```

**Proof.** We include both finite coefficient substitutions. They use the chart of [ZL, §§3–4], now without a three-cycle numerator. Use variables $w_i^2=0$. Set

```math
b(y)=\sum_i w_iF_i(y),\quad V(y)=1-\sum_i w_i A_i(y),\quad
 M(y)=1-\sum_i m_iw_i A_i(y),\quad B_1(y)=\sum_i w_i A_i'(y).
```

Here $M=1-b'$. Equations (2) become $Y=x+b(Y)$, $V=V(Y)$, $q_i=w_iV^{k_i}$. With $E=\sum_i k_i w_i\partial_{w_i}$ one has, for every squarefree series $C$,

```math
[q_I]C(q)=[w_I] C((w_iV^{k_i})_i)\,V^{-K}(1+EV/V). \tag{8}
```

For a monomial $q_S$ with $S\ne I$, the desired coefficient on the right is the $w_{I\setminus S}$ coefficient of $V^{-l}-E(V^{-l})/l$, $l=K-k(S)>0$, hence zero. It is one for $S=I$.

From (1) we have, at $y=Y$,

```math
M EY=(Y^2-1)B_1,\qquad EV=-\sum_i k_i w_i A_i-B_1 EY .
```

In particular $1+EV/V=(M^2-(Y^2-1)B_1^2)/(VM)$. Apply (8) to $V^{-a}f(Y)$. It gives

```math
Tf=[w_I]\frac{D(Y)}{M(Y)},\qquad
 D(y)=V(y)^{-d-1} f(y)\left(M(y)^2-(y^2-1)B_1(y)^2\right).
```

All powers of units are finite expansions in the nilpotent variables. The second substitution gives

```math
\frac{D(Y)}{M(Y)}
 =\sum_{j=0}^s\frac{\partial^j}{j!}\big[D(x)b(x)^j\big]. \tag{9}
```

To verify it, put $v=Y-x$ and factor $z-b(x+z)=(z-v)C_1(z)$. The polynomial $C_1$ is 1 modulo the nilpotent ideal, and $C_1(v)=M(Y)$. The coefficient of $z^{-1}$ in $D(x+z)/(z-b(x+z))$ is $D(Y)/M(Y)$ by expansion in $v/z$. Expansion in $b(x+z)/z$ gives the displayed sum.

Use $[w_O]b^j=j! F_O$ for $|O|=j$. In $V^{-d-1} M^2$, the coefficient of $w_U$, divided by $(d+u-2)!/d!$, is $A_U$ times

```math
(d+u)(d+u-1)-2(d+u-1)\sum_{i\in U}m_i
       +\sum_{i,l\in U,\ i\ne l}m_i m_l
 =(a+k(O))(a+k(O)-1)-\sum_{i\in U}k_i m_i .
```

The sum over distinct pairs is ordered. The contribution of $-\Delta B_1^2$ with the same division is $-\Delta\sum_{i\ne l\in U} A_i'A_l'A_{U\setminus\{i,l\}}$. Since $(\Delta A_i')'=k_i m_i A_i$, the result for $d!Tf$ is

```math
\sum_O(d+u-2)!\,\partial^j\big[
 f F_O\big((a+k(O))(a+k(O)-1)A_U-(\Delta A_U')'\big)\big]. \tag{10}
```

We spell out the cancellation in the last term. Put $W_U=\Delta A_U'=\sum_{i\in U} k_i F_i A_{U\setminus\{i\}}$. Replace $-f F_O W_U'$ by

```math
-\partial(f F_O W_U)+f' F_O W_U+ f F_O' W_U.
```

In the first term move $i$ from $U$ to $O$. For the resulting $O$, relative to the factorial $(d+u-2)!$, the coefficient of $fF_O A_U$ is $-(d+u-1)k(O)$. In the last term differentiate $F_l$ in $O$, giving $m_l A_l$, and exchange $l$ with $i\in U$. The coefficient for the resulting $O$ is $k(O)\sum_{l\in U} m_l$. Thus the coefficient in (10) becomes

```math
(a+k(O))(a+k(O)-1)-(d+u-1)k(O)
 +k(O)(d+u-a-k(O))=a(a-1+k(O)).
```

The middle term gives the derivative of $f$ in (7), proving the lemma. $\square$

## 4. A labelled polynomial independent of the input roots

Take $f$ of degree $m=a+1$ with real roots. Set $F_0=f$, $m_0=m$, $A_0=f'/a$. From now on $p$ denotes the output degree and $D$ is an integer. Put

```math
b_0=a-1,\qquad b_i=k_i\ (i\in I),\qquad
 p=d+1,\qquad N=p+s,\qquad D=d+s-2 .
```

Thus $D\ge s$, $p\ge s+2$. The coefficients $b_i$ are nonnegative and sum to $d-1>0$, even when $a=1$. The internal blocks satisfy $A_i=F_i'/m_i$. The distinguished block has the extra factor $1+1/a$ in $A_0=(1+1/a)F_0'/m$.

Dividing (7) by $a$ yields

```math
\frac{d!}{a}Tf
 =\sum_{\ell=0}^s b_\ell
   \sum_{J\subseteq \{0,\ldots,s\}\setminus\{\ell\}}
 (D-|J|)!\,\partial^{|J|}
 \left[F_\ell F_J\!\!
  \prod_{i\notin J\cup\{\ell\}} A_i\right]. \tag{11}
```

Indeed, $\ell=0$ gives the $a-1$ part after division. For $\ell\ne0$, if $0\in J$, set $O=(J\setminus\{0\})\cup\{\ell\}$. Summing over $\ell\in O$ gives $k(O)$. If $0\notin J$, set $O=J$ and sum over $\ell\in U$ to get $f'\Delta A_U'/a$.

Give every root of every $F_i$ an individual label $v$, of value $r_v$. There are $N$ slots. Choose an omitted block $\ell$ with probability $b_\ell/(d-1)$. In each other block independently choose a uniformly random representative. Call the resulting set of $s$ labels $P$. If block 0 is represented denote its representative by $z_0$. In the following formulas labels and variables indexed by them are distinguished by context.

For $0\le q\le s$ put

```math
W(q)=\sum_{h=0}^q\binom qh\binom D{s-h}^{-1}
 =\frac{(D+1)(s-q)!(d-2)!}{(D-q+1)!}. \tag{12}
```

For the equality insert $\binom Dk^{-1}=(D+1)\int_0^1 u^k(1-u)^{D-k}du$, obtained by integration by parts. The binomial sum leaves $u^{s-q}(1-u)^{D-s}$.

For a deleted set $S$ of size $s$, let $q=|S\cap P|$, and give it coefficient

```math
w(S;P)=W(q)+\frac1a\,{\bf1}_{z_0\text{ exists and lies in }S}
                    \big(W(q)-W(q-1)\big), \tag{13}
```

using just the first term when the indicator is zero. Let

```math
R(\mathbf z)=\mathbb E_P\sum_{|S|=s} w(S;P)\prod_{v\notin S} z_v .
```

Then

```math
Tf(x)=\frac{a(d-1)D!}{d!}\Big(\prod_{i=0}^s\operatorname{lc}F_i\Big)
                   R((x-r_v)_v). \tag{14}
```

In fact $F_i'/m_i$ is the average product with one uniformly selected factor deleted, times the leading coefficient. A term in (11) with $j=|J|$ deletes $s-j$ representatives this way, and differentiates $j$ times to remove $j$ further distinct factors. Each choice contributes $j!(D-j)!/D!=1/\binom Dj$ after extracting $D!$. For a fixed $S$, the directly deleted labels may be any subset of $S\cap P$. Their sum gives (12). The choices containing $z_0$ have total ordinary weight $W(q)-W(q-1)$, giving the extra term in (13).

We shall need three facts about $R$. It is real stable, its diagonal with shifted arguments is simple-rooted at every root of input multiplicity at most $s+1$, and each single-slot derivative has the same property on the remaining slots. All its squarefree coefficients in degree $p$ are positive. This last fact already follows from (12)–(13).

## 5. Stability, including the distinguished factor

A real polynomial is stable if it is nonzero whenever all arguments are in the open upper half-plane. We give details of the operations used below.

* To polarize a variable of degree at most $l$, replace its $j$-th power by $e_j/\binom lj$ on $l$ slots, with $e_j$ the elementary symmetric function. For $l=0$ leave the constant unchanged. For $l\ge1$ and a univariate section $F(z)$ with the other arguments fixed in the upper half-plane, split off one slot $w$ by taking $F(z)+(w-z)F'(z)/l$. Unless $F$ is constant, $S=F'/F=\sum_\alpha 1/(z-\alpha)$ has $-\operatorname{Im}S\ge(\operatorname{Im}z)|S|^2/l$ by Cauchy–Schwarz, as the roots of $F$ have $\operatorname{Im}\alpha\le0$. Thus $w=z-l/S$ lies outside the open upper half-plane. Iterating with $l-1,\ldots,1$ gives polarization, by separating monomials according to whether they use the new slot.
* A partial transposition $(1-\gamma)I+\gamma\tau$, $0\le\gamma\le1$, preserves multiaffine stability [BBL, Theorem 4.20]. For completeness fix the other variables and write the two sections as $A+B w=a+bz+(c+ez)w$ and $\widetilde A+\widetilde B w=a+cz+(b+ez)w$. For $\operatorname{Im}z>0$ both $\operatorname{Im}(A\overline B)$ and its swapped counterpart are nonnegative. Their convex combination differs from $\operatorname{Im}(A_\gamma\overline{B_\gamma})$ by a term with

```math
\operatorname{Im}(A_\gamma\overline{B_\gamma})
 =(1-\gamma)\operatorname{Im}(A\overline B)+\gamma\operatorname{Im}(\widetilde A\overline{\widetilde B})
 +\gamma(1-\gamma)|b-c|^2\operatorname{Im}z ,
```

where $A_\gamma,B_\gamma$ are the averaged coefficients. Strict positivity excludes a zero with $\operatorname{Im}w>0$, and the other cases $\gamma=0,1$ or $b=c$ are immediate.
* Passing a homogeneous multiaffine form of degree $s$ to its complementary monomials preserves stability, since it amounts to evaluating it at $(-1/z_v)_v$ and multiplying by $(-1)^s\prod_v z_v$.
* For a multiaffine stable polynomial with real coefficients, the shifted univariate specialization $z_v=x-r_v$ is real-rooted. A nonzero single-slot derivative has a real-rooted shifted specialization whenever that specialization is nonzero. Indeed send that slot to $iM$, divide by $iM$, and let $M$ tend to infinity. A nonzero limit cannot acquire an upper half-plane zero by continuity of roots, and it has real coefficients.

### 5.1. Reduction to a single weighted representative

Suppose $s\ge1$. Work first with deleted monomials, whose variables are the deleted slots. Fix one candidate in each block. Choose $s-1$ ordinary candidates as a common set $U$, and call the two remaining candidates $z$ (block 0) and $w$ (an ordinary block). Define $E_z^\lambda$ using $P=U\cup\{z\}$ and (13), with $1/a$ replaced by $\lambda\ge0$. Define $E_w^\lambda$ by swapping $z,w$, including the position of the extra weight.

Let $\alpha=K/(d-1)$, the probability of an ordinary omission, $\lambda=\alpha/a$, and $\gamma=(\alpha+\lambda)/(1+\lambda)$. Then

```math
\alpha E_z^{1/a}+(1-\alpha)E_w^0
 =\gamma E_z^\lambda+(1-\gamma)E_w^\lambda. \tag{15}
```

For a set containing neither slot, the equality is immediate. For a set containing both, the extra multiplier is $\alpha/a=\lambda$. If only $z$ occurs, the coefficient of $W(q+1)-W(q)$, where $q=|S\cap U|$, is $\alpha(1+1/a)=\gamma(1+\lambda)$ on both sides. If only $w$ occurs, it is $1-\alpha=(1-\gamma)(1+\lambda)$.

Thus a partial transposition gives the required mixture when the only possible omissions are $z,w$. To spread the ordinary omission, swap $w$ successively with candidates in $U$, assigning to each a fraction of the mass still at $w$ so that its final conditional mass is $k_i/K$. Once moved, the omission stays put since later swaps exchange two equivalent ordinary representatives. The state omitting block 0 is invariant. Within each block the same procedure, now moving its candidate among the slots of the block, gives an independent uniform representative conditional on inclusion. An omitted block is invariant under these swaps.

It suffices, therefore, to prove stability for $E_z^\lambda$. All the swaps are fixed linear operations independent of the slot values. They fix every fully symmetric multiaffine polynomial.

### 5.2. The three-variable diagonal

Identify the ordinary $s-1$ representative slots with $X$, the $p$ nonrepresentative slots with $Y$, and the special slot with $Z$. Write $E_z^0=A(X,Y)+Z B(X,Y)$ on this diagonal. The polynomial with all $s$ representatives identified is

```math
C=A+XB=\sum_{q=0}^s\binom sq\binom p{s-q}W(q)X^qY^{s-q}.
```

In particular $B=C_X/s$ and $A=Y C_Y/s$. Directly from (12), if $L=p+d-1,\ l=s+d-1$, then

```math
C=c_0Y^{-(d-1)} e_l(X^{[s]},Y^{[L]}),\qquad
 c_0=(D+1)(d-2)!\,p!/L!, \tag{16}
```

where brackets denote repetitions. Indeed the coefficient aside from $\binom sq$ is $c_0\binom L{l-q}$. The power of $Y$ cancels. An elementary symmetric function is stable since repeated differentiation in $u$ of $\prod_v(u+z_v)$, followed by evaluation at zero, produces it up to a nonzero factor. With all $z_v$ in the open upper half-plane the roots in $u$ start strictly below the real axis and stay there, by the logarithmic derivative argument. Hence $C$ is stable.

The extra coefficient of $\lambda Z$ equals

```math
\begin{aligned}
 \sum_{q=0}^{s-1}\binom{s-1}q\binom p{s-1-q}
    (W(q+1)-W(q))X^q Y^{s-1-q}
 &= c_0\,\frac{d-1}{p+d}\,Y^{-d}e_l(X^{[s-1]},Y^{[L+1]})\\
 &= \frac{d-1}{p+d}(A/Y+B).
 \end{aligned} \tag{17}
```

For the first step use $W(q+1)-W(q)=(D+1)(s-q-1)!(d-1)!/(D-q+1)!$. For the second, split off the last $Y$ and use separate polarization of one $X$ in (16). In particular $A/Y$ is polynomial. The biased diagonal is

```math
E=A+Z B_*,\qquad B_*=(1+\delta)B+\delta A/Y,\quad
 \delta=\lambda(d-1)/(p+d)\ge0. \tag{18}
```

We record the strict structure of (18). The $s$ roots of $C(X,1)$ are negative, by stability, homogeneity and positive coefficients. For instance an upper half-plane root would give a zero with $Y=1+i\epsilon$ and $X$ multiplied by this same $Y$. They are simple. Write $c_j=\binom sj\binom L{l-j}$ and $C_1(u)=\sum c_j u^j$. Then

```math
(j+1)(L-l+j+1)c_{j+1}=(s-j)(l-j)c_j ,
```

whence

```math
u(1-u)C_1''+[L-l+1+(s+l-1)u]C_1'-sl C_1=0 .
```

At a multiple negative root the least nonzero order in the first term cannot be cancelled. Thus $C$ is a positive constant times $\prod_{j=1}^s(X+\eta_jY)$, with distinct $\eta_j>0$.

Consequently

```math
A=c_1Y\prod_{i=1}^{s-1}(X+\xi_iY),\qquad
 \frac{B_*}{A}=\frac{\rho_0}Y+\sum_{i=1}^{s-1}\frac{\rho_i}{X+\xi_iY}, \tag{19}
```

with $c_1>0$, distinct $\xi_i>0$, and every $\rho_i>0$. To see this put $Y=1$. The zeros of $A$ are those of $\sum_j\eta_j/(u+\eta_j)$, one simple zero in each gap by strict decrease. At such a zero $r$, $\sum_j1/(r+\eta_j)=s/r<0$, so $B/A$ has positive residue there. Its limit at infinity is $s/\sum_j\eta_j>0$. Formula (18) preserves all these strict signs. Empty products and sums give the same conclusions at $s=1$.

In the upper half-plane $B_*/A$ has strictly negative imaginary part by (19), so $Z=-1/(B_*/A)$ cannot be in the upper half-plane. Polarizing $X,Y$ separately reproduces $E_z^\lambda$ by symmetry. Using (15), the other partial transpositions and complementation proves that $R$ is stable. For $s=0$ the polynomial $R$ is just the product of its slots.

## 6. Strictness under differentiation of a slot

The simplicity argument in [ZL, §7] uses two families of perturbations of a two-variable diagonal. The special weight (13) calls for a third variable. A small symmetric matrix will provide the missing perturbations.

For real numbers $r_v$, let

```math
Q(x)=\prod_v(x-r_v),\quad R_0(x)=R((x-r_v)_v),\quad
 R_v(x)=(\partial_{z_v}R)((x-r_u)_u).
```

**Lemma 4.** If $R_0$ has a multiple zero at $r$, then at least $s+2$ of the $r_v$ equal $r$. If $R_v$ has a multiple zero at $r$, the same bound holds among the slots other than $v$.

**Proof.** The product case $s=0$ is immediate. Assume $s\ge1$. Write $\mathcal M$ for separate polarization into $s-1,p,1$ slots of $X,Y,Z$, followed by the partial transpositions in §5.1. It preserves stability. Complementation commutes with permutations. The retention diagonal complementary to (18) is, by (19),

```math
B_0=c_1Y^{p-s}\prod_{i=1}^{s-1}(Y+\xi_i X)
 \left(Z+\rho_0Y+\sum_{i=1}^{s-1}\frac{\rho_iXY}{Y+\xi_i X}\right). \tag{20}
```

In particular $R=\mathcal M B_0$. For $j=p,p-1$ put $\delta_j=e_j(X^{[s-1]},Y^{[p]},Z)$. Then $\mathcal M\delta_j=e_j(\mathbf z)$, by separate symmetry and invariance under all permutations.

We will use the following elementary fact. If $P+\epsilon Q_1$ is real-rooted for every sufficiently small real $\epsilon$ of both signs and $P\ne0$, then $Q_1$ vanishes at any multiple root $r$ of $P$. Otherwise write $P=(x-r)^h H(x)$ with $h\ge2$, $H(r)\ne0$. For $x$ close to $r$ choose $\epsilon=2P(x)/Q_1(x)$, keeping it fixed in derivatives. At the chosen $x$ the expression

```math
((P+\epsilon Q_1)')^2-(P+\epsilon Q_1)(P+\epsilon Q_1)''
```

has leading term $h(3-2h)H(r)^2(x-r)^{2h-2}$, which is negative for $x\ne r$ sufficiently close. For a real-rooted polynomial $U$, $U'^2-UU''\ge0$ by the logarithmic derivative, a contradiction.

Apply this fact to either of the two linear operations

```math
\mathcal L(C)=(\mathcal MC)((x-r_u)_u)
 \quad\hbox{or}\quad
 \mathcal L(C)=(\partial_{z_v}\mathcal MC)((x-r_u)_u).
```

Both send a stable input to a real-rooted polynomial or zero by §5. Their values on $B_0$ are nonzero by positivity of all its output coefficients. For a multiple root $r$ of $\mathcal L(B_0)$, every direction $C$ for which $B_0+\epsilon C$ remains stable for small real $\epsilon$ therefore satisfies $\mathcal L(C)(r)=0$. This vanishing holds throughout the linear span of the directions.

**Degree $p$.** In particular $B_0+\epsilon\delta_p$ remains stable for sufficiently small $|\epsilon|$. To check it, complement on the same slots. The resulting deletion diagonal is (18) plus $\epsilon\delta_s$, where $\delta_s=e_s(X^{[s-1]},Y^{[p]},Z)$. The coefficient at $Z^0$ remains divisible by $Y$ and has at $Y=1$ degree $s-1$, with $s-1$ distinct negative roots for small perturbations, by bracketing the original simple roots in disjoint negative intervals. The coefficient at $Z^1$ has degree at most $s-1$ at $Y=1$. The residues and the value at infinity of their quotient stay strictly positive by continuity. Thus (19) still holds with perturbed positive parameters. This also applies for $s=1$ with the constant quotient. Stability and complementation give the claim, hence $\mathcal L(\delta_p)(r)=0$.

**Degree $p-1$.** Put $L_i=Y+\xi_i X$, $c_i^*=\rho_i/\xi_i>0$ and let $M_0$ be the symmetric $s\times s$ matrix indexed by $0,\ldots,s-1$, with entries

```math
(M_0)_{00}=Z+\left(\rho_0+\sum_i c_i^*\right)Y,\quad
 (M_0)_{ii}=L_i,\quad (M_0)_{0i}=(M_0)_{i0}=\sqrt{c_i^*}\,Y\quad(i>0),
```

and all others zero. Expansion along the first row, or the Schur complement, gives $B_0=c_1Y^{p-s}\det M_0$. Indeed $c_i^*Y-c_i^*Y^2/L_i=\rho_iXY/L_i$. The $Y$-coefficient matrix is positive definite, with quadratic form $\rho_0 u_0^2+\sum_i(u_i+\sqrt{c_i^*}u_0)^2$, and the other two coefficient matrices are positive semidefinite. Hence $M_0+\epsilon vv^{\mathsf T}$ is invertible whenever $\operatorname{Im} X,\operatorname{Im} Y,\operatorname{Im} Z>0$, for every real vector $v$ and real $\epsilon$, by positivity of its imaginary part. Its determinant is affine in $\epsilon$ by multilinearity. These perturbations yield the span of all cofactors of $M_0$ times $Y^{p-s}$, since the matrix is symmetric and the real rank-one forms span the symmetric matrices.

The $00$ cofactor is $\prod_i L_i$. The $0i$ cofactors are nonzero multiples of $Y\prod_{j\ne i} L_j$. Together they span $\mathbb R[X,Y]_{s-1}$, the homogeneous forms of degree $s-1$, by evaluation at $Y=1,\ X=-1/\xi_i$ and comparison of leading terms. The $ii$ cofactors for $i>0$ have $Z$-coefficient $\prod_{j\ne i}L_j$, spanning $\mathbb R[X,Y]_{s-2}$ by the same evaluations. Thus we have all directions

```math
Y^{p-s}\left(\mathbb R[X,Y]_{s-1}+Z\,\mathbb R[X,Y]_{s-2}\right)
```

with a negative subscript interpreted as the zero space. Translating one of the $p-s\ge2$ pure factors $Y$ in (20) to $Y+\epsilon$ adds the direction $Y^{p-s-1}\det M_0$ up to a constant. It supplies the remaining monomial $Y^{p-s-1}ZX^{s-1}$ with nonzero coefficient. This spans every monomial in $\delta_{p-1}$, so $\mathcal L(\delta_{p-1})(r)=0$.

For the first operation $\mathcal L$, these two vanishings say that $e_p((r-r_u)_u)$ and $e_{p-1}((r-r_u)_u)$ vanish. For the second operation they say the same with slot $v$ removed and both indices decreased by one. Since $N-p=s$, in either case the product of the corresponding linear factors has its $s$-th and $(s+1)$-st derivatives zero at $r$, by the product rule. Each multiple root of the derivative of a real-rooted polynomial comes from a root of multiplicity one higher. Indeed Rolle's theorem gives one root in every gap and, together with the inherited roots, exhausts the degree. Applying this backwards proves both assertions. $\square$

**Lemma 5.** Suppose $R_0(r)=0$, with at most $s+1$ input slots equal to $r$. Then $R_0'(r)\ne0$ and

```math
\frac{R_v(r)}{R_0'(r)}\ge0\qquad\text{for every }v .
```

If at most $s$ slots equal $r$, all the inequalities are strict. If exactly $s+1$ slots equal $r$, they are strict for precisely those slots.

**Proof.** Simplicity follows from Lemma 4. By multiaffinity and stability $R_0(x)+w R_v(x)$ does not vanish when both arguments have positive imaginary part. If $R_v(r)\ne0$, then $-R_0(x)/R_v(x)$ has nonpositive imaginary part near $x=r+i\epsilon$, $\epsilon>0$. Its linear term gives $R_0'(r)/R_v(r)>0$.

If at most $s$ slots equal $r$ and $R_v(r)=0$, then $R_v'(r)\ne0$ by Lemma 4. Changing just $r_v$ to $r_v+R_0'(r)/R_v'(r)$ makes $R_0$ into $R_0-(R_0'(r)/R_v'(r))R_v$, which has a multiple root at $r$. After this change at most $s+1$ slots can equal $r$, contrary to Lemma 4. Finally, when $s+1$ slots equal $r$, a term of $R_v(r)$ survives exactly when $v$ is one of these slots and the other $s$ are deleted. That coefficient is positive and the remaining factors are nonzero. $\square$

### A stability preserver in all degrees

**Proposition 6.** For every $a\ge1$ and list $\nu$ of positive integers, $T$ sends each nonzero polynomial of degree $m\ge0$ without zeros in the open upper half-plane to a polynomial of degree $m+K$ with the same exclusion. It takes real polynomials with simple real roots to polynomials with simple real roots and preserves strict interlacing of real polynomials whose degrees differ by one.

**Proof.** The empty list gives the identity. For $s\ge1,\ m\ge1$ keep $d=a+K$ and $D=d+s-2$, but put $p=m+K$, $N=p+s$. In (11) the distinguished numerator is still $f'/a$, so in (13) and (15) replace $1/a$ by $\tau=m/a-1>-1$. All coefficients remain positive since the direct deletion weight is multiplied by $1+\tau>0$. In (15) use $\lambda=\alpha\tau$ and $\gamma=(\alpha+\lambda)/(1+\lambda)$, which lies in $[0,1]$ since $1+\lambda>0$ and $0\le\alpha\le1$. Equations (16)–(18) are unchanged with these values. Here $p\ge s+1$ suffices for all binomial coefficients and for the pure $Y$ factor in (20).

If $\delta<0$, the residues at finite poles in (19) remain positive since $1+\delta>0$. At $Y=1$ the original limit of $B/A$ is $d/p$, since $\sum_j\eta_j=sp\,W(s-1)/W(s)=sp/d$. The new limit is

```math
\frac{d+\delta(p+d)}p=\frac{a+Km/a}{p}>0 .
```

Thus the stability and simplicity proofs apply for all $m\ge1$. Formula (14) is algebraic in the labels and also holds for complex roots $r_v$. When $\operatorname{Im} r_v\le0$, every $x-r_v$ lies in the upper half-plane for $\operatorname{Im}x>0$. The leading coefficient is nonzero by positivity. For simple real roots there are at most $s+1$ coincident slots, so Lemma 4 applies.

For a polynomial $f$ with simple real roots and a polynomial $g$ of degree $m-1$ strictly interlacing it, change the sign of $g$ if necessary so that $g(r_v)/f'(r_v)>0$ at every root of $f$. Interpolate $g$ as the sum of $f(u)/(u-r_v)$ times these ratios. Differentiating (14) with respect to a distinguished root gives the image of this quotient as the prefactor in (14) times $R_v$. Lemma 5 gives $Tg(r)/(Tf)'(r)>0$ at each root of $Tf$, since any $s+1$ coincident slots include a distinguished slot. The degree of $Tg$ is at most $m-1+K$ by (7), so alternating signs give strict interlacing and the exact degree. Taking a linear $f$ and $g=1$ also proves the claims for constants, up to arbitrary nonzero scalar multiplication. $\square$

## 7. Comparison at the larger roots

Take $f=\Theta_a$. Every input block now has simple roots in $[-1,1]$. At most $s+1$ slots coincide at a point, and each endpoint has exactly $s+1$ slots. By (14), stability and Lemma 4, $T\Theta_a$ has degree $p=d+1$ with simple real roots. The degree follows since the retention coefficients are positive. Each endpoint is a root because only $s$ slots are deleted. Outside $[-1,1]$ all retained products have a common nonzero sign. Thus there are exactly $d-1$ interior roots.

Let $r$ be any such interior root. For each distinguished root $y=r_v$ of $\Theta_a$, (1) and $P_{a-1}(y)=yP_a(y)$ give

```math
P_a(u)-rP_{a-1}(u)=
 \sum_{v\text{ in block }0}\frac{1-r r_v}{a+1}
             \frac{\Theta_a(u)}{u-r_v}. \tag{21}
```

Both sides have degree at most $a$, and they agree at the $a+1$ distinct roots. Every multiplier is strictly positive. In (14) vary a single distinguished root $r_v$ while keeping the leading coefficient fixed. The derivative on the left is $-T(\Theta_a(u)/(u-r_v))$ by linearity. The derivative on the right is $-R_v$ times the same prefactor as in (14). This argument differentiates a polynomial identity in the root labels and leaves the degree parameter $m=a+1$ fixed.

By (3), (21) and Lemma 5,

```math
\frac{2a(d+s-1)G_{a,\nu}(r)}
      {2(a+1)(d+1)G'_{a+1,\nu}(r)}
 =\sum_{v\text{ in block }0}\frac{1-r r_v}{a+1}
                    \frac{R_v(r)}{R_0'(r)}>0 . \tag{22}
```

If $s+1$ slots coincide at $r$, precisely one lies in each block, so the distinguished block still contributes a positive term.

At consecutive interior roots of $G_{a+1,\nu}$ the derivative alternates sign. Equation (22) places a zero of $G_{a,\nu}$ in each intervening gap. These $d-2$ distinct zeros together with the two endpoints exhaust its degree bound. The polynomial is nonzero by (22), also when $d=2$. This proves strict interlacing of the interior zeros.

Finally $t=(x-1)/(x+1)$ is strictly increasing on $(-1,1)$ with image $(-\infty,0)$. Clearing denominators sends a factor $x-r$ to $(1-r)+(1+r)t$. Thus the endpoint $-1$ contributes a nonzero constant, $1$ contributes the single factor $2t$, and all interior roots retain their order. For $d=1$ the empty word and the unique transposition give the pair stated in §1. This completes the proof. $\square$

## 8. A bilinear formula in genus one

Reinstate the genus subscript on $G_{g,\mu}(x)=(1-t)^{-d}H_{g,\mu}(t)$, where $r=d+n-2+2g$ in the definition of the words. We derive a formula for $G_{1,a,b}$, using only §2. Write

```math
\Delta=x^2-1,\quad L_k=\Theta_k/\Delta=P_k'/k,\quad I_k=\Delta L_k',
 \quad \lambda_k=(k-1)(k+2).
```

We use these identities, from (1):

```math
\begin{aligned}
 (k+1)P_k&=2xL_k+\Delta L_k',&
 \Delta L_k''+4xL_k'&=\lambda_k L_k,\\
 (k+1)L_{k+1}&=(k+2)xL_k+\Delta L_k',&
 (k+1)L_{k+1}'&=k(k+2)L_k+kxL_k'.
 \end{aligned}\tag{23}
```

For the second row first use $P'_{k+1}=(k+1)P_k+xP_k'$ from the generating function, then differentiate. Each $L_k$ has exactly $k-1$ simple roots in $(-1,1)$ and $L_k(1)=(k+1)/2$.

For $a,b\ge1$ set

```math
c=a^2+ab+b^2+a+b-2,\quad u=\frac a{b+1},\quad v=\frac b{a+1},\quad w=1+u+v .
```

We claim

```math
\begin{aligned}
 12 G_{1,a,b}&=\Delta Q_{a,b},\\
 Q_{a,b}&=cL_a L_b+2x(u L_a' L_b+v L_a L_b')+\Delta w L_a' L_b'.
 \end{aligned}\tag{24}
```

Thus $Q_{a,b}$ has degree at most $a+b-2$, and $Q_{a,b}(1)>0$.

To prove (24), let $A,L,R,B,V,Y$ be exactly as in §2, with all auxiliary cycles marked by the square-zero variables. Let $A_{,k}$ denote the coefficient of one **additional** variable for a cycle of length $k$, retaining every original variable. By (4), (5),

```math
[L A_{,k}]_+=[z^{-k} A]_+,\qquad
 A_{,k}=-\frac1{2B}[z^{-k}B]_+ .
```

Indeed on dividing the projected equation by $R$, the term $z^{-k}(1+z-p)/R$ has no strictly positive powers. Multiplying by $kz^k$ and summing over $k\ge1$ therefore gives the planar series for two additional cycles

```math
\sum_{k\ge1}k z^k A_{,k}
 =-\frac{z^2\partial_z^2 B}{4B}
 =\frac{(Y^2-1)z^2}{4V^2 B^4}.
 \tag{25}
```

In the first equality the coefficient at degree $l$ of the numerator before the prefactor uses $\sum_{k=1}^{l-1}k=l(l-1)/2$.

Let $D(z)=\sum_{m,S}mG_{1,m,\nu_S}z^m q_S$. On removing the last transposition in genus one, a cut may remain transitive. This gives the two additional genus-zero cycles, since the shorter length decreases by one while the cycle count increases by one. A disconnected cut has genus one on one side and zero on the other, by adding the two minimum lengths and their even excesses. All remaining terms are those in the linearization of (4) and there is no empty word in genus one. Consequently $[L D]_+$ is the series in (25), and

```math
D(z)=\frac1B\left[\frac{(Y^2-1)z^2}{4V^2 B^4 R}\right]_+ .
 \tag{26}
```

Put $B_z=(1-2xz+z^2)^{1/2}$, with the subscript now indicating the argument. At zero auxiliary variables,

```math
D_0(z)=\frac{\Delta z^2}{4B_z^5}
       =\frac1{12}\sum_{a\ge1} a I_a z^a
```

by differentiating the Legendre generating function twice. For one auxiliary variable $q$ of length $b$, (2), (5) give

```math
V=1-qP_b,\quad Y=x+q\Theta_b,\quad
 R=1-q U_b,\qquad U_b=\sum_{l=0}^b P_l z^{l-b}.
```

Since the expression in (26) before projection, with $R=1$, already has strictly positive powers, the coefficient of $q$ in (26) is

```math
\sum_{a\ge1} aG_{1,a,b}z^a
  =(P_b z\partial_z+\Theta_b\partial_x)D_0(z)
   +\frac{\Delta}{4B_z}N_b(z),
 \qquad N_b=[U_b z^2/B_z^4]_+ .
 \tag{27}
```

The projection needed here is

```math
N_b=\frac z{3B_z^2}(P_{b+1}''-zP_b'')
          +\frac{z^2}{B_z^4}\big((b+1)P_b+(x-z)P_b'\big).
 \tag{28}
```

To check (28), also allow $b=0$. For any strictly positive series $H(z)$,
$\sum_{j\ge0}y^j [z^{-j}H(z)]_+=z(H(z)-H(y))/(z-y)$.
Hence the generating series of the left side is

```math
\frac{z}{B_y}\frac{z^2/B_z^4-y^2/B_y^4}{z-y}
 =\frac{z(1-zy)(z B_y^2+y B_z^2)}{B_z^4 B_y^5}.
```

The two terms on the right of (28) sum respectively to $zy(1-zy)/(B_z^2B_y^5)$ and $z^2(1-zy)/(B_z^4 B_y^3)$, proving the identity.

For clarity the coefficient conversion of (28) is

```math
\frac{3\Delta}a [z^a]\frac{N_b}{B_z}
 =\Theta_a'\Theta_b'
   +(ab\Delta-2(x^2+1))L_a L_b
   +bP_a I_b+\Theta_a I_b'.
 \tag{29}
```

Indeed multiply its right side by $az^a$ and sum. The contributions use

```math
\begin{aligned}
 \sum_{a\ge1} a\Theta_a' z^a
    &=3\Delta z^2/B_z^5+2xz/B_z^3,&
 \sum_{a\ge1} a P_a z^a&=z(x-z)/B_z^3,\\
 \sum_{a\ge1} a L_a z^a&=z/B_z^3,&
 \sum_{a\ge1} a^2 L_a z^a&=z/B_z^3+3z^2(x-z)/B_z^5 .
 \end{aligned}
```

The coefficient multiplying $3\Delta z^2/B_z^5$ is $\Theta_b'+b(x-z)L_b$. The coefficient multiplying $z/B_z^3$ is

```math
2x\Theta_b'+(b\Delta-2(x^2+1))L_b+\Delta I_b'+b(x-z)I_b
 =\Delta (P_{b+1}''-zP_b'')
```

by (23). This proves (29). In (27), the other two terms add $aP_b I_a+\Theta_b I_a'$ to the right side of (29) to give $12G_{1,a,b}$. Substitute (23) and $I'_k=\lambda_k L_k-2xL'_k$ to get (24).

## 9. Counting the zeros by an angle

For $-1<x<1$ write

```math
s=\sqrt{1-x^2},\qquad t_0=x/s,\qquad
 V_k=\binom{L_k}{s L_k'},\qquad
 M_{a,b}=\begin{pmatrix}c&2t_0 u\\2t_0 v&-w\end{pmatrix},
 \qquad D_{a,b}=M_{a,b}V_a .
```

Here $s,t_0,V_k,D_{a,b}$ are local notation for §§9–10. By (24),

```math
Q_{a,b}=\langle D_{a,b},V_b\rangle .
```

Both vectors are nonzero since the roots of $L_k$ are simple and the determinant of $M_{a,b}$ is strictly negative. View the vectors as complex numbers with second coordinate the imaginary part. Use continuous arguments.

The argument $\theta_k$ of $V_k$, set equal to 0 at $x=1$, has value $(k-1)\pi$ at $x=-1$. Indeed on each interval between roots take the arctangent of $s L_k'/L_k$ and add the multiple of $\pi$ that ensures continuity. Passing a simple root from right to left adds $\pi$ to this multiple. At the two endpoints $s\to0$.

For a fixed $x$ the action of $M_{a,b}$ on a unit vector of angle $\theta$ gives a continuous argument $\Phi(x,\theta)$, with

```math
\Phi(x,0)=\arctan(2t_0 v/c),\qquad
 \Phi(x,\theta+\pi)=\Phi(x,\theta)-\pi .
```

In fact the derivative in $\theta$ is
$\det M_{a,b}/\|M_{a,b}(\cos\theta,\sin\theta)^{\mathsf T}\|^2<0$.
An invertible linear map takes a half-turn to a half-turn, since no earlier direction is parallel to the starting one. This also gives a lift continuous in $x$. Define

```math
\phi_{a,b}(x)=\Phi(x,\theta_a(x))-\theta_b(x).
```

Its limits are

```math
\phi_{a,b}(1)=\pi/2,\qquad
 \phi_{a,b}(-1)=\pi/2-(a+b-1)\pi .
 \tag{30}
```

To justify the limits when $|t_0|\to\infty$, reduce $\theta_a$ by its limiting multiple of $\pi$. The remainder is $O(s)$. For every angle between zero and this remainder the first component of the image stays bounded and the second diverges with the sign of $t_0$. The lift therefore tends to the corresponding endpoint argument without an extra turn.

Each level

```math
\pi/2-j\pi,\qquad 1\le j\le a+b-2
 \tag{31}
```

must occur at an interior point. Each such occurrence is a zero of the scalar product. Since $Q_{a,b}$ is nonzero and its degree is at most $a+b-2$, those points are all its roots, each is simple, and each level occurs exactly once. The level order follows from continuity. This proves the simple-root assertion of Theorem 7, since (24) also gives simple endpoint roots of $G_{1,a,b}$.

## 10. Comparing the two angles

We claim that for every $-1<x<1$,

```math
\det(D_{a,b},D_{a+1,b})<0 .
 \tag{32}
```

This is sufficient for interlacing. Indeed the difference $\phi_{a+1,b}-\phi_{a,b}$ tends to 0 at $x=1$, so (32) keeps it strictly between $-\pi$ and 0. At each point (31) the child's angle therefore lies strictly between its levels $j+1$ and $j$. Each of these two levels occurs exactly once, placing the parent root in the intervening gap. Symmetry handles increasing $b$. The endpoint transformation of §7 then completes Theorem 7, also for $a=b=1$ with no interior parent root.

### 10.1. The determinant as a quadratic

Use the subscript $+$ on $c,u,v,w$ for replacing $a$ by $a+1$, and put $e=2a+b+2$, so $c_+=c+e$. By (23),

```math
V_{a+1}=\frac{s}{a+1}
 \begin{pmatrix}(a+2)t_0&-1\\a(a+2)&a t_0\end{pmatrix} V_a .
```

When $L_a\ne0$, write $y=s L_a'/L_a$. Directly,

```math
-\frac{a+1}{s L_a^2}\det(D_{a,b},D_{a+1,b})
 =B+A t_0^2-(3H+E)t_0 y+(H-2u t_0^2)y^2 ,
 \tag{33}
```

where

```math
\begin{aligned}
 H&=w c_+,& B&=c\,a(a+2) w_+,\\
 A&=2v\{c+(a+2)(e+2a u_+)\},&
 E&=u(a+2b+5).
 \end{aligned}
```

For a check, the first vector after dividing by $L_a$ has entries $c+2t_0 u y,\ 2t_0 v-w y$. The second after dividing by $s L_a/(a+1)$ has entries

```math
\begin{aligned}
 &(a+2)t_0(c_++2a u_+)+(-c_++2a t_0^2u_+)y,\\
 &(a+2)(2v_+t_0^2-a w_+)-t_0(2v_++a w_+)y .
 \end{aligned}
```

In forming the negative determinant, the cubic term in $t_0$ cancels by $a v u_+=(a+2)u v_+$. The quadratic coefficient in $y$ uses $2v_++a w_+=(a+1)w-1$. The negative of the coefficient of $t_0 y$ is

```math
2v c_++(a+2)w(c_++2a u_+)-c(2v_++a w_+)-2a(a+2)u w_+
 =3H+E.
```

If $a=1$ then $y=0$, proving (32). Assume $a\ge2$, put $\lambda=\lambda_a=(a-1)(a+2)>0$, and note

```math
B>\lambda H,\qquad H>u\lambda,\qquad A H\ge E^2 .
 \tag{34}
```

For the first inequality let $D=(a+1)(b+1)w=c+a+b+3$. Then

```math
(a+1)(b+1)(B-\lambda H)
 =2D c_+-a(a+1)(a^2+2ab+7a+4b+8).
```

Use $D>a(a+1)$ and
$2c_+-(a^2+2ab+7a+4b+8)=a^2-a+2b^2-8\ge0$
except at $(2,1)$, where the displayed difference of products is $420-204>0$. The middle inequality in (34) is immediate. For the third one, $A\ge4b(a+2)u$, $H\ge u c_+$, and

```math
4b(a+2)c_+\ge 12c_+\ge 9(a+b)^2+24(a+b)
 \ge (a+2b+5)^2
```

using $a+2b+5\le 2(a+b)+4$.

Completing the square in $A t_0^2-E t_0 y$ gives the lower bound $-H y^2/4$. It therefore suffices to show

```math
\lambda-3t_0 y+\big(3/4-2t_0^2/\lambda\big)y^2>0
 \tag{35}
```

for the actual logarithmic derivative $y$. The quadratic does not have this sign for arbitrary real $y,t_0$, so a bound near the endpoints is needed.

### 10.2. Endpoint control

For $T=t_0^2/\lambda<3/17$, the quadratic in (35) has positive leading term and negative discriminant $17t_0^2-3\lambda$. At a zero of $L_a$ in this range, (33) after multiplying by $L_a^2$ still has the strictly positive term $(H-2u t_0^2)s^2(L_a')^2$, proving (32) there as well.

Suppose $T\ge3/17$. Write $\rho$ for the roots of $L_a$ and $h=\lambda/4$. By (23) and its derivative at 1,

```math
\sum_\rho\frac1{1-\rho}=h,\qquad
 \sum_\rho\frac1{(1-\rho)^2}
 =h^2-\frac{L_a''(1)}{L_a(1)}
 =h^2/3+2h/3 .
```

Using symmetry about 0 gives

```math
\sum_\rho\frac1{1-\rho^2}=h,\qquad
 \sum_\rho\frac{\rho^2}{(1-\rho^2)^2}=\frac{h(h-1)}6 .
 \tag{36}
```

In particular $\rho^2/(1-\rho^2)\le h/2=\lambda/8$ since every nonzero root occurs in a pair. Hence $|x|>|\rho|$ for every root in the present range. By (36),

```math
\begin{aligned}
 0\le t_0 y=x\frac{L_a'}{L_a}
 &=\sum_\rho\frac{x^2}{x^2-\rho^2}
 =\sum_\rho\frac1{1-\rho^2}
       \frac{t_0^2}{t_0^2-\rho^2/(1-\rho^2)}\\
 &\le h+\frac{h(h-1)}{6(t_0^2-\lambda/8)} .
 \end{aligned}
```

Put $q=24T-3\ge21/17$, $Y=t_0 y/\lambda$. It follows that
$0\le Y\le(q+1)/(4q)$.
Dividing the left side of (35) by $\lambda$ gives

```math
F(Y)=1-3Y+\left(\frac{18}{q+3}-2\right)Y^2.
```

It is decreasing on this interval, since the quadratic coefficient is at most $9/4$ and the right endpoint is less than $1/2$. At that endpoint

```math
16q^2(q+3)F\left(\frac{q+1}{4q}\right)
 =2(q^3+4q^2-7q+6)>0.
```

This proves (35), hence (32) on the whole interval. The proof of Theorem 7 is complete. $\square$

## Sources

- **[CDM]** X. Coulter, N. Do and E. Moskovsky, [Integration on complex Grassmannians, deformed monotone Hurwitz numbers, and interlacing phenomena](https://doi.org/10.4153/S0008414X25101168), Canadian Journal of Mathematics. See [§3, Theorem 3.7, Conjectures 3.13–3.14 and Proposition 3.17](https://arxiv.org/pdf/2308.04015).
- **[Ab]** K. Abdelli, [Real-rootedness and strict interlacing of genus-0 two-point deformed monotone Hurwitz numbers](https://doi.org/10.5281/zenodo.25156047), 2026. See also the [RealRooted port](https://github.com/PerAlexandersson/RealRooted/commit/6ffffbfead01362fb1dfbd17c98acb375dc4c091).
- **[ZL]** B. Zuo and X. Luo, [Simple real zeros of genus-zero deformed monotone Hurwitz polynomials](https://arxiv.org/abs/2612.31266v1), 13 December 2026. See §§2–7 for the two-cycle comparison, the Legendre chart, the labelled deletion method and the two perturbation comparisons for simplicity. The proof above derives the chart directly from (4). It uses a new one-cycle input, a biased deletion law and the extra comparison for each differentiated slot.
- **[BBL]** J. Borcea, P. Brändén and T. M. Liggett, [Negative dependence and the geometry of polynomials](https://arxiv.org/abs/0707.2340), Journal of the American Mathematical Society 22 (2009), 521–567, Theorem 4.20.
