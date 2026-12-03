# Independent check of the one-third activity bound

The [one-third all-board theorem](../schubert/one-third-cell-activity.md) holds for the original feasible placement law, with every admissible rank and finite nonnegative cell weights. The following check includes the signs of the one-cut terms and the numerical constants.

At the central point the two parity subsequences of \(M_m E_m\) have initial values \((3/2)[(3/2)^2-3/4]=9/4\) and \(5/2\). The two positive rational successive differences and the common Wallis limit in the [single-cut energy calculation](../../priority-frontier/schubert/single_cut.md) bound the entire sequence above by \(8/\pi\). On the first half interval \(E_m(\phi)\le E_m(\pi/2)\) by monotonicity. In the large-\(z\) part of the upper amplitude estimate, \(z^2>2^{4/3}>9/4\) implies \(1-3/(4z^2)>2/3\); hence \((8/\pi)/(1-3/(4z^2))<4\). In the complementary part \(2z^{-3/2}\ge1\). This works also in degree zero.

The [extreme-point argument](all-rank-small-cell-activity-review.md) gives \(n^2u^2>3\) at each interior critical point of an ordinary row. Writing \(z=M_nu\), there \(q>0\) and
\[
 E=(q+9\cot^2\phi/4)u^3 A_n^2,
 \qquad q+9\cot^2\phi/4=M_n^2+3/(2u^2)-9/4.
\]
Insert the lower central energy and \(q(\pi/2)\le M_n^2\) into \(E\ge E_c q/q_c\). The resulting lower squared amplitude is at least \((9/4)z^{-3}(1-3/(4z^2))/(1+3/(2z^2))\ge(9/8)z^{-3}\). The two bounds on opposite row amplitudes therefore give the ratio constant \(2/(3/\sqrt8)=4\sqrt2/3\).

At each critical point the denominator \(A_n\) is nonzero. All singleton inclusion–exclusion terms appear with a minus sign. Dividing the whole polynomial by \(A_n\) first leaves each of them as minus the *signed* ratio \(A_j A_{n-j}/A_n\), which is strictly less than one before negation by the single-cut theorem. This justifies a lower debit of one per singleton even if some signed ratios are negative. For \(h\ge2\) the largest gap \(m\ge n/(h+1)\) satisfies \(M_n/M_m\le h+1\), and every other normalized Jacobi factor has modulus at most one. For a placement with \(D\) rooks, each subset of \(h\) occupied rows has a unique corresponding subset of its cells. Thus deletion gives \(\mathbb E\binom Dh\le e_h((w_e/(1+w_e))_e)\le T^h/h!\) without assuming independence under the conditioned law.

At \(T=1/3\) the terms for \(h=2,3,4\) before the amplitude constant are \(\sqrt3/6,4/81,5\sqrt5/1944\). The ratio of consecutive terms for \(h\ge5\) is \([(h+2)/(h+1)]^{3/2}/[3(h+1)]\), decreasing and initially less than \(1/13\). Applying the stated rational square-root ceilings gives a strict bound of 0.985 on the total loss including the singleton. The endpoint signs come from the positive empty placement. The intermediate-value and degree count proves the claimed simplicity for every rank, with degree one requiring only its endpoints.
