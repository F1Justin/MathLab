# Maximal antichains of small Lubell weight

[Horn, Paprzycki and Walsh, Section 6](https://arxiv.org/pdf/2612.22488v1#page=21) ask four questions about the minimum weight of an antichain maximal in the full Boolean lattice.

* [Unrestricted families, Questions 1 and 2](proof.md). The minimum has exponential base $1/\sqrt2$. The same rate is possible with closure under complements.
* [Capped families, Questions 3 and 4](rank.md). For each fixed cap $K$, a finite covering problem determines the limit to within $1/m$ on $m$ points. A simultaneous estimate gives $2^{-K+o(K)}$ whenever $K\to\infty$ and $K=o(n)$. Theorem 8 strengthens the lower bound for the limit using mixed edge sizes.
* [Middle-layer cap, Question 4](RESERVE.md). Eight span tests on the same subset of the ground set give $L_{n,\lfloor n/2\rfloor}\le 2^{-67n/200+O(\log n)}$. This improves on the optimal expected exponent in the more restricted model of Theorem 7. The exact exponent for arbitrary families is still open.
* [Conditionally independent extensions](extensions.md). If each negative set admits conditionally iid one-point extension decisions, the expected weight before selecting a realization has exponent at most $b(\rho)$ from (E1). At the middle cap it is below $0.36$. The hypothesis excludes fixed reserves.
* [Exact value at rank four](rank4.md). The limit is $c_4=7((\sqrt7-2)/3)^2=0.3243292544\ldots$. For $n>4$ the minimum lies between $c_4-1/n$ and $c_4+4/n$. A four-class construction attains the limit. The lower bound allows arbitrary numbers of classes and unequal weights.
* [First correction at rank four](LATIN.md). For the relaxed covering problem the coefficient of $1/n$ is $-1+3a^2+d^2+18a^3$, with $a=(\sqrt7-2)/3$ and $d=1-3a$. Maximality adds $(24d-6)a^2/n+O(n^{-2})$. The missing triples at an optimum follow a near-Latin-square pattern.
* [Exact minima and all equality families for sufficiently large orders](EXACT.md). Two explicit integer choices suffice for each minimum. The missing triples for maximality form an array containing every symbol in every row and every column. Formula (8) gives the oscillation at order $1/n^2$.
* [Alternative stability proof and enumeration](rank4-finite.md). For sufficiently large $n$ the minimizing sizes for maximal antichains are unique, while the covering problem has four infinite sequences of ties. Theorem 13 counts the extremal families and their symmetries for all three array shapes.

The fixed-cap existence and iterated exponential rate were already reported in [trureturing issue 44573](https://github.com/the-omega-institute/trureturing/issues/44573). Its proof uses a different completion. No claim of priority is intended for those results.

These are written arguments generated and internally checked by OpenAI Codex. No human review or Lean verification of these notes is claimed.
