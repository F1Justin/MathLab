# Disconnected real-rooted shapes in row 18421

Let $\mathcal H_{n,j}$ be the set of positive real $\kappa$ for which the whole Gamma row $R_{n,j}^{(\kappa)}$ has only real zeros. Then **$\mathcal H_{18421,9}$ is disconnected**. It contains the two explicit half-lines
\[
 (0,2^{-4032}]\quad\hbox{and}\quad
 [2^{3252},\infty)
\]
and is disjoint from the closed intermediate interval
\[
 \left[\frac{2000000000000}{1000001},
       \frac{2000000000000}{999999}\right].
\]
The roots on the two half-lines are all simple and negative. In particular the proposed single-interval shape law fails for the Gamma family. At least two distinct positive parameters bound the excluded component that contains $\kappa=2000000$. At either finite boundary, all roots are real and at least one is repeated. This theorem concerns the row directly adjacent to the original unordered counterexample.

**The intermediate interval.** Write $x=20000000/\kappa$. At $t=-9729/20000$ and $999999/100000\le x\le1000001/100000$, the following strict inequalities hold for $P=R_{18421,9}^{(\kappa)}$:
\[
 P(t)>0,\quad P''(t)>0,\quad
 \frac{P'(t)^2}{P(t)P''(t)}<0.000834792429<1.
\]
The [integer verifier](certify_neighbour_gap.py) uses the [Fourier construction](gamma-collisions.md) with index $18421$ in the Fourier phase, $e^{-2285}9^{18421}/18421!$ as a common positive normalization and $v=10000(t+9729/20000)$. Its three interval enclosures are in [the exact run record](neighbour-gap.json). At contour radius nine, the exponent change relative to the pruning baseline is bounded by
\[
 4500\big(|-9729/20000-b_0|+10^{-4}\big)
  +11\cdot6100^2/\big(2(A-11\cdot6100)\big)<30.
\]
Thus the $-160$ pruning threshold gives error below $2^{-120}$ including the two mark derivatives. The radius-ten alias bound improves as the row index increases by one. A real-rooted polynomial obeys $(P')^2-PP''\ge0$, so the strict reverse sign rules out real-rootedness throughout the interval.

**A uniform relative estimate at small shapes.** Use the scaled row $S_n(\kappa,t)$ from [the circle limit](strong-mixing.md). For every $n\ge1$, every $j\ge2$, and $0\le\kappa n^2\le1/2$, the coefficientwise inequalities are
\[
 0\ \le_{\mathrm{coeff}}\ S_n(\kappa,t)-S_n(0,t)
 \ \le_{\mathrm{coeff}}\ 8\kappa n^2 S_n(0,t).
 \tag{1}
\]
Fix a mark count $k$. A skeleton consists of $k$ disjoint $j$-element blocks and singletons, with $b_0=n-(j-1)k$ blocks in total. Every partition with $k$ marked blocks can be obtained from such a skeleton in $h=b_0-b$ binary merges, where $b$ is its block count. To find a skeleton, retain $j$ labels in each large block and split every remaining label into a singleton. From any given skeleton at most $n^{2h}$ different ordered merge histories of length $h$ are possible. Overcounting the resulting partitions gives an upper bound. Their individual scaled weights divided by the weight $(j!)^k(b_0-1)!$ of one skeleton satisfy
\[
 \kappa^h \frac{(b-1)!}{(b_0-1)!}
             \prod_{i=1}^{b-1}(1+\kappa/i)\le \kappa^h e^{\kappa n}.
\]
Writing $w=\kappa n^2$, summation in $h$ bounds the ratio of each coefficient to its circle-limit value by $e^{\kappa n}/(1-w)\le(1-w)^{-2}$. It is at least one by the surviving skeletons. For $w\le1/2$, $(1-w)^{-2}-1\le8w$, proving (1). This estimate is uniform in the cutoff.

At each of 2045 finite real separators of the circle polynomial $C_n=S_n(0,\cdot)/(n-1)!$, the [strong-shape checker](certify_circle_perturbation.py) verifies
\[
 2^{4032}|C_n(-r)|>8n^2 C_n(r)
\]
for both $n=18420$ and $18421$ at $j=9$. The binomial formula constructs every circle coefficient exactly. Original-row signs and inequalities use directed Arb arithmetic. Bound (1) preserves all these signs for every $0<\kappa\le2^{-4032}$, giving all 2046 distinct negative roots in each of these rows. The two run records are [18420](circle-18420.json) and [18421](circle-neighbour.json).

The same argument improves the explicit bound for an entire strict-interlacing window without evaluating any probes. Let $D=\lfloor M/j\rfloor\ge1$ and $K=D2^M$. Every coefficient of $C_n$, $n\le M$, is at most $2^M$ by the circular subset-of-starts interpretation. Hence the Sylvester entries for two rows, or a row and its derivative, have magnitude at most $K$. Normalize perturbed rows by $(n-1)!$ so their values at zero shape are the integer $C_n$. Each nonzero entry changes by a relative amount at most $\epsilon=8\kappa M^2$ by (1), and zero entries stay zero. The determinant differs from its nonzero integer circle value by at most
\[
 \big((1+\epsilon)^{2D}-1\big)(2D)!\,K^{2D}\le 4D\epsilon(2D)!\,K^{2D}
\]
if $2D\epsilon\le1/2$. Therefore every row and shift in the [strict circle window](strong-mixing.md) retains its simplicity and orientation for
\[
 0<\kappa\le\big(64DM^2(2D)!(D2^M)^{2D}\big)^{-1}.
\]
For instance $M=18429,j=9$ allows all $\kappa\le2^{-75542535}$ simultaneously. The individual row estimate above is much sharper still.

**Certified large-shape half-line.** Let $P(t)=U(0,t)$ denote the unordered polynomial, and let $r>0$ be one of the 2045 certified dyadic probes. For $u=1/\kappa\ge0$ with $un(n-1)\le1$, the weight of a partition with $b$ blocks satisfies
\[
 0\le\prod_{h=1}^{b-1}(1+hu)-1
 \le e^{un(n-1)/2}-1\le un(n-1).
\]
The last bound follows from $e^s\le1/(1-s)$ for $0\le s<1$ and $s\le1/2$. The original coefficients are nonnegative, so
\[
 |U(u,-r)-P(-r)|\le un(n-1)P(r).
\]
The [endpoint replay](replay_ordinary_endpoint.py) certifies using directed Arb evaluations on the untransformed row that $2^{3252}|P(-r)|>n(n-1)P(r)$ at every probe. Therefore each alternating sign survives simultaneously for all $\kappa\ge2^{3252}$. The positive constant and leading coefficients preserve the endpoint signs, so all 2046 roots remain simple and negative throughout this half-line.

**General large-shape bound.** Put $n=18421,\ j=9,\ D=\lfloor n/j\rfloor=2046,\ u=1/\kappa$. The coefficient polynomial
\[
 U(u,t)=\sum_{\pi}t^{k_j(\pi)}
             \prod_{i=1}^{b(\pi)-1}(1+i u)
\]
has nonnegative integer coefficients in both variables and equals the Gamma row. At $u=0$ it is the original unordered polynomial. Its 2046 distinct negative roots are established by the [unordered partition theorem](../../../papers/editions/large-blocks/large-blocks.tex). The [standalone endpoint replay](replay_ordinary_endpoint.py) also verified a strict sign change in each of 2046 disjoint original-row intervals. Its [recorded output](ordinary-neighbour.json) uses 2045 finite dyadic probes, zero and the leading sign at negative infinity. Its leading and constant coefficients stay strictly positive for $u\ge0$.

Set $T=2^{n}n!$. The coefficient 1-norm of $U$ equals $U(1,1)=\sum_\pi b(\pi)!\le T$. Sorting the elements of every block of an ordered partition gives a permutation and a choice of cuts among its successive positions, an injective description. The derivative $U_t$ has coefficient 1-norm at most $DT\le nT$. Let $F(u)=\mathrm{Res}_t(U,U_t)$. The Sylvester determinant has at most $(2D)!$ products of at most $2D$ factors, so $\|F\|_1\le(2D)!(nT)^{2D}$. The simple roots at $u=0$ imply $F(0)$ is a nonzero integer. With $L=\lceil\log_2 n\rceil$ choose
\[
 E=1+2D\big(\lceil\log_2(2D)\rceil+L+n(1+L)\big)=1206170197.
\]
The bounds $(2D)!\le(2D)^{2D}$ and $n!\le n^n$ imply $2^{-E}\|F\|_1\le1/2$. For $0\le u\le2^{-E}$ it follows that $|F(u)-F(0)|\le1/2$. There is no multiple root on this closed interval. Root continuity with fixed degree, positive leading and constant coefficients now gives $D$ distinct negative roots throughout. The same large-shape argument applies to any fixed ordinary row with simple roots and the analogous explicit bound for that row.

**Boundaries.** Polynomials here have fixed degree, and coefficients depend continuously on the positive shape. The real-rooted locus is closed relative to the positive axis, and simplicity makes its interior open at each all-simple real-rooted point. The component of the complement containing the excluded interval lies between the two included half-lines. Its distinct endpoints therefore belong to $\mathcal H_{18421,9}$ and each is a multiple-root parameter. All coefficients are positive, excluding a nonnegative root. The number of other components and the exact two boundary values are open.

For the unordered endpoint, the phase-four verifier regenerates the polynomial from its labeled recurrence and tests root counts after signed Graeffe squaring. The actual replay returned `18421 2046 0 10` (row, real roots, nonreal roots, Graeffe stage). Its source is `research/phase-four/partitions/nine/neighbours.py` in the phase-four worktree. A fresh check with the archived published recurrence and python-flint is available as `python3 -B replay_ordinary_endpoint.py --output ordinary-neighbour.json`. Run `python3 -B certify_circle_perturbation.py --output circle-neighbour.json` for the small-shape endpoint and change the row argument to 18420 for the neighboring sample. The intermediate Gamma interval can be replayed from this directory with `python3 -B certify_neighbour_gap.py --output neighbour-gap.json`; it has no external dependencies.
