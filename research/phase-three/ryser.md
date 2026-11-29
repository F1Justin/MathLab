# A pencil obstruction for finite affine split-and-merge constructions

29 November 2026

**Theorem.** An instance of Proposition 2.1 of *Balanced counterexamples to Ryser's conjecture at prime orders* requires \(q\ge64\). For odd prime powers it requires \(q\ge73\). If six or more deleted lines pass through one affine point, the smallest possible prime order is at least 89. At order 73, at least 68 points must each lie on five removed constituent lines and on no split line. Here \(q\) is the order of the affine plane and the resulting hypergraph would have rank \(q+1\). These bounds concern the hypotheses of that particular deterministic construction. The least rank of a counterexample to Ryser's conjecture remains a separate question. [Source manuscript, Proposition 2.1 and Appendix A](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/paper.pdf) · [Authors' formalization scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/162.md)

## Counting deletions and covers through a point

In any affine plane of order \(q\), choose \(d\) distinct lines from each of its \(q+1\) parallel classes, with \(1\le d<q\). Let \(t(x)\) count the chosen lines through \(x\), and put \(n_i=\#\{x:t(x)=i\}\). Counting incidences and ordered intersections of nonparallel lines gives

\[
 \sum_x t(x)=dq(q+1),\qquad \sum_x t(x)(t(x)-1)=d^2q(q+1).
\]

In particular \(\sum_x t(x)(t(x)-d-1)=0\). The maximum \(T\) of \(t\) is at least \(d+1\). If \(T=d+1\), every multiplicity is \(0\) or \(d+1\). An unchosen line meets exactly \(dq\) chosen lines, counted with multiplicity. Consequently \(d+1\mid dq\), hence \(d+1\mid q\). When \(d+1\nmid q\), we obtain \(T\ge d+2\).

The polynomial \((t-d-1)(t-d-2)\) is nonnegative at every integer \(t\). Summing it and retaining the contributions of \(t=0,1\) gives

\[
 (d+1)(d+2)n_0+d(d+1)n_1\ \le\ (d+2)q(q-d). \tag{1}
\]

Let \(C\) be the set of points on no chosen line. Suppose every cover of \(C\) by at most \(q\) unchosen lines contains at least \(q-e\) lines in a single projective pencil. For any \(x\) with \(t(x)\ge1\), the \(q+1-t(x)\) unchosen lines through \(x\) cover \(C\): every \(y\in C\) is different from \(x\), and the line \(xy\) cannot be chosen. Our cover already has at most \(q\) lines, so its cardinality must be at least \(q-e\). Therefore

\[
                         T\le 1+e. \tag{2}
\]

Only the minimum size forced on a core cover is used in (2). Together, (1) and (2) restrict both the size of the core and the multiplicity of its deleted lines. The second-moment identities are classical affine incidence counting.

## Applying the two counts at different deletion levels

The source chooses two split lines per direction and four distinct marked points private to each split line. Let \(R\) be the points on no split line. In (1) take \(d=2\). Since \(n_1\ge8(q+1)\),

\[
 |R|\le (q^2-14q-12)/3 . \tag{3}
\]

The source also removes one constituent \(M_g^1\) per direction \(g\), distinct from both split lines of that direction. Write \(D\) for the resulting three deleted lines per direction and \(R_0\) for their common complement. Set \(u=\rho q>0\). The concentration hypothesis of Proposition 2.1 has \(e=u/4\). For \(d=3\), (2) and the maximum-multiplicity lemma give \(u\ge12\). They give \(u\ge16\) whenever \(4\nmid q\).

Occupancy on the \(q-3\) nondeleted parallel lines in any one direction gives \(|R_0|\ge u(q-3)\). Each of the \(q+1\) removed constituents contains at least \(u\) points of \(R\). All incidences so counted lie in \(R\setminus R_0\), where the constituent multiplicity equals the deletion multiplicity and is at most \(1+u/4\). Thus

\[
 |R|\ge u(q-3)+\frac{u}{1+u/4}(q+1). \tag{4}
\]

The right side is increasing in \(u\) for \(q\ge4\). Substituting \(u=12\) and comparing with (3) gives \(q^2-59q+87\ge0\), hence \(q\ge58\). Substituting \(u=16\) when \(4\nmid q\) gives \(5q^2-358q+612\ge0\), hence \(q\ge70\). These bounds follow by locating the larger roots between 57 and 58, and between 69 and 70. An even prime power is a power of two, so it must be at least 64.

## A mixed moment forces a pencil with few deletions

Write \(Q=q+1,\ h=\lceil u\rceil,\ Z=|R_0|,\ W=|R\setminus R_0|\). At each point let \(a,c\) count split lines and removed constituents, respectively. Let \(r=\max(a+c)\), \(P_{ij}=\#\{a=i,c=j\}\), \(n_i=\#\{a=i\}\), and \(I_i=\sum_{a=i}c\). Equations (2)–(4) give \(u\ge4(r-1)\), \(W\ge hQ/r\). At a point with \(0<a+c\le2\), its \(Q-a-c\) nondeleted lines partition \(R_0\) into sets of size at least \(h\). Such a point forces \(Z\ge h(q-1)\).

For \(r=5\) or \(6\), we have
\[
 4P_{10}+2P_{11}+P_{20}\ge
  3hQ+(12-r)n_1/2+(6-r)n_2/2-qQ . \tag{5}
\]
Indeed \(\sum ac=2qQ\) counts intersections of the two families, so
\(qQ=3I_0+2I_1+I_2-\sum_{i\ge4}(i-3)I_i\).
The sum subtracted is at most
\((r-4)\sum_{i\ge4}i(i-3)n_i/4=(r-4)(n_1+n_2)/2\);
use \(c\le r-i\) when \(a=i\), and \(\sum a(a-3)=0\).
Finally \(I_0\ge hQ,\ 2I_1\ge4n_1-4P_{10}-2P_{11},\ I_2\ge n_2-P_{20}\).
This proves (5). Since \(n_1\ge8Q\), a point with \(0<a+c\le2\) exists whenever \(3h+28>q\) for \(r=5\), or \(3h+24>q\) for \(r=6\).

If \(r\ge6\), then \(u\ge20\). In (4) this gives \(q^2-84q+158\ge0\), hence \(q\ge83\). At \(q=83\), (3) gives \(|R|\le1905\). If \(r\ge7\), \(Z\ge24(q-3)=1920\). If \(r=6\), (5) gives a low pencil and \(|R|\ge20(82)+20(84)/6=1920\). Both contradict (3), proving the prime bound 89 on this branch.

At \(q=71\) we must therefore have \(r=5\). With \(h\ge16\), (5) forces a low pencil, whence \(|R|\ge16(70)+16(72)/5>1345\), contradicting (3). This gives the odd-order bound 73. At \(q=73\), \(r=5\) and \(h\ge17\) would give \(|R|\ge17(70)+17(74)/5>1431\frac23\). Hence \(h=u=16\). By (5), \(Z\ge16(72)=1152\), so \(W\le279\). The \(I_0\ge16(74)=1184\) removed-constituent incidences on these \(W\) points give \(P_{05}\ge I_0-4W\ge68\).

The original existence result applies to every sufficiently large prime and gives no numerical sufficiency threshold. Feasibility at 64 or 73 remains open in this investigation. The first two counts were checked against the primary manuscript by the project and in an independent API review. That review supplied the mixed-moment argument, which was separately rederived, including its strict endpoint comparisons. The hypergraph construction and the disproof of the general conjecture are due to the authors of the source manuscript.
