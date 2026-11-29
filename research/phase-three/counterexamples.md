# Exact and numerical counterexample searches

29 November 2026

## Set partitions

If a real polynomial $P$ has only real zeros, then for $\Im t>0$ its logarithmic derivative has negative imaginary part, since $P'/P=\sum_\lambda(t-\lambda)^{-1}$ with multiplicities. An interval proof of $\Im(P'\overline P)>0$ therefore certifies a conjugate pair of nonreal roots. For the threshold-nine row $n=18682$ this happens at $t=-1/2+i/100000$. This supplies a short independent witness of the known failing threshold and a positive control near a real saddle competition. The proof is the finite sum below.

Let $A(z)=\sum_{k=1}^{j-1}z^k/k!$, $B(z)=e^z-1-A(z)$ and $F=e^{A+tB}$. Then $P=n![z^n]F$. Take $r=9,\ R=101/10,\ L=262144>n$. Evaluate the roots-of-unity sum on $|z|=r$ with the $n$th Fourier factor; denote the averages with multipliers $1,B$ by $f,g$. The exact coefficients scaled by $r^n$ differ from these averages by at most $E,ME$, respectively, where
$$
 M=B(R),\qquad E=e^{A(R)+|t|M}(r/R)^{n+L}/(1-(r/R)^L).
$$
This follows by summing the Cauchy bounds at indices $n+sL$ for $s\ge1$. The script establishes $\Im(g\overline f)>E(|g|+M|f|+ME)$ using 160-bit complex balls. The ratio of its lower signal to the alias-error bound exceeds $10^{8074}$. Rounding of the Fourier sum is already enclosed by Arb. A parallel project review has exact rational-point certificates at rows 18,517 and 20,000. Thus the row here is a control for the complex-valued test, with an earlier failure already documented. The previous explicit row-20000 complex disk and the theorem giving a failure at every threshold from nine have separate proofs. The separate review is recorded locally at commit <code>c06b153</code>. [Prior counterexample](../priority-frontier/partitions/finite_20000_root.md) · [All thresholds from nine](../priority-frontier/partitions/every_threshold_from_nine.md)

For threshold eight the search sampled 47 Cauchy radii from 5 to 11.90 and 57 logarithmically spaced real markings $-x$, $0.035\le x\le2$. At each pair it selected row indices near the dominant angular peak, computed three Fourier coefficient sums, and tested a centred Laguerre inequality. Replacing the marking derivatives by $g=P'-aP,\ h=P''-2aP'+a^2P$ preserves $g^2-Ph$. At each radius and marking $a$ was the real part of $B$ at the angular peak. Only positive products $Ph$ with both factors above the stated numerical cutoff were retained. The smallest observed $g^2/(Ph)$ was $1.0097368573$ at $n=2025$ across 1,137,790 retained triples $(r,x,n)$. The identical scout at threshold nine gave $0.0000129847$ at $n=18682,x=1/2$. These are floating-point search statistics. The later [all-row proof](partition_classification.md) covers precisely the thresholds five through eight that survived this search.

Run <code>python3 partition_scout.py</code> with NumPy and SciPy to reproduce the scout, and <code>python3 partition_obstruction.py</code> with python-flint 0.9.0 to check the rigorous nonreal-pair witness.

## The one-third conjecture for partial orders

Aires, Chan, Pak and Panova's improvement over the Brightwell–Felsner–Trotter bound and their results for large width or range motivate a search in bounded-width, bounded-interaction examples. Here the balance of an $n$-element poset is the maximum over pairs of the smaller of their two orientation probabilities in a uniformly random linear extension. [Aires, Chan, Pak and Panova](https://arxiv.org/html/2609.30888v2)

The search starts with three interleaved chains. A proposal toggles one forward relation across chains over at most six positions of the fixed reference order. Transitive closure is implicit. Each admitted poset has an antichain of size three and connected incomparability graph, hence width exactly three and no nontrivial ordinal-sum decomposition. Forward and backward counts on order ideals give exact numerators for every orientation probability. A separate recursive algorithm checks each best example by imposing each orientation and counting extensions by deletion of maximal elements.

| Elements | Admitted proposals | Smallest balance observed |
|---:|---:|---:|
| 18 | 920 | $995/2413$ |
| 24 | 875 | $28128307/63532038$ |
| 30 | 810 | $2715314/6527793$ |

Each size used 1,200 proposals with a recorded seed. Revisited posets are counted as proposals. All three values exceed $1/3$. Run <code>python3 poset_search.py</code> to regenerate the three relation masks and verify their exact balances. No universal lower bound is inferred from these samples.
