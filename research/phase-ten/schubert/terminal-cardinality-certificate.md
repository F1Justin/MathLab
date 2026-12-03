# Certifying an entire terminal law one cardinality at a time

A terminal family $\mathcal A$ on $[d]$ is defined by nested prefix capacities, numbered from the latest physical row backwards. Its effective prefix ranks start at zero and have increments zero or one. Indeed the maximal feasible cardinality at prefix $i$ is $\min(c_i,1+r_{i-1})$ because the capacities are nondecreasing. Replacing each $c_i$ by $r_i$ leaves the family unchanged. Thus all possible terminal families of length $d$ appear among the $2^d$ binary rank words.

Let $k=\max_{D\in\mathcal A}|D|$, $a_e=|\{D\in\mathcal A:|D|=e\}|$. For every pivotal pair $(D,\ell)$ of cardinality $|D|=e$ as in the [influence formula](terminal-girth.md), compute
\[
 (R_{\ell,D},G_{\ell,D})=\left(\Re(a^\ell F_{\ell,D_{<\ell}}),
                        \frac{\Im(a^\ell F_{\ell,D_{<\ell}})}{ru}\right),
 \qquad a=r+iu,\quad x=r^2,\quad u^2=1-x .
\]
Write $R_e,G_e$ for their sums and extend $a_e,R_e,G_e$ by zero outside $0\le e\le k$. These are real polynomials in $x$ with degrees at most $d,d-1$, respectively, for the two sums: each $a^\ell F_{\ell,D_{<\ell}}$ is a polynomial in $a^2$ of degree at most $\ell$, and $a^2$ has real part $2x-1$. The first-cut expansion for this computation is the one in the [free-prefix identity](terminal-pivotal-prefix.md).

For $e=0,\dots,k+1$ set
\[
 W_e=4(a_e+a_{e-1})+4R_{e-1}-(1-x)(G_e+2G_{e-1}).
\]
Sufficient univariate sign tests on $0\le x\le1$ are
\[
 \begin{gathered}
 G_e(x)\ge0\quad(0\le e\le k),\qquad W_e(x)\ge0\quad(0\le e\le k+1),\\
                        W_0(x)>0,\qquad W_{k+1}(x)>0.                  \tag{1}
 \end{gathered}
\]
They imply strict positivity of all four mixed groups on the full joint range of spectral angle and positive limiting density. Together with the [common dilute theorem](dilute-mixed-terminal-heights.md), each family satisfying (1) has all four present true-node signs with an existential common rank threshold.

Indeed use the odds variable $s=\tau/(1-\tau)$ and $B(s)=\sum_{e=0}^k a_e s^e>0$. The influence expansion of the mixture has real part $1+\tau\sum R_e s^e/B$ and normalized imaginary part $\tau \sum G_e s^e/B$. The latter is nonnegative. Applying $\Re T\ge -(1+\tau)(1-x)J/(4\tau)$ to its product with any of the four full mask factors gives a numerator bounded below by
\[
                    J\frac{\sum_{e=0}^{k+1}W_e(x)s^e}{4(1+s)B(s)} .
\]
The first strict coefficient handles every finite $s$ and the last yields a strict limit at $s=\infty$, in agreement with uniform conditioning on maximal admitted terminal sets. Every continuous angle on the compact segment is included. Failure of a layer test by itself leaves open the sign of the original group.

The [exact rational checker](check_terminal_profiles.py) constructs all constrained angular excursions using the normalized Jacobi recurrence and first-cut recursion at $d+1$ rational $x$-values. It recovers the unique Bernstein polynomial of degree at most $d$ via forward differences, with the endpoint rank word and cardinality kept separately. A nonnegative Bernstein vector proves the weak inequalities; for the two strict curves it also requires both endpoint values positive on every accepted cell. The midpoint subdivision is exact by de Casteljau. A reported failing layer is an obstruction to this certificate at the permitted subdivision depth. The code supports finite word intervals for separate worker batches.

## Arbitrary mixtures of the nine longest heights

There exists a rank $N$ such that for every $n\ge N$, every multiset of long physical columns whose heights lie in $[n-9,n-1]$, every $p,q\ge0$ short columns of heights 1 and 2, and every finite nonnegative column weighting, the whole board polynomial has $n$ simple negative roots. There is no bound on the number of physical columns or on the number selected except the board capacity. The same single $N$ works for all these choices.

Every feasible selected list has a terminal law of length eight. Its effective rank word is one of the 256 words at $d=8$, including rank-zero and full-rank words. All four present groups have the strict signs by (1) for positive limiting density and the common dilute theorem at density tending to zero. If a common $N$ failed, a sequence of counterexamples with increasing ranks would have a subsequence with one fixed terminal word and a limiting selection density. The corresponding argument gives strict signs on that subsequence. Summing the selected groups with their nonnegative column weights and applying the existing Jacobi interlacer gives the full simple-root conclusion.

The exact returns include every word for $d=4,5$ (16 and 32), then for $d=6,7,8$ (64, 128, 256). All required weak and strict signs passed. The first two runs used at most one dyadic subdivision and 113 and 260 accepted Bernstein cells in total, respectively. The last three ran in 0.1511, 0.3163, and 0.9268 seconds on the guarded Kanako worker. These finite algebraic certificates leave the transfer rank $N$ existential. [Ranks four and five](../verification/terminal-profiles-4-5.json) · [Ranks six through eight](../verification/terminal-profiles-6-8.json)
