# Unit directions and additive colourings of the reflected heptagon graph

29 November 2026

Let \(\xi=\exp(\pi i/21)\), \(\zeta=\xi^6\), \(\omega=\xi^{14}\), \(O=\mathbb Z[\xi]\), \(\pi_7=1-\zeta\), and \(M_h=\pi_7^{-h}O\) for integer \(h\ge0\). Write \(U=\langle\xi\rangle\). For a subset of the complex plane, its unit-distance graph joins every pair at Euclidean distance one. A proper additive colouring is a homomorphism from the additive group to a finite abelian group whose kernel contains no edge difference.

**Theorem.** Put \(P=(\zeta^4-\zeta^{-4})^{-1}\), \(Q=\omega/(\zeta-\zeta^{-1})\), and \(\delta=Q-P\). The full set of unit vectors of \(M_h\) is the disjoint union

\[
                 \coprod_{k=-h}^{h}\delta^k U .
\]

The reflected direction set used to grow \(G_{449}\) generates \(M_1\) additively and contains every unit vector of \(M_1\). The least order of an abelian group giving a proper additive colouring of this graph is **six**. It also admits an explicit circular \((28,5)\)-colouring. Thus its ordinary chromatic number lies in \(\{5,6\}\), and its circular chromatic number is at most \(28/5\).

**Sharp direction threshold.** Start with Haugland's 84 oriented directions and add the antipodal pairs \(\{\pm\delta^{-1}\xi^k\}\) indexed by \(I\subseteq\mathbb Z/21\). For every \(|I|\le14\) there is an additive five-colouring. Exactly 21 sets of size 15 first obstruct all such colourings. Their complements are precisely the unions of two distinct residue classes modulo 7. The published \(G_{449}\) uses \(I=\{0,3,\ldots,18\}\), and the infinite graph restricted to its 98 oriented edge directions has ordinary chromatic number **exactly five**.

## The two primes over the heptagon denominator

The coordinates \(P,Q,R=\omega^2/(\zeta^2-\zeta^{-2})\) and their seven rotations are Haugland's seed. The edge from \(P\) to \(Q\) has length one. The oriented directions of the seed are \(U\cup\delta U\) by his arc table. Reflection adds \(\delta^{-1}U\), since \(\bar\delta=\delta^{-1}\). All three identifications can also be made by exact arithmetic on the 21 points. [Haugland, §2](https://arxiv.org/html/2608.04542v1) · [Heule and Przybocki, §2.1](https://arxiv.org/html/2611.28518v1)

The cyclotomic ring \(O=\mathbb Z[\zeta,\omega]\) is the full ring of integers. Over \(\mathbb Z[\zeta]\) the basis \(1,\omega\) is free, since the compositum has degree twelve. Modulo \(1-\zeta\) this gives

\[
 O/(\pi_7)=\mathbb F_7[X]/(X^2+X+1)
             \simeq\mathbb F_7\times\mathbb F_7
\]

with \(X=2,4\) in the two factors. Hence \((\pi_7)=\mathfrak p\bar{\mathfrak p}\), with both valuations one. Conjugation exchanges the primes as \(\bar\omega=\omega^2\). For \(a=1,2,4\), \((\zeta^a-\zeta^{-a})/\pi_7\) is a unit of \(\mathbb Z[\zeta]\): it is a root of unity times \((1-\zeta^{2a})/(1-\zeta)\), whose norm is one. Its residue is \(-2a\bmod\pi_7\). In particular \(\pi_7\delta\) is integral and reduces to \(1/8-\omega/2\). This vanishes in the \(2\)-factor and is nonzero in the \(4\)-factor. Therefore \(v_{\bar{\mathfrak p}}(\delta)=-1\) after designating the \(4\)-factor by \(\bar{\mathfrak p}\). The norm equation \(\delta\bar\delta=1\) gives \(v_{\mathfrak p}(\delta)=1\) and both \(\delta,\bar\delta\) are integral away from the two primes.

If \(\alpha\in M_h\) has complex modulus one, then \(\alpha\bar\alpha=1\) as a field identity. At every prime away from \((\pi_7)\), both summands in \(v(\alpha)+v(\bar\alpha)=0\) are nonnegative. At the remaining two primes the valuations are \(k,-k\) with \(|k|\le h\). The quotient \(\beta=\alpha/\delta^k\) is therefore an algebraic integer unit. Each embedding commutes with conjugation, so every conjugate of \(\beta\) has modulus one. Kronecker's theorem makes \(\beta\) a root of unity. The roots of unity of \(\mathbb Q(\zeta_{21})\) are exactly \(U\). Conversely, the valuations of \(\delta^k u\) put it in \(M_h\) for the indicated \(k\), and the valuations distinguish the cosets.

The integral span of \(U\cup\delta U\cup\delta^{-1}U\) is an \(O\)-module because it is stable under multiplication by \(\xi\). It is the fractional ideal \((1,\delta,\delta^{-1})\), with valuations \(-1,-1\) above \(\pi_7\) and zero everywhere else. Thus it equals \(M_1\). In particular, adding unit edges after arbitrarily many growth steps from the seed introduces no extra directions. The use of conjugate prime factors in cyclotomic coincidence rotations is classical. The specialization here identifies the precise generator and all denominator levels for this graph. [Pleasants, Baake and Roth](https://arxiv.org/abs/math/0511147)

More generally, the integral span of \(\bigcup_{j\in J}\delta^j U\) for any finite nonempty set \(J\subset\mathbb Z\) has valuations \(\min J,-\max J\) at the two primes. Its unit directions consist of exactly the cosets indexed by the full integer interval \([\min J,\max J]\). This follows by the same ideal-sum calculation and covers asymmetric starting sets.

## Colourings and the obstruction modulo five

For \(z\in M_1\), let \(a_0,\ldots,a_{11}\) be the integral power-basis coordinates of \(\pi_7 z\). The following dot products give the two certificates.

| Modulus | Weights in increasing order of the basis exponent | Residues on oriented edges |
|---|---|---|
| 6 | \(4,0,4,1,4,4,0,2,0,3,0,2\) | \(1,\ldots,5\) |
| 28 | \(-11,2,9,-3,-10,2,9,-13,18,2,-2,15\) | all lie in \([5,23]\) |

They can be checked on three seeds \(\pi_7,\pi_7\delta,\pi_7\bar\delta\), each rotated through 42 powers of \(\xi\). Reduction uses \(\Phi_{42}=X^{12}+X^{11}-X^9-X^8+X^6-X^4-X^3+X+1\). A cyclic difference between 5 and 23 is precisely the edge condition of the circular complete graph \(K_{28/5}\).

For the converse, any group of order five is \(\mathbb F_5\) additively. Restriction from \(M_1\) to \(O\) determines a character uniquely and every character extends, since \(M_1/O\) has order \(49\). Its twelve coordinates are \(f(1),f(\xi),\ldots,f(\xi^{11})\), and each must be nonzero. Multiplying by a nonzero scalar normalizes \(f(1)=1\). Of the resulting \(4^{11}\) tuples, the numbers avoiding zero on \(U\), then on \(U\cup\delta U\), then on the reflected union, are respectively \(358071,1890,0\). One enumeration computes \(f(\xi^k)\) by the cyclotomic recurrence and tests \(7\delta,7\bar\delta\), since 7 is invertible modulo 5. The second reconstructs the full vectors over \(\mathbb Q\) and tests them by independent matrix products modulo 5. Negation reduces each test to 21 representatives. Groups of order at most four are ruled out by the embedded \(G_{449}\), whose four-colour obstruction is due to Heule and Przybocki. The question whether a general five-colouring of \(M_1\) exists remains open here. [Authors' graph and SAT verification](https://github.com/bprzybocki/G449/tree/125bfda97ed1d336f84694de04dedcfb349c5164)

For each of the 1890 characters let \(B_f=\{k:f(\bar\delta\xi^k)=0\}\). A set \(I\) of extra pairs permits exactly \(\#\{f:B_f\subseteq I^c\}\) normalized characters. The two checkers count by \(B_f\) and sum over all subsets of every complement. They exhaust the \(2^{21}\) possibilities. The minimum size with no survivors is 15, and the checker compares the full list of minimizers with the stated two-residue-class description. For the directions present in \(G_{449}\), 420 characters survive. One explicit choice is

\[
 (f(\xi^i))_{i=0}^{11}=(1,1,1,1,2,1,1,3,3,4,4,3).
\]

Apply this vector to the unscaled rational coordinates, reducing their power-of-seven denominators modulo five. It colours all translates of the 98 directions, including in arbitrary finite constructions using only those edges. Restoring every unit-distance edge of an arbitrary vertex set in \(M_1\) can use the remaining 28 directions. The authors' finite graph provides the matching lower bound of five for the 98-direction graph.

## What reduction modulo a single prime above five loses

The polynomial \(\Phi_{42}\bmod5\) factors into two distinct sextics. Reduction modulo either prime maps \(M_1\) onto \(\mathbb F_{5^6}\), since \(\pi_7\) is invertible there. All 126 directions have distinct nonzero images. In either quotient, the Cayley graph is 126-regular and its least adjacency eigenvalue is

\[
                      -9-5\sqrt5.
\]

Indeed, the characters of the additive group are indexed by \(a\in\mathbb F_5^6\) in the power basis. For a nonzero \(a\), let \(c_i\) count the directions \(v\) with \(a\cdot v=i\). Antipodal symmetry gives \(c_i=c_{5-i}\) for \(1\le i\le4\). The corresponding eigenvalue is

\[
     \tfrac12\big(2c_0-c_1-c_2+(c_1-c_2)\sqrt5\big).
\]

The checker evaluates all 15,624 nontrivial characters for each factor, compares these surds by integer squaring, and checks attainment of the displayed value. The Hoffman bound gives \(\chi\ge1+126/(9+5\sqrt5)>7\). Thus even a nonlinear colouring factored through a single one of those residue fields would require at least eight colours. Both the domain and the target matter when using finite quotients to search for a planar colouring.

## Reproduction

Run the following in this directory. The Python checker reconstructs the seed from the three algebraic numbers. Its optional graph argument checks the pinned SHA-256 digest, integrality of all 449 scaled coordinates, all vertex pairs and the published five-colouring. The upstream program independently reconstructs the graph by a norm equation. The upstream non-four-colourability proof is used as a published input.

~~~sh
c++ -std=c++17 -O2 heptagon.cpp -o /tmp/heptagon && /tmp/heptagon
python3 heptagon.py /path/to/G449.k21 --enumerate
lean Heptagon.lean
~~~

The Lean file checks the five-colouring on the observed 98 directions and the two colour maps on the full 126, including arbitrary translates of every step. The identification with the planar module and the cyclotomic classification use the proof above. SymPy and NumPy are needed for the Python replay. The integer enumeration and Lean 4.35.0 with its standard library run independently. A blind API derivation obtained the same fractional ideal and suggested a one-prime obstruction using Kloosterman sums. Its bound was sharpened here by evaluating the exact spectrum. The two enumeration programs detected a mistyped coefficient in an intermediate C++ version by disagreeing on the 98-direction count. The corrected programs agree on that count and on all minimal obstructions. The graph, finite lower bound and growth construction retain their original attribution.
