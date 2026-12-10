# A common exact threshold configuration for 58 through 62 runners

**Theorem.** For every \(58\le n\le62\), there is an explicit shifted configuration of \(n\) distinct positive integer speeds whose covering radius is exactly \(1/(n+1)\). Each configuration has an exposed two-junction cycle, so the displayed radius is a local minimum at those speeds. For \(n=58,60\) the certificate has 20 and 21 disjoint cycles, respectively. At these two sizes, up to two slots may be replaced at arbitrary positive integer speeds and arbitrary real phases, with distinct speeds in the final roster. Even if all surviving phases vary by up to \(1/3835\) and \(1/15860\) turns respectively, the covering radius cannot decrease below \(1/(n+1)\).

Start with \(2,4,\ldots,2n\), remove \(8,32,96\), and add \(3,9,128\). Write \(d=1/(n+1)\). Give the speeds \(12,24,48\) phase \((1+d)/2\), the speeds \(16,64\) phase \(-d\), speed \(128\) phase \(d\), and the speeds \(3,9\) phase \(3/4\). All other phases are zero. This is a truncation of the [local replacement in Poliakova's Theorem 7](https://arxiv.org/html/2609.23952v1#S3). It also uses the speed-128 track of the [fixed-size 63-runner construction](https://github.com/munimtechnologies/shifted-lonely-runner/blob/633f7f5db4bca44d3a9b5466815bdde2c41d755a/cover_n063_simple.json).

## Coverage at the threshold

Among the \(n\) original even speeds choose the smallest speed \(q\) covering a given time at radius \(d\). Such a speed exists by applying the circle pigeonhole argument to the \(n+1\) points \(0,2t,\ldots,2nt\). Write \(qt=k+dz\), \(-1\le z\le1\). Every touched original speed is a multiple of four. At one of these speeds, \(k\) is odd, since an even \(k\) would allow the smaller original speed \(q/2\) to cover the time. The replacements are checked at this odd numerator as follows.

- For \(q=8,16,32\), the track of speed \(3q/2\) has deviation \(d(3z+1)/2\) modulo an integer and covers \([-1,1/3]\). Speed \(16\) for \(q=8,16\) and speed \(64\) for \(q=32\) cover \([0,1]\), from the deviation \(d(vz/q-1)\).
- For \(q=64\), speed \(128\) has deviation \(d(2z+1)\) and covers \([-1,0]\). Speed \(64\) covers \([0,1]\).
- For \(q=24,48,96\), speed \(q/2\) has deviation \(d(z+1)/2\) and covers the whole interval.
- For \(q=12\), speed \(3\) works at \(k\equiv1\pmod4\) and speed \(9\) at \(k\equiv3\pmod4\). Their constant phases are integral after adding \(v k/q\), and the remaining deviations have absolute value at most \(3d/4\).

Untouched speeds keep their coverage. This argument in fact supplies a closed cover with the displayed replacement and phase rule whenever \(48\le n\le63\), where the speed roster is admissible.

## Attainment and the exposed cycle

At \(t_1=1/[2(n+1)]\), the unshifted speeds 2 and \(2n\) have deviations \(+d\) and \(-d\) respectively. Every other unshifted speed has clearance at least \(2d\). For the three half-shifted even speeds their positions are \(1/2+(i+1/2)d\), \(i=6,12,24\), with clearance greater than \(d\). The rephased speeds 16 and 64 have positions \(7d,31d\), likewise with greater clearance. The position of speed 128 is \(65d\), whose clearance is \((64-n)d>d\) throughout \(58\le n\le62\). The two odd positions \(3/4+3d/2\) and \(3/4+9d/2\) also have clearance greater than \(d\). Thus exactly the two displayed tracks attain the threshold at \(t_1\).

At \(t_2=1/2-t_1\), for \(58\le n\le60\), the deviations of speeds 2 and \(2n\) are reversed. All other tracks have clearance greater than \(d\): the half-shifted evens give \(1/2-(i-1/2)d\), 16 and 64 give \(-9d,-33d\), 128 gives \(-63d\) with clearance \((62-n)d\), and the odd positions reduce to \(1/4-3d/2,1/4-9d/2\). At \(t_1\) the arc of speed 2 ends and that of speed \(2n\) begins; at \(t_2\) their roles switch. The [exposed-junction argument](../../phase-eleven/runner/search.md#why-a-forced-pair-gives-a-genuine-local-minimum) proves the local obstruction under arbitrary sufficiently small simultaneous retiming.

For \(n=61\) another exposed cycle uses speeds \(42,82\) at \(65/124,121/124\). For \(n=62\) one uses speeds \(20,106\) at \(41/63,107/126\). The threshold cover and the distance of each track at these witness times are rational checks. [Phase table and exact witness times](../verification/runner/tight-58-to-62.json)

## A collective obstruction from disjoint cycles

At \(n=p-1\) with \(p=59\) or \(61\), the certified cycles have complementary speed pairs \(2i,2(p-i)\). Their two junctions are at grid points \(k/(2p)\); between different pairs the residues of these grid sites modulo \(p\) are distinct, because a junction of the pair fixes \(ik\equiv\pm1\pmod p\). At the junctions chosen in the certificate, every other track's clearance exceeds \(d\) by at least \(\sigma\), where \(\sigma=1/59\) for 58 runners and \(\sigma=1/244\) for 60. The census and these margins are verified by substitution in the rational phase lists.

Suppose the surviving phases can move by a common half-width \(\eta\le\sigma/65\). Fix one cycle. A phase displacement gives its track a time delay of magnitude at most \(\eta/2\). A removed track can be assigned hypothetical delay zero. Choose the junction at which the ending track has the earlier delay, and move the witness time by that delay. The ending track is then at distance exactly \(d\) if present. The starting track, if present, has yet to enter its open band. Its phase on that branch lies between \(-d-128\eta\) and \(-d\), and thus has distance at least \(d\). Every other surviving track loses at most \(65\eta\) clearance, so none covers the witness strictly. Consequently each cycle needs a replacement to cover one moved witness. This argument still applies to cycles whose two original tracks have both been removed.

For a replacement of speed \(v\), that coverage entails distance smaller than \(d+v\eta/2\) at the unmoved grid point. If \(p\nmid v\), a single even speed can help at most \(\lceil2+p v\eta\rceil\) distinct cycles, since the selected residues give distinct sites in a \(p\)-point grid. An odd speed gives distinct sites in a \(2p\)-point grid, hence at most \(\lceil4+2p v\eta\rceil\). These bounds follow by counting grid sites in an open circular interval. For example, if all replacement speeds are at most \(V\) and \(2pV\eta\le1\), a set of \(m_e\) even and \(m_o\) odd replacements, each a nonmultiple of \(p\), must satisfy \(3m_e+5m_o\ge20\) at 58 and \(3m_e+5m_o\ge21\) at 60.

## Complete single-slot exclusion in the new configurations

Use \(\eta=\sigma/65\). For each deleted slot, enlarge the nominal bands of the surviving tracks to radius \(d+\eta\). Any remaining positive-length gap \([a,b]\) must be covered by the replacement, which bounds its speed by \(\lfloor2d/(b-a)\rfloor\). Every slot has such a gap. The largest caps are 2117 for 58 and 306 for 60. Discard velocities excluded by the cycle count and velocities already used by a surviving track. For each remaining speed \(v\), intersect
\[
                         [-va-d,-vb+d]\pmod 1
\]
over the residual gap closures. Each surviving interval is necessary even when the replaced runner is allowed a real phase. All the intersections are empty, for 1432 surviving slot-speed possibilities at 58 and 97 at 60. The exact per-slot lengths, speed caps and remaining-phase counts are in the [integer-arithmetic receipt](../verification/runner/affine-single-surgery.json). The geometric test at radius \(d\) handles every strictly smaller covering radius at these same phase widths.

## Two replacements with one or both speeds divisible by \(p\)

Keep the same two widths \(\eta\). It is impossible to replace any two slots by two speeds divisible by \(p\), even with unbounded replacement speeds and arbitrary phases. If just one replacement is divisible by \(p\), the folded tests retain only 94 of the 1653 deletion pairs for 58 and 73 of the 1770 deletion pairs for 60. They also constrain the speed of the other replacement modulo \(p\).

For a chosen deletion set, let \(D\) be the residual after enlarging the retained nominal bands. Fold time by \(t\mapsto pt\bmod1\), and let \(m(x)\) count the lifts of folded time \(x\) that belong to \(D\). A replacement with speed divisible by \(p\) covers the same folded set on every lift of the folded circle. Its band in folded coordinates has measure \(2/p\), independently of its speed and phase. A nonmultiple can cover at most two lifts of a given folded time. Thus for \(h\) divisible and \(j\) nondivisible replacements, the set \(\{x:m(x)>2j\}\) must have measure at most \(2h/p\). With two divisible replacements this bounds the entire folded image of \(D\) by \(4/p\). The rational interval sweep gives a minimum over all deletion pairs greater than \(1/10\) at 58 and greater than \(1/7\) at 60, which exclude both cases.

For the mixed case let \(v\) be the replacement speed not divisible by \(p\). At any folded time, its phases on the \(p\) lifts differ by the permuted grid of spacing \(1/p\). Its open bands cover at most two lifts. If there are two, their lift indices have difference \(\pm v^{-1}\pmod p\). For each nonzero residue class up to sign, mark all folded times with at least three missing lifts, together with the times with exactly two missing lifts whose difference is outside that class. The multiple-speed track must cover this entire marked set. First check its measure against \(2/p\), then apply the same longest-gap speed bound and circular phase intersection to the marked intervals in folded coordinates. The integer sweep and intersections leave the deletion pairs and residue restrictions in the [folded interval receipt](../verification/runner/affine-folded-two-slot.json).

## Completion for all pairs of replacements

Delete any two slots and enlarge the nominal bands of the survivors to radius \(d+\eta\). Let \(D\) be their residual gaps. A strict cover needs the two replacements to cover \(D\). The closed radius-\(d\) bands of the replacements then cover the closure of every residual gap. Write the replacement speeds as \(v<w\).

For a gap of length \(L\), the track of speed \(v\) covers measure at most \(2dL+2d/v\), by dividing the interval into full periods and at most one remainder. Hence
\[
 (1-4d)L\le 2d(1/v+1/w).
\]
This already bounds \(v\). To bound \(w\), suppose its band length \(2d/w\) is at most a chosen \(\delta>0\). The gap can meet at most one band of the slower track. Otherwise it contains the whole interval between consecutive slow bands, of length \((1-2d)/v>2d/w\), which cannot be covered continuously by the faster track. For a gap \([a,b]\) of length greater than \(\delta\), a slow band must start no later than \(a+\delta\) and end no earlier than \(b-\delta\). The allowed phase interval for \(v\) is therefore
\[
 [-v(a+\delta)-d,\ -v(b-\delta)+d]\pmod1.
\]
The two endpoint conditions still apply when \(b-\delta<a+\delta\), provided \(b-a>\delta\).

For each deletion pair use the longest gap to bound \(v\) by the smaller of \(4d/((1-4d)L)\) and \(2d/(L-2\delta)\). For \(\delta=1/125000\) at 58 and \(\delta=1/100000\) at 60, every single-phase intersection is empty. Consequently \(w<2d/\delta\), giving integer upper bounds of 4237 and 3278.

When neither speed is divisible by \(p\), refine the cycle constraint by using the speed \(s\) of the ending track at each nominal junction \(t\). The moved witness is within \(\eta/s\) of \(t\). To help a cycle, a replacement with speed \(a\) and phase \(\phi\) must satisfy \(\|at+\phi\|\le d+a\eta/s\) at one of its two nominal junctions. Sweep these closed phase intervals to compute the largest number of distinct cycles that each speed can help. Among the nonmultiple speed pairs satisfying the joint measure bound at the smallest longest-gap length, the two capacities sum to at most 17 at 58 and 12 at 60. They fall short of the required 20 and 21 cycles.

The mixed case first uses the folded restrictions. For every surviving speed pair, apply the longest-gap measure inequality and the slow phase intersection with \(\delta=2d/w\). This leaves 547 pairs of speeds and deletion slots at 58 and 332 at 60. Each is excluded even on the endpoints and midpoints of the residual gaps. To decide sample coverage, sweep one replacement phase through the endpoints of its closed phase intervals for those points. If some phase pair covers all the points, the first phase can be moved to a sweep endpoint while preserving all its current point coverage, and the other phase must belong to every interval required by the remaining points. The replay checks those intersections with exact integer arithmetic. This excludes the mixed case and finishes the two-slot theorem. [Exact replay](check_two_slot_surgery.mjs) · [Counts and rational gap bounds](../verification/runner/affine-complete-two-slot.jsonl)
