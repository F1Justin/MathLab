# Several exceptional columns may have different intermediate heights

Fix an integer \(k\ge1\). There are \(\epsilon_k>0\) and \(d_k\) such that for every fixed \(d\ge d_k\) all sufficiently large ranks have the following property. Start with any number of physical columns of height \(n-1-d\), and add up to \(k\) columns whose heights may be chosen independently anywhere in
\[
        [\,n-1-d,\ n-1-d+\epsilon_k d\,].
\]
Arbitrary multiplicities of both short heights and all finite nonnegative column weights give \(n\) simple negative roots. The rank floor at fixed \(d,k\) is common to every permitted list and weight. In fact the actual-node four-sign assertion holds for any nested terminal deadline with at most \(k\) admitted rows, whose first \(f\) reverse positions are forbidden and \(d-f\le\epsilon_k d\).

The argument uses a sum over actual pivot positions with the admitted set held fixed. It requires no positivity test for several full-height exceptions.

## Fixed admitted sets

Write \(a=r+iu,\ p_\ell=a^\ell A_\ell(r),\ P_b=\sum_{i=1}^b p_i\), with \(P_0=0\). Under the conditional Bernoulli law at density \(0<\tau<1\), fix an admitted set \(D\subset(f,d]\), \(|D|\le k\). A vacant position is pivotal exactly when it lies at or before the largest saturated prefix \(s=s(D)\), taking \(s\ge f\). This is the [prefix influence identity](terminal-pivotal-prefix.md). In particular all positions at most \(f\) contribute their free excursion \(p_\ell\). The exact multiplier is
\[
 E=1+\tau P_f+\tau\,\mathbb E_D U_D,\qquad
 U_D=\sum_{\substack{f<\ell\le s\\ \ell\notin D}}
       \sum_{S\subseteq D\cap[1,\ell-1]}(-1)^{|S|}
                        p_{t_1}p_{t_2-t_1}\cdots p_{\ell-t_b},
 \tag{1}
\]
where \(S=\{t_1<\cdots<t_b\}\) and an empty \(S\) contributes \(p_\ell\). This is inclusion-exclusion for the internal cuts of the excursion of length \(\ell\) at its compulsory marks. It also follows by splitting the excursion at the prescribed returns. The law at \(\tau=1\) is obtained by continuity.

There are two ways to bound (1). Term by term, \(|U_D|\le 2^k(d-f)\). Grouping instead by \(S\), the empty subset contributes \(P_s-P_f\) less at most \(k\) omitted individual terms. Each nonempty \(S\) has first factor \(p_{t_1}\) with \(t_1>f\), then fixed factors of positive lengths, and a last sum \(P_{s-t_b}\) less at most \(k\) omitted individual terms. Terms with \(t_b\ge s\) contribute zero. The number of these groups is at most \(2^k\), independently of the deadlines or their conditional probabilities.

## All angles and all densities

If no constants as claimed existed, one could find failing terminal limiting signs with \(d\to\infty,\ h=d-f=o(d)\). The passage between limiting and actual ranks is given below. All estimates on \(U_D\) are uniform in the admitted set, so they also apply to its conditional expectation.

On each strip \(u\ge u_0>0\), use the two coordinates \(\Re z,\Im z/(ru)\) with the removable value at \(r=0\). Both coordinates of \(P_s-P_f\) are \(O_{u_0}(f^{-1/2})\) uniformly in \(s\ge f\), by the geometric beta remainder in the [single-exception proof](arbitrary-exceptional-height.md). Both coordinates of every \(P_b\) are bounded on the strip by the same remainder and the free sum. The corresponding \(p_j\) coordinates are \(O_{u_0}(j^{-1/2})\), by its central angular derivative estimate and the off-center Jacobi bound. These two coordinates of a product are bounded by a fixed constant times the product of the respective two-coordinate norms, by expanding a complex product. In the grouped formula all omitted terms of the empty group have index \(>f\); in each other group its first factor has index \(>f\). Hence \(U_D=O_{k,u_0}(f^{-1/2})\) in both coordinates. The relative error from \(E-(1+\tau P_f)\) tends to zero even as \(\tau\downarrow0\), since the full group satisfies \(\tau|\Re T|/J=O(1)\). The common-deficit multiplier has the uniform \(0.11J\) margin for sufficiently large \(f\). [Group bounds](terminal-girth.md) · [Common-height margin](growing-terminal-deficit.md)

Suppose \(u\to0,\ du\to\infty\). Then \(fu\to\infty\). Uniformly in \(s\ge f\), \(uP_s\to2i\), by the complex geometric beta remainder: its error is \(O((su)^{-1/2})+O(u)\) after multiplication by \(u\). Thus \(u(P_s-P_f)=o(1)\); removing \(k\) individual summands also costs \(o(1)\). In every nonempty group \(|p_{t_1}|\le C(fu)^{-3/2}\), and the final sum is \(O(1/u)\) by the absolute [Jacobi envelope](free-frequency-cutoff.md). Therefore \(uU_D=o(1)\). Writing \(W=P_f+\mathbb E_D U_D,\ I=\Im W/(ru)\), one has \(u\Re W=o(1)\) and \(u^2I\to2\). For bounded \(\tau/u\), the [full-group inequality](one-exceptional-full-height.md) \(\Re T/J\ge-(1+\tau)u^2/(4\tau)\) gives lower limit at least \(1/2\) for \(1+\tau\Re W+\tau(\Re T/J)I\). When \(\tau/u\to\infty\), the lower bound \(\Re T/J\ge c\tau\) makes the positive term of order \((\tau/u)^2\) dominate \(o(\tau/u)\).

Suppose \(du\to X\in(0,\infty)\). Since \(uh=o(1)\), the termwise bound gives \(uU_D=o(1)\). The [semicircle limit](one-exceptional-full-height.md) for \(P_f\) yields \(u\Re W\to C(X)>0\) and \(u^2I\to S(X)\in(0,4)\). If \(\tau/u\) is bounded, the preceding group inequality gives a strictly positive lower limit; if it is unbounded pass to \(\tau/u\to\infty\) and use the positive sign of \(\Re T/J\).

Finally take \(du\to0\), allowing the removable endpoint. Then \(\Re P_f\sim f\), \(\Im P_f/(ru)\sim f^2/2\). A single product in (1) has phase \(a^\ell\) times real factors of absolute value at most one; its normalized imaginary component is bounded by \(\ell/r\le 2d\). Thus the active corrections cost \(O_k(h)\) and \(O_k(dh)\) in the two coordinates, respectively. Both total coordinates are positive and the negative part allowed by the full-group inequality costs \(O((du)^2)=o(1)\).

This excludes all failure sequences for the limiting groups and establishes some \(\epsilon_k,d_k\). At each fixed \(d\) the [common dilute result](dilute-mixed-terminal-heights.md) handles actual ranks with vanishing selected fraction. Every other rank sequence passes to a positive density and one of finitely many fixed deadline profiles, where the terminal transfer applies. An arbitrary choice of physical columns within the stated board uses at most \(k\) exceptional columns and has the required terminal restrictions. The four group signs at the true nodes give the full weighted conclusion.

## One additional height is unrestricted

In the physical-board theorem one may add **one more column at any height from \(n-1-d\) to \(n-1\)**. The same existential quantifiers hold after decreasing \(\epsilon_k\) and increasing the deficit and rank floors if necessary. Thus when \(k=1\), the two exceptional heights can be different, one anywhere in the full terminal interval and the other within the stated proportional range of its lower boundary.

Argue again by contradiction along \(d\to\infty\). Let \(F=d-h\) with \(h=o(d)\) bound the extensions of the other \(k\) exceptions. The additional column has deficit \(g\). If it is unselected, or \(g\ge F\), use the preceding theorem for up to \(k+1\) clustered columns. Otherwise a selected terminal set \(D\) meets the first \(F\) positions only in \((g,F]\), where it has at most one mark. Let \(s(D)\) be the last saturated prefix in the entire profile. If there is no early mark, \(s(D)\) is either at most \(g\) or at least \(F\), because all prefixes strictly between \(g\) and \(F\) have capacity one. In fact the first \(g\) positions are permanently forbidden. If there is one early mark, every prefix from it through \(F\) is saturated. Conditional on the latter event its position \(t\) is uniform on \((g,F]\), even conditionally on the late configuration, by exchangeability within this interval.

Thus the contribution \(W\) in \(E=1+\tau W\) through \(F\) is exactly
\[
 W_{\rm early}=aP_g+bP_F+cV,\qquad a+b+c=1,\qquad
 V=P_F-\frac{P_F-P_g}{F-g}
       -\frac{1}{F-g}\sum_{\substack{g<i,\ j\ge1\\ i+j\le F}}p_i p_j .
 \tag{2}
\]
Here \(a,b\) are the probabilities of the two no-early-mark cases just described and \(c\) is the probability of one early mark. For fixed \(t\) the missed pivot is \(p_t\); above \(t\) the sole compulsory cut subtracts \(p_t p_{\ell-t}\). In the case of mass \(a\) every addition in \((g,F]\) is legal. Counting its \(F-g\) images, whose unique early mark identifies the preimage, gives
\[
           (F-g)\tau a\le(1-\tau)c .
 \tag{3}
\]
This also holds in the continuous terminal limit \(\tau=1\).

For the remaining pivot positions \(\ell>F\), group the fixed-\(D\) expansion as before. Its empty group is a suffix difference \(P_s-P_F\) up to at most \(k+1\) omissions when \(s>F\). A group with a chosen cut \(>F\) has one of its first two increments \(>F/2\), since there is at most one early mark. If its only chosen cut is an early \(t\le F\), then either \(t>F/2\), or its final summed factor is \(P_{s-t}-P_{F-t}\) with \(F-t\ge F/2\), up to at most \(k+1\) omissions each of index \(>F/2\). On the strips \(u\ge u_0\) these observations give \(O_k(F^{-1/2})\) in both coordinates, with a strip-dependent constant, by precisely the partial-sum and product bounds above. When \(u\to0,\ Fu\to\infty\), they give \(o(1/u)\) in absolute value using the beta remainder and the absolute Jacobi envelope. When \(du\) is bounded the direct active-sum bound is \(O_k(h)\) in modulus and \(O_k(dh)\) in normalized imaginary part.

On a fixed strip, \(V-P_F=o(1)\) in both coordinates. If \(F-g\) is a fixed positive fraction of \(F\), the numerator of the twofold sum has absolute bound \(O_{u_0}(1)\) and central angular derivative \(O_{u_0}(\sqrt F)\), by summing one derivative against the absolutely summable other factor. If \(g/F\to1\), the first factor has index \(>g\); after averaging over that index the derivative costs \(O_{u_0}(g^{-1/2}+g^{-3/2}\sqrt F)=o(1)\), and the omitted single-term average is also \(o(1)\). For \(\tau\) bounded below, (3) forces \(a\to0\) in the first case, and in the second \(P_g-P_F=o(1)\) in both coordinates. This transfers the common-height margin. For \(\tau\to0\), the convex combination of \(P_g,P_F\) has upper Fejér bound \(3.54\) and nonnegative scaled imaginary part, and the residual \(o(1)\) in both coordinates suffices by the full-group strip bounds.

At \(du\to\infty,\ u\to0\), one has \(uV\to2i\). For \(F-g\) comparable with \(F\), the double-sum cost after normalization is \(O(1/(Fu))\). For \(g/F\to1\), average over its first large index and bound the remaining sum by \(C/u\), giving \(O((gu)^{-3/2})\) after multiplying by \(u\). The other term removed in (2) has modulus at most one. On a subsequence with \(gu\to x<\infty\), \(uP_g\to Z(x)\), where \(Z(0)=0,\ \Re Z(x)\ge0,\ 0\le\Im Z(x)<4\). If \(gu\to\infty\) the limit is \(2i\). For bounded \(\tau/u\) the group inequality gives a positive lower limit as before. If \(\tau/u\to\infty\), then \(F\tau\to\infty\); (3) makes \(a\to0\) unless \(g/F\to1\) along a further subsequence, where \(uP_g\to2i\) anyway. Thus \(u^2I\to2\), and the positive quadratic group term dominates \(O(\tau/u)\).

At \(du\to X\in(0,\infty),\ gu\to x\in[0,X]\), the restricted simplex gives \(uV\to Z(X)-A(x,X)\) for the [arbitrary-height triangle](arbitrary-exceptional-height.md). At \(x=X\) the correction has modulus \(O(u(F-g))+O(u)=o(1)\), also for bounded active length. Hence all three forward real limits in (2) are nonnegative, and their imaginary parts lie in \([0,4)\). The bounded \(\tau/u\) case follows immediately. If \(\tau/u\to\infty\), both coordinates of \(W\) have strictly positive scaled limits along subsequences: the sole possibility with a zero coordinate is \(x=0\) from \(P_g\), where (3) forces \(a\to0\) because \(F\tau\to\infty\).

At \(du\to0\), conditioning on one early mark \(t\) gives the two coordinates of its contribution through \(F\) as \(t-1+o(F)\) and \(t(t-1)/2+o(F^2)\), uniformly in \(t\). Indeed each pair \(p_\ell-p_t p_{\ell-t}\) after \(t\) has respective components \(o(1),o(\ell)\). The uniform average over \(t\in(g,F]\) is consequently at least \((1/2-o(1))F,\ (1/6-o(1))F^2\), using the full interval for its smallest averages. The two coordinates of \(P_F\) are asymptotic to \(F,F^2/2\); those of \(P_g\) are nonnegative. If \(g>F/2\), these lower bounds already give positive margins of order \(F,F^2\) in the mixture, absorbing the late costs \(O_k(h),O_k(dh)\). If \(g\le F/2\), (3) gives \(b+c\ge c_0\min(1,d\tau)\) with an absolute \(c_0>0\). A late pivot requires \(D\ne\varnothing\), because every singleton beyond \(F\) is feasible. For the Bernoulli law conditioned on a down-set, each one-site occupancy is at most \(\tau\), by conditioning on that site's two states before restricting to the down-set. Hence \(\Pr(D\ne\varnothing)\le\min(1,d\tau)\). The actual late costs are \(O_k((b+c)h),O_k((b+c)dh)\) and are absorbed by the two positive contributions from \(b+c\). This proves positivity of both coordinates even when activity tends to zero arbitrarily quickly. Since \(I=O_k(d^2)\), the negative part allowed by the full-group inequality is still \(O_k((du)^2)\). The fixed-deficit actual-node transfer completes the proof.

## Eight full columns together with clustered intermediate heights

Fix \(k\). One may add **up to eight full-height columns** to the original board with up to \(k\) independently varying clustered columns, with the same existential quantifiers on \(\epsilon_k,d_k,N_{d,k}\). More generally, any fixed upper bound \(T\) for which the [single-ceiling functions](fixed-cardinality-bessel.md) \(L_0,\ldots,L_T\) have the three strict signs gives this theorem with \(T\) full columns. The directed certificate proves these hypotheses through \(T=8\).

Fix a selection with \(1\le t\le T\) full columns; \(t=0\) is the first theorem above. The first \(F=d-o(d)\) positions have constant ceiling \(t\). Let \(w_m\) be the conditional probability that exactly \(m\) early rows are occupied and the last saturated prefix \(s(D)\) satisfies \(s(D)\ge F\), and write \(w=\sum_{m=0}^t w_m\). If \(s(D)<F\) then no early positions are pivotal: early prefixes have a constant capacity, so any saturation in them persists through \(F\). Otherwise every vacant early position is pivotal. Conditional on its cardinality and on the late configuration the early set is uniform. Hence its exact contribution to \(W\) is
\[
                W_{\rm early}
                   =\sum_{m=0}^t w_m(1-m/F) W_{F,m}.                  \tag{4}
\]
Indeed a prescribed pivot is vacant with probability \(1-m/F\), and conditionally its other \(m\) marks are uniform over the remaining \(F-1\) positions. This gives precisely the single-ceiling inclusion-exclusion formula.

On the exceptional event of probability \(1-w\), any vacant early position can be added. Each resulting set has at most \(t\) possible preimages by removing an early mark. Counting weighted images gives \((F-t)\tau(1-w)\le t(1-\tau)\). Therefore \(w\to1\) whenever \(F\tau\to\infty\). Uniformly in the entire density interval one has
\[
        w\ge c_T\min(1,(F\tau)^t),\qquad
        \Pr_\mathcal A(|D|\ge t)\le C_T\min(1,(d\tau)^t).
 \tag{5}
\]
For the lower bound at \(F\tau\le 4T+1\), the event of exactly \(t\) early marks and no late ones is feasible, has \(s(D)\ge F\), and has unconditioned probability \(\binom Ft\tau^t(1-\tau)^{d-t}\). Conditioning on feasibility only increases that probability, and \(d/F\to1\). Above this fixed range use the preceding exchange bound. For the upper bound, each prescribed \(t\)-subset is entirely occupied with conditional probability at most \(\tau^t\), since forcing its coordinates to one can only lower the probability of a down-set. Sum over the \(t\)-subsets.

For the late positions in (1), at most \(T+k\) cuts are possible. If a group has any chosen cut beyond \(F\), one of its first \(t+1\) increments has length at least \(F/(t+1)\). If all chosen cuts are early and the last lies at or beyond \(F/2\), one increment has length at least \(F/(2t)\). If all cuts end before \(F/2\), including the empty group, the final factor is a partial-sum difference starting above \(F/2\), with at most \(T+k\) omissions. The same strip and large-\(du\) arguments consequently bound the late part by \(o(1)\) in both strip coordinates and by \(o(1/u)\) in absolute value for \(u\to0,\ du\to\infty\). For bounded \(du\) its absolute size is \(O_{T,k}(h)\). A late pivot requires \(|D|\ge t\), since every set of size at most \(t\) is feasible using the full columns alone. Equations (5) therefore improve the two late bounds to \(O_{T,k}(wh),O_{T,k}(wdh)\) for the thin endpoint \(du\to0\).

On each strip the finitely many \(W_{F,m}\) differ in both coordinates from \(P_F\) by \(o(1)\). At positive density \(w\to1\); at vanishing density the factor \(0\le w\le1\) preserves the common Fejér upper bound \(3.54\) and its nonnegative lower bound, up to \(o(1)\). At \(u\to0,\ du\to\infty\), \(uW_{F,m}\to2i\) for each \(m\). At \(du\to X>0\) these limits are \(L_m(X)\). The full-group lower bound thus applies when \(\tau/u\) is bounded, including any residual weight \(1-w\) at zero. When \(\tau/u\to\infty\) in these two regimes, \(F\tau\to\infty\), so \(w\to1\) and the scaled imaginary coordinate has a strictly positive lower limit. The positive group term then dominates \(O(\tau/u)\). At \(du\to0\) the two early coordinates are bounded below by \(c_T wF,c_T wF^2\) by (2) of the single-ceiling proof. They absorb the relative late errors from (5), and \(u^2 I=O_{T,k}((du)^2)\). This proves the mixed-height conclusion at all selection densities and all true nodes by the same rank passage.
