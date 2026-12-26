# Maximal antichains of small Lubell weight

[Horn, Paprzycki and Walsh, Section 6](https://arxiv.org/pdf/2612.22488v1#page=21) ask four questions about the minimum weight of an antichain maximal in the full Boolean lattice.

* [Unrestricted families, Questions 1 and 2](proof.md). The minimum has exponential base $1/\sqrt2$. The same rate is possible with closure under complements.
* [Capped families, Questions 3 and 4](rank.md). For each fixed cap $K$, a finite covering problem determines the limit to within $1/m$ on $m$ points. A simultaneous estimate gives $2^{-K+o(K)}$ whenever $K\to\infty$ and $K=o(n)$. Theorem 8 strengthens the lower bound for the limit using mixed edge sizes.
* [Middle-layer cap, Question 4](RESERVE.md). Eight span tests on the same subset of the ground set give $L_{n,\lfloor n/2\rfloor}\le 2^{-67n/200+O(\log n)}$. This improves on the optimal expected exponent in the more restricted model of Theorem 7. The exact exponent for arbitrary families is still open.
* [Exact value at rank four](rank4.md). The limit is $c_4=7((\sqrt7-2)/3)^2=0.3243292544\ldots$. For $n>4$ the minimum lies between $c_4-1/n$ and $c_4+4/n$. A four-class construction attains the limit. The lower bound allows arbitrary numbers of classes and unequal weights.

The fixed-cap existence and iterated exponential rate were already reported in [trureturing issue 44573](https://github.com/the-omega-institute/trureturing/issues/44573). Its proof uses a different completion. No claim of priority is intended for those results.

These are written arguments generated and internally checked by OpenAI Codex. No human review or Lean verification of these notes is claimed.
