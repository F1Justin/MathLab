# Strict interlacing for planar dessins of every face profile

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

Let $D_\mu(t)=D^t_{0,n}(\mu)$ count connected genus-zero dessins with $n$ labelled faces of positive degrees $\mu_1,\ldots,\mu_n$, in the convention of [Coulter, Do and Moskovsky, Definition 4.5](https://arxiv.org/pdf/2308.04015#page=24). The variable marks the black vertices. Equivalently, for a fixed permutation $\sigma$ of cycle type $\mu$ on $d=\sum_i\mu_i$ letters, sum $t^{c(b)}$ over transitive pairs $bw=\sigma$ with $c(b)+c(w)=d+2-n$, then divide by $\prod_i\mu_i$. Here $c$ counts cycles including fixed points. The positive factor accounts for the choices of a starting edge on each labelled face, by orbit-stabilizer.

**Theorem.** For every such $\mu$ and every $i$, $D_\mu$ and $D_{\mu+e_i}$ have degrees $d+1-n$ and $d+2-n$, respectively. Each has a simple zero at zero. All other zeros are simple and negative, and strictly interlace under this change. In particular zero is their only common root.

This proves both parts of [Conjecture 4.11](https://arxiv.org/pdf/2308.04015#page=26) in genus zero. There is no restriction on the lengths or the number of faces. The proof treats the genus-zero dessin recursion directly. It builds on the Legendre variables and labelled roots used for [monotone Hurwitz polynomials by Zuo and Luo](https://arxiv.org/abs/2612.31266) and on the common-operator method in our [planar Hurwitz comparison](https://github.com/F1Justin/MathLab/blob/23f29a45ca23a8a3fda24fb6876060787134b6c5/research/phase-twelve/hurwitz/PROOF.md). The weights in the present operator are reciprocal factorials. A differential contraction and a perturbation by one more derivative give strictness.

## 1. Removing one letter

Put $x=(1+t)/(1-t)$, $X=(x-1)/2$, $Y_0=(x+1)/2$ and $\Delta=x^2-1$. Write $C_\mu(x)$ for the fixed-permutation sum with weights $X^{c(b)}Y_0^{c(w)}$. Thus

```math
C_\mu(x)=(1-t)^{-(d+2-n)}\left(\prod_i\mu_i\right)D_\mu(t).
```

We distinguish the face to be increased, writing $\mu=(a,\nu)$, $a\ge1$, $\nu=(\nu_i)_{i\in I}$. For a subset $S\subseteq I$ use the corresponding labelled list $\nu_S$. The planar recursion is

```math
\begin{aligned}
 C_{a,\nu_S}={}&\mathbf 1_{\{a=1,S=\varnothing\}}\Delta/4
       +x C_{a-1,\nu_S}
       +\sum_{i\in S}\nu_i C_{a+\nu_i-1,\nu_{S\setminus\{i\}}}\\
 &+\sum_{\substack{b+c=a-1\\b,c\ge1}}\ \sum_{J\subseteq S}
               C_{b,\nu_J} C_{c,\nu_{S\setminus J}},
 \end{aligned}                                                        \tag{1}
```

with a zero first part contributing zero. We give the derivation to fix the weights, including the initial value. Compare [CDM, Proposition 4.8](https://arxiv.org/pdf/2308.04015#page=24).

Choose the newest letter $h$ in the distinguished cycle of the product. Remove it from the two permutations, obtaining $b',w'$ on the old letters. To restore it in either permutation, make it fixed or multiply that permutation on the right by a transposition with $h$. Passing the first such transposition through $w'$ rewrites the product as

```math
b'w'(u\,h)(v\,h),
```

with one or both transpositions omitted in the fixed cases. Here $w'(u)$ is the actual insertion letter of the first permutation. Transitivity means that the two insertions connect all old orbits through $h$. Indeed in the bipartite incidence graph of black and white cycles one adds one edge between the indicated cycles, allowing a new vertex for a fixed point. This description also proves that the transitivity condition is sufficient.

Two fixed points occur only for a single letter, contributing $XY_0=\Delta/4$. With one insertion the predecessor of $h$ is prescribed, the old pair is connected and the two fixed-point weights give $X+Y_0=x$. With two equal insertion indices $u=v$ the product fixes $h$, and one may choose any old letter. This is the join sum at $a=1$.

Otherwise $u$ is the predecessor of $h$ in $\sigma$, and deleting $h$ in $\sigma$ leaves $b'w'(u\,v)$. A choice of $v$ in a different product cycle joins the two cycles in $b'w'$ and the old pair must be connected. There are $\nu_i$ choices in cycle $i$. A choice of $v\ne u$ in the same cycle splits it into two positive lengths of sum $a-1$, once for each ordered split, with the two pieces distinguished by their insertion letters. The old pair then cannot be connected. A connected pair on $d-1$ letters with $n+1$ product cycles has at most $d-n$ vertex cycles by Euler's formula, whereas both insertions preserve the total $d+2-n$. Thus there are two old components, with the insertion letters in different ones. Both are planar by the same count. The join and one-insertion cases likewise have genus zero. Distributing the labelled faces proves (1).

At $a=1$ with other faces present, (1) says that appending a unit face multiplies $C$ by the old total size. It suffices to drop all **undistinguished** unit faces, both before and after increasing $a$. Henceforth put

```math
k_i=\nu_i-1\ge1,\quad s=|I|,\quad m=a+1,\quad
 p=m+\sum_i k_i=d+1-s,\quad d=a+\sum_i \nu_i .
```

The distinguished part may still be one, and $I$ may be empty. The polynomials to compare in $x$ have degrees at most $p,p+1$ and both have the factors $x-1,x+1$.

## 2. A common operator

Use the Legendre polynomials and the auxiliary polynomials

```math
\sum_{j\ge0}P_j(y)z^j=(1-2yz+z^2)^{-1/2},\qquad
 F_j(y)=P_{j+1}(y)-yP_j(y)=\frac{(y^2-1)P_j'(y)}{j+1}.
```

Here $F_j'=jP_j$, and $((y^2-1)P_j')'=j(j+1)P_j$, by differentiating the series. The latter equation and integration by parts give orthogonality on $[-1,1]$ for distinct indices. As the degrees are consecutive with positive leading coefficients, each $P_j$ has $j$ simple roots in $(-1,1)$ by integrating against the product of its sign-changing factors. Rolle's theorem gives $j+1$ simple zeros for $F_j$ on $[-1,1]$ when $j\ge1$, including both endpoints.

Use commuting markers $q_i$ with $q_i^2=0$ and $q_S=\prod_{i\in S}q_i$. Uniquely by successive substitution define

```math
U=1+\sum_i q_i U^{\nu_i}P_{k_i}(Y),\qquad
 Y=x+\sum_i q_i U^{\nu_i}F_{k_i}(Y),\qquad
 T f=[q_I]U^m f(Y).                                                    \tag{2}
```

Write $G_j=C_{j,\nu}/\prod_{i\in I}\nu_i$. We claim

```math
\begin{aligned}
 2d\,G_a&=T F_a,\\
 2(p+1) G_{a+1}&=x\,T P_{a+1}-T P_a .
 \end{aligned}                                                        \tag{3}
```

The factor $x$ is outside $T$.

To prove this put

```math
A=\sum_{j\ge1,\ S\subseteq I} \frac{C_{j,\nu_S}}{\prod_{i\in S}\nu_i}z^{j+1}q_S,\qquad
 B=\sqrt{1-2YU z+U^2 z^2},\qquad h=\sum_i q_i z^{-k_i}.
```

Project Laurent series in $z$ by retaining the indicated powers. Then (1) becomes

```math
(1-xz)A=\Delta z^2/4+A^2+[hA]_{\ge2}.
```

The shift by one in $z^{j+1}$ ensures that the two series in a split give exactly the required power. Let $L=1-xz-h-2A$. Then

```math
[L^2]_{\ge2}=z^2,\qquad L=RB,\qquad R=[(1-h)/B]_{\le0}.                \tag{4}
```

Indeed the first identity follows by squaring and using the equation for $A$. The constant coefficient of $R$ is $1-\sum q_i U^{k_i}P_{k_i}(Y)=1/U$ by (2). Thus $[(RB)^2]_{\ge2}=z^2$. The nonpositive coefficients of $RB$ are those of $1-h$. Its linear coefficient is

```math
-YU+\sum_i q_i U^{\nu_i}P_{k_i+1}(Y)=-x,
```

again by (2). At zero markers both $L$ and $RB$ have constant term one and square $1-2xz+z^2$. If $L-RB$ first differs from zero at any positive marker degree, the corresponding difference of squares is that part times $2\sqrt{1-2xz+z^2}$. It has only powers at least two, so is zero. This proves (4). As $1/R$ has only nonpositive powers, multiplying a projected identity by it and projecting once more is legitimate.

For independent scalars $u,v$ near one set

```math
\mathcal A=u A(vz/u,\ (q_i v^{k_i}/u^{\nu_i})_i,\ x/v)
```

with arguments ordered as $z,(q_i),x$. This changes the equation to

```math
(u-xz)\mathcal A=(x^2-v^2)z^2/4+\mathcal A^2+[h\mathcal A]_{\ge2}.
```

Take partial derivatives at $u=v=1$. The projections onto powers at least two of
$L(2\mathcal A_u-1),L(2\mathcal A_x+z),2L\mathcal A_v$ are $0,0,-z^2$, respectively. Divide by $R$ as above and restore the constant and linear terms using $\mathcal A=O(z^2)$. This gives

```math
2\mathcal A_u=1+\frac{YU z-1}{B},\qquad
 2\mathcal A_x=\frac{z}{B}-z,\qquad
 2\mathcal A_v=-\frac{U z^2}{B}.
```

The first equality at $z^{a+1}q_I$ gives the first line of (3). At $z^{j+1}q_I$ the other two give

```math
\begin{aligned}
 2G_j'&=[q_I]U^j P_j(Y),\\
 2\left((j+1+\textstyle\sum_i k_i)G_j-xG_j'\right)
       &=-[q_I]U^j P_{j-1}(Y).
 \end{aligned}
```

Putting $j=a+1$ proves the second line of (3).

## 3. The reciprocal factorials

Write $A_i=P_{k_i}$, $B_i=F_{k_i}$ for $i\in I$ and use products such as $B_O=\prod_{i\in O}B_i$. Set $B_0=f$, $A_0=f'/m$ and

```math
b_0=m+1,\qquad b_i=\nu_i\quad(i\in I),\qquad I_0=I\cup\{0\}.
```

With $\partial=d/dx$ we have the identity

```math
\frac{Tf}{m\,d!}=
 \sum_{\ell\in I_0} b_\ell
 \sum_{J\subseteq I_0\setminus\{\ell\}}
 \frac{\partial^{|J|}}{(p+1+|J|)!}
       \left[B_\ell B_J A_{I_0\setminus(J\cup\{\ell\})}\right].
                                                                        \tag{5}
```

This identity holds for any polynomial $f$ with the integer $m$ fixed.

To check it substitute $v_i=q_i U^{\nu_i}$, so

```math
Y=x+b(Y),\quad b(y)=\sum_i v_i B_i(y),\qquad
 U=U(Y),\quad U(y)=1+\sum_i v_i A_i(y).
```

In this calculation the same letter $U$ with no argument refers to the value at $Y$. Set $E=\sum_i\nu_i v_i\partial_{v_i}$, $M(y)=1-b'(y)$ and $W(y)=\sum v_i A_i'(y)$. For every series $C$ in the square-zero markers,

```math
[q_I]C(q)=[v_I]C((v_i U^{-\nu_i})_i)\, U^{\sum_i\nu_i}(1-EU/U).
```

For a monomial $q_S$ with $S\ne I$, the right hand side is the $v_{I\setminus S}$ coefficient of $U^r-E(U^r)/r$ for $r=\sum_{i\notin S}\nu_i$, hence zero. For $S=I$ it is one.

Because $B_i'=k_i A_i$ and $\nu_i B_i=(y^2-1)A_i'$, we have

```math
M(Y)EY=(Y^2-1)W(Y),\qquad U-EU=M(Y)-W(Y)EY.
```

Consequently

```math
Tf=[v_I]\frac{D(Y)}{M(Y)},\quad
 D(y)=f(y)U(y)^d\left(M(y)^2-(y^2-1)W(y)^2\right).
```

Now

```math
D(Y)/M(Y)=\sum_{j=0}^s \partial^j\left[D(x)b(x)^j\right]/j!.
```

Indeed expand $D(x+z)/(z-b(x+z))$ geometrically in $b(x+z)/z$ and take the coefficient of $z^{-1}$. Factoring its denominator as $(z-(Y-x))$ times a unit whose value at $z=Y-x$ is $M(Y)$ gives the same coefficient on expanding in $(Y-x)/z$.

Put $O\subseteq I$, $J'=I\setminus O$, $j=|O|$, $l=|J'|$ and
$h_0=d-l+1-\sum_{i\in J'}k_i=m+\sum_{i\in O}\nu_i$. Extraction gives

```math
\frac{Tf}{d!}=\sum_{O\subseteq I}\frac{
 \partial^j\!\left[
 f B_O\{h_0(h_0+1)A_{J'}-(\Delta A_{J'}')'\}
 \right]}{(p+1+j)!}.                                                  \tag{6}
```

In detail, $[v_O] b^j=j!B_O$. In $U^d M^2$, extracting $v_{J'}$ and dividing by $d!/(d-l+2)!$ gives $A_{J'}$ times

```math
(d-l+2)(d-l+1)-2(d-l+2)\sum_{i\in J'} k_i
 +\sum_{\substack{i,h\in J'\\i\ne h}}k_i k_h
 =h_0(h_0+1)-\sum_{i\in J'}k_i(k_i+1).
```

The last sum combines with the cross derivatives from $-\Delta W^2$ to give $-(\Delta A_{J'}')'$, using the Legendre equation. Here $d-l+2=p+1+j$.

Finally write $Z_{J'}=\Delta A_{J'}'=\sum_{i\in J'}\nu_i B_i A_{J'\setminus\{i\}}$. Replace $-fB_O Z_{J'}'$ by

```math
-\partial(f B_O Z_{J'})+f' B_O Z_{J'}+ f B_O' Z_{J'}.
```

For each resulting $O$, the first term moves an index into $O$, giving coefficient $-(p+1+j)\sum_{i\in O}\nu_i$ on $fB_O A_{J'}$ relative to the denominator in (6). The last exchanges a differentiated index of $O$ with one in $J'$, giving $(\sum_{i\in J'}k_i)\sum_{i\in O}\nu_i$. Together with $h_0(h_0+1)$ these give $m(h_0+1)$. After dividing by $m$, the part $m+1$ comes from $\ell=0$ in (5), the part $\sum_{i\in O}\nu_i$ from $\ell\ne0$ and $0\in J$, and the $f'$ term from $\ell\ne0$ and $0\notin J$. This proves (5).

## 4. A contraction with reciprocal factorials

A polynomial is stable if it is nonzero whenever all variables have positive imaginary part. We call it real stable when its coefficients are real. The following form of differential substitution will also allow us to separate multiple roots.

**Contraction lemma.** Suppose $\sum_{j=0}^r (-w)^j H_j(\mathbf z)$ is real stable. Let $D=\sum_v\partial_{z_v}$. If the polynomial $\sum_{j=0}^r\binom rj c_j u^j$ has positive constant term and $r$ negative real roots, then

```math
\sum_{j=0}^r c_j D^j H_j(\mathbf z)                  \tag{7}
```

is real stable or zero. For every integer $h\ge0$ the multipliers $c_j=1/(h+j)!$ satisfy this criterion with distinct roots, so all sufficiently small real perturbations of these multipliers also satisfy it.

**Proof.** First polarize $w$ into $r$ slots. This replaces $w^j$ by $e_j(w_1,\ldots,w_r)/\binom rj$ for the elementary symmetric polynomial $e_j$. To check stability, split off one slot $u$ from a polynomial $P(w)$ of degree at most $l$ by forming $P+(u-w)P'/l$. With the other arguments in the open upper half-plane, $S=P'/P$ is a sum of at most $l$ reciprocals $1/(w-\xi)$ with $\operatorname{Im}\xi\le0$. For nonconstant $P$, Cauchy–Schwarz gives $-\operatorname{Im}S\ge(\operatorname{Im}w)|S|^2/l>0$. Thus $u=w-l/S$ lies outside the open upper half-plane. The constant case is immediate. Repeating with $l=r,r-1,\ldots,1$ gives the stated polarization, as is seen on monomials by separating the choices using the new slot.

Factor $\sum\binom rj c_j u^j=c_0\prod_i(1+\gamma_i u)$ with $\gamma_i>0$. In the polarized polynomial scale $w_i$ by $\gamma_i$. Now replace each slot in turn by $-D$, acting only on the coefficients. Indeed if $g+w_i f$ is stable and $f\not\equiv0$, then $f$ is stable by taking $w_i=iM$, dividing by $iM$ and letting $M\to\infty$. We use here the closure of stability under limits of bounded degree up to an identically zero limit, which follows from the one-variable limit theorem on a complex line through any putative zero. At upper half-plane arguments $\operatorname{Im}(g/f)\ge0$ and $\operatorname{Im}(Df/f)\le0$. The latter follows from the logarithmic derivative on simultaneously translating the $z_v$ by one variable. The holomorphic quotient $(g-Df)/f$ thus has nonnegative imaginary part, so cannot vanish at an interior point unless identically zero, by the open mapping theorem on lines. If $f\equiv0$ nothing changes. These substitutions give (7) after multiplication by $c_0$.

For the factorials, the polynomial at $u=-x$ is a positive constant times

```math
x^{-h}e^x \frac{d^r}{dx^r}\left(e^{-x}x^{r+h}\right),
```

by the product rule. Integrating by parts $r$ times proves orthogonality to powers of degree below $r$ for the positive weight $x^h e^{-x}$ on $(0,\infty)$. All boundary terms vanish. Thus it has $r$ distinct positive roots, again by integration against the sign-changing factors. Disjoint open intervals bracketing these roots still bracket them after small real perturbations. This proves the lemma. $\square$

## 5. Strictness even with coincident input roots

Take $f$ of degree $m$. Give every root of every $B_i$ a distinct slot $v$, writing its value as $\xi_v$. There are $N=p+s$ slots. For the block of $B_i$ set

```math
Q_i=\prod_{v\in i} z_v,\quad
 L_i=\frac1{h_i}\sum_{v\in i}\frac{Q_i}{z_v},\qquad
 h_0=m,\quad h_i=k_i\ (i\in I).
```

Here the block constants $h_i$ are local to this section. In (5) these are the monic-factor versions of $B_i$ and $A_i$, respectively, evaluated at $z_v=x-\xi_v$. Define $H_j$ and $R$ by

```math
\sum_{j=0}^s(-w)^j H_j=
        \sum_{\ell\in I_0} b_\ell Q_\ell
                         \prod_{i\ne\ell}(L_i-w Q_i),\qquad
 R=\sum_{j=0}^s \frac{D^j H_j}{(p+1+j)!}.                            \tag{8}
```

The first polynomial is real stable. Divide by $\prod Q_i$ and factor out $\prod_i(L_i/Q_i-w)$. Every factor in the latter product has strictly negative imaginary part and the remaining sum $\sum b_\ell/(L_\ell/Q_\ell-w)$ has strictly positive imaginary part. By the lemma $R$ is real stable. Indeed it is multiaffine, homogeneous of degree $p$, with all squarefree coefficients of degree $p$ positive since $H_s=(\sum b_i)\prod Q_i$ and each term adds nonnegative coefficients. Equation (5) says precisely

```math
Tf(x)=m\,d!\left(\prod_i\operatorname{lc}B_i\right)
                          R((x-\xi_v)_v),                              \tag{9}
```

since differentiation after applying the shifts is $D$ before them.

For arbitrary real shifts let $R_0(x)=R((x-\xi_u)_u)$, $R_v(x)=(\partial_{z_v} R)((x-\xi_u)_u)$. These are nonzero real-rooted polynomials, the latter by taking a leading coefficient in one slot as in the lemma.

**Multiplicity claim.** If $R_0$ has a multiple root $r$, then at least $s+2$ slots equal $r$ in value. For a multiple root of $R_v$, at least $s+2$ slots other than $v$ equal $r$.

For the proof let $\mathcal L$ denote either of the two operations on $R$ giving $R_0$ or $R_v$. If $P+\epsilon Q$ is real-rooted for all sufficiently small real $\epsilon$ of both signs and $P$ has a multiple root $r$, then $Q(r)=0$. Otherwise, for multiplicity $l\ge2$, rescaling $x=r+|\epsilon|^{1/l}z$ and dividing by $|\epsilon|$ gives the two limits $cz^l\pm Q(r)$ with $c\ne0$ real. At least one has a nonreal root, impossible by continuity.

Apply this observation at the given multiple root of $\mathcal L(R)$. Perturb the last multiplier in (8), using the lemma at degree $s$. We get

```math
\mathcal L(D^s H_s)(r)=0 .
```

For a second perturbation multiply the first polynomial in (8) by $1-\epsilon w$, which preserves stability for every real $\epsilon$. Apply the lemma at degree $s+1$ with the original factorial multipliers through index $s$ and vary just $c_{s+1}$ near $1/(p+s+2)!$. The constant term in $\epsilon$ is still $R$ and the direction is

```math
\sum_{j=0}^s c_{j+1}D^{j+1} H_j.
```

Subtracting the vanishings for two choices of the last multiplier gives
$\mathcal L(D^{s+1}H_s)(r)=0$. These are consecutive derivatives of order $s,s+1$ of a nonzero multiple of $\prod_u(x-\xi_u)$, with slot $v$ omitted in the second application of $\mathcal L$. A multiple root of the derivative of a real-rooted polynomial must come from a root of multiplicity one higher, by Rolle's theorem and the degree count. Iterating proves the claim.

In particular for a zero $r$ of $R_0$ with at most $s+1$ coincident slots there, we have $R_0'(r)\ne0$ and

```math
R_v(r)/R_0'(r)\ge0.                            \tag{10}
```

For nonzero numerator this follows from the stability of $R_0(x)+w R_v(x)$, obtained by adding $w$ to slot $v$, and evaluating $-R_0(x)/R_v(x)$ at $x=r+i\epsilon$ with $\epsilon>0$ small. If at most $s$ slots coincide at $r$ and $R_v(r)=0$, the claim gives $R_v'(r)\ne0$. Changing $\xi_v$ by $R_0'(r)/R_v'(r)$ introduces a multiple root at $r$ with at most $s+1$ coincident slots, contradicting the claim. Thus in this case every inequality in (10) is strict. When exactly $s+1$ slots coincide, it is strict precisely for those slots. Indeed after differentiating in any such slot, the only surviving product omits all $s$ other coincident slots, and its coefficient is positive.

## 6. Adjacent face lengths

Use $f=F_a$. Each block has simple real roots in $[-1,1]$, with both endpoints present. There are $s+1$ blocks. No value occurs in more than $s+1$ slots. Hence $R_0$ has $p$ simple real roots. Outside $[-1,1]$ every monomial has the same nonzero sign. At either endpoint $s+1$ slots vanish and a monomial omits only $s$ slots, so both endpoints occur as roots. By (3) and (9) this proves the same statements for $G_a$ and shows its leading coefficient is positive. Applying the result at $a+1$ gives the analogous statements with degree $p+1$ for $G_{a+1}$.

At any interior root $r$ of $G_a$, interpolation in the input variable $y$ gives

```math
rP_{a+1}(y)-P_a(y)
      =c_r f(y)-\sum_{v\in 0}\frac{1-r\xi_v}{a}\frac{f(y)}{y-\xi_v}.     \tag{11}
```

Here $v\in 0$ denotes the distinguished block. Indeed choose $c_r$ to cancel the leading term. At each root $\xi_v$ of $f$ we have $P_{a+1}(\xi_v)=\xi_v P_a(\xi_v)$ and $f'(\xi_v)=a P_a(\xi_v)$. This proves (11) by the degree bound. At fixed leading coefficient, varying just this one labelled input root in (9) gives

```math
T\!\left[\frac{f(y)}{y-\xi_v}\right]\!(x)
        =m\,d!\left(\prod_i\operatorname{lc}B_i\right)R_v(x).
```

The two minus signs cancel and the markers in (2) are independent of $f$. Applying $T$ to (11) at $x=r$ and using (3) gives

```math
\frac{(p+1)G_{a+1}(r)}{d\,G_a'(r)}
                  =-\sum_{v\in 0}\frac{1-r\xi_v}{a}
                                    \frac{R_v(r)}{R_0'(r)}<0.
```

All the weights are positive. At least one ratio is strictly positive by (10), since if $s+1$ slots coincide at $r$, exactly one of them belongs to the distinguished block.

Divide both $G$'s by $x^2-1$. At each root of the smaller polynomial the ratio of the larger one to the derivative of the smaller one is unchanged. Since the leading coefficients are positive, these signs force one root in each interior gap and one on each exterior side. When $p=2$ the comparison is simply constant versus linear. All these roots lie in $(-1,1)$. The increasing map $t=(x-1)/(x+1)$ sends this open interval to the negative axis. The simple endpoint $x=1$ gives a simple root at zero and $x=-1$ accounts for the drop by one from the homogenizing degree. Restoring unit faces only multiplies by positive constants. This proves the theorem. $\square$

As a normalization check, take $(a,\nu)=(2,2)$. Here $U=1+qx$, $Y=x+q\Delta/2$ and $Tf=3xf+\Delta f'/2$. Thus $TF_2=\Delta(9x^2-1)/2$, $G_2=\Delta(9x^2-1)/16$ and the fixed-permutation polynomial is $4D_{(2,2)}=4t+10t^2+4t^3$. The two nonzero roots are $-2$ and $-1/2$.
