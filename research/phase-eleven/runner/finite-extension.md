# A finite decision for extending any rational runner core

Let \(H\subset\mathbb R/\mathbb Z\) be a finite union of closed arcs and isolated points with rational endpoints. Each additional runner has a distinct positive integer speed outside a given finite forbidden set and an arbitrary real phase. For rational \(0<d<1/2\), a runner covers a time when \(\|vt+s\|<d\); closed coverage uses \(\le d\).

**Theorem.** If \(2dk<1\), the existence of a strict cover of \(H\) by at most \(k\) additional runners is decidable by finite rational operations and integer enumeration. The possible largest speeds are unbounded precisely when the positive-length components of \(H\) admit a closed cover by at most \(k-1\) runners. In that case rational phases and one common-multiple speed give a strict cover; any unused places can be padded. In the other case the proof computes a finite upper bound on all usable speeds and decides the full continuous phase space for each tuple below that bound. The conclusions also apply to the closed cover problem, with the corresponding choice of endpoints.

We assume \(k\ge1\), and with zero runners the cover exists exactly for the empty target. The finite forbidden set may be empty. The [existing finite extension theorem](../../harvest/2026-12-09/runner-core/runner-core.tex) already gives a strict decision on the entire circle with a given speed prefix and compact rational constraints on its phases, using the same interval measure bound. Here the input is an arbitrary prescribed rational residual. The added conclusions are the positive-length characterization of unbounded maximum speed and the computable cap on all speeds in its complementary case. The [earlier two-speed test](../../harvest/2026-12-09/runner-methods.md) gives the unbounded-fast-speed alternative with a single fixed slower speed.

## The interval estimate

Put \(c=2d\). A runner of speed \(v\) covers on every interval of length \(L\) a measure at most
\[
                         c L+\frac{c(1-c)}v.                         \tag{1}
\]
Rescale the interval by \(v\), write \(vL=m+\theta\) with \(m\) an integer and \(0\le\theta<1\), and split off \(m\) full periods. They contribute exactly \(mc\). The remaining interval contributes at most \(\min(c,\theta)\). The excess over \(c\theta\) is maximized at \(\theta=c\), with value \(c(1-c)\). An interval consisting of one complete covering band attains the additive constant. Thus if \(r\) runners with every speed at least \(v\) cover an interval of length \(L>0\), then
\[
                    v\le\frac{r c(1-c)}{(1-rc)L}                     \tag{2}
\]
whenever \(rc<1\). Endpoints do not affect these estimates.

## Exact finite checks at fixed speeds

Use phase representatives \(s\in[0,1]\) and split \(H\) at the seam of the circle. Each candidate band's lifted endpoints have the form \((j-s\pm d)/v\) for finitely many integers \(j\) intersecting the unit interval. Cut the phase cube by the affine hyperplanes that compare these endpoints to each other and to the endpoints of \(H\). Keep every nonempty face of the arrangement, including boundary equalities. On a face the endpoint order, all ties, and thus strict and closed coverage of the intervals and isolated points are constant. Feasibility of all defining inequalities is a rational linear problem. Any nonempty face has a rational point in its relative interior. The same arrangement yields the greatest missed length inside one positive-length component of the split target, with the candidate lengths given by affine differences on each face. This maximum is continuous on the original phase cube. Translating every band endpoint by at most \(\eta\) lowers the largest uncovered gap length by at most \(2\eta\), since the part of any gap farther than \(\eta\) from its endpoints remains missed. The reverse comparison gives continuity.

## Unbounded or finite speeds

Suppose the positive-length components have a closed cover by at most \(k-1\) runners. Replace their phases by rational ones using the arrangement. Their strictly uncovered times in these components are among the finitely many rational band endpoints. Include the isolated input points in that list. Any sufficiently large integer multiple of all the denominators, at phase zero, covers those times strictly. The same reasoning covers the empty exceptional list and avoids all finitely many forbidden or already used speeds. It also verifies that the largest speed may be arbitrarily large.

Conversely, order the speeds of a sequence of covers with largest speed tending to infinity. Pass to subsequences on which each bounded speed is constant and its phase converges, and each remaining speed tends to infinity. There are at most \(k-1\) bounded speeds. If the limiting closed bands fail to cover a positive-length component, the missed relatively open set contains a nontrivial closed subinterval. On a smaller subinterval the bounded bands of all sufficiently late covers are absent by endpoint continuity. The other runners cannot cover it by (1), since their measure there is at most \(rc L+o(1)<L\). This proves necessity for either kind of cover.

## Effective enumeration

Decide the closed cover of the positive-length components by at most \(k-1\) runners recursively. If it exists, the common-multiple argument supplies the required cover. Otherwise fix any prefix \(v_1<\cdots<v_p\) of a possible increasing speed tuple, \(0\le p<k\). For every prefix phase, the positive components have a nonempty relatively open missed interval for the closed bands. The largest missed interval length therefore has a strictly positive minimum \(L_p\) on the compact phase cube. This includes \(p=0\), when \(L_0\) is the longest component. Compute \(L_p\) rationally by minimizing the maximum of the finitely many affine gap lengths on each arrangement face closure. Continuity at the boundaries makes the minimum over the closures exact. In a cover extending this prefix, (2) bounds the next speed by \((k-p)c(1-c)/[(1-(k-p)c)L_p]\). Enumerate the finite admissible choices at each depth, then use the exact phase test on the tuples of length \(k\). Padding with unused distinct speeds preserves covers with fewer runners. The recursion terminates because each closed preliminary query has one fewer runner and still satisfies the density assumption. If \(H\) has only isolated points, the initial closed query on its empty positive part succeeds. This completes the decision, with no unproved stopping condition on the velocity or phase enumeration.

For a rational frozen runner core, take \(H\) to be the complement of its open bands at the target radius. The theorem applies directly to the radii for 58 runners whenever the number \(k\) of replacements is at most 29. It is an effective reduction for an arbitrary prescribed rational core. The running time grows with the arrangement size and can be substantial.
