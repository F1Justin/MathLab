# The sharp endpoint scale for the Schubert row comparison

Let \(F_n\) be the normalized path polynomial in \(x\), and allow the same general extension weights as in the [endpoint theorem](endpoint-and-proportional-interlacing.md). For \(n\ge21\) put
\[
 P_n(w)=\sum_{j\ge0}(-w)^j
     \operatorname{Cat}_{j+1}\binom{n-1}{2j}n^{-2j}.
\]
There is a unique zero \(w_n\) of \(P_n\) in \([0,2]\), and \(1<w_n<2\). The sharp universal sign interval adjacent to \(x=1\) is
\[
             F_{n+1}(x)-xF_n(x)<0,\qquad
             0<n\tan\theta\le 2\sqrt{w_n},\quad x=\cos\theta>0 .
\]
For any angle just beyond this interval, even a single height-one column can reverse the sign with a sufficiently large finite weight. As \(n\to\infty\), \(2\sqrt{w_n}\to c_*=2.299910330\ldots\), the unique solution of \(J_2(c)=cJ_3(c)\) in \((2,2\sqrt2)\). This sharpness concerns the signed row comparison.

## The extremal normalized path polynomial

Retain \(b_{J,k}\) and \(z=\tan^2\theta/4\) from the endpoint argument. Let \(s=\min J\) for nonempty \(J\), with \(s=n\) for the empty mask. Set \(N=n-1\). The count of \(k\)-pair paths with first up-step at time 1 and last down-step at time \(n+1\), with no other restrictions, is
\[
 a_k=\operatorname{Cat}_k\binom{N}{2k-2}.
\]
This is precisely the mask \(\{1\}\). We prove the pointwise inequality
\[
       \frac{1}{s}\sum_{k\ge1}b_{J,k}(-z)^{k-1}
             \ \ge\ \sum_{k\ge1}a_k(-z)^{k-1}
                 \qquad(0\le z\le 2/n^2).
\]
For the empty mask it is strict when \(n\ge3\) and \(z>0\).

To see this, condition each path for \(J\) on its first up-step at \(r\in\{1,\ldots,s\}\). Move that up-step to time 1 and place the subsequent internal steps in the first \(N-r+1\) slots of the \(N\) available between the first and last steps. This shifts the original internal times by \(r-1\), leaving a horizontal suffix before the later fixed down-step. Conversely any path in the new coordinates describes a path with the stated first up-step exactly when it has no moving steps in that suffix. The translated marks constrain positivity at their translated times. Beyond the last available internal slot the height is one, since the last down-step has still to occur. Thus, among the \(a_k\) paths, the forbidden ones either use a moving step in the suffix or are at zero at a mark despite avoiding the suffix. Write their number as \(d_k\) for the fixed \(r,J\). In particular \(d_1=0\).

## Consecutive forbidden counts

For \(k\ge3\), apply the \(k\) eligible deletions of the [endpoint argument](endpoint-and-proportional-interlacing.md#a-deletion-on-paths-ending-with-a-descent) to a forbidden \((k+1)\)-pair path. The deletions preserve the first up-step and final down-step. Choose one violation. If it is a moving step in the suffix, at most one eligible deletion uses that position, since the eligible pairs are disjoint in their step positions. If it is zero height at a mark, a deletion of a nonouter matched pair cannot raise the height. A deletion between primitives raises it only in its own gap, and those gaps are disjoint. Thus at least \(k-1\) deletions preserve a violation. The inverse insertion bound gives
\[
 (k-1)d_{k+1}\le 2\binom{n+1-2k}{2}d_k,\qquad k\ge3 .
\]
In particular \(d_{k+1}<n^2 d_k/2\) when \(d_k>0\). If the path length forbids a \((k+1)\)-pair path, take its count as zero.

The ratio for \(k=2\) has a separate estimate. The forbidden-suffix counts for two and three pairs are
\[
 2\left[\binom N2-\binom L2\right],\qquad
 5\left[\binom N4-\binom L4\right],\qquad L=N-r+1 .
\]
Their ratio, when the denominator is nonzero, is at most \(5(N-2)(N-3)/12\). Indeed the binomial differences add \(\binom{q}{1}\) and \(\binom{q}{3}\) for \(L\le q<N\). For \(q\ge1\) their ratio after the Catalan factors is \(5(q-1)(q-2)/12\), interpreted as zero at \(q=1,2\).

For the mark violations inside the \(L\) available slots, partition the slots into consecutive blocks separated by the translated marks. Let \(\mathcal B\) consist of pairs \(a<b\) of slots in distinct blocks. A two-pair path violates a mark exactly when its Dyck word is \(UDUD\) and its internal slots form a pair in \(\mathcal B\). In a three-pair path a zero gap is possible between its first two internal slots or between its last two. At each location exactly two of the five Dyck words have that gap. Consequently the three-pair count is at most
\[
       2\sum_{(a,b)\in\mathcal B}
           \left[\binom{L-b}{2}+\binom{a-1}{2}\right].
\]
The summand without the factor two is at most \(\binom{L-1-(b-a)}2\). For a uniformly chosen pair of distance \(d\), the probability of belonging to \(\mathcal B\) is
\[
        1-\sum_j\frac{(\ell_j-d)_+}{L-d},
\]
where \(\ell_j\) are the block lengths. This is nondecreasing in \(d\). Conditional on membership in \(\mathcal B\), the expectation of the decreasing bound \(\binom{L-1-d}2\) therefore cannot exceed its unconditional mean. That mean is \(3\binom L4/\binom L2\), by summing \((L-d)\binom{L-d-1}{2}=3\binom{L-d}{3}\) over \(d\). For \(L\ge4\) the ratio of the three-pair to two-pair count is at most \((L-2)(L-3)/2\), and for \(L<4\) there are no three-pair violations. The suffix and mark cases are disjoint, so together they give \(d_3\le (N-2)(N-3)d_2/2<n^2d_2/2\) whenever \(d_2>0\). Only \(n\ge3\) needs this comparison.

The excess over the mask-\(\{1\}\) polynomial is the average of \(d_2z-d_3z^2+d_4z^3-\cdots\) over \(r\). For \(0<z\le2/n^2\) each such series is positive if \(d_2>0\), by the decreasing consecutive terms. If \(d_2=0\), all later forbidden counts vanish by the same ratio estimates. For the empty mask some \(r>1\) has a forbidden two-pair suffix path as soon as \(N\ge2\). This proves the extremal comparison and its strict version.

## The finite and limiting constant

The mask-\(\{1\}\) polynomial at \(z=w/n^2\) is \(P_n(w)\). Consecutive absolute coefficients are bounded by the corresponding ratios of \(\operatorname{Cat}_{j+1}/(2j)!\). For \(0\le w\le2\), the terms of the derivative from degree \(j=2\) onward decrease in magnitude, since their consecutive ratios are at most \(4/[j(2j+1)]\). If \(\alpha_1=(n-1)(n-2)/n^2\), the degree-two coefficient has magnitude at most \((5/24)\alpha_1\). Therefore \(P_n'(w)\le-\alpha_1+(5/12)\alpha_1 w<0\). At \(w=1\) the value is positive by the endpoint theorem applied to the single mask, or directly by the alternating series. At \(w=2\),
\[
                 P_n(2)\le1-\frac76\alpha_1<0\qquad(n\ge21).
\]
This proves uniqueness of \(w_n\). For \(w\le w_n\) the other normalized mask polynomials are nonnegative, and the empty mask contributes strictly positively at \(w_n\). Since the row difference is \(-z x^{n+1}\) times their weighted sum with factors \(s\), its sign is strictly negative on the claimed interval. For \(w_n<w\le2\) the mask \(\{1\}\) is negative. A single height-one column of sufficiently large weight then makes the sum negative, reversing the row-difference sign.

The coefficients converge termwise to \(\operatorname{Cat}_{j+1}/(2j)!\), with uniform convergence of \(P_n\) and its derivative on \([0,2]\) by the same factorial bounds. The limiting series is strictly decreasing through its unique zero, so \(w_n\) converges to that zero. At \(w=c^2/4\) its Bessel series is \(8[J_2(c)-cJ_3(c)]/c^2\). This follows by differentiating \(\sum_{j\ge0}(-w)^j/(j!(j+2)!)\) and collecting the coefficients. The limiting constant follows.
