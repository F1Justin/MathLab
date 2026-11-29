# An exact threshold for separating residue classes of all divisors

29 November 2026

For $N=\prod_{i=1}^k p_i^{a_i}>1$, choose one residue $r_d\bmod d$ for every divisor $d>1$ of $N$. Call a choice **exclusive** if every two classes whose moduli have a common prime divisor are disjoint. Write $u(N)$ for the smallest number of residues modulo $N$ missed when each $r_d$ ranges independently over *all* residues modulo $d$.

**Theorem.** An exclusive choice exists if and only if

$$
 p_i\ge k\quad\text{for every }i,\qquad a_i=1\quad\text{whenever }p_i=k.
$$

Under this condition put $X_i=\sum_{e=1}^{a_i}p_i^{-e}$, and let $b_h=\sum_{\pi}(-1)^{|\pi|}$, over set partitions of an $h$-set, with $b_0=1$. Then

$$
       \frac{u(N)}N=\sum_{I\subseteq[k]}b_{|I|}\prod_{i\in I}X_i .
$$

The residue prescription below attains the minimum and works with arbitrarily large exponents. For all odd $p,q$ distinct this gives $u(p^a q^b)=p^a q^b(1-X_p-X_q)$. For three distinct odd primes,
$u(pqr)=pqr-pq-pr-qr+1$.

## Prefixes and cycles

Identify each prime-power coordinate with its base-$p_i$ digits, least significant first. The residue for modulus $p_i^e$ fixes a prefix of length $e$. Label the prime coordinates by $0,\ldots,k-1$. If $p_i>k$, reserve the digit $k$. For $1\le e\le a_i$ and a coordinate label $j$, assign the word

$$
              c_i(e,j)=(\underbrace{k,\ldots,k}_{e-1},j).
$$

When $p_i=k$ only $e=1$ is needed, so take $c_i(1,j)=(j)$. At each coordinate the words form a prefix-free set: compatible words must have the same length and terminal label.

For every nonempty support $S$ choose one cycle $\sigma_S$ visiting all its elements, fixing the unique element when $S$ is a singleton. For a divisor of support $S$ with exponents $e_i$, prescribe $c_i(e_i,\sigma_S(i))$ at coordinate $i\in S$. The Chinese remainder theorem gives one residue modulo the divisor. If two intersecting supports $S,T$ have compatible prescriptions, each common coordinate has both the same exponent and the same successor. The nonempty intersection is therefore invariant under each of the two cycles. A cycle has no proper nonempty invariant subset, so $S=T$ and their exponents also coincide. This proves sufficiency.

For necessity, consider $p_i$ and the $k-1$ moduli $p_i p_j$ with $j\ne i$. Each pair has gcd exactly $p_i$. Exclusivity forces $k$ different first digits at coordinate $i$. If $p_i=k$, they occupy every first digit. A class modulo $p_i^2$ must then intersect one of them, since all other coordinates of that class are free. This proves the equivalence.

## Divisor-closed families

More generally, let the selected moduli form a finite family closed under taking divisors greater than one. Join two prime coordinates if some chosen modulus contains both. Put $b_i=1+\\deg(i)$, and let $h_i$ be the largest exponent of $p_i$ in the family. An exclusive choice exists exactly when $p_i\\ge b_i$ for each vertex, with $h_i=1$ at equality. Indeed the singleton and all its two-prime neighbours form the same compulsory star used above, with the square compulsory if $h_i\\ge2$. For sufficiency, at each coordinate separately assign digit labels to the vertex itself and its neighbours. Every successor of a cycle on a used support is in this alphabet. The reserved digit when $p_i>b_i$ and the same prefix and cycle proof apply verbatim.

Every resulting subfamily has a common missed point. In each connected component on $m$ prime vertices the largest prime exceeds $m$, and its local alphabet has size at most $m$. Root a spanning tree there, use only the escape digit at the root, and at every other vertex choose the first digit for its tree parent. A matched support would be closed under the parent map and would meet the root. Thus the independence polynomial below is strictly positive for every subfamily in this extension.

## Optimality over all choices

For completeness, let $G$ join pairs of moduli with gcd larger than one. For a vertex set $S$, put
$$
 Z(S)=\sum_{\substack{J\subseteq S\\J\ {\rm independent}}}(-1)^{|J|}
          \prod_{d\in J}1/d.
$$
In the exclusive construction, a nonindependent event intersection is empty and an independent one has density $\prod_{d\in J}1/d$ by CRT. Inclusion–exclusion gives uncovered density $Z(S)$ for every subfamily.

These quantities are strictly positive. Pick an index $i_*$ with $p_{i_*}>k$; one exists because the primes are distinct and every prime exceeds one. Give this coordinate only the reserved digit $k$. At every other coordinate choose first digit $i_*$ and complete arbitrarily. A matched cycle could not contain $i_*$, and every matched coordinate would have successor $i_*$. Thus this point avoids every class.

For any residue choices let $H(S)$ be their uncovered density. For $i\in S$, the event for $i$ is independent of the entire family on $T=S\setminus N[i]$, since its modulus is coprime to their lcm. Consequently
$$
 H(S)\ge H(S\setminus\{i\})-H(T)/i,\qquad
 Z(S)=Z(S\setminus\{i\})-Z(T)/i .
$$
Here $i$ denotes the modulus. Induct on $|S|$ to prove $H(S)/H(S\setminus\{i\})\ge Z(S)/Z(S\setminus\{i\})>0$. Multiplying the already proved ratios along a chain from $T$ to $S\setminus\{i\}$ gives $H(T)/H(S\setminus\{i\})\le Z(T)/Z(S\setminus\{i\})$; substitution gives the next ratio. This is the usual Shearer argument. Multiplying from the empty set proves optimality. In any positive Shearer region, equality requires exclusivity as well: start the ratio chain with a noncoprime pair having positive intersection, and its strict inequality persists to the full family.

For all divisors, an independent family has disjoint prime supports. Their union $I$ can be partitioned into blocks in all ways, with one exponent choice per prime of $I$. Summing gives the displayed complementary Bell formula. Taking $b_1=-1,b_2=0,b_3=1$ gives the two special cases.

## Prior work and scope

McNew and Setty introduced the complementary Bell expression in the study of covering numbers. In 2026, Gokalp and Schroeder discussed failures of its unrestricted use. Schroeder proves the independence-polynomial optimum for an exclusive assignment and gives a sufficient construction when each prime $p$ occurs in at most $p$ of the moduli. In the full squarefree divisor family there are $2^{k-1}$ moduli through every prime. The cycle construction needs just $k$ digits in the squarefree case and gives a necessary and sufficient condition for every prime-power profile. The new contribution claimed here is this divisor-family classification and its explicit optimizer. [McNew and Setty](https://doi.org/10.1090/mcom/4209) · [Schroeder's paper and proof materials](https://michaelschroeder.ai/research/Erdos278/companion) · [Gokalp's November note, §§3–4](https://doi.org/10.5281/zenodo.24587641)

The three-prime value was stated as Conjecture 1 in *Closed-form nonexistence certificates for odd covering systems*. A three-prime squarefree maximality result also appears in an April preprint. The simple three-line calculation in that case and the older CRT box methods are prior context. The classification above concerns the exact maximum covered density and leaves the unrestricted odd-covering question open. [Ege Öztürk, Conjecture 1](https://www.researchgate.net/publication/412442828_Closed-form_nonexistence_certificates_for_odd_covering_systems) · [Earlier three-prime calculation](https://rxiv.org/pdf/2604.0035v1.pdf) · [Berger, Felzenbaum and Fraenkel](https://matwbn.icm.edu.pl/ksiazki/aa/aa48/aa4816.pdf)

## Verification

The initial construction and a separate API referee's proof agree on the full-divisor criterion. That referee supplied the local-degree extension, whose necessity, common missed point and sufficiency were checked separately. Run <code>python3 cover_cycles.py</code> with standard Python. It constructs the CRT classes, compares every noncoprime pair, counts the actual uncovered residues, and evaluates the signed partition formula independently. A separate exhaustive search over all 2,304 mixed-line choices after normalizing the prime planes gives 35 missed residues modulo 105.

[CoverCycles.lean](CoverCycles.lean) formalizes prefix incompatibility and the support and exponent identification for two intersecting single cycles, from the cycle closure and reachability axioms in the structure definition. Lean 4.35.0 with its standard library reports only <code>propext</code> for the two named theorems. The number-theoretic CRT reduction, the necessary local degrees and the extremal density calculation are established in the mathematical proof above.
