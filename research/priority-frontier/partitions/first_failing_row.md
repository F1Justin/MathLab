# The first failure for a fixed large block threshold

For each integer \(j\ge2\), let \(n_{\rm first}(j)\) and \(n_{\rm last}(j)\) denote the first and last integers \(n\) for which the unrestricted large-block polynomial \(P_{n,j}\) has a nonreal root, whenever such rows exist. For all sufficiently large \(j\) both are defined and finite. They satisfy
\[
       \lim_{j\to\infty}\frac{\log n_{\rm first}(j)}{(2j)^{2/3}}=1,
       \qquad
       \lim_{j\to\infty}\frac{\log n_{\rm last}(j)}{j}=+\infty .
\]
The first assertion concerns every sufficiently large integer block threshold, including the ones between successive maxima of the failure envelope.

**Transfer of the lower construction.** The [critical saddle proof](critical_variational_counterexample.md) has the following sequential form. Fix \(0<b<1/2\), and choose \(\alpha_b\) and the two compact angle intervals there. For any integer pairs with \(R=W(n)\to\infty\), \(j/R^{3/2}\to b\), and \(j/R\bmod1\to\alpha_b\), the same pairs of intervals have a strictly positive difference in normalized log modulus for all sufficiently large rows. Indeed the only occurrences of \(j\) in the normalized local actions are through \(j/(bR^{3/2})\to1\), \(\exp(2\pi i h j/R)\to\exp(2\pi i h\alpha_b)\) for finitely many \(h\), and the geometric upper bound on \(H\) from \(R/j\to0\). The global contour bounds involve only the fixed amplitude, the preceding limits, and the strict height margins. In particular there are at least \(c_b n/R^2\) nonreal zeros along every such sequence.

Now give \(j\) as input. Choose \(m=\lfloor b^{2/3}j^{1/3}\rfloor\), put \(s=j/(m+\alpha_b)\), and take \(n\) to be a nearest integer to \(s e^s\). Since \(W'(x)=1/(e^{W(x)}(1+W(x)))\), \(R=s+O(e^{-s}/s)\). Thus \(j/R=m+\alpha_b+o(1)\), \(j/R^{3/2}\to b\), and
\[
                      \log n\sim s\sim (j/b)^{2/3} .
\]
This proves existence of a failing row for every sufficiently large \(j\), with \(\limsup\log n_{\rm first}(j)/j^{2/3}\le b^{-2/3}\). On the other hand the [uniform upper threshold](largest_failing_threshold.md) implies that every failing pair, with \(n\) sufficiently large, satisfies \(j<(1/2+\epsilon)W(n)^{3/2}\) for any fixed \(\epsilon>0\). Every first failing row has \(n\ge j\), because rows with \(n<j\) are constant. As \(j\to\infty\) this gives \(\liminf\log n_{\rm first}(j)/j^{2/3}\ge(1/2+\epsilon)^{-2/3}\). Taking \(b\uparrow1/2\) and \(\epsilon\downarrow0\) proves the first limit.

**Late failures.** For any fixed \(c>1\) with \(2c\notin\mathbb Z\), a nearest integer \(n\) to \((j/c)e^{j/c}\) gives \(j/W(n)\to c\). The [two-saddle zero count](nonreal_zero_spacing.md) yields at least a constant multiple of \(n/W(n)^2\) distinct simple nonreal roots for every sufficiently large \(j\) on these rows. More generally, every row with \(j/W(n)\in K\) has this property for all sufficiently large \(j\), for any compact \(K\subset(1,\infty)\) disjoint from the half-integers and integers. The constant may depend on \(K\): a counterexample to a uniform positive lower bound would give a subsequence with limiting slope in \(K\) and normalized count tending to zero, contradicting that count. For each fixed \(j\ge4\) the [eventual real-rootedness theorem](fixed_threshold_rows.md) makes the last failing row finite. Hence \(\liminf\log n_{\rm last}(j)/j\ge1/c\) for all these \(c\). The [small-block saddle theorem](sublogarithmic_alias.md) also applies below this range. For each fixed \(L>0\), choose \(C>\max(L,1)\) with \(2\exp(C-1)\notin\mathbb Z\). Taking \(n=\lfloor e^{Cj}\rfloor\) gives \(j/W(n)\to1/C\), so these rows have nonreal zeros for all sufficiently large \(j\). Hence \(\log n_{\rm last}(j)/j>L\) eventually, proving the second assertion. \(\square\)
