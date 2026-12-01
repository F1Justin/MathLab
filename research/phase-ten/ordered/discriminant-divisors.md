# Forced negative factors and a count of the possible Gamma collisions

Write $\beta=1/\kappa$, $j\ge2$, $d=\lfloor n/j\rfloor\ge2$, and $D(\beta)=\operatorname{disc}_t R_{n,j}(t;\beta)$. Each partition into $b$ blocks contributes $W_b(\beta)t^k$, where $W_b=\prod_{i=0}^{b-1}(1+i\beta)$ and $k$ is the number of blocks of size at least $j$.

**Theorem.** $D$ has exact degree
\[
 L=(d-1)[2(n-1)-(j-1)d].
\]
In $\mathbb Z[\beta]$ it is divisible by
\[
 F_d(\beta)=\prod_{m=1}^{d-2}(1+m\beta)^{d-m-1}.
\]
All positive critical parameters, counted with their discriminant multiplicities, are consequently bounded in number by $L-\binom{d-1}{2}$. The positive real-rooted set has at most $1+\lfloor (L-\binom{d-1}{2})/2\rfloor$ connected components, including any isolated points.

Every term $[t^k]R$ has degree at most $n-1-(j-1)k$ in $\beta$. To attain this degree its $k$ large blocks must have exactly $j$ elements and all remaining blocks must be singletons. The limit of $\beta^{1-n}R(j!\beta^{j-1}x;\beta)$ is the circle tiling polynomial multiplied by $(n-1)!$; its roots are simple by the elementary circle recurrence. The discriminant changes by $a^{2d-2}b^{d(d-1)}$ for $P(x)\mapsto aP(bx)$. Its nonzero circle limit gives the stated exact degree. [Circle limit and strict interlacing](../../phase-nine/ordered/strong-mixing.md)

At $\beta_m=-1/m$ the weight $W_b$ vanishes above $m$ blocks, and is strictly positive through $m$. For $1\le m<d$ the specialized row $Q_m(t)$ has degree exactly $m$: one can partition the labels into $m$ blocks of size at least $j$. Its leading coefficient $A_m$ is positive. Projectively $d-m$ roots meet at infinity. The order of the discriminant at this parameter is at least $d-m-1$ by the following local formula. The factors are pairwise coprime over $\mathbb Q$ and primitive over $\mathbb Z$, so their product divides $D$ integrally.

## The local coefficient and the escaping roots

For a degree-$d$ polynomial analytic in a real or complex parameter $\epsilon$, suppose the central polynomial $q$ has degree $m\ge1$ with leading coefficient $A$, and write $\ell=d-m$. Put $C=\partial_\epsilon[t^d]R(0)$. With $\operatorname{disc}_1=1$,
\[
 D(\epsilon)=(-1)^{\ell(\ell-1)/2}\ell^\ell
 A^{\ell+1}C^{\ell-1}\operatorname{disc}_m(q)\,\epsilon^{\ell-1}
       +O(\epsilon^\ell).                                      \tag{1}
\]
For $C\ne0$ and simple $q$, its $m$ finite roots tend to those of $q$. In $t=\epsilon^{-1/\ell}z$ the $\ell$ other scaled roots tend to the distinct solutions of $z^\ell=-A/C$: multiply the polynomial by $\epsilon^{m/\ell}$ and use continuity at each simple nonzero limiting root. In the Vandermonde product the large-large differences contribute the discriminant of $z^\ell+A/C$ times $\epsilon^{-(\ell-1)}$. The mixed differences contribute $(A/C)^{2m}\epsilon^{-2m}$, the finite differences contribute $\operatorname{disc}_m(q)/A^{2m-2}$, and the leading coefficient contributes $(C\epsilon)^{2d-2}$. This proves (1) on the dense set of jets with $C\ne0$ and squarefree $q$. The coefficients through order $\ell-1$ are polynomial functions of the Taylor coefficients through that same order (and of $C$ for $\ell=1$). Polynomial continuity extends (1) to every such row. A collision of $\ell=1$ imposes no discriminant zero.

For the component count, between two consecutive all-real components there is a nonempty interval of nonreal rows with two critical endpoints. At a shared endpoint of two such gaps the intermediate real component is an isolated point and the discriminant zero has multiplicity at least two. Indeed a simple discriminant zero of a fixed-degree real family with nonvanishing leading coefficient has exactly one double root, unfolding to two real roots on one side if the central polynomial is real-rooted. To see this, use local monic clusters around the distinct central roots. Distinct clusters have nonzero pairwise resultant. A cluster of size $s$ contributes order at least $s-1$ by the same Vandermonde scaling (or (1) after reversing about its root). A single cluster of size two with a simple discriminant has real quadratic coefficients and its discriminant changes sign. Positive $\beta$ never cancels the leading term of the full row. Thus the two gap boundaries per extra component can be charged with multiplicity to the positive discriminant roots.

## A genuinely stronger factor on resonant rows

If $n=jd$, the leading $t$-coefficient is $cW_d$ with $c=n!/((j!)^d d!)$. Its derivative is nonzero at every $\beta_m$ with $m<d$. If $n=jd+1$, the leading coefficient is
\[
 cW_d(\beta)\big(1+d/(j+1)+d\beta\big),
 \qquad c=n!/((j!)^d d!).
\]
The $d$ large blocks are all $j$-sets with a single additional singleton, or one of them has size $j+1$. Their weights are respectively $W_{d+1}$ and $W_d$, giving the formula. When $m=d(j+1)/(d+j+1)$ is an integer with $m\le d-2$, (1) gives at least one extra factor $1+m\beta$. This occurs in infinitely many rows, for example $j=2m-1$, $d=2m$, $n=jd+1$, $m\ge2$. At any nonresonant $\beta_m$ in either residue class the $\ell$ escaping roots obey the preceding power law even if some finite roots coincide.

For $m=1$ the specialized row is $t$. For $m=2<d$ it is $a t+b t^2$ with $a,b>0$, since at least one large block is necessary and both counts occur. Thus the forced multiplicity is exact in these two cases whenever the leading coefficient derivative does not vanish. The negative parameters here remove nonphysical roots of the discriminant before counting possible positive shape transitions. The resulting upper bound leaves open the growth rate of the number of actual positive collisions.


For every fixed $j,m$, the forced order $d-m-1$ is **exact for every sufficiently large rank**, over all residues modulo $j$. The finite $m$-box row has one zero at the origin and $m-1$ simple negative zeros at exponentially separated scales. In each residue the remaining derivative condition reduces to a nonzero polynomial in $d$. [Independent proof and the exact multiplicities](../verification/gamma-divisors-review.md)

The [integer checker](check_discriminant_divisors.py) reconstructs $D$ in the falling-factorial basis from integer resultants, tests it at an extra integer, and divides out the negative factors exactly. For $2\le j\le5$ and $4\le d\le6$ all 42 rows have a residual polynomial with positive constant and no coefficient sign change. The circle limit therefore implies $d$ simple negative zeros of each original row for all positive Gamma shapes and also at the ordinary endpoint. All three extra negative multiplicities found in this rectangle occur at residue-one resonances: $(n,j,m)=(13,2,2),(13,3,2),(31,5,3)$. [Exact certificates](../verification/gamma-divisors.json)
