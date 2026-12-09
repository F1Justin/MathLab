# Recovered methods for shifted-runner replacements

The archived derivations below treat replacing runners whose surviving speeds and phases are prescribed. The frozen-seed paper already includes the finite search, a slow-phase length test and 24 exact negative triple-replacement cases. The 50-runner report gives a general extension algorithm with compact rational constraints on the prefix phases. This note records the constructive two-speed tail criterion, an alternative fixed-speed phase test, and two grid arguments from the earlier answers. [Frozen-seed paper](https://hexagonmath.org/2611.01189v1) · [General extension decision](https://doi.org/10.5281/zenodo.24991478)

## Two speeds and a rational residual set

Let \(H\) be a proper compact subset of the circle consisting of finitely many closed arcs and isolated points with rational endpoints. Merge intersecting components and denote the length and midpoint of each arc by \(L_i,c_i\) in a real lift. Fix rational \(0<d<1/4\). A runner of speed \(u\) and phase \(a\) covers the times \(t\) with \(\|ut+a\|<d\), where the norm is distance to the nearest integer.

Take positive integer speeds \(v<w\). Write \(B=2d/w\), the length of a fast band. A closed gap of the slow runner has length \((1-2d)/v>B\). Therefore a covered component of \(H\) meets at most one open slow band. The residual on either side of that band has length strictly below \(B\). If \(L=\max_i L_i>0\), this gives \(L<2d/v+4d/w<6d/v\).

### Unbounded fast speeds

For a fixed slow speed \(v\), strict solutions exist at arbitrarily large integer \(w\) if and only if
\[
 C_v=\bigcap_{L_i>0}
       \{s:\|s+vc_i\|\le d-vL_i/2\}
\]
is nonempty. A negative right-hand side denotes the empty set. The intersection includes all positive-length components. A phase \(s\in C_v\) puts each of them in one closed slow band. The times not covered strictly are among the finitely many rational endpoints and isolated points. Every sufficiently large multiple of their denominators serves at phase zero. A finite list of forbidden fast speeds can be avoided by taking a large enough multiple.

For the converse, suppose \(L_i\ge B\). A slow band must meet the component and leave residual intervals shorter than \(B\). If its endpoints are \(p_i,q_i\) in the lift, the exact length conditions are \(p_i<a_i+B,\ q_i>b_i-B\), where the component is \([a_i,b_i]\). Equivalently,
\[
 \|s+vc_i\|<d+vB-vL_i/2 .
\]
Components with \(L_i<B\) already satisfy the required residual length bound. Let \(F_v(B)\) be the resulting open phase intersection. It is necessary for actual strict coverage, and it tests exactly the lengths of the residual components. If \(F_v(2d/W)\) is empty, its monotonicity excludes every \(w\ge W\). If it stays nonempty along a sequence of \(W\) diverging to infinity, compactness gives a limiting phase in \(C_v\). Thus when \(C_v\) is empty, doubling \(W\) eventually gives an exact finite cutoff.

For reflection \(t\mapsto h-t\), an invariant \(H\) gives the phase reflection \(s\mapsto-vh-s\). Each constraint defining \(F_v(B)\) has width at most \(2d+vB<4d\). For \(d\le1/8\) any two such arcs have total width below one, so their common intersection lifts to an interval after one arc is fixed. A nonempty invariant interval contains a fixed phase. The length test can therefore be decided at \(-vh/2\) and \(-vh/2+1/2\). The same reasoning applies to \(C_v\) for every \(d<1/4\). The fixed phases concern the length test. Actual coverage also requires one compatible fast phase.

### Testing a prescribed pair

Use the fast phase \(t\) and the shifted coordinate \(u=t-(w/v)s\pmod1\), with \(s\) in one fixed lift of the phase circle. At a fixed time endpoint \(e\) left uncovered by the slow phase \(s\), require \(\|t+we\|<d\). At any active slow-band edge \((k\pm d-s)/v\), require \(\|u+(w/v)(k\pm d)\|<d\). Slow edges enter and leave a lifted component at affine event phases \(s=k\pm d-va_i\) or \(s=k\pm d-vb_i\). An event itself is tested, since a slow band is open.

On a phase cell \(I\) surviving the length test, let \(T,U\) be the intersections of the active \(t\)- and \(u\)-arcs. With no active constraint the corresponding circle remains unrestricted. Exact feasibility is
\[
  ((w/v)I\bmod1)\cap(T-U)\ne\varnothing .
\]
Indeed every residual component has length below \(B\). If both endpoints lie in fast bands, the fast gap \((1-2d)/w>B\) forces them into the same lifted band. Singletons have just one endpoint to check.

After the slow-speed length bound, \(vL_i<6d\) makes the number of events linear in the number \(m\) of components, including the phase endpoints for the length inequalities. The sweep uses \(O(m\log m)\) arithmetic operations if it maintains the active circular centers and their largest gap in ordered sets. Open arcs of radius \(d\) meet exactly when the largest center gap is greater than \(1-2d\). This determines \(T,U\) and reduces their compatibility to an interval-translate comparison. The frozen-seed paper's implementation uses intersections of closed missed bands. Its self-test checks strict boundary cases and distinguishes a speed cap from global exclusion. [Published solver](../../../snapshot/research/runner/two_speed_search.py)

### Testing a range of fast speeds at once

Fix \(v\). Cut the slow-phase circle wherever a band edge meets an input endpoint, keeping every cut point as its own cell. In each lifted cell \(I\), every closed residual component has endpoints \(\alpha_j+\beta_js,\gamma_j+\eta_js\), with slopes in \(\{0,-1/v\}\). They vary affinely because the cyclic order of all source endpoints and slow edges is fixed between cuts.

Introduce real \(y=ws,t\), integer \(w>v\), and one integer level \(k_j\) per residual component. In addition to \(0\le t<1\), impose \(y/w\in I\) by multiplying the interval's endpoint conditions by \(w>0\). The inequalities
\[
 k_j-d<\alpha_j w+\beta_j y+t,\qquad
 \gamma_j w+\eta_j y+t<k_j+d
\]
are necessary and sufficient for the \(j\)-th lifted component to fit strictly in one fast band. A connected covered component must lie in a single band, since positive gaps separate the fast bands. For rational \(d,H\), strict rational elimination of \(y,t\), followed by integer linear feasibility after clearing denominators, decides the entire integer speed range. Excluding a finite list of forbidden speeds amounts to restricting \(w\) to the remaining intervals. This reduction comes from the archived proof.

## Signed witnesses on a prime grid

Let \(p\ge5\) be prime. Remove \(m\) speeds from \(1,\ldots,p-1\), leave the subset \(C\), and add \(m\) positive integer speeds distinct from each other and from \(C\). Measure all phase errors at a common time \(\tau\). Write \(e_i\) for the signed representative of the retained phase at \(\tau\). Pair the old speeds as \(\{i,p-i\}\), and let \(e\) count the pairs with both speeds removed. For a time displacement budget \(D\), assume that each intact pair has a member \(i\) with \(|e_i|/i\le D\). Set
\[
\begin{split}
 N&=(p-1)/2,\qquad
 E=\max_{i\in C}(|e_i|+iD),\\
 L&=N+e+\#\{\text{single surviving pairs with member }i,\ |e_i|/i\le D\},\\
 r_0&=\max(0,\min(1/p,2/p-E)).
\end{split}
\]
The maximum over an empty retained set is zero. There are at least \(L\) distinct nonzero signed grid sites, at least one in each opposite pair, which can each be moved by at most \(D\) in time so that every retained runner has clearance at least \(r_0\).

At \(x/p\) the two critical speeds satisfy \(ix\equiv\pm1\pmod p\). All other speeds have original clearance at least \(2/p\). Anchor an intact pair's eligible member by moving both candidate times by \(-e_i/i\), giving that member clearance \(1/p\) at both times. One sign gives the partner clearance at least \(1/p\), since \(\|z+1/p\|+\|z-1/p\|\ge\|2/p\|=2/p\) for \(p\ge5\). For a single surviving member one sign works without a displacement, and both work if it can be anchored. An empty pair gives two signs. The noncritical runners lose at most \(E\), proving the claimed clearance.

Suppose \(0<r\le r_0\). If the total radius is below \(r\), the added tracks must repair all selected sites. A track of speed \(v\) and phase \(b\) at \(\tau\) can repair only
\[
 S_{v,b}=\{x\in\mathbb F_p^\times:\|b+vx/p\|<r+vD\}.
\]
The union of these sets then contains at least \(L\) signed sites and meets all \(N\) opposite pairs. For \(p\nmid v\), the modular permutation and an open interval of length \(2p(r+vD)\) give \(|S_{v,b}|\le\min(p-1,\lceil2p(r+vD)\rceil)\). With \(m\ge1\), no added multiple of \(p\), and \(V\) the largest added speed, put \(h=\lfloor(L-1)/m\rfloor\). The resulting radius lower bound is
\[
  R\ge \max(0,\min(r_0,h/(2p)-VD)).
\]
At full height \(r_0=1/p\), \(R<1/p\) with \(3m<L\) forces \(VD>1/(2p)\). If every single member admits the displacement \(D\), then \(L=N+m-e\), and \(2m+e<N\) suffices.

The exact open-endpoint count also retains the phases. Put \(\lambda=\|pb\|\) for a nonmultiple track and take \(r=1/p\). The third nearest shifted integer is at scaled distance \(1+\lambda\), and the fourth at \(2-\lambda\). Thus the count is at most two if \(pvD\le\lambda\), and at most three if \(pvD\le1-\lambda\). The source example at \(p=11\) removes \(1,10\), uses speeds \(15,14\), and centres the extra runners at \(1/11,-1/11\) respectively. Their radius-\(1/11\) boundary sites have signs \(4,-2,3,-5\). At each boundary assign the two critical retained trajectories phases making the local gap a small interval directed into the added runner's open band. The four pairs are disjoint. The explicit rational replay certifies strict coverage on the radius-\(3/10000\) time neighbourhoods of all ten nonzero grid points. This is a local repair example. It leaves the full-circle radius of the construction undetermined.

The prime-phase paper treats all consecutive speeds near zero phases, using the same complementary-pair geometry. The recovered bounds address prescribed deletions and added distinct speeds. Davis's related two-insertion theorem concerns zero-phase speeds, Goddyn–Wong accelerations and a prescribed time interval. Poliakova's construction gives upper bounds for the infimum over configurations. [Prime-phase paper](https://hexagonmath.org/2611.01186v1) · [Two ordinary insertions](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/) · [Shifted constructions](https://arxiv.org/abs/2609.23952)

## Primitive rows and finite endpoint counts

In the local affine test, a track of speed \(v\), intercept \(a\) and tilt \(x\in[-1,1]\) serves an endpoint \(z=\pm 1\) of an even row \(q\) with numerator \(k\) when
\[
 vk/q+a\in\mathbb Z,\qquad |x+(v/q)z|\le1.
\]
The row uses \(0\le k<q\), \(\gcd(k,q/2)=1\). Its mass is one, divided equally among the numerator and endpoint pairs. Each per-track interval containing an endpoint also contains zero, since \(|x|\le1\). Covering both endpoints for each numerator gives the local intervals between them.

Write \(n=q/2\). For even \(v\) put \(s=v/2\) and \(c=\operatorname{den}(a)\), and for odd \(v\) put \(s=v\), \(c=\operatorname{den}(2a)\). A row passes the intercept test for some numerator if and only if \(c=n/\gcd(n,s)\). In a passing row the fraction of successful numerators is \(1/\varphi(c)\) for even \(v\) and \(1/(2\varphi(c))\) for odd \(v\). In the odd case the two lifts of a given residue modulo \(n\) have opposite parity, so only one satisfies the original integrality test. For \(v/q\) fixed the endpoint conditions change only at \(|x|=|1-v/q|\); both inequalities are closed.

With even speeds limited to 118 and odd speeds allowed freely, the rows \(2,4,\ldots,118\) therefore give a finite search for tracks of mass above one. The absolute speed cap is \(236\), since even an endpoint hit requires \(v/q\le2\). The census has exactly fourteen types. For even \(v\) there are nine with \(c=2,\ s=3,6,\ldots,27,\ |x|=1/2\) and four with \(c=3,\ s=4,8,12,16,\ |x|=1/3\). For odd \(v\) there is one, with \(c=2,\ s=15,\ |x|=1/4\). These are capacity constraints before intersections between tracks are deducted. Whether the whole 118 cutoff admits a saving remains open in these records.

There is a general necessary condition on capacity. Write \(W_q(T)\) for the mass that track \(T\) serves in row \(q\), and \(W(T)=\sum_q W_q(T)\). If a cover of the \(N\) rows uses \(N-g\) tracks, let \(H\) be its tracks with \(W(T)>1\). Then
\[
 \sum_q\min\Bigl(1,\sum_{T\in H}W_q(T)\Bigr)-|H|
 \ \ge\ g+\sum_{T\notin H}(1-W(T)),
\]
where the last sum runs over the remaining tracks in the cover. Cap the mass covered by \(H\) in each row at one, and add the full mass of the remaining tracks. Their sum must be at least \(N\). The same count can cap each endpoint class separately when tilt signs are fixed.

An archived extension of Poliakova's rule gives actual savings in this local test. For an odd positive \(t\), let \(Q_j=8t\,2^j\), \(0\le j<2r\), \(r\ge1\). Replace the \(4r+1\) rows with speeds \(Q_j,3Q_j\) and \(12t\) as follows.

- For each \(j\), use speed \(3Q_j/2\), intercept \(1/2\), tilt \(1/2\). This serves both endpoints at \(3Q_j\) and the negative endpoint at \(Q_j\).
- For every two consecutive indices \(2i,2i+1\), use speed \(Q_{2i+1}\), intercept zero, tilt \(-1\). This serves the positive endpoints at both \(Q_{2i},Q_{2i+1}\).
- Use odd speeds \(3t,9t\), intercepts \(1/4\), tilts zero at row \(12t\). The two congruences cover \(k=3\bmod4\) and \(k=1\bmod4\), respectively.

The even speeds in the new set are distinct and drawn from the old set, so this uses \(3r+2\) distinct tracks and saves \(r-1\). At \(r=2\) it is exactly Poliakova's Theorem 7, with the first positive saving at cutoff \(192\) when \(t=1\). The parameterized extension has affected cutoff \(24t\,2^{2r-1}\). A separate published certificate rules out any local saving through cutoff 46, even with unrestricted tilts and suitably counted helpers. [Poliakova, Theorem 7](https://arxiv.org/html/2609.23952v1#S3) · [Published local certificate](../../../certificates/primitive-row-46/) · [Compatible replacements](https://doi.org/10.5281/zenodo.24990686)

## Sources and replay

| Local original | Response completed (Taipei) | Scope |
| --- | --- | --- |
| `package1/api_runs/two_free_001/answer.md` | 2026-11-26 20:10:16 | Two-speed tail limit, reflection and endpoint sweep |
| `package1/api_runs/two_free_solver_001/answer.md` | 2026-11-26 20:25:39 | Exact closed-gap solver, later copied into the published reproduction tree |
| `package1/api_runs/mass_obstruction_001/answer.md` | 2026-11-26 21:40:09 | Endpoint capacities, fourteen types at 118, and the local construction |
| `package1/api_runs/prime_repair_001/answer.md` | 2026-11-26 21:55:05 | Time-displaced witnesses, phase-sensitive count and the \(p=11\) example |

The archived two-speed responses and solver entered Git in `c9e755f`. The mathematical proofs above were reconstructed from the responses. Kanako replayed the finite endpoint examples and the pinned solver's self-test in Python. The general criteria and the parameterized construction use the displayed arguments. [First two-speed answer in Git](https://github.com/F1Justin/MathLab/blob/c9e755fa5f8152eaa89e2195d6c2b0b66b35034a/snapshot/package1/api_runs/two_free_001/answer.md) · [Exact verifier](verify-runner-methods.py) · [Replay log](kanako-runner-methods.log)
